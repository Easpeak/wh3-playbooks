#!/usr/bin/env python3
"""Build the game data files that are not about skills: units, characters, buildings, technologies,
items, factions, mechanics, settlements and campaign rules.

Input : the same dump as build_skills.py, github.com/Shazbot/WH3-Dump (tables, texts and campaign scripts).
Output: Markdown files in --out. Needs `pip install lupa` to read the campaign scripts.

Example:
  python3 -B tools/build_data.py --dump ../WH3-Dump --race dwarfs --patch 9.0.6 \
          --stats tools/stats_check.json --out data
"""
import argparse, collections, datetime, glob, itertools, json, os, re, subprocess
import build_skills as bs
from build_data_campaign import Campaign

RACES = {
    "dwarfs": {
        "name": "Dwarfs", "code": "dwf", "culture": "wh_main_dwf_dwarfs", "sub": "wh_main_sc_dwf_dwarfs",
        "lords": [("Malakai Makaisson", "wh3_dlc25_dwf_malakai", "wh3_dlc25_dwf_malakai_makaisson"),
                  ("Thorgrim Grudgebearer", "wh_main_dwf_dwarfs", "wh_main_dwf_thorgrim_grudgebearer"),
                  ("Belegar Ironhammer", "wh_main_dwf_karak_izor", "wh_dlc06_dwf_belegar")],
        "techs": "dwf_mil",
    },
    "high_elves": {
        "name": "High Elves", "code": "hef", "culture": "wh2_main_hef_high_elves", "sub": "wh2_main_sc_hef_high_elves",
        "lords": [("Tyrion", "wh2_main_hef_eataine", "wh2_main_hef_tyrion")],
        "techs": "hef_mil",
    },
}
CAMPAIGN = "wh3_main_combi"
MAX_KB = 28
NEUTRAL = ["wh2_pro08_neu_cha_gotrek", "wh2_pro08_neu_cha_felix", "wh3_dlc23_neu_cha_ulrika"]     # can join several races


def num(v):
    return "%g" % round(float(v or 0), 2)


class Game:
    def __init__(self, dump, race):
        self.dump, self.r = dump, RACES[race]
        self.race, self.code = race, self.r["code"]
        self.d = d = bs.Data(bs.Db(dump))
        self.T, self.loc = d.db.table, d.db.loc
        self.book = bs.Book(d, self.code, f"_{self.code}_", {}, {})
        for s in self.book.sets:                        # same order as build_skills.py, so [U1] means the same list
            self.book.character(s, "x")
        self.w = self.book.w
        self.skill_groups = len(self.w.groups)
        self.old_abilities = set(re.sub(r" \[T\]", "", r) for r in self.book.ability_rows())
        self.w.used_abilities = collections.OrderedDict()
        ctx = {j["key"]: j["army_special_ability"] for j in self.T("battle_context_army_special_ability_junctions")}
        for e in self.T("effect_bonus_value_battle_context_army_special_ability_junctions"):
            ab = next((v for v in e.values() if v in ctx), None)
            if ab:
                key = next(v for v in e.values() if v in self.d.effect_loc or "effects_description_" + v in self.d.effect_loc)
                self.d.effect_ability[key].append(("enable", ctx[ab]))
        self._cond, self.expr = {}, {r["key"]: r["expression"] for r in self.T("building_effect_context_expressions")}
        self.race_factions = sorted(r["key"] for r in self.T("factions") if r["subculture"] == self.r["sub"]
                                    and not re.search(r"rogue|_qb|separatist|rebel|invasion|intervention|mutineer|_mp_|prologue|_waaagh|brayherd", r["key"]))
        self.ctx = {k[len("building_effect_context_expressions_display_text_"):]: self.text(v)
                    for k, v in self.loc("building_effect_context_expressions").items()}
        T = self.T
        self.levels = {b["level_name"]: b for b in T("building_levels")}
        self.chain_levels = collections.defaultdict(list)
        for b in T("building_levels"):
            self.chain_levels[b["chain"]].append(b)
        self.chain_row = {c["key"]: c for c in T("building_chains")}
        self.beff = collections.defaultdict(list)
        for e in T("building_effects_junction"):
            self.beff[e["building"]].append((e["effect"], e["effect_scope"], float(e["value"]), e["context_requirement"]))
        ids = {a["set_id"] for a in T("building_chain_availabilities")
               if a["culture"] == self.r["culture"] and not a["faction"] and a["campaign"] in ("", CAMPAIGN)}
        in_sets = collections.defaultdict(list)
        for c in T("building_chain_availability_sets"):
            in_sets[c["id"]].append(c["building_chain"])
        self.chains = [c for i in sorted(ids) for c in in_sets[i]]
        sub_of = {r["key"]: r["subculture"] for r in T("factions")}
        self.own_chains, self.closed_chains = {}, {}        # a faction with a building list of its own, for example Sea Lord Aislinn
        for a in T("building_chain_availabilities"):
            if a["faction"] and sub_of.get(a["faction"]) == self.r["sub"] and a["campaign"] in ("", CAMPAIGN):
                self.own_chains[a["faction"]] = [c for c in in_sets[a["set_id"]] if c not in self.chains]
                self.closed_chains[a["faction"]] = [c for c in self.chains if c not in in_sets[a["set_id"]]]
        for cs in self.own_chains.values():
            self.chains += cs
        self.bundle_eff = collections.defaultdict(list)
        for e in T("effect_bundles_to_effects_junctions"):
            self.bundle_eff[e["effect_bundle_key"]].append((e["effect_key"], e["effect_scope"], float(e["value"]), ""))
        self.pool = collections.defaultdict(list)
        for e in T("resource_cost_pooled_resource_junctions"):
            self.pool[e["resource_cost"]].append(e)
        self.factor = {f["unique_id"] if "unique_id" in f else f["factor"]: f for f in T("pooled_resource_factor_junctions")}
        self.trade = collections.defaultdict(list)
        for e in T("resource_cost_trade_resource_junctions"):
            self.trade[e["resource_cost"]].append(e["trade_resource"])
        self.gold = {e["id"]: float(e["treasury_cost"] or 0) for e in T("resource_costs")}

    # ------------------------------------------------------------ text
    TABLES = None

    def text(self, t):
        """Text of the game without markup. {{tr:key}} can point into any text table."""
        if self.TABLES is None:
            Game.TABLES = sorted((os.path.basename(p)[:-10] for p in glob.glob(f"{self.dump}/text/db/*__.loc.tsv")), key=len, reverse=True)

        def sub(m):
            k = m.group(1)
            for tab in self.TABLES:
                if k.startswith(tab + "_") and k in self.loc(tab):
                    return re.sub(r"\{\{tr:([^}]+)\}\}", sub, self.loc(tab)[k])
            return m.group(0)
        return self.d.clean(self.d.resolve(re.sub(r"\{\{tr:([^}]+)\}\}", sub, t or "")))

    def get(self, table, key):
        return self.text(self.loc(table).get(key, ""))

    def in_set(self, faction, name):
        """Is a faction in a set of factions? The most exact entry decides: faction, then subculture, then culture."""
        if not hasattr(self, "_sets"):
            self._sets = collections.defaultdict(list)
            for r in self.T("faction_set_items"):
                self._sets[r["set"]].append(r)
        hit = None
        for col, key in (("culture", self.r["culture"]), ("subculture", self.r["sub"]), ("faction", faction)):
            for r in self._sets.get(name, []):
                if r[col] == key:
                    hit = r["remove"] != "true"
        return bool(hit)

    def condition(self, key):
        """Text for the condition of a building effect. "" = always true for this race, None = never true.

        The game leaves many conditions without a text. They are worked out here from the expression itself, for every faction of the race."""
        if key in self._cond:
            return self._cond[key]
        said = self.ctx.get(key, "")
        said = "" if re.match(r"\W*PH\b", said) else said.rstrip(": ")
        expr, factions = self.expr[key], self.race_factions
        free, result = [], {}
        for f in factions:
            free = []

            def value(m):
                region, what, op, args = bool(m[1]), m[2], m[3], re.findall(r'"(\w+)"', m[0])
                if region and said:                         # the settlement can belong to somebody else, and the game says so
                    free.append(m[0])
                    return f" x[{len(free) - 1}] "
                v = {"CultureKey": self.r["culture"] in args, "SubcultureKey": self.r["sub"] in args, "RecordKey": f in args,
                     "RecordKeyIsOneOf": f in args, "IsInFactionSet": any(self.in_set(f, a) for a in args), "CampaignKey": "wh3_main_combi" in args}[what]
                return f" {v ^ (op in ('!=', '== false'))} "
            e = re.sub(r'(Region\.)?(?:Owner|CampaignModelRoot)\.(CultureKey|SubcultureKey|RecordKeyIsOneOf|RecordKey|IsInFactionSet|CampaignKey)\s*(?:\([^)]*\)\s*(== true|== false)?|(?:==|!=)\s*"\w+")',
                       lambda m: value([m[0], m[1], m[2], m[3] or ("!=" if "!=" in m[0] else "")]), expr)
            def other(m):
                free.append(m[0])
                return f" x[{len(free) - 1}] "
            e = re.sub(r"(?:Region|Province|Owner)\.\w+(?:\.\w+)*(?:\([^()]*(?:\([^()]*\))?[^()]*\))?(?:\s*(?:==|!=|>=|<=|>|<)\s*[\w.\"]+)?", other, e)
            e = re.sub(r"!(?!=)", " not ", e.replace("&&", " and ").replace("||", " or "))
            got = set()
            for x in itertools.chain([(True,) * len(free)], itertools.product((False, True), repeat=len(free))):
                got.add(bool(eval(e, {"x": x})))
                if len(got) == 2:
                    break
            result[f] = got.pop() if len(got) == 1 else "open"
        yes = [f for f in factions if result[f] is not False]
        if not yes:
            c = None
        else:
            names = lambda fs: ", ".join(sorted({self.faction(f) for f in fs}))
            who = "" if len(yes) == len(factions) else f"Only {names(yes)}" if len(yes) <= len(factions) / 2 else f"Not for {names(f for f in factions if f not in yes)}"
            is_open = any(result[f] == "open" for f in yes)
            if is_open and not said:
                said = self.SPECIAL if key == "IsNOTUniqueRegionOrFort" else f"[CHECK] condition {key}"
            c = ": ".join(x for x in (who, said if is_open else "") if x)
        self._cond[key] = c
        return c

    SPECIAL = "Not in special settlements"

    def special_settlements(self):
        return sorted({self.region(k) for k in re.findall(r'"(wh\w*_combi_\w+)"', self.expr["IsNOTUniqueRegionOrFort"])})

    def effects(self, rows):
        """rows = [(effect, scope, value, condition)] -> one line of text, like the Effect column of the skill files."""
        return "; ".join(self.effect_parts(rows))

    def effect_parts(self, rows):
        out = collections.OrderedDict()
        for e, sc, v, cond in rows:
            t = self.w.effect_line(e, sc, [v])
            if not t or t == "Stance" or re.search(r"^\W*(hidden(?! armies)|ph\]|dummy|placeholder)|Used in climates, on faction buildings", t, re.I):
                continue
            t = re.sub(r"\s*\(HIDDEN[^)]*\)", "", t).replace("::", ":")
            on = [(bonus, ab) for bonus, ab in self.d.effect_ability.get(e, []) if bonus.startswith("enable")]
            for bonus, ab in on:
                self.w.used_abilities.setdefault(ab, set()).add("over" if bonus != "enable" else "base")
            said = re.findall(r'"([^"]+)"', t)
            if len(on) == 1 and said and on[0][0] == "enable":       # effect text and ability can have different names
                flat = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
                if flat(said[0]) != flat(self.d.ability_name(on[0][1])):
                    self.w.alias.setdefault(on[0][1], said[0])
            g = self.w.group_id(e, sc)
            stat, target = t, ""
            if g and " for " in t:
                stat, target = t.split(" for ", 1)
            scope = self.scope(sc)
            c = self.condition(cond) if cond else ""
            if c is None:                                   # can never be true for this race in Immortal Empires
                continue
            hit = next((x for x in out if g and x[1] == g and x[2] == scope and x[3] == c), None)
            lst = out.setdefault(hit or (target, g, scope, c), [])
            if stat not in lst:
                lst.append(stat)
        parts = []
        for (target, g, scope, c), stats in out.items():
            t = (" & " if g or scope else "; ").join(stats) + (f" for {target}" if g and target else "") + (f" [{g}]" if g else "")
            parts.append((f"{c.rstrip(':')}: " if c else "") + t + (f" {scope}" if scope else ""))
        return parts

    def scope(self, k):
        t = self.text(self.loc("campaign_effect_scopes").get("campaign_effect_scopes_localised_text_" + k, ""))
        if t:
            return t
        k = k.replace("_unseen", "")
        known = {"faction_to_faction_own": "faction", "building_to_faction_own": "faction", "province_to_region_own_factionwide": "factionwide",
                 "faction_to_region_own": "all settlements", "faction_to_province_own": "all provinces", "faction_to_force_own": "all armies",
                 "building_to_building_own": "", "region_to_region_own": "", "region_to_province_own": "local province", "province_to_province_own": "local province",
                 "building_to_region_own": "", "foreign_building_to_province": "local province", "foreign_building_to_region": "",
                 "building_to_province_own": "local province", "in_all_provinces": "all provinces", "force_to_force_own": "own army",
                 "province_to_force_own_provincewide": "own armies in the province", "building_to_force_own_provincewide": "own armies in the province",
                 "region_to_force_own": "own armies in the region", "building_to_forces_in_adjacent_regions": "own armies in adjacent regions",
                 "building_to_force_own_in_adjacent_province": "own armies in adjacent provinces",
                 "province_to_faction": "faction", "character_to_faction_own": "faction", "region_to_faction_own": "faction"}
        if k in known:
            return f"({known[k]}*)" if known[k] else ""
        return ""

    def cost(self, rc):
        """Text for a resource cost: Oathgold, trade goods and so on."""
        out = []
        if self.gold.get(rc):
            out.append(f"{num(abs(self.gold[rc]))} gold")
        for p in self.pool.get(rc, []):
            f = self.factor.get(p["pooled_resource_factor"], {})
            res = f.get("resource", "") or f.get("pooled_resource", "")
            nm = self.get("pooled_resources", "pooled_resources_display_name_" + res) or res.replace("_", " ")
            out.append(f"{num(abs(float(p['amount'])))} {nm}")
        for t in self.trade.get(rc, []):
            out.append(self.get("resources", "resources_onscreen_text_" + t) or t)
        return ", ".join(out)

    def building(self, b):
        """Name of a building level as this race sees it."""
        n = self.loc("building_culture_variants")
        for suf in ("", self.r["culture"] + self.r["sub"], self.r["culture"], self.r["sub"]) + tuple(f for _, f, _ in self.r["lords"]):
            v = n.get("building_culture_variants_name_" + b + suf)
            if v:
                return self.text(v)
        for k, v in n.items():
            if k.startswith("building_culture_variants_name_" + b) and re.match(r"(wh|$)", k[len("building_culture_variants_name_" + b):]):
                return self.text(v)
        return ""

    def region(self, k):
        return self.get("regions", "regions_onscreen_" + k) or k

    def faction(self, k):
        return self.get("factions", "factions_screen_name_" + k) or k


