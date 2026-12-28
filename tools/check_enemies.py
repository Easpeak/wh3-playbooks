#!/usr/bin/env python3
"""Reads the enemies_ files back and compares every row with the raw tables. Own small reader, no code of the generator.

  python3 -B tools/check_enemies.py --dump ../WH3-Dump --data data
"""
import argparse, collections, csv, glob, os, re, sys

ap = argparse.ArgumentParser()
for a in ("dump", "data"):
    ap.add_argument("--" + a, required=True)
A = ap.parse_args()
bad = []


def T(t, path="db/{}_tables/data__.tsv"):
    with open(f"{A.dump}/" + path.format(t), encoding="utf-8") as fh:
        rd = csv.reader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)
        head = next(rd)
        return [dict(zip(head, r)) for r in rd if r and not r[0].startswith("#")]


def test(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + (f"  {detail}" if detail else ""))
    if not ok:
        bad.append(name)


num = lambda v: "%g" % round(float(v or 0), 2)
main, land = {r["unit"]: r for r in T("main_units")}, {r["key"]: r for r in T("land_units")}
arm = {r["key"]: r["armour_value"] for r in T("unit_armour_types")}
blade = {r["key"]: r for r in T("melee_weapons")}
sub = {r["key"]: r["subculture"] for r in T("factions")}
loc = {r["key"].replace("land_units_onscreen_name_", ""): r["text"] for t in ("agent_subtypes", "land_units") for r in T(t, "text/db/{}__.loc.tsv")}
RES = (("damage_mod_physical", "physical"), ("damage_mod_missile", "missile"), ("damage_mod_magic", "spell"), ("damage_mod_flame", "fire"), ("damage_mod_all", "ward"))


def name(k):
    t = loc.get(k, "").replace(" (Custom VO)", "")
    m = re.fullmatch(r"\{\{tr:(?:land_units_onscreen_name_)?(.+)\}\}", t)
    return name(m[1]) if m else re.sub(r" ?[\u2013\u2014] | - ", ", ", t).replace("\u2019", "'").replace("\u2018", "'")      # the files write a comma for a long dash


def fact(u):
    l = land[main[u]["land_unit"]]
    w = blade.get(l["primary_melee_weapon"], {})
    return (num(arm.get(l["armour"])), num(l["morale"]), num(l["melee_attack"]), num(l["melee_defence"]), num(l["charge_bonus"]), num(w.get("damage")), num(w.get("ap_damage")),
            ", ".join(f"{num(l[c])}% {t}" for c, t in RES if float(l[c] or 0)) or "-")


foot = collections.defaultdict(set)
for r in T("units_custom_battle_mounts"):
    if r["mounted_unit"] in main:
        foot[r["mounted_unit"]].add(r["base_unit"])
roster = collections.defaultdict(set)
for r in T("units_custom_battle_permissions"):
    if r["unit"] in main and sub.get(r["faction"]):
        roster[sub[r["faction"]]].add(r["unit"])
for us in roster.values():
    us |= {m for m, bs in foot.items() if bs & us}
own = {"wh_main_sc_dwf_dwarfs", "wh2_main_sc_hef_high_elves"}
want = collections.defaultdict(set)                     # (name, numbers) -> units of the raw tables
for s, us in roster.items():
    for u in us:
        for b in foot.get(u) or {u}:
            want[(name(main[b]["land_unit"]), fact(u))].add(u)

files = {os.path.basename(p): open(p, encoding="utf-8").read() for p in sorted(glob.glob(f"{A.data}/enemies_*.md"))}
got, wrong, n_rows, listed, unmarked = set(), [], 0, collections.defaultdict(set), True
for f, t in files.items():
    race = re.search(r"^# (.+?) as an opponent", t, re.M)[1]
    listed[race] |= {x.strip() for l in re.findall(r"^- `[^:]+\.md`: (.+)$", t, re.M) for x in re.split(r", (?![^(]*\))", l)}
    for l in t.split("\n"):
        c = [x.strip() for x in l.strip().strip("|").split(" | ")] if l.startswith("| ") else []
        if len(c) != 16 or c[0] in ("Unit", "Name"):
            continue
        n_rows += 1
        d = re.match(r"([\d.]+) \+ ([\d.]+)", c[11])
        nums = c[4:5] + c[6:7] + c[8:11]
        key = (*nums, d[1], d[2], c[13])
        unmarked &= not re.search(r"\[(T|CHECK)\]", c[0])
        n = re.sub(r" \[(T|CHECK)\]$", "", c[0])
        q = re.fullmatch(r"(.+?) \((.+)\)", n)
        each = [f"{q[1]} ({y})" for y in q[2].split("; " if "; " in q[2] else ", ")] if q else []      # one row for several lores
        ns = [n] if (n, key) in want else each
        if not ns or any((x, key) not in want for x in ns):
            wrong.append((n, key))
        got |= {(x, key) for x in ns}
        listed[race] |= set(ns)
