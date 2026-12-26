#!/usr/bin/env python3
"""Build the skill reference files from Total War: WARHAMMER III database tables.

Input : a folder with the game's tables as TSV files, laid out like
        github.com/Shazbot/WH3-Dump  (db/<table>_tables/*.tsv, text/db/*.loc.tsv).
        RPFM can export the same layout from your own game.
Output: Markdown files in --out.

Example:
  python3 tools/build_skills.py --dump ../WH3-Dump --race dwarfs --patch 9.0.6 \
          --planner tools/planner_check_dwarfs.json --out data
"""
import argparse, collections, csv, glob, hashlib, json, os, re, subprocess, sys

RACES = {  # race id: (display name, code used inside the game's character keys)
    "dwarfs": ("Dwarfs", "dwf"), "high_elves": ("High Elves", "hef"), "empire": ("Empire", "emp"),
    "cathay": ("Grand Cathay", "cth"), "kislev": ("Kislev", "ksl"), "lizardmen": ("Lizardmen", "lzd"),
    "bretonnia": ("Bretonnia", "brt"), "tomb_kings": ("Tomb Kings", "tmb"),
}
SHARED = "_neu_"            # neutral characters used by several races: Gotrek, Felix, Ulrika
LINE = {"F1413D": "Red", "43DDF8": "Blue", "FFB62F": "Yellow"}
AGENT = {"general": "Lord", "champion": "Hero", "dignitary": "Hero", "engineer": "Hero",
         "runesmith": "Hero", "spy": "Hero", "wizard": "Hero"}


# ---------------------------------------------------------------- loading
class Db:
    def __init__(self, root):
        self.root, self._t, self._l = root, {}, {}

    def table(self, name):
        if name not in self._t:
            rows = []
            files = sorted(glob.glob(f"{self.root}/db/{name}_tables/*.tsv"))
            if not files:
                sys.exit(f"Missing table: {name}_tables. Check --dump.")
            for path in files:
                with open(path, encoding="utf-8") as fh:
                    rd = csv.reader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)
                    head = next(rd)
                    rows += [dict(zip(head, r)) for r in rd if r and not r[0].startswith("#")]
            self._t[name] = rows
        return self._t[name]

    def loc(self, name):
        if name not in self._l:
            d = {}
            with open(f"{self.root}/text/db/{name}__.loc.tsv", encoding="utf-8") as fh:
                for r in csv.reader(fh, delimiter="\t", quoting=csv.QUOTE_NONE):
                    if len(r) > 1:
                        d[r[0]] = r[1]
            self._l[name] = d
        return self._l[name]


def num(v):
    return "%g" % round(float(v), 4)