def meta_of(a):
    try:
        sha, when = subprocess.run(["git", "-C", a.dump, "log", "-1", "--format=%h %cs"], capture_output=True, text=True, check=True).stdout.split()
        src = f"github.com/Shazbot/WH3-Dump commit {sha[:7]} of {when}"
    except Exception:
        src = "local export"
    return {"patch": a.patch, "date": datetime.date.today().isoformat(), "source": src}


def head(title, meta, extra):
    return [f"# {title}", "",
            f"Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch {meta['patch']}. No mods.",
            f"Built: {meta['date']} by `tools/build_data.py`. Do not edit by hand, run the script again.",
            f"Source: game files, {meta['source']}.", *extra, ""]


def table(cols, rows):
    return bs.table(cols, ["| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows])


# ---------------------------------------------------------------- units
class Units:
    def __init__(self, g):
        T = g.T
        self.g, self.d = g, g.d
        self.main, self.land = g.d.main, g.d.land
        self.ent = {e["key"]: e for e in T("battle_entities")}
        self.arm = {a["key"]: a["armour_value"] for a in T("unit_armour_types")}
        self.shield = {a["key"]: a["missile_block_chance"] for a in T("unit_shield_types")}
        self.eng = {e["key"]: e for e in T("battlefield_engines")}
        self.mount = {m["key"]: m for m in T("mounts")}
        self.art = {m["key"]: m for m in T("land_unit_articulated_vehicles")}
        self.melee = {m["key"]: m for m in T("melee_weapons")}
        self.missile = {m["key"]: m for m in T("missile_weapons")}
        self.shot, self.boom = g.d.shot, g.d.boom
        self.more = collections.defaultdict(list)
        for r in T("missile_weapons_to_projectiles"):
            self.more[r["missile_weapon"]].append(r["projectile"])
        self.attr = collections.defaultdict(list)
        for r in T("unit_attributes_to_groups_junctions"):
            self.attr[r["attribute_group"]].append(r["attribute"])
        self.hidden_attr = {a["key"] for a in T("unit_attributes") if a.get("is_hidden_in_ui") == "true"}
        self.abil = collections.defaultdict(list)
        for r in T("land_units_to_unit_abilites_junctions"):
            if r["culture"] in ("", "*", g.r["culture"]):
                self.abil[r["land_unit"]].append(r["ability"])
        self.allowed = collections.defaultdict(list)
        usable = {b["level_name"] for c in g.chains for b in g.chain_levels[c]}
        for r in T("building_units_allowed"):
            if r["building"] in usable:
                self.allowed[r["unit"]].append((r["building"], r["XP"], r["conditions"], r["faction"]))
        self.all = [u for u in self.main if f"_{g.code}_" in u]

    def name(self, u):
        n = self.d.unit_name(u)
        return n + " (Malakai's Adventures)" if u.endswith("_malakai") else n

    def f(self, row, col):
        return float((row or {}).get(col) or 0)

    def health(self, u):
        """Health on Ultra unit size. The same formula as twwstats.com, which goes by the caste of the unit, not by its category."""
        m, l = self.main[u], self.land[self.main[u]["land_unit"]]
        e, f, caste = self.ent[l["man_entity"]], self.f, m["caste"]
        men, man, plus = f(m, "num_men"), f(e, "hit_points"), f(l, "bonus_hit_points")
        en = self.eng.get(l["engine"])
        ee = self.ent.get(en["battle_entity"]) if en else None
        mt = f(self.ent.get(self.mount[l["mount"]]["entity"]) if l["mount"] in self.mount else None, "hit_points")
        n_eng, n_mnt = f(l, "num_engines"), f(l, "num_mounts")
        art = f(self.ent.get(self.art[l["articulated_record"]]["articulated_entity"]) if l["articulated_record"] in self.art else None, "hit_points")
        if n_eng:
            engine = f(ee, "hit_points")
            if caste == "warmachine" and e["type"] == "man" and ee and ee["type"] != "chariot" and "no_crew" not in en["engine_type"].lower():
                return men * (man + plus) + n_eng * (engine + plus)
            return men * man + n_mnt * (n_eng if caste == "chariot" else 1) * mt + n_eng * (engine + plus) + n_eng * art
        if n_mnt:
            return men * man + (men if caste in ("melee_cavalry", "missile_cavalry", "war_beast") else n_mnt) * (mt + plus)
        return men * (man + plus)

    def speed(self, u):
        l = self.land[self.main[u]["land_unit"]]
        e = self.ent[l["man_entity"]]
        if l["mount"] in self.mount:
            e = self.ent.get(self.mount[l["mount"]]["entity"], e)
        elif l["engine"] in self.eng and self.eng[l["engine"]]["battle_entity"] in self.ent and l["category"] not in ("artillery",):
            e = self.ent[self.eng[l["engine"]]["battle_entity"]]
        fly = self.f(e, "fly_speed") * 10
        return f"{num(fly)} flying" if fly else num(self.f(e, "run_speed") * 10)

    def stat_row(self, u):
        m, l = self.main[u], self.land[self.main[u]["land_unit"]]
        w = self.melee.get(l["primary_melee_weapon"], {})
        dmg = f"{num(w.get('damage'))} + {num(w.get('ap_damage'))}" + ("" if w.get("is_magical") != "true" else " magical") + \
              (" flaming" if self.f(w, "ignition_amount") > 0 else "")
        plus = [f"+{num(w[c])} {t}" for c, t in (("bonus_v_large", "large"), ("bonus_v_infantry", "infantry")) if self.f(w, c)]
        res = [f"{num(l[c])}% {t}" for c, t in (("damage_mod_physical", "physical"), ("damage_mod_missile", "missile"), ("damage_mod_magic", "spell"),
                                                ("damage_mod_flame", "fire"), ("damage_mod_all", "ward")) if self.f(l, c)]
        return [num(m["num_men"]), num(self.health(u)), self.arm.get(l["armour"], "0"), num(self.shield.get(l["shield"], 0)) + "%", num(l["morale"]),
                self.speed(u), num(l["melee_attack"]), num(l["melee_defence"]), num(l["charge_bonus"]), dmg, ", ".join(plus) or "-", ", ".join(res) or "-"]

    def crew_guns(self, land_unit):
        """[(missile weapon, number of crew places)] of a unit whose crew has weapons of its own."""
        if not hasattr(self, "_crew"):
            T = self.g.T
            gun = {r["key"]: r["primary_missile_weapon"] for r in T("battle_entity_stats") if r["primary_missile_weapon"]}
            man = {r["key"]: gun.get(r["battle_entity_stats"]) for r in T("battle_personalities")}
            self._crew = collections.defaultdict(collections.Counter)
            for r in T("land_units_to_battle_personalities_junctions"):
                if man.get(r["battle_personality"]):
                    self._crew[r["land_unit"]][man[r["battle_personality"]]] += 1
        return sorted(self._crew.get(land_unit, {}).items())

    def gun_name(self, w):
        return re.sub(r"^wh\d?_[a-z0-9]+_[a-z]+_(thunderbarge_)?", "", w).replace("_grungni", "").replace("_", " ")

    def switch_ammo(self, u):
        """[(missile weapon, text of the effect that unlocks it)]"""
        if not hasattr(self, "_switch"):
            T = self.g.T
            eff = collections.defaultdict(list)
            for r in T("effect_bonus_value_missile_weapon_junctions"):
                eff[r["missile_weapon_junction"]].append(r["effect"])
            self._switch = collections.defaultdict(list)
            for r in T("unit_missile_weapon_junctions"):
                for e in eff.get(r["id"], []):
                    t = self.g.w.effect_line(e, "", [1.0]) or ""
                    q = re.search(r'"([^"]+)"', t)
                    if q:
                        self._switch[r["unit"]].append((r["missile_weapon"], q[1]))
        return sorted(set(self._switch.get(u, [])), key=lambda x: (x[1], x[0]))

    def missile_rows(self, u):
        """One row per weapon and ammunition: [weapon, range, damage, explosion, strength per 10 s, reload, ammo, notes]"""
        l, out = self.land[self.main[u]["land_unit"]], []
        weapons = []
        if l["primary_missile_weapon"]:
            weapons.append(l["primary_missile_weapon"])
        en = self.eng.get(l["engine"])
        if en and en["missile_weapon"]:
            weapons.append(en["missile_weapon"])
        label = {}
        for w, n in self.crew_guns(self.main[u]["land_unit"]):      # guns of the crew, for example on a Thunderbarge
            if w not in weapons:
                weapons.append(w)
                label[w] = f"{n} x {self.gun_name(w)}"
        for w, t in self.switch_ammo(u):                            # ammunition from a skill, a mission or a rune
            if w not in weapons:
                weapons.append(w)
                label[w] = f"with {t}"
        for w in dict.fromkeys(weapons):
            mw = self.missile.get(w)
            if not mw:
                continue
            ammo = l["secondary_ammo"] if mw["use_secondary_ammo_pool"] == "true" else l["primary_ammo"]
            for i, p in enumerate(dict.fromkeys([mw["default_projectile"]] + self.more[w])):
                s = self.shot.get(p)
                if not s or self.f(s, "effective_range") <= 1:
                    continue
                b = self.boom.get(s["explosion_type"])
                reload = self.f(s, "base_reload_time") * (1 - self.f(l, "reload") / 100)
                shots = max(1, self.f(s, "shots_per_volley")) * max(1, self.f(s, "projectile_number")) * max(1, self.f(s, "burst_size"))
                per = self.f(s, "damage") + self.f(s, "ap_damage") + (self.f(b, "detonation_damage") + self.f(b, "detonation_damage_ap") if b else 0)
                notes = [f"+{num(s[c])} vs {t}" for c, t in (("bonus_v_large", "large"), ("bonus_v_infantry", "infantry")) if self.f(s, c)]
                notes += [t for t, ok in (("magical", s["is_magical"] == "true"), ("flaming", self.f(s, "ignition_amount") > 0)) if ok]
                if shots > 1:
                    notes.append(f"{num(shots)} projectiles per volley")
                if s["can_target_airborne"] == "false":
                    notes.append("cannot aim at flying units")
                if self.f(s, "minimum_range"):
                    notes.append(f"minimum range {num(s['minimum_range'])} m")
                nm = self.g.get("projectile_shot_type_displays", "projectile_shot_type_displays_onscreen_name_" + s["projectile_shot_type_display"]).replace("placeholder", "")
                if w in label:
                    if label[w].startswith("with ") and i == 0 and len(set(self.more[w])) > 1:
                        continue                            # the normal shot, already in its own row
                    nm = label[w]
                out.append([nm or ("second ammunition" if i else "standard"), num(s["effective_range"]),
                            f"{num(s['damage'])} + {num(s['ap_damage'])}",
                            f"{num(b['detonation_damage'])} + {num(b['detonation_damage_ap'])}, radius {num(b['detonation_radius'])} m" if b else "-",
                            num(round(per * shots * 10 / reload)) if reload else "-", num(round(reload, 1)), num(ammo), ", ".join(notes) or "-"])
        return out

    def attributes(self, u):
        l = self.land[self.main[u]["land_unit"]]
        out = []
        for a in self.attr.get(l["attribute_group"], []):
            if a in self.hidden_attr:
                continue
            t = self.g.get("unit_attributes", "unit_attributes_bullet_text_" + a)
            if t:
                out.append(t.split(": ")[0])
        if self.main[u]["can_siege"] == "true":             # a column of its own, not in the attribute groups
            out.append(self.g.get("random_localisation_strings", "random_localisation_strings_string_can_siege_tooltip").split(": ")[0])
        return sorted(dict.fromkeys(out))

    def abilities(self, u, note=True):
        l = self.land[self.main[u]["land_unit"]]
        out = []
        for a in self.abil.get(l["key"], []):
            r = self.d.ability_row.get(a)
            if not r or r["is_hidden_in_ui"] == "true" or r["requires_effect_enabling"] == "true":
                continue
            n = self.d.ability_name(a)
            if n and n != a:
                out.append(n)
                if note:
                    self.g.w.used_abilities.setdefault(a, set()).add("base")
        return sorted(dict.fromkeys(out))

    def kind(self, u):
        m = self.main[u]
        if m["caste"] in ("lord", "hero"):
            return m["caste"]
        if m["is_renown"] == "true":
            return "renown"
        if u.endswith("_malakai"):
            return "malakai"
        if u.endswith("_grudge_reward"):
            return "grudge"
        return "normal" if self.allowed.get(u) else "other"


# ---------------------------------------------------------------- files
def cut(name, title, meta, notes, blocks):
    """blocks = [[lines]]. Returns {file: lines}, split into _1, _2 ... so that no file reaches the size limit."""
    limit = (MAX_KB - 2.5) * 1024
    size = lambda ls: sum(len(x.encode()) + 1 for x in ls)
    total = sum(size(b) for b in blocks)
    want = -(-total // limit) if total > limit else 1
    room = max(total / want, max(size(b) for b in blocks))
    while True:                                              # even parts instead of one full file and a rest
        parts, cur = [], []
        for b in blocks:
            if cur and size([y for x in cur for y in x]) + size(b) > room:
                parts.append(cur)
                cur = []
            cur.append(b)
        parts.append(cur)
        if len(parts) <= want or room >= limit:
            break
        room = min(room * 1.02, limit)
    out = {}
    for i, p in enumerate(parts, 1):
        many = len(parts) > 1
        fn = f"{name}_{i}.md" if many else f"{name}.md"
        extra = [f"Part {i} of {len(parts)}: " + ", ".join(f"`{name}_{j}.md`" for j in range(1, len(parts) + 1)) + "."] if many else []
        out[fn] = head(title + (f", part {i}" if many else ""), meta, notes + extra) + [y for x in p for y in x]
    return out


def level(b):
    return int(float(b["primary_slot_building_building_level_requirement"] or 0))


ROMAN = ["-", "I", "II", "III", "IV", "V"]


class Files(Campaign):
    def __init__(self, g, meta, stats):
        self.g, self.meta, self.stats = g, meta, stats or {}
        self.u = Units(g)
        self.out = collections.OrderedDict()
        self.race, self.title = g.race, g.r["name"]
        self.look = f"`skills_{g.race}_lookup.md` for [U1] to [U{g.skill_groups}], `lookup_{g.race}_groups.md` for higher numbers"
        self.regs = {r["region"].replace(CAMPAIGN + "_region_", ""): r["region"] for r in g.T("region_to_province_junctions") if CAMPAIGN in r["region"]}
        self.place = self.places()

    def add(self, *a):
        self.out.update(cut(*a))

    def mark(self, kind, key):
        """'' when the second source gives the same values, otherwise ' [T]' or ' [CHECK]'."""
        v = self.stats.get(kind, {}).get(key)
        return {"same": "", "differs": " [CHECK]"}.get(v, " [T]")

    def second(self, kind, what):
        """The line that says how far a file is checked."""
        if not self.stats:
            return "`[T]` = only the game tables, not checked against a second source."
        return (f"Compared on {self.stats['read']} with twwstats.com ({self.stats['version']}): no mark = the site has the same raw values for this {what}, `[T]` = not on the site, `[CHECK]` = the site has another value. "
                "Health and strength per 10 seconds are worked out from those values with the formulas of the site.")

    # ------------------------------------------------------------ units
    HULLS = {"spirit_of_grungni": "wh3_dlc25_dwf_spirit_of_grungni_main_chain", "dragonship": "wh3_dlc27_hef_dragonship_main_building_aislinn"}

    def hull(self, chain, n):
        """Name of the hull a building on the airship or on a Dragonship needs. Hull levels count from 0 there, so a number misleads."""
        main = next((m for k, m in self.HULLS.items() if k in chain), None)
        if not main or "main_" in chain:
            return ""
        return next((self.g.building(b["level_name"]) for b in self.g.chain_levels[main] if int(b["level"]) == n), "")

    def recruit(self, u):
        g, by = self.g, collections.OrderedDict()
        for b, xp, cond, fac in sorted(self.u.allowed.get(u, []), key=lambda x: (x[0].find("grungni") > 0, g.levels[x[0]]["chain"], int(g.levels[x[0]]["level"]))):
            c = g.levels[b]["chain"]
            by.setdefault(c, [])
            if b not in by[c]:
                by[c].append(b)
        out, seen = [], set()
        for c, bs_ in by.items():
            first = min(bs_, key=lambda b: (level(g.levels[b]) or int(g.levels[b]["level"]) + 1, int(g.levels[b]["level"])))
            n, name = level(g.levels[first]), g.building(first)
            main = (g.chain_row.get(c) or {}).get("building_superchain", "").endswith("main_settlement")
            if "grungni" in c:
                t = f"{name} (airship)" if "main_chain" in c else f"{name} (airship, needs {self.hull(c, n)})"
            elif "dragonship" in c:
                t = f"{name} (Dragonship)"
            elif main and "special_settlement_colony" in c and int(g.levels[first]["level"]) > 1:      # not from the first level, and only in a colony
                t = f"{name} (main building of a colony, level {int(g.levels[first]['level'])})"
            elif main and not self.place.get(c):
                t = "any settlement building"
            elif main:
                t = f"{name} ({', '.join(self.place[c])})" if not name.startswith(self.place[c][0]) else name
            else:
                t = f"{name} (settlement tier {n})" + (f" in {', '.join(self.place[c])}" if self.place.get(c) else "")
            who = self.only(first)
            t += f", {who}" if who else ""
            if t not in seen:
                seen.add(t)
                out.append(t)
        if "any settlement building" in out:                # special settlements add nothing then
            out = ["any settlement building"]
        return "; ".join(out) or "-"

    def units(self):
        g, U, m = self.g, self.u, self.meta
        rows = collections.defaultdict(list)
        for u in U.all:
            rows[U.kind(u)].append(u)
        order = {"melee_infantry": 0, "missile_infantry": 1, "melee_cavalry": 2, "missile_cavalry": 3, "chariot": 4, "war_beast": 5, "monstrous_infantry": 6, "monster": 7, "warmachine": 8}
        srt = lambda us: sorted(us, key=lambda u: (order.get(U.main[u]["caste"], 9), float(U.main[u]["recruitment_cost"]), U.name(u)))
        stat = ["Unit", "Models", "Health", "Armour", "Block", "Leadership", "Speed", "Melee attack", "Melee defence", "Charge", "Weapon damage", "Bonus vs", "Resistance"]
        shot = ["Unit", "Shot", "Range", "Damage", "Explosion", "Strength per 10 s", "Reload s", "Ammo", "Notes"]
        notes = [f"All numbers are base values on Ultra unit size, before skills, technologies, difficulty and rank. Damage is normal + armour piercing.",
                 self.second("units", "unit")]
        legend = ["Block = chance to block a missile with the shield. Strength per 10 s = all shots of one model, with explosion, as on the unit card. Bonus vs = melee attacks only, a bonus of a shot stands in its notes. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.", ""]

        def stats_of(us):
            b = ["### Numbers", ""] + table(stat, [[U.name(u) + self.mark("units", u)] + U.stat_row(u) for u in us])
            ms = [[U.name(u) + self.mark("units", u)] + r for u in us for r in U.missile_rows(u)]
            if ms:
                b += [""] + table(shot, ms)
            return b + [""]

        def traits_of(us):
            return ["### Attributes and abilities", ""] + table(["Unit", "Attributes", "Abilities"],
                    [[U.name(u), ", ".join(U.attributes(u)) or "-", ", ".join(a for a in U.abilities(u) if a != "Wounds") or "-"] for u in us]) + [""]
        us = srt(rows["normal"])
        b1 = ["## Recruitable units", ""] + table(["Unit", "Type", "Cost", "Upkeep", "First building that gives it"],
              [[U.name(u), U.main[u]["caste"].replace("_", " "), num(U.main[u]["recruitment_cost"]), num(U.main[u]["upkeep_cost"]), self.recruit(u)] for u in us]) + [""]
        half = [u for u in us if U.main[u]["caste"] in ("melee_infantry", "missile_infantry")]
        rest = [u for u in us if u not in half]
        blocks = [b1, legend + stats_of(half), traits_of(half)] + ([stats_of(rest), traits_of(rest)] if rest else [])
        self.add(f"units_{self.race}", f"{self.title}: units", m, notes, blocks)
        special = []
        if rows["renown"]:
            us = [u for u in srt(rows["renown"]) if not u.endswith("_mp")]
            special += [["## Regiments of Renown", "", "Rank = the character rank the tables ask for before the regiment can be hired.", ""]
                        + table(["Unit", "Cost", "Upkeep", "Rank"], [[U.name(u), num(U.main[u]["recruitment_cost"]), num(U.main[u]["upkeep_cost"]), self.ror_rank(u)] for u in us]) + [""]
                        + stats_of(us), traits_of(us)]
        for kind, h in (("grudge", "Grudge Settlers units (reward of the Age of Reckoning)"), ("malakai", "Units of Malakai's Adventures")):
            us = srt(rows[kind])
            if not us:
                continue
            special.append([f"## {h}", ""] + table(["Unit", "Cost", "Upkeep"], [[U.name(u), num(U.main[u]["recruitment_cost"]), num(U.main[u]["upkeep_cost"])] for u in us]) + [""]
                           + (self.same_as(us) if kind == "malakai" else stats_of(us) + traits_of(us)))
        us = srt(rows["other"])
        if us:
            special.append(["## Other units in the tables", "", "No Dwarf building recruits these: summoned units, units from landmarks, quests or allies." if self.race == "dwarfs"
                            else "No High Elf building recruits these: summoned units, units from missions, rites, quests or allies.", ""] + stats_of(us) + traits_of(us))
        self.add(f"units_{self.race}_special", f"{self.title}: special units", m, notes, special)

    def ror_rank(self, u):
        """Rank a lord or hero of the faction needs before the regiment can be hired."""
        if not hasattr(self, "_ror"):
            self._ror = {r["unit"]: num(r["character_level"]) for r in self.g.T("campaign_mercenary_unit_character_level_restrictions")}
        return self._ror.get(u, "no rank in the tables")

    def same_as(self, us):
        U = self.u
        lines = []
        for u in us:
            base = u[:-len("_malakai")]
            if base in U.main and U.stat_row(base) == U.stat_row(u) and U.missile_rows(base) == U.missile_rows(u) and U.attributes(base) == U.attributes(u) and U.abilities(base, False) == U.abilities(u, False):
                lines.append(U.name(base))
            else:
                diff = [f"{a} instead of {b}" for a, b in zip(U.stat_row(u), U.stat_row(base)) if a != b] if base in U.main else []
                lines.append(U.name(base) + " (differs: " + ("; ".join(diff) or "shots, attributes or abilities") + ")")
        return ["Base numbers, attributes and abilities are the same as those of the normal unit: " + ", ".join(lines) + ". The differences come from effects that name one of the two versions.", ""]

    # ------------------------------------------------------------ characters
    def characters(self):
        g, U = self.g, self.u
        cbm = collections.defaultdict(list)
        for r in g.T("units_custom_battle_mounts"):
            cbm[r["base_unit"]].append((r["mounted_unit"], r["icon_name"]))
        us = [u for u in U.all if U.kind(u) in ("lord", "hero")]
        self.character_file(f"characters_{self.race}", f"{self.title}: lords and heroes, numbers and mounts", us, cbm)
        self.character_file("characters_gotrek_felix_ulrika", "Gotrek, Felix and Ulrika Magdova: numbers and mounts", [u for u in NEUTRAL if u in U.main], cbm)

    def character_file(self, stem, title, us, cbm):
        g, U = self.g, self.u
        child = {m for v in cbm.values() for m, _ in v}
        stat = ["Mount", "Health", "Armour", "Block", "Leadership", "Speed", "Melee attack", "Melee defence", "Charge", "Weapon damage", "Bonus vs", "Resistance"]
        shot = ["Mount", "Range", "Damage", "Explosion", "Strength per 10 s", "Reload s", "Ammo", "Notes"]
        blocks = []
        for u in sorted((u for u in us if u not in child), key=lambda u: (U.kind(u) != "lord", U.name(u))):
            fam = [(u, "on foot")] + [(m, self.mount_name(m, ic)) for m, ic in cbm.get(u, []) if m in U.main and m != u]
            solo = U.land[U.main[u]["land_unit"]]
            if len(fam) == 1 and (solo["mount"] or solo["engine"]):
                fam = [(u, "always mounted" if solo["mount"] else "on the Throne of Power" if "thorgrim" in u else "with a carriage or engine")]
            b = [f"### {U.name(u)} ({U.kind(u)})", "", f"Recruitment {num(U.main[u]['recruitment_cost'])}, upkeep {num(U.main[u]['upkeep_cost'])}. "
                 + "Attributes: " + (", ".join(U.attributes(u)) or "none") + ". Abilities without any skill: "
                 + (", ".join(a for a in U.abilities(u) if a != "Wounds") or "none") + ".", ""]
            b += table(stat, [[n + self.mark("units", x)] + U.stat_row(x)[1:] for x, n in fam])
            ms = [[n + (", " + r[0] if r[0].startswith("with ") else "")] + r[1:] for x, n in fam for r in U.missile_rows(x)]
            if ms:
                b += [""] + table(shot, ms)
            ex = [f"{n}: {', '.join(sorted(set(U.attributes(x)) ^ set(U.attributes(u))))}" for x, n in fam[1:] if set(U.attributes(x)) != set(U.attributes(u))]
            if ex:
                b += ["", "Attributes that differ on a mount: " + "; ".join(ex) + "."]
            blocks.append(b + [""])
        self.add(stem, title, self.meta,
                 ["Base values at rank 1 on Ultra unit size, before skills, items and technologies. Damage is normal + armour piercing. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.",
                  self.second("units", "character"), "The same lord can stand here twice when the game has several variants."], blocks)

    def mount_name(self, u, icon):
        l = self.g.d.land[self.g.d.main[u]["land_unit"]]
        n = re.sub(r"^mount_|\\.png$|_(hef|dwf|emp|generic)$", "", os.path.basename(icon.replace("\\\\", "/")).replace(".png", ""))
        return re.sub(r"^mount_", "", n).replace("_", " ") or l["mount"]

    # ------------------------------------------------------------ buildings
    def places(self):
        """building chain -> settlement names. The dump has no region table for this, so the names of the slot templates are used."""
        g, fix = self.g, {"bordeleux": "bordeleaux", "dragon_isle": "dragon_isles", "the_broken_teeth_nagashizar": "nagashizzar", "plain_of_bones_fortress_of_vorag": "fortress_of_vorag",
                          "plain_of_bones_darkhold": "darkhold", "mine_of_bearded_skulls_major": "mine_of_the_bearded_skulls", "drackle_spire": "drackla_spire", "hef_vauls_anvil": "vauls_anvil",
                          "fortress_gate_eagle": "eagle_gate", "fortress_gate_griffon": "griffon_gate", "fortress_gate_phoenix": "phoenix_gate", "fortress_gate_unicorn": "unicorn_gate",
                          "elf_major_secondary_oak_of_ages": "the_oak_of_ages", "elf_major_primary_oak_of_ages": "the_oak_of_ages"}
        sets, tm = collections.defaultdict(set), collections.defaultdict(set)
        for r in g.T("building_chain_set_items"):
            if r["remove"] != "true":
                sets[r["chain"]].add(r["set"])
        for r in g.T("slot_template_permitted_building_chains"):
            if r["remove"] != "true":
                tm[r["chain_set"] or "c:" + r["chain"]].add(r["slot_template"])

        def region(t):
            x = re.sub(r"_(secondary|primary|port|ruin|major|minor)$", "", re.sub(r"^wh\d?_(main|dlc\d+|twa\d+|pro\d+)_(combi_|special_|landmark_)?(special_)?(settlement_)?", "", t))
            x = fix.get(x, x)
            if x in self.regs:
                return g.region(self.regs[x])
            c = [k for k in self.regs if k.replace("the_", "") == x.replace("the_", "") or x.startswith(k + "_") or k.startswith(x + "_") or k.endswith("_" + x)]
            return g.region(self.regs[c[0]]) if len(c) == 1 else ""
        out = {}
        for c in g.chains:
            ss = [s for s in sets[c] if "landmark" in s or "special" in s]
            ts = [t for t in {t for s in ss for t in tm[s]} | tm.get("c:" + c, set()) if "chaos" not in t]
            names = sorted({region(t) for t in ts} - {""})
            out[c] = names if len(names) <= 6 else []
        return out

    def garrison(self, b):
        g = self.g
        if not hasattr(self, "_gar"):
            self._gar = collections.defaultdict(list)
            self._grp = collections.defaultdict(collections.Counter)
            for r in g.T("building_level_armed_citizenry_junctions"):
                self._gar[r["building_level"]].append(r["unit_group"])
            for r in g.T("armed_citizenry_units_to_unit_groups_junctions"):
                self._grp[r["unit_group"]][r["unit"]] += 1
        c, gs = collections.Counter(), self._gar.get(b, [])
        own = [x for x in gs if any(f"_{g.code}_" in u for u in self._grp[x])]
        for x in own or gs:
            c.update(self._grp[x])
        return ", ".join(f"{n} {self.u.name(u)}" for u, n in c.items() if u in self.u.main)

    def variants(self, k):
        """Rows of the table that names a building per culture and faction. A building can be limited to one faction there."""
        if not hasattr(self, "_var"):
            self._var = collections.defaultdict(list)
            for r in self.g.T("building_culture_variants"):
                self._var[r["building"]].append(r)
        return [r for r in self._var[k] if r["culture"] in ("", self.g.r["culture"])]

    def only(self, k):
        vs = self.variants(k)
        some = [self.g.faction(r["faction"]) for r in vs if r["faction"] and r["disables"] != "true"]
        return "only " + ", ".join(some) if some and all(r["faction"] for r in vs) else ""

    def chain_block(self, c, size="###"):
        g = self.g
        lv = sorted((b for b in g.chain_levels[c] if g.building(b["level_name"])), key=lambda b: (int(b["level"]), b["level_name"]))
        if not lv:
            return []
        names = list(dict.fromkeys(g.building(b["level_name"]) for b in lv))
        where = self.place.get(c)
        title = (names[0] if len(names) == 1 else names[0] + " to " + names[-1]) + (f": {', '.join(where)}" if where else "")
        rows = []
        ups = collections.defaultdict(list)
        for r in self.ups():
            ups[r["to"]].append(r["from"])
        parts = {b["level_name"]: g.effect_parts(g.beff[b["level_name"]]) for b in lv}
        live = [b["level_name"] for b in lv if int(self.f(b["create_cost"])) or len(lv) < 3]        # ruins have other effects
        common = [p for p in parts[live[0]] if all(p in parts[k] for k in live)] if len(live) > 2 else []
        linear = all(len(ups[b["level_name"]]) <= 1 for b in lv)
        for b in lv:
            k = b["level_name"]
            eff = "; ".join(p for p in parts[k] if p not in common)
            units = sorted({self.u.name(u) for u, bl in self.u.allowed.items() if any(x[0] == k for x in bl) and u in self.u.main and self.u.kind(u) not in ("lord", "hero")})
            extra = []
            vs = self.variants(k)
            if self.only(k):
                extra.append(self.only(k))
            off = [g.faction(r["faction"]) for r in vs if r["faction"] and r["disables"] == "true"]
            if off:
                extra.append("not for " + ", ".join(off))
            if b["only_in_capital"] == "true":
                extra.append("province capital only")
            if b["faction_unique"] == "true":
                extra.append("one per faction")
            if b["resource_cost"]:
                t = g.cost(b["resource_cost"])
                extra += ["costs " + t] if t else []
            if self.f(b["development_point_cost"]):
                extra.append(f"{num(b['development_point_cost'])} growth point" + ("s" if self.f(b["development_point_cost"]) > 1 else ""))
            for t in self.techs_for().get(k, []):
                extra.append(f"needs technology {t}")
            if b["visible_in_ui"] == "false":
                extra.append("hidden in the building browser")
            if not linear and ups[k]:
                extra.append("from " + " or ".join(dict.fromkeys(g.building(x) for x in ups[k] if g.building(x))))
            if common and k not in live:
                eff = "; ".join(parts[k])
            cell = "; ".join(x for x in (eff, "Units: " + ", ".join(units) if units else "", "Garrison: " + self.garrison(k) if self.garrison(k) else "",
                                         "Conditions: " + ", ".join(extra) if extra else "") if x)
            rows.append([g.building(k), self.hull(c, level(b)) or (str(level(b)) if level(b) else "-"), num(b["create_cost"]), b["create_time"], cell or "-"])
        return [f"{size} {title}", ""] + (["Every level" + (" that has a cost" if len(live) < len(lv) else "") + ": " + "; ".join(common) + ".", ""] if common else []) + table(["Building", "Tier", "Cost", "Turns", "Effects"], rows) + [""]

    @staticmethod
    def f(v):
        return float(v or 0)

    def ups(self):
        if not hasattr(self, "_ups"):
            self._ups = self.g.T("building_upgrades_junction")
        return self._ups

    def techs_for(self):
        if not hasattr(self, "_tb"):
            self._tb = collections.defaultdict(list)
        return self._tb

    def buildings(self):
        g = self.g
        kind = collections.defaultdict(list)
        for c in dict.fromkeys(g.chains):
            sc = (g.chain_row.get(c) or {}).get("building_superchain", "")
            if "spirit_of_grungni" in c:
                kind["airship"].append(c)
            elif "underdeep" in c:
                kind["deeps"].append(c)
            elif "dragonship" in c:
                kind["dragonship"].append(c)
            elif any(c in cs for cs in g.own_chains.values()):
                kind["own"].append(c)
            elif "allied_outpost" in c or "foreign_slot" in c:
                kind["foreign"].append(c)
            elif "resource_" in c:
                kind["resource"].append(c)
            elif self.place.get(c) or "special" in c or "eight_peaks" in c or "dlc29_stolen" in c:
                kind["landmark"].append(c)
            elif "main_settlement" in sc or sc.endswith("_port") or "garrison" in sc or "walls" in sc or "defence" in sc:
                kind["settlement"].append(c)
            else:
                kind["core"].append(c)
        notes = ["Tier = tier the main settlement building needs. Cost in gold before discounts. Settlement buildings have no tier, their own level is the tier.",
                 f"Unit lists such as [U4]: {self.look}. A star, as in (faction*), marks a scope the game does not print.",
                 "`[T]` for the whole file: only the game tables, there is no second source for buildings.",
                 f"Effects that can never happen for a {'Dwarf' if g.code == 'dwf' else 'High Elf'} faction in Immortal Empires are left out. Special settlements, as the game lists them: {', '.join(g.special_settlements())}."]
        T = f"{self.title}: "

        def block(cs):
            out = collections.OrderedDict()                 # chains with the same table are printed once
            for c in cs:
                b = self.chain_block(c)
                if b:
                    out.setdefault("\n".join(b[1:]), []).append(b)
            res = []
            for bs_ in out.values():
                first = list(bs_[0])
                more = [b[0].split(": ", 1)[-1].lstrip("# ") for b in bs_[1:]]
                first[0] += "".join(", " + m for m in more if m not in first[0])
                res.append(first)
            return res
        self.add(f"buildings_{self.race}_core", T + "buildings, military, support and economy", self.meta, notes, block(kind["core"]))
        self.add(f"buildings_{self.race}_settlement", T + "buildings, settlements, garrisons, ports and resources", self.meta, notes, block(kind["settlement"]) + block(kind["resource"]))
        note2 = notes[:2] + ["`[T]` for the whole file. The settlement after a name comes from the name of its building slot in the tables, not from a list of regions."]
        self.add(f"buildings_{self.race}_landmarks", T + "landmarks and special settlements", self.meta, note2,
                 block(sorted(kind["landmark"], key=lambda c: ((self.place.get(c) or ["~"])[0], c))))
        if kind["airship"]:
            self.add(f"buildings_{self.race}_airship", T + "the Spirit of Grungni (Malakai)", self.meta, ["Tier = the airship frame a building needs, by name. Order: " + ", ".join(self.hull("x_spirit_of_grungni", i) for i in range(5)) + "."] + notes[1:], block(kind["airship"]))
        if kind["dragonship"]:
            self.add(f"buildings_{self.race}_dragonship", T + "Dragonships (only High Elf Sea Patrol, Sea Lord Aislinn)", self.meta, ["Tier = the bridge a building needs, by name. Order: " + ", ".join(self.hull("x_dragonship", i) for i in range(5)) + "."] + notes[1:], block(kind["dragonship"]))
        if kind["deeps"]:
            self.add(f"buildings_{self.race}_deeps", T + "the Deeps", self.meta, notes, block(kind["deeps"]))
        for fac, cs in g.own_chains.items():
            if cs:
                shut = [n for n in dict.fromkeys(g.building(g.chain_levels[c][0]["level_name"]) for c in g.closed_chains[fac] if g.chain_levels[c]) if n]
                self.add(f"buildings_{self.race}_colonies", T + f"Elven Colonies and Sea Patrol Outposts, only {g.faction(fac)}", self.meta, notes +
                         [f"{g.faction(fac)} has a building list of its own. These buildings of the other factions are closed to it, named by their first level: {', '.join(shut)}."], block([c for c in kind["own"] if c in cs]))
        if kind["foreign"]:
            self.add(f"buildings_{self.race}_foreign", T + "outposts and buildings in other settlements", self.meta, notes, block(kind["foreign"]))


    # ------------------------------------------------------------ room on the field
    def formation(self):
        """How much room a unit takes in its first line, and how far it can shoot to the side."""
        u, T = self.u, self.g.T
        space = {r["key"]: r for r in T("unit_spacings")}
        num = lambda v: "%g" % round(float(v), 1)
        rows, seen = [], set()
        chars = [k for k in u.all if u.kind(k) in ("lord", "hero")] + [k for k in NEUTRAL if k in u.main]
        for k in [k for k in u.all if k not in chars] + chars:
            m, l, n = u.main[k], u.land[u.main[k]["land_unit"]], u.name(k)
            if n in seen or (k in chars and not l.get("primary_missile_weapon")):
                continue
            seen.add(n)
            s, e = space.get(l["spacing"], {}), u.eng.get(l.get("engine") or "", {})
            h, v = (float(s.get(f"close_formation_spacing_{x}") or 0) for x in ("horizontal", "vertical"))
            men, guns, ranks = int(m["num_men"]), int(l.get("num_engines") or 0), max(1, int(l["rank_depth"] or 1))
            skirmish = "yes" if l.get("can_skirmish") == "true" else "no"
            body = u.ent.get(e.get("battle_entity") or u.mount.get(l.get("mount") or "", {}).get("entity") or l.get("man_entity") or "", {})
            shoots = bool(l.get("primary_missile_weapon") or e.get("missile_weapon"))
            arc = num(body["fire_arc_close"]) if shoots and body.get("fire_arc_close") else "-"
            if guns:
                rows.append([n, f"{guns} guns", 1, f"{num(guns * h)} x {num(h)}", arc, skirmish])
            elif men == 1 or h > 20:
                r = 2 * float(body.get("radius") or 0)
                rows.append([n, "1 model", 1, f"{num(r)} x {num(r)}", arc, skirmish])
            else:
                rows.append([n, f"{men} models", ranks, f"{num(-(-men // ranks) * h)} x {num(ranks * v)}", arc, skirmish])
        rows.sort(key=lambda r: r[0])
        self.add(f"formation_{self.race}", f"{self.title}: room on the battlefield and firing arcs", self.meta,
                 ["Units, and the lords and heroes who shoot (on foot).",
                  "Line = width x depth in metres of the first formation on Ultra unit size: models per rank times the spacing of the tables. In battle the player can drag a unit wider or deeper, the area stays about the same.",
                  "Guns stand side by side here. The tables give their spacing, but not the number of rows. The depth of a row of guns is the spacing too, because the crew stands around them.",
                  "Firing arc = degrees in front of the unit, the whole angle. 360 = to all sides. A unit without guard mode turns by itself.",
                  "Skirmish = the game table gives the unit a skirmish mode, in which it backs away from an enemy by itself. The tables start no unit in guard mode, and they say nothing about fire at will.",
                  "`[T]` for the whole file: only the game tables (unit_spacings, land_units, battle_entities), no second source."],
                 [table(["Unit", "Models", "Ranks", "Line in m", "Firing arc", "Skirmish"], rows[i:i + 40]) + [""] for i in range(0, len(rows), 40)])

    # ------------------------------------------------------------ technologies
    def technologies(self):
        g, T, code = self.g, self.g.T, self.g.code
        name = lambda k: g.get("technologies", "technologies_onscreen_name_" + k) or k
        eff = collections.defaultdict(list)
        for e in T("technology_effects_junction"):
            eff[e["technology"]].append((e["effect"], e["effect_scope"], float(e["value"]), ""))
        nodes = {n["key"]: n for n in T("technology_nodes") if n["technology_node_set"] == g.r["techs"] and n["campaign_key"] in ("", CAMPAIGN)}
        up = collections.defaultdict(list)
        for l in T("technology_node_links"):
            if l["child_key"] in nodes and l["parent_key"] in nodes:
                up[l["child_key"]].append(l["parent_key"])
        tab = {r["node"]: r["tab"] for r in T("technology_ui_tabs_to_technology_nodes_junctions")}
        tabn = lambda t: g.get("technology_ui_tabs", "technology_ui_tabs_localised_name_" + t) or t
        need = collections.defaultdict(list)
        for r in T("technology_required_building_levels_junctions"):
            need[r["technology"]].append(g.building(r["required_building_level"]))
        for r in T("technology_required_technology_junctions"):
            need[r["technology"]].append("technology " + name(r["required_technology"]))
        hidden = {t["key"] for t in T("technologies") if t["is_hidden"] == "true"}
        blocks = []
        for t in sorted({tab.get(n, "") for n in nodes}):
            rows = []
            for k, n in sorted(((k, n) for k, n in nodes.items() if tab.get(k, "") == t), key=lambda x: (int(x[1]["tier"]), int(x[1]["indent"]))):
                tk = n["technology_key"]
                if tk in hidden:
                    continue
                ps = [name(nodes[p]["technology_key"]) for p in up[k]]
                req = int(n["required_parents"] or 0)
                p = ", ".join(ps) or "-"
                if len(ps) > 1:
                    p = (f"any {req} of: " if 0 < req < len(ps) else "all of: ") + p
                if need[tk]:
                    p = "; ".join(x for x in (p if p != "-" else "", "building " + ", ".join(x for x in need[tk] if not x.startswith("technology ")) if any(not x.startswith("technology ") for x in need[tk]) else "",
                                              ", ".join(x for x in need[tk] if x.startswith("technology "))) if x)
                cost = num(n["research_points_required"]) + (", " + g.cost(n["resource_cost"]) if n["resource_cost"] and g.cost(n["resource_cost"]) else "")
                fac = f" (only {g.faction(n['faction_key'])})" if n["faction_key"] else ""
                rows.append([name(tk) + fac, cost, p, g.effects(eff[tk]) or "-"])
            for i in range(0, len(rows), 25):
                part = f" ({i + 1} to {min(i + 25, len(rows))} of {len(rows)})" if len(rows) > 25 else ""
                blocks.append([f"## {tabn(t) or 'Technologies'}{part}", ""] + table(["Technology", "Cost", "Needs", "Effects"], rows[i:i + 25]) + [""])
        self.add(f"technologies_{self.race}", f"{self.title}: technologies", self.meta,
                 ["Cost in research points, plus Oathgold where the game asks for it. Order: column of the tree from left to right." if code == "dwf" else "Cost in research points. Order: column of the tree from left to right.",
                  f"Unit lists such as [U4]: {self.look}. A star, as in (faction*), marks a scope the game does not print.",
                  "`[T]` for the whole file: only the game tables, there is no second source for technologies."], blocks)


    # ------------------------------------------------------------ items
    def items_prepare(self):
        if hasattr(self, "anc"):
            return
        g, T = self.g, self.g.T
        self.anc = {a["key"]: a for a in T("ancillaries")}
        self.anc_eff = collections.defaultdict(list)
        for e in T("ancillary_to_effects"):
            self.anc_eff[e["ancillary"]].append((e["effect"], e["effect_scope"], float(e["value"]), ""))
        self.anc_sub, self.anc_agent = collections.defaultdict(list), collections.defaultdict(list)
        for r in T("ancillaries_included_agent_subtypes"):
            self.anc_sub[r["ancillary"]].append(r["agent_subtype"])
        for r in T("ancillary_to_included_agents"):
            self.anc_agent[r["ancillary"]].append(r["agent"])
        self.quest = collections.defaultdict(list)
        for r in T("character_ancillary_quest_ui_details"):
            self.quest[r["ancillary"]].append((r["agent_subtype"], int(r["rank"] or 0), r["is_quest_battle"] == "true"))
        self.how = collections.defaultdict(list)
        title = lambda table, col, k: g.get(table, f"{table}_localised_title_{k}") or k
        for t, key, what in (("cdir_events_mission_payloads", "mission_key", "missions"), ("cdir_events_incident_payloads", "incident_key", "incidents"),
                             ("cdir_events_dilemma_payloads", "dilemma_key", "dilemmas")):
            for r in T(t):
                if r["payload_key"] == "ADD_ANCILLARY":
                    m = re.search(r"ANCILLARY_KEY\[([^\]]+)\]", r["value"])
                    if m and "chaos" not in r[key].replace("chaos_dwarf", ""):
                        x = title(what, key, r[key])
                        x = f"{what[:-1]} \"{x}\"" if x != r[key] else ""
                        if x and x not in self.how[m.group(1)]:
                            self.how[m.group(1)].append(x)
        node = {n["key"]: n["technology_key"] for n in T("technology_nodes")}
        for r in T("technology_nodes_to_ancillaries_junctions"):
            self.how[r["ancillary"]].append("technology " + g.get("technologies", "technologies_onscreen_name_" + node.get(r["technology_node"], "")))
        rit = {r["completion_payload"]: r for r in T("rituals") if r["completion_payload"] != "empty"}
        self.followers()
        bundle = {b["banner"]: b["effect_bundle"] for b in T("banners")}
        self.banner_set = collections.defaultdict(list)
        for r in T("banners_permitted_unit_sets"):
            self.banner_set[r["banner"]].append(r["unit_set"])
        for k, a in self.anc.items():
            if a["provided_banner"] in bundle:
                self.anc_eff[k] += g.bundle_eff.get(bundle[a["provided_banner"]], [])
        self.craft, self.copies = {}, collections.Counter()
        for r in T("ritual_payload_ancillaries"):
            x = rit.get(r["payload"])
            if x and x["category"] == "CRAFTING_RITUAL":
                self.craft[r["ancillary"]] = x
                self.copies[r["ancillary"]] += 1            # one row for each copy that the recipe gives
        self.sets = collections.defaultdict(list)
        for r in T("ancillary_set_ancillary_junctions"):
            self.sets[r["set_key"]].append(r["ancillary_key"])
        self.set_eff = collections.defaultdict(list)
        for r in T("ancillary_set_effect_junctions"):
            self.set_eff[r["set_key"]].append((r["effect_key"], r["effect_scope"], float(r["value"]), ""))
        allow = collections.defaultdict(lambda: [False, False])
        c, sub, facs = g.r["culture"], g.r["sub"], {f for _, f, _ in g.r["lords"]}
        for r in T("faction_set_items"):
            if r["culture"] == c or r["subculture"] == sub or r["faction"] in facs:
                allow[r["set"]][r["remove"] == "true"] = True
        self.allowed_set = lambda s: s == "all" or (allow[s][0] and not allow[s][1]) or (s.startswith("all_except") and not allow[s][1])

    def item_name(self, k):
        return self.g.get("ancillaries", "ancillaries_onscreen_name_" + k)

    def followers(self):
        """Followers are handed out by a campaign script. Read event, chance and the names in the condition."""
        g = self.g
        path = f"{g.dump}/script/campaign/wh3_campaign_followers.lua"
        ev = {"CharacterRankUp": "when a character gains a rank", "CharacterCompletedBattle": "after a battle", "CharacterSackedSettlement": "after sacking a settlement",
              "CharacterLootedSettlement": "after looting a settlement", "CharacterRazedSettlement": "after razing a settlement", "CharacterTurnStart": "at the start of a turn"}
        cul = {c["key"]: g.get("cultures", "cultures_name_" + c["key"]) for c in g.T("cultures")}
        for m in re.finditer(r'\["follower"\] = "(\w+)",(.*?)\["chance"\] = ([\d.]+)', open(path, encoding="utf-8").read(), re.S):
            k, body, ch = m.groups()
            e = re.search(r'\["event"\] = "(\w+)"', body).group(1)
            t = ev.get(e, "script event " + e)
            if e == "CharacterCompletedBattle" and "won_battle()" in body and "not character:won_battle()" not in body or "character_won_battle_against" in body:
                t = "after a won battle"
            keys = [x for x in re.findall(r'"(\w+)"', body) if x not in (e, k)]
            b = [g.building(x) for x in keys if x in g.levels]
            u = [g.d.unit_name(x) for x in keys if x in g.d.main]
            c = [cul[x] for x in keys if cul.get(x)]
            why = [w for w in ("in a region with " + " or ".join(dict.fromkeys(x for x in b if x)) if any(b) else "", "with " + " or ".join(dict.fromkeys(u)) if u else "",
                               "against " + " or ".join(dict.fromkeys(c)) if c else "") if w]
            plain = re.search(r"function\(\)\s*return true", body)
            self.how[k].append(f"{num(ch)}% {t}" + (" " + " ".join(why) if why else "" if plain else ", more conditions in the script"))

    CAT = {"weapon": "Weapon", "armour": "Armour", "talisman": "Talisman", "enchanted_item": "Enchanted item", "arcane_item": "Arcane item", "general": "Follower or banner"}

    def item_kind(self, k):
        a = self.anc[k]
        if a["category"] == "arcane_item" and "_rune_" in k:
            return "Rune"
        if a["category"] == "general":
            return "Follower" if "follower" in k or a["subcategory"] == "follower" else "Banner"
        return self.CAT.get(a["category"], a["category"])

    def who(self, k):
        subs = [self.g.d.char_name(s) for s in self.anc_sub.get(k, [])]
        subs = [s for s in dict.fromkeys(subs) if s]
        return ", ".join(subs)

    def items(self):
        self.items_prepare()
        g, code = self.g, self.g.code
        names = [k for k, a in self.anc.items() if a["category"] in self.CAT and self.item_name(k) and a["mp_exclusive"] != "true"]
        own = [k for k in names if self.allowed_set(self.anc[k]["faction_set"]) and self.anc[k]["faction_set"] != "all" and not self.anc[k]["faction_set"].startswith("all_except")]
        own += [k for k in names if k not in own and any(f"_{code}_" in s for s in self.anc_sub.get(k, []))]
        eff = lambda k: g.effects(self.anc_eff[k]) or "-"
        order = {n: i for i, n in enumerate(("Weapon", "Armour", "Talisman", "Enchanted item", "Rune", "Arcane item", "Banner", "Follower"))}
        srt = lambda ks: sorted(ks, key=lambda k: (order.get(self.item_kind(k), 9), self.item_name(k), k))
        blocks = []

        def section(title, note, ks, cols, row, size=30):
            rows, seen = [], set()
            for k in srt(ks):
                r = row(k)
                if tuple(r) not in seen:
                    seen.add(tuple(r))
                    rows.append(r)
            for i in range(0, len(rows), size):
                part = f" ({i + 1} to {min(i + size, len(rows))} of {len(rows)})" if len(rows) > size else ""
                blocks.append([f"## {title}{part}", "", note, ""] + table(cols, rows[i:i + size]) + [""])
        q = [k for k in own if k in self.quest]
        left = [k for k in own if k not in q]
        qrow = lambda k: [self.item_name(k), self.item_kind(k), "; ".join(f"{g.d.char_name(s)}, rank {r}" + (" (quest battle)" if b else "") for s, r, b in self.quest[k] if g.d.char_name(s)), eff(k) + self.set_note(k)]
        if q:
            section("Quest items of lords and heroes", "Rank = rank of the character at which the quest starts. Effects count while the item is worn.", q, ["Item", "Slot", "Who and when", "Effects"], qrow)
        crafts = [k for k in left if k in self.craft]
        if crafts:
            left = [k for k in left if k not in crafts]
            once = lambda k: int(self.craft[k]["cooldown_time"]) > 1000                 # the waiting time is 9001 or 9999 turns
            section("Items from the forge", "Price in Oathgold plus a trade good that the faction must have. Can be made: \"once\" means that the recipe has a waiting time of 9001 or 9999 turns, so one time in a campaign. The number of copies is what that one time gives. Items can be moved from one character to another.",
                    crafts, ["Item", "Slot", "Price", "Effects", "Can be made"],
                    lambda k: [self.item_name(k), self.item_kind(k), g.cost(self.craft[k]["expended_resources"]) or "-", eff(k) + self.set_note(k), f"once, {self.copies[k]} cop{'y' if self.copies[k] == 1 else 'ies'}" if once(k) else "any number"])
        given = [k for k in left if self.how.get(k)]
        left = [k for k in left if k not in given]
        if given:
            section("Items from missions, events, technologies and scripts", "Source as named in the tables. A percentage is the base chance in `wh3_campaign_followers.lua`, which can hold more conditions than are written here.", given, ["Item", "Slot", "Source", "Effects"],
                    lambda k: [self.item_name(k), self.item_kind(k), "; ".join(self.how[k][:3]), eff(k) + (f" (only {self.who(k)})" if self.who(k) else "")])
        drop = [k for k in left if self.anc[k]["randomly_dropped"] == "true"]
        left = [k for k in left if k not in drop]
        if drop:
            section("Items found at random", f"Only for {self.title} and the races that share the item. Items that every race can find: `items_common.md`.", drop, ["Item", "Slot", "Effects"],
                    lambda k: [self.item_name(k), self.item_kind(k), eff(k) + (f" (only {self.who(k)})" if self.who(k) else "")])
        if left:
            section("Items whose source is not in the tables read", "They can come from a script, a building, a skill, a victory reward or not at all. Check in the game before you plan with them.", left, ["Item", "Slot", "Effects"],
                    lambda k: [self.item_name(k), self.item_kind(k), eff(k) + (f" (only {self.who(k)})" if self.who(k) else "")])
        common = [k for k in names if self.anc[k]["faction_set"] in ("all",) and self.anc[k]["randomly_dropped"] == "true" and not self.anc_sub.get(k)]
        self.common_items = (common, eff)
        self.add(f"items_{self.race}", f"{self.title}: items", self.meta,
                 [f"Unit lists such as [U4]: {self.look}. Abilities: `lookup_{self.race}_abilities.md` and `skills_{self.race}_lookup.md`.",
                  "`[T]` for the whole file unless noted: only the game tables."], blocks)

    def items_common(self):
        """Items any race can find. Written once, for all races. Unit groups are avoided here: the text of the game is used."""
        self.items_prepare()
        g = self.g
        names = [k for k, a in self.anc.items() if a["category"] in self.CAT and self.item_name(k) and a["mp_exclusive"] != "true" and a["randomly_dropped"] == "true"
                 and (a["faction_set"] == "all" or a["faction_set"].startswith("all_except")) and not self.anc_sub.get(k)]
        order = {n: i for i, n in enumerate(("Weapon", "Armour", "Talisman", "Enchanted item", "Arcane item", "Banner", "Follower"))}
        by, seen = collections.defaultdict(list), set()
        for k in sorted(names, key=self.item_name):
            e = re.sub(r" \[U\d+\]", "", g.effects(self.anc_eff[k])) or "-"
            a = self.anc[k]
            r = (self.item_name(k), "not Dwarfs, not Khorne" if "khorne_dwarfs" in a["faction_set"] else "all" if a["faction_set"] == "all" else a["faction_set"].replace("_", " "), e)
            if r not in seen:
                seen.add(r)
                by[self.item_kind(k)].append(r)
        blocks = [[f"## {n}", ""] + table(["Item", "Races", "Effects"], by[n]) + [""] for n in sorted(by, key=lambda n: order.get(n, 9))]
        self.add("items_common", "Items every race can find", self.meta, ["Found at random, mostly after battles. `[T]` for the whole file: only the game tables."], blocks)

    def set_note(self, k):
        out = []
        for s, ks in self.sets.items():
            if k in ks and len(ks) > 1:
                t = self.g.effects(self.set_eff[s])
                if t:
                    out.append(f"Set with {' and '.join(sorted({self.item_name(x) for x in ks if x != k} - {''}))}: {t}")
        return ("; " + "; ".join(out)) if out else ""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dump", required=True)
    ap.add_argument("--race", default="dwarfs", choices=sorted(RACES))
    ap.add_argument("--patch", required=True)
    ap.add_argument("--stats", help="JSON written by stats_check.js")
    ap.add_argument("--out", default="data")
    a = ap.parse_args()
    g = Game(a.dump, a.race)
    f = Files(g, meta_of(a), None)
    if a.stats:
        import stats_check
        f.stats = stats_check.compare(f.u, json.load(open(a.stats)))
        for k in ("units", "traits", "difficulty"):
            print(f"twwstats.com, {k}: {dict(collections.Counter(f.stats[k].values()))}")
    f.units(); f.formation(); f.characters(); f.buildings(); f.technologies(); f.items(); f.items_common(); f.factions(); f.mechanics(); f.settlements(); f.defeat_traits(); f.rules(); f.lookup()
    os.makedirs(a.out, exist_ok=True)
    for stem in {re.sub(r"(_\d+)?\.md$", "", n) for n in f.out}:
        for p in glob.glob(f"{a.out}/{stem}.md") + glob.glob(f"{a.out}/{stem}_[0-9].md"):
            os.remove(p)
    part = lambda m: m.group(0) if os.path.exists(f"{a.out}/{m.group(1)}") or m.group(1) in f.out else \
        " to ".join(f"`{os.path.basename(p)}`" for p in (lambda ps: ps[:1] + ps[-1:])(sorted(glob.glob(f"{a.out}/{m.group(1)[:-3]}_[0-9].md")))) or m.group(0)
    for n, ls in f.out.items():
        ls = [re.sub(r"`((?:skills|lookup)_[a-z_]+\.md)`", part, x) for x in ls]
        t = "\n".join(ls).rstrip().replace("\u2013", "-").replace("\u2014", "-") + "\n"
        open(os.path.join(a.out, n), "w").write(t)
        print(f"{n:48} {len(t.encode())/1024:6.1f} KB")
    import write_readme
    write_readme.write(a.out, a.patch)


if __name__ == "__main__":
    main()