test("every row has the numbers of the raw tables", not wrong, f"{n_rows} rows {wrong[:3] or ''}")
others = {u for s, us in roster.items() if s not in own for u in us}
ours = {u for s in own for u in roster[s]}
lost = [k for k, us in want.items() if us & others and not us & ours and k not in got]
test("every unit, lord and hero of every roster is there with its numbers", not lost, f"{len(others)} units {lost[:3] or ''}")
title = {r["key"].replace("cultures_subcultures_name_", ""): r["text"] for r in T("cultures_subcultures", "text/db/{}__.loc.tsv")}
gone = [(title[s], name(main[u]["land_unit"])) for s, us in roster.items() if s not in own and "_pro_" not in s for u in us if u not in foot and name(main[u]["land_unit"]) not in listed[title[s]]]
test("every race lists its whole roster", not gone, f"{len(listed)} races {gone[:4] or ''}")
fire = {name(main[u]["land_unit"]) for u in roster["wh3_main_sc_kho_khorne"] if float(land[main[u]["land_unit"]]["damage_mod_flame"] or 0)}
test("glance line and table agree, example: fire resistance of Khorne", not fire and "- fire: none" in files["enemies_khorne.md"])
test("the second source has every unit", unmarked)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))      # the rule for the settlement tier, tried on the two races whose buildings are written out one by one
import build_enemies
E, off, seen = build_enemies.Enemies(A.dump, {"patch": "", "date": "", "commit": ""}, None), [], 0
for race, s in (("dwarfs", "wh_main_sc_dwf_dwarfs"), ("high_elves", "wh2_main_sc_hef_high_elves")):
    known = {m[1]: m[2].split("; ") for m in re.finditer(r"^\| ([^|]+?) \| [a-z ]+ \| [\d-]+ \| [\d-]+ \| ([^|]+?) \|$", open(f"{A.data}/units_{race}.md", encoding="utf-8").read(), re.M)}
    for u in E.roster[s]:
        if E.U.name(u) in known and E.home[u] == s and main[u]["caste"] not in ("lord", "hero") and main[u]["is_renown"] != "true":
            ways = known[E.U.name(u)]
            t = [0] * ("any settlement building" in ways) or [int(m[1]) for w in ways for m in [re.search(r"\(settlement tier (\d)\)$", w)] if m]
            mine = E.tier(u, s)
            seen += 1
            if t and (not mine or mine[1] or mine[0] != min(t)) or not t and mine and not mine[1]:
                off.append((E.U.name(u), ways, mine))
test("settlement tier: the rule gives the buildings of units_dwarfs and units_high_elves", not off, f"{seen} units {off[:4] or ''}")
none = [f for f, t in files.items() if "## Resistances at a glance" in t and "## Settlement tier a unit needs" not in t]
test("every race has its settlement tiers", not none, str(none or ""))
text = {n: "".join(open(p, encoding="utf-8").read() for p in sorted(glob.glob(f"{A.data}/{n}*.md"))) for n in ("rivals", "diplomacy")}
cells = lambda t: [[x.strip() for x in l.strip().strip("|").split(" | ")] for l in t.split("\n") if l.startswith("| ")]
people = {(r["faction"], r["agent_subtype_record"]) for r in T("frontend_faction_leaders")} & {(f["faction"], r["agent_subtype_record"]) for f in T("start_pos_factions") if f["campaign"] == "wh3_main_combi" for r in T("frontend_faction_leaders")}
rows = [c for c in cells(text["rivals"]) if len(c) == 6 and c[0] != "Lord"]
test("every playable lord of Immortal Empires stands in rivals", len(rows) == len(people) and all(c[5] != "-" for c in rows), f"{len(rows)} lords, {len(people)} in the tables")
rel = {(r["source"], r["target"]): r for r in T("campaign_cultural_relations") if not r["campaign"]}
key_of = {r["text"]: r["key"].replace("cultures_subcultures_name_", "") for r in T("cultures_subcultures", "text/db/{}__.loc.tsv")}
wrong_ = []
for who, s in (("Dwarfs", "wh_main_sc_dwf_dwarfs"), ("High Elves", "wh2_main_sc_hef_high_elves")):
    block = text["diplomacy"].split(f"## Base relations of the {who}")[1].split("\n## ")[0]
    for c in cells(block):
        if c[0] != "Race" and [float(c[1]), float(c[2])] != [float(rel[key_of[c[0]], s]["attitude_base"]), float(rel[s, key_of[c[0]]]["attitude_base"])]:
            wrong_.append(c)
deed = {}
for r in T("cai_personality_diplomatic_event_values"):
    deed.setdefault(r["event_id"], {})[r["component_id"]] = (float(r["value"]), float(r["falloff"]))
pairs = collections.Counter((v["wh3_default"], v["wh3_holds_grudges"]) for v in deed.values() if "wh3_default" in v)
for c in cells(text["diplomacy"]):
    if len(c) == 6 and c[0] != "Deed" and ((float(c[1]), float(c[2])), (float(c[3]), float(c[4]))) not in pairs:
        wrong_.append(c)
test("diplomacy: relations and deeds have the values of the raw tables", not wrong_ and len(cells(text["diplomacy"])) > 80, str(wrong_[:3] or ""))
files.update({n: t for n, t in text.items()})
junk = [(f, m) for f, t in files.items() for m in re.findall(r"\{\{|\[\[|_onscreen_|placeholder|\bwh\d?_\w+|\\\\|[\u2013\u2014\u2019]", t)]
test("no leftover codes or long dashes", not junk, str(junk[:5]) if junk else "")
big = {f: len(t.encode()) for f, t in files.items() if f.endswith(".md") and len(t.encode()) > 28 * 1024}
test("size of every file", not big, f"{len(files)} files, largest {max(len(t.encode()) for f, t in files.items() if f.endswith(".md")) / 1024:.1f} KB")
sys.exit(1 if bad else 0)
