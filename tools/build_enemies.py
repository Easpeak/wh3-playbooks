#!/usr/bin/env python3
"""Units of every race that has no playbook yet, seen as an opponent: numbers, resistances, shots, attributes, ability names.
The roster is the one the game itself uses for custom battle. Skills, buildings and technologies of these races are not here.

  python3 -B tools/build_enemies.py --dump ../WH3-Dump --patch 9.0.6 --stats tools/stats_check.json --out data
"""
import argparse, collections, glob, json, os, re
import build_data as bd
from build_data import num, table

OWN_FILES = {"wh_main_sc_dwf_dwarfs": "units_dwarfs.md", "wh2_main_sc_hef_high_elves": "units_high_elves.md"}
CODES = {"tmb": "wh2_dlc09_sc_tmb_tomb_kings", "cst": "wh2_dlc11_sc_cst_vampire_coast", "def": "wh2_main_sc_def_dark_elves", "hef": "wh2_main_sc_hef_high_elves", "lzd": "wh2_main_sc_lzd_lizardmen",
         "skv": "wh2_main_sc_skv_skaven", "chd": "wh3_dlc23_sc_chd_chaos_dwarfs", "nag": "wh3_dlc29_sc_nag_undead_legions", "cth": "wh3_main_sc_cth_cathay", "dae": "wh3_main_sc_dae_daemons",
         "kho": "wh3_main_sc_kho_khorne", "ksl": "wh3_main_sc_ksl_kislev", "nur": "wh3_main_sc_nur_nurgle", "ogr": "wh3_main_sc_ogr_ogre_kingdoms", "sla": "wh3_main_sc_sla_slaanesh",
         "tze": "wh3_main_sc_tze_tzeentch", "bst": "wh_dlc03_sc_bst_beastmen", "wef": "wh_dlc05_sc_wef_wood_elves", "nor": "wh_dlc08_sc_nor_norsca", "brt": "wh_main_sc_brt_bretonnia",
         "chs": "wh_main_sc_chs_chaos", "dwf": "wh_main_sc_dwf_dwarfs", "emp": "wh_main_sc_emp_empire", "grn": "wh_main_sc_grn_greenskins", "vmp": "wh_main_sc_vmp_vampire_counts"}
ORDER = {"melee_infantry": 0, "missile_infantry": 1, "melee_cavalry": 2, "missile_cavalry": 3, "chariot": 4, "war_beast": 5, "monstrous_infantry": 6, "monstrous_cavalry": 6, "monster": 7, "warmachine": 8}
SHIP = re.compile(r"spirit_of_grungni|dragonship|black_ark|blackark|horde|colony|special_settlement")        # buildings that do not stand in an ordinary settlement
RES = (("damage_mod_physical", "physical"), ("damage_mod_missile", "missile"), ("damage_mod_magic", "spell"), ("damage_mod_flame", "fire"), ("damage_mod_all", "ward"))