class Data:
    LOCS = ("character_skills", "unit_abilities", "effects", "agent_subtypes", "agent_actions",
            "land_units", "ui_text_replacements", "names", "unit_attributes",
            "unit_abilities_additional_ui_effects", "special_ability_invalid_usage_flags")

    def __init__(self, db):
        self.db = db
        T = db.table
        self.nodes = {n["key"]: n for n in T("character_skill_nodes")}
        self.sets = {s["key"]: s for s in T("character_skill_node_sets")}
        self.items = collections.defaultdict(list)
        for i in T("character_skill_node_set_items"):
            if i.get("mod_disabled") != "true" and i["item"] in self.nodes:
                self.items[i["set"]].append(i["item"])
        self.links = collections.defaultdict(list)
        for l in T("character_skill_node_links"):
            self.links[l["child_key"]].append(l)
        self.effects = collections.defaultdict(list)
        for e in T("character_skill_level_to_effects_junctions"):
            self.effects[e["character_skill_key"]].append(e)
        self.rank = collections.defaultdict(dict)
        for d in T("character_skill_level_details"):
            if not (d["campaign_key"] or d["faction_key"] or d["subculture_key"]):
                self.rank[d["skill_key"]][int(d["level"])] = int(d["unlocked_at_rank"]) + 1
        self.auto = collections.defaultdict(dict)
        for a in T("character_skills_to_level_reached_criterias"):
            self.auto[a["character_skill"]][int(a["upgrade_to_skill_level"])] = int(a["character_level"]) + 1
        self.blocks = collections.defaultdict(set)          # skill -> nodes it locks
        for b in T("character_skill_nodes_skill_locks"):
            self.blocks[b["character_skill"]].add(b["character_skill_node"])
        self.skill_loc = db.loc("character_skills")
        self.effect_loc = db.loc("effects")
        self.scope_loc = db.loc("campaign_effect_scopes")
        self.subtypes = {a["key"]: a for a in T("agent_subtypes")}
        self.unique = {u["agent_subtype"]: u for u in T("unique_agents")}
        self.main = {u["unit"]: u for u in T("main_units")}
        self.land = {u["key"]: u for u in T("land_units")}
        self.ability_row = {a["key"]: a for a in T("unit_abilities")}
        self.special = {a["key"]: a for a in T("unit_special_abilities")}
        self.phase = {p["id"]: p for p in T("special_ability_phases")}
        self.phases_of = collections.defaultdict(list)
        for p in T("special_ability_to_special_ability_phase_junctions"):
            self.phases_of[p["special_ability"]].append(p)
        self.phase_stats = collections.defaultdict(list)
        for p in T("special_ability_phase_stat_effects"):
            self.phase_stats[p["phase"]].append(p)
        self.phase_attr = collections.defaultdict(list)
        for p in T("special_ability_phase_attribute_effects"):
            self.phase_attr[p["phase"]].append(p)
        self.ui_text = collections.defaultdict(list)
        for u in T("unit_abilities_to_additional_ui_effects_juncs"):
            self.ui_text[u["ability"]].append(u["effect"])
        self.only_if, self.target_if = collections.defaultdict(list), collections.defaultdict(list)
        for t, col, dst in (("auto_deactivate_flags", "deactivate_flag", self.only_if),
                            ("invalid_target_flags", "invalid_target", self.target_if)):
            for r in T(f"special_ability_to_{t}"):
                dst[r["special_ability"]].append(r[col])
        self.vortex = {v["vortex_key"]: v for v in T("battle_vortexs")}
        self.shot = {v["key"]: v for v in T("projectiles")}
        self.boom = {v["key"]: v for v in T("projectiles_explosions")}
        self.effect_set = collections.defaultdict(set)
        for e in T("effect_bonus_value_ids_unit_sets"):
            self.effect_set[e["effect"]].add(e["unit_set"])
        for t, col in (("unit_set_unit_ability", "unit_set_ability"), ("unit_set_unit_attribute", "unit_set_attribute")):
            junc = {j["key"]: j for j in T(f"{t}_junctions")}
            for e in T(f"effect_bonus_value_{t}_junctions"):
                j = junc.get(e[col])
                if j:
                    self.effect_set[e["effect"]].add(j["unit_set"])
        self.effect_ability = collections.defaultdict(list)
        for e in T("effect_bonus_value_unit_ability_junctions"):
            self.effect_ability[e["effect"]].append((e["bonus_value_id"], e["unit_ability"]))
        junc = {j["key"]: j for j in T("unit_set_unit_ability_junctions")}
        for e in T("effect_bonus_value_unit_set_unit_ability_junctions"):
            j = junc.get(e["unit_set_ability"])
            if j:
                self.effect_ability[e["effect"]].append((e["bonus_value_id"], j["unit_ability"]))
        ctx = {j["key"]: j for j in T("battle_context_unit_ability_junctions")}
        for e in T("effect_bonus_value_battle_context_unit_ability_junctions"):
            j = ctx.get(e["battle_context_unit_ability"])
            if j:
                self.effect_ability[e["effect_key"]].append((e["bonus_value_id"], j["unit_ability"]))
        self.army_ability = {a["army_special_ability"]: a for a in T("army_special_abilities")}
        for e in T("effect_bonus_value_military_force_ability_junctions"):
            ab = self.army_ability.get(e["force_ability"], {}).get("unit_special_ability") or e["force_ability"]
            self.effect_ability[e["effect"]].append((e["bonus_value_id"], ab))
        self.set_def = {s["key"]: s for s in T("unit_sets")}
        self.set_rows = collections.defaultdict(list)
        for r in T("unit_set_to_unit_junctions"):
            self.set_rows[r["unit_set"]].append(r)
        self.cat = T("character_skill_categories")
        self.stat_loc = db.loc("unit_stat_localisations")
        self.attr_loc = db.loc("unit_attributes")
        self.permitted = collections.defaultdict(set)
        for p in T("faction_agent_permitted_subtypes"):
            if p.get("mod_disabled") != "true":
                self.permitted[p["subtype"]].add(p["faction"])
        self.points = {(r["agent_key"], int(r["skill_rank"])): int(r["skill_points"])
                       for r in T("character_experience_skill_tiers")
                       if r["optional_campaign_key"] in ("", "wh3_main_combi")}

    # ------------------------------------------------------------ text
    def resolve(self, text, depth=0):
        def sub(m):
            k = m.group(1)
            for loc in self.LOCS:
                d = self.db.loc(loc)
                for key in (k, f"{loc}_localised_text_{k}", f"{loc}_localised_action_name_{k}"):
                    if key in d and depth < 5:
                        return self.resolve(d[key], depth + 1)
            for loc in ("ancillaries",):                    # mounts take their name from the item
                if k.startswith(loc + "_") and k in self.db.loc(loc) and depth < 5:
                    return self.resolve(self.db.loc(loc)[k], depth + 1)
            return k
        return re.sub(r"\{\{tr:([^}]+)\}\}", sub, text)

    @staticmethod
    def clean(text):
        text = re.sub(r"\[\[.*?\]\]", "", text).replace("\\\\n", " ").replace("\\n", " ").replace("\\t", " ").replace("||", ": ")
        text = text.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
        text = text.replace(" \u2013 ", ", ").replace(" \u2014 ", ", ").replace("\u2013", "-").replace("\u2014", "-")
        return re.sub(r"\s+", " ", text.replace("|", "/")).strip()

    def skill_name(self, k):
        return self.clean(self.resolve(self.skill_loc.get("character_skills_localised_name_" + k, k)))

    def ability_name(self, k):
        return self.clean(self.resolve(self.db.loc("unit_abilities").get("unit_abilities_onscreen_name_" + k, k)))

    HIDDEN_SCOPE = {"character_to_faction": "faction*", "faction_to_faction_own": "faction*",
                    "character_to_faction_when_on_map": "faction, while on the map*",
                    "character_to_force_own": "own army*", "general_to_force_own": "Lord's army*"}

    def scope(self, k):
        """Scope as the game prints it. A star marks a scope the game hides, read from the table key."""
        t = self.clean(self.resolve(self.scope_loc.get("campaign_effect_scopes_localised_text_" + k, "")))
        if not t and k not in ("character_to_character_own", "general_to_character_own"):
            t = f"({self.HIDDEN_SCOPE.get(k.replace('_unseen', ''), k.replace('_', ' ') + '*')})"
        return t

    def owner(self, n):
        k = n["subculture"] or n["faction_key"]
        t = self.db.loc("cultures_subcultures").get("cultures_subcultures_name_" + n["subculture"], "") if n["subculture"] else \
            self.db.loc("factions").get("factions_screen_name_" + k, "")
        return self.clean(self.resolve(t)) or k

    def unit_name(self, u):
        l = self.main.get(u, {}).get("land_unit", u)
        return self.clean(self.resolve(self.db.loc("land_units").get("land_units_onscreen_name_" + l, u)))

    def char_name(self, sub):
        q = self.unique.get(sub)
        if q:
            n = self.db.loc("names")
            parts = [n.get("names_name_" + q[f]) for f in ("forename", "surname")]
            parts = [p for p in parts if p]
            if parts:
                return self.clean(" ".join(parts))
        u = self.subtypes.get(sub, {}).get("associated_unit_override", "")
        nm = self.unit_name(u) if u else sub
        return re.sub(r"^([^,]+), (.+)$", r"\1 (\2)", nm)

    def flag(self, k):
        """A flag names a state that is not allowed, so the text must say the opposite. The game has such a text only for some flags."""
        l = self.db.loc("special_ability_invalid_usage_flags")
        p = "special_ability_invalid_usage_flags_"
        t = self.clean(self.resolve(l.get(p + "alt_description_" + k, "")))
        if t:
            return t
        t = self.clean(self.resolve(l.get(p + "flag_description_" + k, ""))).rstrip(".") or k.replace("_", " ")
        return t[4:].capitalize() if t.lower().startswith("not ") else "Not " + t[0].lower() + t[1:]

    def flag_shown(self, k):
        """True when the game has its own wording for the opposite."""
        return bool(self.db.loc("special_ability_invalid_usage_flags").get("special_ability_invalid_usage_flags_alt_description_" + k, ""))

    def title(self, sub):
        l = self.db.loc("agent_subtypes")
        t = l.get("agent_subtypes_onscreen_name_override_" + sub) or l.get("agent_subtypes_onscreen_name_" + sub, "")
        return self.clean(self.resolve(t))

    # ------------------------------------------------------------ trees
    def visible(self, s):
        """Visible nodes, without the versions that only one other subculture or faction gets."""
        out = []
        for i in self.items[s]:
            n = self.nodes[i]
            if n["visible_in_ui"] == "true" and not (n["subculture"] or n["faction_key"] or n["campaign_key"]) \
                    and "[hidden]" not in self.skill_loc.get("character_skills_localised_name_" + n["character_skill_key"], "").lower():
                out.append(n)
        return sorted(out, key=lambda n: (int(n["indent"]), int(n["tier"]), n["key"]))

    def variants(self, s):
        return [n for n in (self.nodes[i] for i in self.items[s]) if n["visible_in_ui"] == "true"
                and (n["subculture"] or n["faction_key"] or n["campaign_key"])]

    def innate(self, s, unique):
        """Hidden skills a character starts with. Random traits of generic characters are left out."""
        out = []
        for i in self.items[s]:
            n = self.nodes[i]
            if n["visible_in_ui"] == "true" or int(n["indent"]) == 99 or n["subculture"] or n["faction_key"]:
                continue
            if self.levels(n["character_skill_key"]) and (unique or int(n["points_on_creation"]) > 0):
                out.append(n)
        return out

    def colour(self, sub, indent):
        best = None
        for c in self.cat:
            if int(c["min_indent"]) <= int(indent) <= int(c["max_indent"]):
                if c["agent_subtype_override"] == sub:
                    return LINE.get(c["col_hex"], "Other")
                if not c["agent_subtype_override"]:
                    best = LINE.get(c["col_hex"], "Other")
        return best or "Other"

    def levels(self, k):
        """{level: [(effect, scope, value)]}, effects without in-game text left out."""
        d = collections.defaultdict(list)
        for e in self.effects[k]:
            d[int(e["level"])].append((e["effect_key"], e["effect_scope"], float(e["value"])))
        return dict(sorted(d.items()))

    def effect_text(self, key):
        return self.clean(self.resolve(self.effect_loc.get("effects_description_" + key, "")))

    # ------------------------------------------------------------ unit groups
    def members(self, unit_set, code):
        inc, exc = set(), set()
        for r in self.set_rows[unit_set]:
            hit = set()
            for u, m in self.main.items():
                if f"_{code}_" not in u:
                    continue
                l = self.land.get(m["land_unit"], {})
                if r["unit_record"] and r["unit_record"] != u:
                    continue
                if r["unit_caste"] and r["unit_caste"] != m["caste"]:
                    continue
                if r["unit_category"] and r["unit_category"] != l.get("category"):
                    continue
                if r["unit_class"] and r["unit_class"] != l.get("class"):
                    continue
                if not (r["unit_record"] or r["unit_caste"] or r["unit_category"] or r["unit_class"]):
                    continue
                hit.add(u)
            (exc if r["exclude"] == "true" else inc).update(hit)
        return inc - exc

    def min_rank(self, unit_set):
        s = self.set_def.get(unit_set, {})
        return int(s["min_unit_exp_level_inclusive"]) if s.get("use_unit_exp_level_range") == "true" else 0


# ---------------------------------------------------------------- writing
class Writer:
    def __init__(self, d, code, planner):
        self.d, self.code, self.planner = d, code, planner or {}
        self.groups = {}        # frozenset(units), min rank -> id
        self.used_abilities = collections.OrderedDict()
        self.alias = {}         # ability -> other names the effect texts use for it
        self.roster = {u for u in d.main if code and f"_{code}_" in u}

    # one effect across all levels -> "Melee defence: +4/+4/+6 for ..."
    def effect_line(self, key, scope, vals):
        t = self.d.effect_text(key)
        if not t or "[hidden]" in t.lower() or t.startswith("HIDDEN"):
            return None
        m = re.search(r"%(\+?)n(%?%?)", t)
        if m:
            def f(v):
                if v is None:
                    return "none"
                return ("+" if m.group(1) and v > 0 else "") + num(v) + ("%" if m.group(2) else "")
            shown = [f(v) for v in vals]
            t = t[:m.start()] + ("/".join(shown) if len(set(shown)) > 1 else shown[0]) + t[m.end():]
        elif None in vals:
            on = [str(i + 1) for i, v in enumerate(vals) if v is not None]
            t += f" (level {on[0]}{' only' if len(on) == 1 and int(on[0]) < len(vals) else ''})"
        return t.replace("%%", "%")

    def note_alias(self, text, ab, over):
        """Remember the name an effect text uses when it differs from the name of the ability."""
        d = self.d
        if over:
            ab = d.ability_row.get(ab, {}).get("overpower_option") or ab
        flat = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
        said = re.findall(r'"([^"]+)"', text)
        if len(said) == 1 and said[0].endswith(" Upgraded") == over and flat(said[0]) != flat(d.ability_name(ab)) \
                and flat(d.ability_name(ab))[:8] == flat(said[0])[:8]:
            self.alias.setdefault(ab, said[0])

    def group_id(self, key, scope):
        """Id of the exact unit list an effect applies to. None = the text already says it all."""
        sets = self.d.effect_set.get(key)
        if not sets or scope in ("character_to_character_own", "general_to_character_own"):
            return None
        units, low = set(), 0
        for s in sets:
            units |= self.d.members(s, self.code)
            low = max(low, self.d.min_rank(s))
        if not units or all(self.d.main[u]["caste"] in ("lord", "hero") for u in units):
            return None
        if len(units) >= 0.9 * len(self.roster):
            return None                                     # every unit of the race
        g = (frozenset(units), low)
        if g not in self.groups:
            self.groups[g] = f"U{len(self.groups) + 1}"
        return self.groups[g]

    def effects_cell(self, k):
        lv = self.d.levels(k)
        top = max(lv) if lv else 1
        order, vals = [], {}
        for l, es in lv.items():
            for e, sc, v in es:
                if (e, sc) not in vals:
                    order.append((e, sc))
                    vals[(e, sc)] = [None] * top
                vals[(e, sc)][l - 1] = v
        out = collections.OrderedDict()       # (target, group, scope) -> [stat text]
        for e, sc in order:
            t = self.effect_line(e, sc, vals[(e, sc)])
            if not t:
                continue
            for bonus, ab in self.d.effect_ability.get(e, []):
                if bonus.startswith("enable"):
                    self.used_abilities.setdefault(ab, set()).add("over" if bonus != "enable" else "base")
                    self.note_alias(t, ab, bonus != "enable")
            g = self.group_id(e, sc)
            stat, target = t, ""
            if g and " for " in t:
                stat, target = t.split(" for ", 1)
            scope = self.d.scope(sc)
            hit = next((x for x in out if g and x[1] == g and x[2] == scope), None)
            out.setdefault(hit or (target, g, scope), []).append(stat)
        parts = []
        for (target, g, scope), stats in out.items():
            t = (" & " if g or scope else "; ").join(stats) + (f" for {target}" if g and target else "") + (f" [{g}]" if g else "")
            parts.append(t + (f" {scope}" if scope else ""))
        return "; ".join(parts)

    def rank_cell(self, k):
        top = max(self.d.levels(k) or {1: 0})
        if self.d.auto.get(k):
            a = self.d.auto[k]
            return "auto " + "/".join(str(a.get(i, "?")) for i in range(1, top + 1))
        r = self.d.rank.get(k, {})
        if not r or max(r.values()) <= 1:
            return ""
        gates = [max([r.get(j, 1) for j in range(1, i + 1)]) for i in range(1, top + 1)]
        return "/".join(map(str, gates)) if len(set(gates)) > 1 else str(gates[0])

    def status(self, k):
        return {"same": "2", "differs": "?"}.get(self.planner.get("skills", {}).get(k), "1")

    def top(self, k):
        return max(self.d.levels(k) or {1: 0})

    # ------------------------------------------------------------ abilities
    def ability_row(self, ab):
        d = self.d
        a, r = d.special.get(ab), d.ability_row.get(ab)
        if not a or not r:
            return None
        kind = d.clean(d.resolve(d.db.loc("unit_ability_types").get("unit_ability_types_onscreen_name_" + r["type"], "")))
        val = lambda c: float(a[c] or 0)
        use = []
        if a["passive"] == "true":
            use.append("passive")
        if val("active_time") > 0:
            use.append(f"lasts {num(val('active_time'))} s")
        if val("recharge_time") > 0:
            use.append(f"recharge {num(val('recharge_time'))} s")
        if val("shared_recharge_time") > 0:
            use.append(f"shared recharge {num(val('shared_recharge_time'))} s")
        if val("initial_recharge") > 0 and a["passive"] != "true":
            use.append(f"first use after {num(val('initial_recharge'))} s")
        if val("num_uses") > 0:
            use.append(f"{num(val('num_uses'))} use" + ("s" if val("num_uses") > 1 else ""))
        if val("mana_cost") > 0:
            use.append(f"{num(val('mana_cost'))} Winds of Magic")
        if val("target_intercept_range") > 0:
            use.append(f"reach {num(val('target_intercept_range'))} m")
        if val("effect_range") > 0:
            use.append(f"radius {num(val('effect_range'))} m")
        for c, who in (("num_effected_friendly_units", "ally"), ("num_effected_enemy_units", "enemy")):
            if val(c) > 0:
                use.append(f"max {num(val(c))} {who} unit" + ("s" if val(c) > 1 else ""))
        if val("miscast_chance") > 0:
            use.append(f"miscast {num(val('miscast_chance') * 100)}%")
        does = []
        if d.only_if.get(ab):
            does.append("only while: " + " and ".join(sorted(d.flag(f) for f in d.only_if[ab])))
        if d.target_if.get(ab):
            does.append("only on: " + " and ".join(sorted(d.flag(f) for f in d.target_if[ab])))
        for p in sorted(d.phases_of.get(ab, []), key=lambda p: int(p["order"])):
            who = [w for w, c in (("self", "target_self"), ("allies", "target_friends"), ("enemies", "target_enemies"))
                   if p[c] == "true"]
            bits = self.phase_bits(p["phase"])
            last = float(d.phase.get(p["phase"], {}).get("duration") or 0)
            if bits and last > 0 and val("active_time") <= 0:
                bits.append(f"for {num(last)} s")
            if bits:
                does.append((", ".join(who) or "target") + ": " + ", ".join(bits))
        v = d.vortex.get(a["vortex"])
        if v and (float(v["damage"]) or float(v["damage_ap"])):
            does.append(f"damage area: {num(v['damage'])} + {num(v['damage_ap'])} armour-piercing per hit, radius {num(v['goal_radius'])} m, "
                        f"{num(v['duration'])} s" + (", also hurts allies" if v["affects_allies"] == "true" else ""))
        sh = d.shot.get(a["activated_projectile"])
        if sh:
            does.append(f"projectile: {num(sh['damage'])} + {num(sh['ap_damage'])} armour-piercing"
                        + (f", +{num(sh['bonus_v_large'])} vs large" if float(sh["bonus_v_large"] or 0) else "")
                        + (f", +{num(sh['bonus_v_infantry'])} vs infantry" if float(sh["bonus_v_infantry"] or 0) else ""))
            bo = d.boom.get(sh["explosion_type"])
            if bo:
                does.append(f"explosion: {num(bo['detonation_damage'])} + {num(bo['detonation_damage_ap'])} armour-piercing, "
                            f"radius {num(bo['detonation_radius'])} m")
        ui = []
        for u in d.ui_text.get(ab, []):
            t = d.clean(d.resolve(d.db.loc("unit_abilities_additional_ui_effects")
                                  .get("unit_abilities_additional_ui_effects_localised_text_" + u, "")))
            if t and t not in ui:
                ui.append(t)
        if ui:
            does.append("game notes: " + ", ".join(t.rstrip(".") for t in ui))
        one = "" if self.planner.get("abilities", {}).get(ab) == "same" or not self.planner else " [T]"
        also = f" (in effects: \"{self.alias[ab]}\")" if ab in self.alias else ""
        return f"| {d.ability_name(ab)}{also}{one} | {kind} | {', '.join(use) or 'passive'} | {'. '.join(does) or 'no numbers in the tables'} |"

    def phase_bits(self, phase, depth=0):
        d, bits = self.d, []
        ph = d.phase.get(phase)
        if not ph:
            return bits
        for st in d.phase_stats.get(phase, []):
            n = d.clean(d.stat_loc.get("unit_stat_localisations_onscreen_name_" + st["stat"], st["stat"]))
            v = float(st["value"])
            pc = "%" if st["stat"].startswith("stat_resistance") else ""
            bits.append(f"{n} x{num(v)}" if st["how"] == "mult" else f"{n} {'+' if v > 0 else ''}{num(v)}{pc}")
        for at in d.phase_attr.get(phase, []):
            t = d.clean(d.attr_loc.get("unit_attributes_bullet_text_" + at["attribute"], at["attribute"])).split(":")[0]
            bits.append(("removes " if at["attribute_type"] == "negative" else "") + t)
        f = num(ph["hp_change_frequency"])
        if float(ph["heal_amount"]) > 0:
            bits.append(f"heals {num(float(ph['heal_amount']) * 100)}% health every {f} s")
        if float(ph["damage_amount"]) > 0:
            most = int(float(ph["max_damaged_entities"]))
            bits.append(f"{num(ph['damage_amount'])} damage every {f} s" + (f" to up to {most} models" if most > 0 else ""))
        for c, label, mul, unit in (("mana_regen_mod", "Winds of Magic recharge", 1, ""), ("ability_recharge_change", "ability recharge", 1, " s"),
                                    ("replenish_ammo", "ammunition", 100, "%"), ("fatigue_change_ratio", "fatigue rate", 1, "")):
            v = float(ph[c] or 0)
            if v:
                bits.append(f"{label} {'+' if v > 0 else ''}{num(v * mul)}{unit}")
        if ph["imbue_magical"] == "true":
            bits.append("magical attacks")
        if float(ph["imbue_ignition"] or 0) > 0:
            bits.append("flaming attacks")
        if ph["imbue_contact"] and depth == 0:
            c = ph["imbue_contact"]
            n = d.clean(d.resolve(d.db.loc("special_ability_phases").get("special_ability_phases_onscreen_name_" + c, c)))
            sub = self.phase_bits(c, 1)
            bits.append(f"on hit {n}" + (f" ({', '.join(sub)}, {num(d.phase[c]['duration'])} s)" if sub and c in d.phase else ""))
        return bits

    # ------------------------------------------------------------ trees
    def tree(self, s, labels):
        """Rows: Line | Needs | Skills (max points)."""
        d, sub = self.d, self.d.sets[s]["agent_subtype_key"]
        nodes = d.visible(s)
        rows = []                                   # [indent, gate, need text, nodes]
        for n in nodes:
            by = collections.defaultdict(list)
            for l in d.links.get(n["key"], []):
                if any(l["parent_key"] == m["key"] for m in nodes):
                    by[l["link_type"]].append(l["parent_key"])
            name = lambda p: labels[d.nodes[p]["character_skill_key"]]
            need = [name(p) for p in sorted(by.get("REQUIRED", []))]
            sub_p = sorted(by.get("SUBSET_REQUIRED", []))
            if len(sub_p) > 1:
                pts = int(n["required_num_parents"])
                need.append(f"{pts} point{'s' if pts != 1 else ''} in the group above")
            elif sub_p:
                need.append(name(sub_p[0]))
            gate = (tuple(sorted(by.get("REQUIRED", []))), tuple(sub_p), n["required_num_parents"] if sub_p else "0")
            hit = next((r for r in rows if r[0] == n["indent"] and r[1] == gate), None)
            if hit:
                hit[3].append(n)
            else:
                rows.append([n["indent"], gate, " and ".join(need), [n]])
        out = []
        for ind, _, need, ns in rows:
            cells = []
            for n in ns:
                k = n["character_skill_key"]
                r = self.rank_cell(k)
                cells.append(f"{labels[k]} {self.top(k)}" + (f" ({r if r.startswith('auto') else 'R' + r})" if r else ""))
            out.append((d.colour(sub, ind), int(ind), need, ", ".join(cells)))
        return out

    def exclusive(self, s, labels):
        d = self.d
        nodes = d.visible(s)
        here = {n["key"]: n["character_skill_key"] for n in nodes}
        pairs = collections.defaultdict(set)
        for n in nodes:
            for b in d.blocks.get(n["character_skill_key"], ()):
                if b in here:
                    pairs[n["character_skill_key"]].add(here[b])
        groups, one = [], []
        for a, bs in pairs.items():
            if all(a in pairs.get(b, ()) for b in bs):
                g = frozenset({a} | bs)
                if g not in groups:
                    groups.append(g)
            else:
                one.append((a, bs))
        order = [n["character_skill_key"] for n in nodes]
        out = ["pick one of " + " / ".join(labels[k] for k in sorted(g, key=order.index)) for g in groups]
        out += [f"{labels[a]} locks {', '.join(labels[b] for b in sorted(bs, key=order.index))}" for a, bs in one]
        return out

    def budget(self, s):
        d = self.d
        ks = [n["character_skill_key"] for n in d.visible(s)]
        agent = d.sets[s]["agent_key"]
        have = sum(v for (a, _), v in d.points.items() if a == agent)
        return have, sum(self.top(k) for k in ks if not d.auto.get(k))