class Enemies:
    def __init__(self, dump, meta, stats):
        self.g = g = bd.Game(dump, "dwarfs")
        self.U = U = bd.Units(g)
        self.meta, T = meta, g.T
        self.same = None
        if stats:
            import stats_check
            U.all = list(U.main)
            self.stats = stats_check.compare(U, stats)
            self.same = self.stats["units"]
        self.sub = {f["key"]: f["subculture"] for f in T("factions")}
        self.culture = {s["subculture"]: s["culture"] for s in T("cultures_subcultures")}
        self.roster = collections.defaultdict(set)
        for r in T("units_custom_battle_permissions"):
            s = self.sub.get(r["faction"], "")
            if s in CODES.values() and r["unit"] in U.main:
                self.roster[s].add(r["unit"])
        self.mounts = {}                                    # mounted version -> (version on foot, name of the mount)
        F = bd.Files.__new__(bd.Files)
        F.g = g
        for r in T("units_custom_battle_mounts"):
            if r["mounted_unit"] != r["base_unit"] and r["mounted_unit"] in U.main:
                b, m = r["base_unit"], r["mounted_unit"]
                n = re.sub(r" (tmb|vmp|\d)$", "", F.mount_name(m, r["icon_name"]).lower())
                if "placeholder" in r["icon_name"] or n == "boneripper":        # no picture of its own: the key names the mount
                    n = m[len(b) + 1:].replace("_", " ") if m.startswith(b) else n
                self.mounts[m] = (b, n)
        for m, (b, _) in self.mounts.items():
            for us in self.roster.values():
                if b in us:
                    us.add(m)
        self.name = {s: g.get("cultures_subcultures", "cultures_subcultures_name_" + s) for s in self.roster}
        home = {}
        for u in sorted(set().union(*self.roster.values())):
            c = re.search(r"_(" + "|".join(CODES) + r")_", u)
            has = [s for s in self.roster if u in self.roster[s]]
            home[u] = CODES[c[1]] if c and CODES[c[1]] in has else min(has, key=lambda s: (len(self.roster[s]), s))
        self.home = home
        abil = collections.defaultdict(list)
        for r in T("land_units_to_unit_abilites_junctions"):
            abil[r["land_unit"]].append((r["ability"], r["culture"]))
        self.abil = abil
        self.burn = num(-next(float(r["value"]) for r in T("special_ability_phase_stat_effects") if r["phase"] == "wh_main_unit_passive_regeneration" and r["stat"] == "stat_weakness_flame"))

    def prepare_tiers(self):
        """Buildings that give a unit, and the chains that belong to a landmark."""
        g, T = self.g, self.g.T
        F = bd.Files.__new__(bd.Files)
        F.g, F.regs = g, {r["region"].replace(bd.CAMPAIGN + "_region_", ""): r["region"] for r in T("region_to_province_junctions") if bd.CAMPAIGN in r["region"]}
        mine, g.chains = g.chains, sorted({b["chain"] for b in T("building_levels")})
        self.landmark = {c for c, ns in F.places().items() if ns}
        g.chains = mine
        self.gives = collections.defaultdict(list)
        for r in T("building_units_allowed"):
            if r["building"] in g.levels:
                self.gives[r["unit"]].append((r["building"], r["faction"]))
        sets = collections.defaultdict(set)
        for c in T("building_chain_availability_sets"):
            sets[c["id"]].add(c["building_chain"])
        self.open_to = collections.defaultdict(set)         # culture -> chains that every faction of it can build
        for a in T("building_chain_availabilities"):
            if a["campaign"] in ("", bd.CAMPAIGN) and a["culture"] and not a["faction"]:
                self.open_to[a["culture"]] |= sets[a["set_id"]]
        self.variant = collections.defaultdict(list)
        for r in T("building_culture_variants"):
            self.variant[r["building"]].append(r)

    def tier(self, u, s):
        """(lowest settlement tier of an ordinary building that gives the unit, the factions if only they have it). None = no such building."""
        if not hasattr(self, "gives"):
            self.prepare_tiers()
        cul, plain, own = self.culture[s], [], collections.defaultdict(set)
        for b, f in self.gives.get(u, []):
            c = self.g.levels[b]["chain"]
            if c not in self.open_to[cul] or c in self.landmark or SHIP.search(c):
                continue
            vs = [r for r in self.variant[b] if r["culture"] in ("", cul)]
            some = {f} if f else {r["faction"] for r in vs if r["disables"] != "true"} if vs and all(r["faction"] for r in vs) else set()
            n = bd.level(self.g.levels[b])
            if some - {""}:
                own[n] |= {self.g.faction(x) for x in some if x}
            else:
                plain.append(n)
        return (min(plain), "") if plain else (min(own), ", ".join(sorted(own[min(own)]))) if own else None

    def tier_lines(self, s, us):
        by = collections.defaultdict(set)
        for u in us:
            t = self.tier(u, s)
            by[t[0] if t else 9].add(self.U.name(u) + (f" (only {t[1]})" if t and t[1] else ""))
        return ["- " + ("any settlement" if t == 0 else "no ordinary building: landmark, ship, mechanic, script or battle only" if t == 9 else f"tier {t}") + ": " + ", ".join(sorted(by[t])) for t in sorted(by)]

    def slug(self, s):
        return "enemies_" + re.sub(r"^the_|^grand_", "", re.sub(r"[^a-z]+", "_", self.name[s].lower()).strip("_"))

    def mark(self, u):
        return "" if not self.same or self.same.get(u) == "same" else " [CHECK]" if self.same.get(u) == "differs" else " [T]"

    def shots(self, u):
        out = []
        for shot, rng, dmg, boom, per10, reload, ammo, notes in self.U.missile_rows(u):
            t = f"{rng} m, {dmg}" + (f", explosion {boom.split(', radius')[0]}" if boom != "-" else "") + f", {per10} per 10 s"
            notes = ", ".join(n for n in notes.split(", ") if n not in ("-",) and "projectiles per volley" not in n and "minimum range" not in n)
            out.append((shot + ": " if shot not in ("standard", "") and out else "") + t + (f", {notes}" if notes else ""))
        return "; ".join(dict.fromkeys(out)) or "-"

    def traits(self, u):
        return ", ".join(self.U.attributes(u) + [a for a in self.U.abilities(u, False) if a != "Wounds"]) or "-"

    def summary(self, us):
        """Who resists or fears what, one line per kind."""
        out = []
        for col, t in RES:
            by = collections.defaultdict(set)
            for u in us:
                v = float(self.U.land[self.U.main[u]["land_unit"]][col] or 0)
                if v:
                    by[v].add(self.label(u))
            if not by:
                out.append(f"- {t}: none")
                continue
            many = lambda ns: ", ".join(sorted(ns)) if len(ns) <= 40 else f"{len(ns)} entries, see the tables"
            out.append(f"- {t}: " + "; ".join(f"{num(v)}% {many(by[v])}" for v in sorted(by, reverse=True)))
        reg = sorted({self.label(u) for u in us if "Regeneration" in self.U.abilities(u, False)})
        return out + ["- Regeneration: " + (", ".join(reg) or "none")] + ([f"  The ability also makes its owner {self.burn}% weaker to fire, on top of the values above."] if reg else [])

    def label(self, u):
        if u in self.mounts:
            return f"{self.U.name(self.mounts[u][0])} on {self.mounts[u][1]}"
        return self.U.name(u)

    def race(self, s):
        U, g = self.U, self.g
        g.r = {**g.r, "culture": self.culture[s]}
        U.abil = {k: [a for a, c in v if c in ("", "*", self.culture[s])] for k, v in self.abil.items()}
        mine = [u for u in self.roster[s] if self.home[u] == s]
        kind = lambda u: "ror" if U.main[u]["is_renown"] == "true" else "lord" if U.main[u]["caste"] in ("lord", "hero") else "unit"
        us = {k: [u for u in mine if kind(u) == k] for k in ("unit", "ror", "lord")}
        srt = lambda x: sorted(x, key=lambda u: (ORDER.get(U.main[u]["caste"], 9), float(U.main[u]["recruitment_cost"] or 0), U.name(u), u))
        stat = ["Models", "Health", "Armour", "Block", "Leadership", "Speed", "Melee attack", "Melee defence", "Charge", "Weapon damage", "Bonus vs", "Resistance"]

        def rows(list_):
            seen, out = set(), []
            for u in srt(list_):
                r = [U.name(u) + self.mark(u), U.main[u]["caste"].replace("_", " ")] + U.stat_row(u) + [self.shots(u), self.traits(u)]
                if tuple(r) not in seen:
                    seen.add(tuple(r))
                    out.append(r)
            return out
        blocks = [["## Resistances at a glance", "", "Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.", ""] + self.summary(mine) + [""],
                  ["## Settlement tier a unit needs", "", "The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.", ""]
                  + self.tier_lines(s, us["unit"]) + [""]]
        parts = collections.OrderedDict((("Units", us["unit"]), ("Regiments of Renown", us["ror"])))
        for h, list_ in parts.items():
            rs = rows(list_)
            for i in range(0, len(rs), 14):
                blocks.append(([f"## {h}", ""] if not i else [""]) + table(["Unit", "Type"] + stat + ["Shots", "Attributes and abilities"], rs[i:i + 14]) + [""])
        fam = collections.OrderedDict()
        for u in sorted(us["lord"], key=lambda u: (U.main[self.mounts.get(u, (u,))[0]]["caste"] != "lord", U.name(self.mounts.get(u, (u,))[0]), u in self.mounts, u)):
            b, m = self.mounts.get(u, (u, "-"))
            row = tuple([m, U.main[b]["caste"]] + U.stat_row(u)[1:] + [self.shots(u), self.traits(u)])
            fam.setdefault(row, []).append(self.U.name(b).replace(" (Custom VO)", ""))      # the same lord with another voice
        rs = []
        for row, ns in fam.items():                         # wizards of several lores with the same numbers share one row
            stem = collections.OrderedDict()
            for n in dict.fromkeys(ns):
                q = re.fullmatch(r"(.+?) \(([^()]+)\)", n)
                stem.setdefault(q[1] if q else n, []).append(q[2] if q else "")
            for n, ls in [(n, part) for n, ls in stem.items() for part in ([x for x in ls if not x], [x for x in ls if x]) if part]:
                rs.append([n + (f" ({('; ' if any(', ' in x for x in ls) else ', ').join(x for x in ls if x)})" if any(ls) else ""), row[0], *row[1:]])
        for i in range(0, len(rs), 14):
            blocks.append((["## Lords and heroes", "", "Without skills and items. Mount: - is the version without a mount to choose.", ""] if not i else [""])
                          + table(["Name", "Mount", "Type"] + stat[1:] + ["Shots", "Attributes and abilities"], rs[i:i + 14]) + [""])
        other = collections.defaultdict(set)
        for u in self.roster[s]:
            if self.home[u] != s:
                other[self.home[u]].add(U.name(u))
        if other:
            b = ["## Units shared with other races", "", "Their numbers are in the file of the other race.", ""]
            for h in sorted(other, key=lambda h: self.name[h]):
                b.append(f"- `{OWN_FILES.get(h, self.slug(h) + '.md')}`: " + ", ".join(sorted(other[h])))
            blocks.append(b + [""])
        second = (f"Compared on {self.stats['read']} with twwstats.com ({self.stats['version']}): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site."
                  if self.same else "`[T]` for the whole file: only the game tables.")
        notes = ["Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.",
                 second, "Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.",
                 "Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate."]
        return bd.cut(self.slug(s), f"{self.name[s]} as an opponent", self.meta, notes, blocks)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dump", required=True)
    ap.add_argument("--patch", required=True)
    ap.add_argument("--stats", help="JSON written by stats_check.js")
    ap.add_argument("--out", default="data")
    a = ap.parse_args()
    E = Enemies(a.dump, bd.meta_of(a), json.load(open(a.stats)) if a.stats else None)
    for p in glob.glob(f"{a.out}/enemies_*.md"):
        os.remove(p)
    total, out = 0, {s: E.race(s) for s in sorted(E.roster, key=lambda s: E.name[s]) if s not in OWN_FILES}
    parts = {E.slug(s) + ".md": " and ".join(f"`{n}`" for n in fs) for s, fs in out.items()}          # a split file is named by its parts
    for s, fs in out.items():
        size = 0
        for n, ls in fs.items():
            ls = [re.sub(r"^- `(enemies_[a-z_]+\.md)`", lambda m: "- " + parts[m[1]], x) for x in ls]
            t = re.sub("[\u2013\u2014]", "-", "\n".join(ls).rstrip()).replace("\u2019", "'").replace("tools/build_data.py", "tools/build_enemies.py") + "\n"
            open(f"{a.out}/{n}", "w", encoding="utf-8").write(t)
            size += len(t.encode())
        total += size
        print(f"{E.name[s]:22} {len(E.roster[s]):4} in the roster  {size / 1024:6.1f} KB")
    print(f"together {total / 1024:.0f} KB")
    import write_readme
    write_readme.write(a.out, a.patch)


if __name__ == "__main__":
    main()