# ---------------------------------------------------------------- files
ORDER = {"Red": 0, "Blue": 1, "Yellow": 2, "Other": 3}


def table(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + rows


class Book:
    """All characters of one race, plus the wording shared by its files."""

    def __init__(self, d, code, keyword, planner, meta):
        self.d, self.meta = d, meta
        self.w = Writer(d, code, planner)
        self.sets = [s for s, x in d.sets.items() if keyword in x["agent_subtype_key"] and d.visible(s)]
        self.planner = planner or {}
        self.name = {}
        names = collections.Counter(d.char_name(d.sets[s]["agent_subtype_key"]) for s in self.sets)
        for s in self.sets:
            x = d.sets[s]
            nm = d.char_name(x["agent_subtype_key"])
            if names[nm] > 1:                       # same name twice: say which version this is
                if x["faction_key"] or x["subculture"]:
                    nm += f" ({d.owner(x)})"
                elif sum(d.sets[o]["agent_subtype_key"] == x["agent_subtype_key"] for o in self.sets) < names[nm]:
                    kinds = {self.kind(o) for o in self.sets if d.char_name(d.sets[o]["agent_subtype_key"]) == nm}
                    nm += f" ({self.kind(s)})" if len(kinds) == names[nm] else f" ({x['agent_subtype_key'].split('_', 3)[-1]})"
            self.name[s] = nm
        self.sets.sort(key=self.sort_key)
        use, first = collections.Counter(), {}
        self.row = {}
        for s in self.sets:
            seen = set()
            for n in d.visible(s):
                k = n["character_skill_key"]
                self.row.setdefault(k, (d.skill_name(k), self.w.top(k), self.w.rank_cell(k), self.w.effects_cell(k), self.w.status(k)))
                first.setdefault(self.row[k], (d.colour(d.sets[s]["agent_subtype_key"], n["indent"]), int(n["indent"]), int(n["tier"])))
                seen.add(self.row[k])
            use.update(seen)
        self.use, self.first = use, first
        by_name = collections.defaultdict(list)
        for r in first:
            by_name[r[0]].append(r)
        self.label_of = {}
        for nm, rs in by_name.items():
            for i, r in enumerate(rs):
                self.label_of[r] = nm if len(rs) == 1 else f"{nm} [{'abcdefgh'[i]}]"
        self.label = {k: self.label_of[r] for k, r in self.row.items()}
        lines = collections.defaultdict(list)
        self.trees = {}
        for s in self.sets:
            t = collections.OrderedDict()
            for colour, ind, need, skills in self.w.tree(s, self.label):
                t.setdefault((colour, ind), []).append((need, skills))
            self.trees[s] = t
            for (colour, ind), rows in t.items():
                lines[(colour, tuple(rows))].append(s)
        self.std = collections.OrderedDict()
        count = collections.Counter()
        for (colour, rows), who in sorted(lines.items(), key=lambda x: (ORDER[x[0][0]], -len(x[1]))):
            if len(who) > 1:
                count[colour] += 1
                self.std[(colour, rows)] = f"{colour} {count[colour]}"

    def kind(self, s):
        d, x = self.d, self.d.sets[s]
        sub = x["agent_subtype_key"]
        if AGENT.get(x["agent_key"]) == "Lord":
            if sub in d.unique or d.subtypes[sub]["recruitment_category"] == "legendary_lords":
                return "Legendary Lord" if d.title(sub).startswith("Legendary") else "Unique Lord"
            return "Lord"
        if d.title(sub).startswith("Legendary"):
            return "Legendary Hero"
        return "Unique Hero" if sub in d.unique else "Hero"

    def sort_key(self, s):
        return (["Legendary Lord", "Unique Lord", "Lord", "Legendary Hero", "Unique Hero", "Hero"].index(self.kind(s)),
                self.name[s])

    def skill_rows(self, rows):
        out = []
        for r in rows:
            mark = {"2": "", "1": " [T]", "?": " [CHECK]"}[r[4]] if self.planner else ""
            out.append(f"| {self.label_of[r]}{mark} | {r[1]} | {r[2] or '-'} | {r[3]} |")
        return out

    def innate_line(self, s):
        d = self.d
        named, base = [], []
        unique = d.sets[s]["agent_subtype_key"] in d.unique or self.kind(s) == "Legendary Lord"
        for n in d.innate(s, unique):
            t = self.w.effects_cell(n["character_skill_key"])
            nm = d.skill_name(n["character_skill_key"])
            if t:
                (base if not nm or "HIDDEN" in nm.upper() else named).append((nm, t))
        seen, out = set(), []
        for nm, t in named:
            if (nm, t) not in seen:
                seen.add((nm, t))
                out.append(f"**{nm}**: {t}")
        out += [f"Built in: {t}" for _, t in base]
        return out

    def character(self, s, shared_file):
        d, x = self.d, self.d.sets[s]
        sub = x["agent_subtype_key"]
        name, title = self.name[s], d.title(sub)
        have, total = self.w.budget(s)
        out = [f"### {name}", ""]
        what = self.kind(s) + (f" ({title})" if title and title not in (d.char_name(sub), "Legendary Lord", "Legendary Hero") else "")
        chk = {"same": "", "missing": "Tree order not on the planner [T]", "differs": "Tree order differs from the planner [CHECK]"}
        st = self.planner.get("trees", {}).get(s)
        out.append(f"{what}. {total} points on offer." + (f" {chk[st]}." if chk.get(st) else "") + f" Key: `{s}`")
        inn = self.innate_line(s)
        if inn:
            out += ["", "Starts with (0 points):", ""] + [f"- {i}" for i in inn]
        rows = []
        for (colour, ind), rs in self.trees[s].items():
            std = self.std.get((colour, tuple(rs)))
            if std:
                rows.append(f"| {colour} | - | standard line **{std}** |")
            else:
                for i, (need, skills) in enumerate(rs):
                    rows.append(f"| {colour if i == 0 else ''} | {need or '-'} | {skills} |")
        out += [""] + table(["Line", "Needs", "Skills and points"], rows)
        ex = self.w.exclusive(s, self.label)
        if ex:
            out += ["", "Choices that lock each other:", ""] + [f"- {e}" for e in ex]
        base = {(n["indent"], n["tier"]): n["character_skill_key"] for n in d.visible(s)}
        diff = []
        for n in (d.nodes[i] for i in d.items[s]):
            k = n["character_skill_key"]
            if not (n["subculture"] or n["faction_key"]) or base.get((n["indent"], n["tier"])) == k or not self.w.effects_cell(k):
                continue
            swap = base.get((n["indent"], n["tier"])) if n["visible_in_ui"] == "true" else None
            what = f"{d.skill_name(k)} becomes" if swap else f"starts with {d.skill_name(k)}"
            diff.append(f"- {d.owner(n)}: {what}: {self.w.effects_cell(k)}")
        if diff:
            out += ["", "Depends on who owns the character:", ""] + list(dict.fromkeys(diff))
        own = [r for r in dict.fromkeys(self.row[n["character_skill_key"]] for n in d.visible(s)) if self.use[r] == 1 or not shared_file]
        if own and shared_file:
            out += [""] + table(["Own skill", "Points", "Rank", "Effect"], self.skill_rows(own))
        return out + [""]

    def std_lines(self):
        out = []
        for (colour, rows), nm in self.std.items():
            who = [self.name[s] for s in self.sets
                   if any((c, tuple(r)) == (colour, rows) for (c, _), r in self.trees[s].items())]
            out += [f"**{nm}**, used by {', '.join(dict.fromkeys(who))}", ""]
            out += table(["Needs", "Skills and points"], [f"| {n or '-'} | {k} |" for n, k in rows]) + [""]
        return out

    def group_rows(self):
        d, out, plain = self.d, [], {}
        for (units, low), g in self.w.groups.items():
            if units in plain:
                out.append(f"| {g} | {'from rank ' + str(low) if low else 'any rank'} | same units as {plain[units]} | same |")
                continue
            plain[units] = g
            normal, ren, seen = [], [], set()
            for u in sorted(units, key=d.unit_name):
                nm = d.unit_name(u)
                if nm in seen or d.main[u]["caste"] in ("lord", "hero"):
                    continue
                seen.add(nm)
                if u.endswith("_malakai") and u[:-8] not in units:
                    nm += " (only Malakai's version)"
                elif u + "_malakai" in d.main and u + "_malakai" not in units:
                    nm += " (not Malakai's version)"
                (ren if d.main[u]["is_renown"] == "true" else normal).append(nm)
            out.append(f"| {g} | {'from rank ' + str(low) if low else 'any rank'} | {', '.join(normal)} | {', '.join(ren) or '-'} |")
        return out

    def ability_rows(self):
        d, out, seen = self.d, [], set()
        todo = list(self.w.used_abilities)
        for ab in list(todo):
            if "over" in self.w.used_abilities[ab]:
                o = d.ability_row.get(ab, {}).get("overpower_option")
                if o and o not in todo:
                    todo.append(o)
        for ab in sorted(todo, key=d.ability_name):
            r = self.w.ability_row(ab)
            if r and r not in seen:
                seen.add(r)
                out.append(r)
        return out


def header(title, meta, extra):
    return [f"# {title}", "",
            f"Game: Total War: WARHAMMER III, Vanilla, patch {meta['patch']}. No mods.",
            f"Built: {meta['date']} by `tools/build_skills.py`. Do not edit by hand, run the script again.",
            f"Source: game database tables, {meta['source']}.", *extra, ""]


def legend(lookup):
    return ["## How to read these files", "",
            "- **Points** is the most you can put into a skill: 1, 2 or 3.",
            "- **Effect** with slashes is the total at 1, 2 and 3 points, not the gain per point. `none` means that level does not have it.",
            "- **Rank** or `R8` means available from character rank 8. `auto 10` means free at rank 10, no point needed.",
            "- **Needs** follows the game: \"4 points in the group above\" means 4 points spent in the row directly above it.",
            "- In **Effect**, `;` separates independent effects. `&` joins stats that share the same units and scope.",
            f"- `[U6]` is the exact unit list in `{lookup}`. It wins over the in-game wording if the two differ.",
            "- `[a]`, `[b]` separate different skills that share one in-game name. The letters are not in the game.",
            "- Round brackets such as (Lord's army) give the scope. A star, as in (own army*), means the game does not print that scope and it "
            "comes from the table. No scope means the character only.",
            "- `[T]` means found in the game tables only. `[CHECK]` means the tables and the planner disagree. No mark means both agree.", ""]


def split(files, limit):
    """Files above the size limit become name_1.md, name_2.md and so on. A cut falls between sections or table rows, headings are repeated."""
    out, parts = {}, {}
    size = lambda ls: sum(len(x.encode()) + 1 for x in ls)
    for f, lines in files.items():
        if size(lines) <= limit:
            out[f] = lines
            continue
        first = next(i for i, x in enumerate(lines) if x.startswith("## ") or x.startswith("### "))
        top, body = lines[:first], lines[first:]
        units, h2 = [], None                                # unit = (headings to repeat when it starts a new part, its lines)
        cuts = [i for i, x in enumerate(body) if x.startswith(("## ", "### "))] + [len(body)]
        for a, b in zip(cuts, cuts[1:]):
            sec = body[a:b]
            if sec[0].startswith("## "):
                h2 = sec[0]
            above = [h2, ""] if h2 and not sec[0].startswith("## ") else []
            mark = next((i for i, x in enumerate(sec) if x.startswith("|---")), None)
            if size(sec) <= limit / 2 or mark is None:      # a section, for example one character, stays in one piece
                units.append((above, sec))
                continue
            end = next((i for i in range(mark + 1, len(sec)) if not sec[i].startswith("|")), len(sec))
            again = above + [sec[0], "", sec[mark - 1], sec[mark]]
            for n in range(mark + 1, end, 12):              # a long table can be cut every 12 rows
                units.append((above, sec[:n + 12]) if n == mark + 1 else (again, sec[n:min(n + 12, end)]))
            units[-1] = (units[-1][0], units[-1][1] + sec[end:])
        total, most = size(body), limit - size(top) - 400
        want = -(-total // most)
        room = total / want
        while True:                                         # the smallest part size that gives the wanted number of parts
            chunks, cur = [], []
            for n, (lead, ls) in enumerate(units):
                ahead = size(ls) + (size(units[n + 1][1]) if ls[0].startswith("## ") and n + 1 < len(units) and len(ls) < 6 else 0)
                if cur and size(cur) + ahead > room:        # a short heading section moves on with the section it introduces
                    chunks.append(cur)
                    cur = list(lead)
                cur += ls
            chunks.append(cur)
            if len(chunks) <= want or room >= most:
                break
            room = min(room * 1.02, most)
        names = [f"{f[:-3]}_{n}.md" for n in range(1, len(chunks) + 1)]
        parts[f] = names
        for n, (name, c) in enumerate(zip(names, chunks), 1):
            heads = [y.lstrip("# ") for y in c if y.startswith("#")]
            out[name] = [top[0] + f", part {n} of {len(names)}"] + top[1:-1] + [f"This part: {heads[0]}" + (f" to {heads[-1]}" if heads[-1] != heads[0] else "") + ".", ""] + c
    for name, lines in out.items():
        for f, names in parts.items():
            lines = [x.replace(f"`{f}`", f"`{names[0]}` to `{names[-1]}`") for x in lines]
        out[name] = lines
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dump", required=True, help="folder with db/ and text/")
    ap.add_argument("--race", default="dwarfs", choices=sorted(RACES))
    ap.add_argument("--patch", required=True, help="patch number of the tables, for example 9.0.6")
    ap.add_argument("--planner", nargs="+", default=[], help="JSON files written by planner_check.js")
    ap.add_argument("--absent", default="", help="comma list of skill names to prove absent")
    ap.add_argument("--out", default="data")
    ap.add_argument("--list-sets", action="store_true", help="print the tree keys for planner_check.js and stop")
    a = ap.parse_args()
    import fingerprint, write_readme
    d = Data(Db(a.dump))
    race, code = RACES[a.race]
    raw = {}
    for p in a.planner:                                     # characters that several races share can stand in the file of another race
        for k, v in json.load(open(p)).items():
            raw[k] = {**raw.get(k, {}), **v} if isinstance(v, dict) else v
    everything = [s for s, x in d.sets.items() if f"_{code}_" in x["agent_subtype_key"] or SHARED in x["agent_subtype_key"]]
    if a.list_sets:
        print(json.dumps(everything))
        return
    planner = {}
    if raw:
        ks = {d.nodes[i]["character_skill_key"] for s in everything for i in d.items[s]}
        planner = fingerprint.compare(d, raw, ks, everything, list(d.special))
    try:
        sha, when = subprocess.run(["git", "-C", a.dump, "log", "-1", "--format=%h %cs"], capture_output=True, text=True, check=True).stdout.split()
        source = f"github.com/Shazbot/WH3-Dump commit {sha[:7]} of {when}"
    except Exception:
        source, when = "local export", ""
    import datetime
    meta = {"patch": a.patch, "date": datetime.date.today().isoformat(), "source": source, "planner_read": raw.get("read", "")}
    os.makedirs(a.out, exist_ok=True)
    files = {}
    b = Book(d, code, f"_{code}_", planner, meta)
    lords = [s for s in b.sets if "Lord" in b.kind(s)]
    heroes = [s for s in b.sets if "Hero" in b.kind(s)]
    pre = f"skills_{a.race}"
    shared, abil = f"{pre}_shared.md", f"{pre}_lookup.md"
    body = {s: b.character(s, shared) for s in b.sets}           # first, because it numbers unit groups

    note = [f"Read first: `{shared}`. Unit lists such as [U4] and ability numbers: `{abil}`.",
            f"Budget: {b.w.budget(b.sets[0])[0]} points by character rank 50. Skills marked auto cost nothing."]
    for part, ss in (("lords", lords), ("heroes", heroes)):
        t = header(f"{race}: {part}", meta, note)
        t += ["Characters: " + ", ".join(b.name[s] for s in ss) + ".", ""]
        for s in ss:
            t += body[s]
        files[f"{pre}_{part}.md"] = t

    t = header(f"{race}: shared skills", meta, [f"Goes with `{pre}_lords.md`, `{pre}_heroes.md` and `{abil}`."])
    if planner:
        shown = {k for x in b.sets + [s for s in d.sets if SHARED in d.sets[s]["agent_subtype_key"]] for k in (n["character_skill_key"] for n in d.visible(x))}
        c, tr = collections.Counter(planner["skills"][k] for k in shown), collections.Counter(planner["trees"][x] for x in everything)
        line = lambda c, what: f"{c['same']} of {sum(c.values())} {what} identical" + "".join(f", {c[k]} {w}" for k, w in (("differs", "different"), ("missing", "not on the planner")) if c[k])
        t.insert(-1, f"Checked against totalwarhammerplanner.com (Vanilla 3) on {meta['planner_read']}: {line(c, 'skills')}; {line(tr, 'skill trees')}. "
                     "Includes Gotrek, Felix and Ulrika.")
    else:
        t.insert(-1, "Not checked against the planner yet.")
    t += legend(abil)
    if a.absent:
        names = [n.strip() for n in a.absent.split(",") if n.strip()]
        nz = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
        here = {nz(r[0]) for r in b.row.values()}
        game = {nz(d.skill_name(n["character_skill_key"])) for n in d.nodes.values()}
        t += ["## Names that are not Dwarf skills" if a.race == "dwarfs" else "## Names that are not skills of this race", ""]
        for n in names:
            where = "on a tree of this race, so this claim is wrong" if nz(n) in here else \
                "on no tree of this race, only on other races" if nz(n) in game else "on no skill tree in the game"
            t.append(f"- {n}: {where}.")
        t.append("")
    t += ["## Standard lines", "", "Two or more characters share these exact lines.", ""] + b.std_lines()
    rows = sorted((r for r in b.first if b.use[r] > 1), key=lambda r: (ORDER[b.first[r][0]], b.first[r][1], b.first[r][2], r[0]))
    t += ["## Shared skills", "", "Every skill that two or more characters have. Skills of a single character are in that character's section.", ""]
    for colour in ORDER:
        part = [r for r in rows if b.first[r][0] == colour]
        if part:
            t += [f"### {colour} line", ""] + table(["Skill", "Points", "Rank", "Effect"], b.skill_rows(part)) + [""]
    files[shared] = t

    t = header(f"{race}: unit lists and abilities", meta, [f"Goes with `{shared}`."])
    t += ["## Unit groups", "", "Exactly which units a skill counts for. Some factions have their own copy of a unit: "
          "\"only Malakai's version\" means the normal unit gets nothing.", ""]
    t += table(["Id", "Unit rank", "Units", "Regiments of Renown"], b.group_rows()) + [""]
    t += ["## Abilities", "", "`x1.25` multiplies, `+16` adds. Times are in seconds, ranges in metres. The numbers are the ability before any upgrade.", ""]
    t += table(["Ability", "Type", "Use", "What it does"], b.ability_rows()) + [""]
    files[abil] = t

    g = Book(d, None, SHARED, planner, meta)
    t = header("Gotrek, Felix and Ulrika", meta, ["Several races can use these characters. This file stands alone.",
                                                  "Budget: 49 points by character rank 50. Skills marked auto cost nothing."])
    t += [x for x in legend("") if "[U6]" not in x]
    gb = {s: g.character(s, None) for s in g.sets}
    for s in g.sets:
        t += gb[s]
    if g.std:
        t += ["## Standard lines in this file", ""] + g.std_lines()
    rows = sorted(g.first, key=lambda r: (ORDER[g.first[r][0]], g.first[r][1], g.first[r][2], r[0]))
    t += ["## Skills", ""] + table(["Skill", "Points", "Rank", "Effect"], g.skill_rows(rows)) + [""]
    t += ["## Abilities", ""] + table(["Ability", "Type", "Use", "What it does"], g.ability_rows()) + [""]
    files["skills_gotrek_felix_ulrika.md"] = t

    old = [p for n in files for p in glob.glob(f"{a.out}/{n[:-3]}_[0-9].md") + glob.glob(f"{a.out}/{n}")]
    for p in old:
        os.remove(p)
    for f, lines in split(files, 27 * 1024).items():
        text = "\n".join(lines).rstrip() + "\n"
        text = text.replace("\u2013", "-").replace("\u2014", "-")
        with open(f"{a.out}/{f}", "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"{f:38} {len(text.encode()):6} bytes")
    write_readme.write(a.out, a.patch)
    shown = {r_k for bk in (b, g) for r_k in bk.row}
    if planner:
        print("skills  ", collections.Counter(planner["skills"][k] for k in shown))
        print("trees   ", {b_s: planner["trees"][b_s] for b_s in everything if planner["trees"][b_s] != "same"} or "all same")
    print("characters", len(b.sets), "+", len(g.sets), "| distinct skills", len(shown))


if __name__ == "__main__":
    main()
