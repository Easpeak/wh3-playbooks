#!/usr/bin/env python3
"""Acceptance test for the files of build_data.py. Reads the Markdown back and compares it with the raw tables.
Uses its own small reader, not the generator, so a bug in the generator can show up here.

  python3 tools/check_data.py --dump ../WH3-Dump --data data --race dwarfs --code dwf
"""
import argparse, collections, csv, glob, os, re, sys

ap = argparse.ArgumentParser()
for a in ("dump", "data", "race", "code"):
    ap.add_argument("--" + a, required=True)
ap.add_argument("--max-kb", type=float, default=28)
A = ap.parse_args()
CAMPAIGN = "wh3_main_combi"
bad = []


def T(t, path="db/{}_tables/data__.tsv"):
    with open(f"{A.dump}/{path.format(t)}", encoding="utf-8") as fh:
        rd = csv.reader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)
        head = next(rd)
        return [dict(zip(head, r)) for r in rd if r and not r[0].startswith("#")]


def test(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + (f"  {detail}" if detail else ""))
    if not ok:
        bad.append(name)


def files(stem):
    return sorted(p for p in glob.glob(f"{A.data}/{stem}*.md") if re.fullmatch(re.escape(stem) + r"(_\d)?\.md", os.path.basename(p)))


def tables(stem, first):
    """All rows of the tables of a file group whose first heading is `first`."""
    rows, keep = [], False
    for p in files(stem):
        for line in open(p, encoding="utf-8"):
            if not line.startswith("|"):
                keep = False
                continue
            c = [x.strip() for x in line.strip().strip("|").split(" | ")]
            if c[0].strip("| ") == first:
                keep = True
            elif keep and not c[0].startswith("---") and not line.startswith("|---"):
                rows.append(c)
    return rows


f = lambda v: float(v or 0)
num = lambda v: "%g" % round(f(v), 2)
bare = lambda n: re.sub(r" \[(T|CHECK)\]$", "", n)
text = {os.path.basename(p): open(p, encoding="utf-8").read() for p in glob.glob(f"{A.data}/*.md")}
mine = {n: t for n, t in text.items() if A.race in n and not n.startswith("skills_")}
shared = {n: t for n, t in text.items() if n.startswith(("items_common", "map_", "traits_", "campaign_"))}

# 0. buildings: every effect of the raw table stands in the row or in the "Every level" line of its block, and nothing stands there without a raw effect
def loc(t, pre):
    return {k[len(pre):]: v for k, v in ((r["key"], r["text"]) for r in T(t, "text/db/{}__.loc.tsv")) if k.startswith(pre)}


eff_text, tr = loc("effects", "effects_description_"), loc("ui_text_replacements", "ui_text_replacements_localised_text_")
cond_text = loc("building_effect_context_expressions", "building_effect_context_expressions_display_text_")
FOREIGN = {"IsChaosCampaign", "IsOwnerNorsca", "FactionIsNagash", "IsBretonnia", "IsRegionTombKing", "IsRegionVampireCoast", "NotDwarf" if A.code == "dwf" else "-",
           "NotDwarfHidden" if A.code == "dwf" else "DwarfHidden"} | {k for k in cond_text if k.startswith(("FavouredCorruption", "IsFactionRogue")) and k != "FavouredCorruptionNone"}


def stem(e):
    """The fixed words of an effect text before its number."""
    t = eff_text.get(e, "")
    for _ in range(3):
        t = re.sub(r"\{\{tr:(\w+)\}\}", lambda m: tr.get(m[1], ""), t)
    t = re.sub(r"\[\[.*?\]\]", "", t).replace("\\\\n", " ").strip()
    return "" if re.match(r"\W*(hidden(?! armies)|ph\]|dummy|placeholder|stance)", t, re.I) or "Used in climates" in t or "%" not in t else re.split(r"%|:", t)[0].strip()


raw = collections.defaultdict(list)
for e in T("building_effects_junction"):
    raw[e["building"]].append(e)
name_of = collections.defaultdict(set)
for k, v in loc("building_culture_variants", "building_culture_variants_name_").items():
    b = next((k[:n] for n in range(len(k), 5, -1) if k[:n] in raw), None)
    if b and f"_{A.code}_" in b:
        name_of[v].add(b)
blocks = [b for n, t in mine.items() if n.startswith("buildings_") for b in re.split(r"\n(?=#+ )", t)]
where = collections.defaultdict(list)
for b in blocks:
    common = "\n".join(l for l in b.split("\n") if not l.startswith("|"))
    for l in b.split("\n"):
        if l.startswith("| "):
            where[re.sub(r" \(.*", "", l[2:].split(" | ")[0])].append(common + l)
miss, seen, wrong = collections.Counter(), 0, []
for v, bs in name_of.items():
    for b in bs:
        need = [(stem(e["effect"]), e) for e in raw[b] if e["context_requirement"] not in FOREIGN and f(e["value"])]
        need = [(s, e) for s, e in need if len(s) > 3]
        if not where.get(v) or not need:
            continue
        best = min(([(s, e["effect"], e["context_requirement"]) for s, e in need if s not in t] for t in where[v]), key=len)
        seen += len(need)
        miss.update(best)
test("buildings: every effect of the raw table is printed", not miss, f"{seen} effects of {len(name_of)} building names" + (f", missing {miss.most_common(12)}" if miss else ""))
foreign_text = [w for w in ("Realms of Chaos", "Sigils within the Black Pyramid", "PH:", "condition Is") if any(w in t for n, t in mine.items() if n.startswith("buildings_"))]
test("buildings: no effects of other races or of the other campaign", not foreign_text, str(foreign_text or ""))

# 1. units: every number of the first table against the raw rows, and no unit twice or missing
main = {u["unit"]: u for u in T("main_units")}
land = {u["key"]: u for u in T("land_units")}
weapon = {w["key"]: w for w in T("melee_weapons")}
armour = {w["key"]: w["armour_value"] for w in T("unit_armour_types")}
want = collections.Counter()
for u, m in main.items():
    if f"_{A.code}_" in u and m["caste"] not in ("lord", "hero"):
        l = land[m["land_unit"]]
        w = weapon.get(l["primary_melee_weapon"], {})
        want[(num(m["num_men"]), num(armour.get(l["armour"])), num(l["morale"]), num(l["melee_attack"]), num(l["melee_defence"]), num(l["charge_bonus"]), num(w.get("damage")), num(w.get("ap_damage")))] += 1
got = collections.Counter()
rows = [r for s in (f"units_{A.race}", f"units_{A.race}_special") for r in tables(s, "Unit") if len(r) == 13]
for r in rows:
    d = re.match(r"([\d.]+) \+ ([\d.]+)", r[10])
    got[(r[1], r[3], r[5], r[7], r[8], r[9], d.group(1), d.group(2))] += 1
test("numbers of every unit row exist in the raw tables", not got - want, f"{len(rows)} units in the files, {sum(want.values())} in the tables" + (f", unknown {list((got - want))[:3]}" if got - want else ""))
price = {(num(m["recruitment_cost"]), num(m["upkeep_cost"])) for u, m in main.items() if f"_{A.code}_" in u}
rec = [r for r in tables(f"units_{A.race}", "Unit") if len(r) == 5]
test("price and upkeep of every recruitable unit", all((r[2], r[3]) in price for r in rec), f"{len(rec)} units")

# 2. buildings: cost and turns of every chain the race may build
sub = {"dwf": "wh_main_sc_dwf_dwarfs", "hef": "wh2_main_sc_hef_high_elves"}[A.code]
race_factions = {r["key"] for r in T("factions") if r["subculture"] == sub}
ids = {r["set_id"] for r in T("building_chain_availabilities") if (r["sub_culture"] == sub and not r["faction"] or r["faction"] in race_factions) and r["campaign"] in ("", CAMPAIGN)}
chains = {r["building_chain"] for r in T("building_chain_availability_sets") if r["id"] in ids}
levels = [b for b in T("building_levels") if b["chain"] in chains]
raw = collections.Counter((num(b["create_cost"]), b["create_time"]) for b in levels)
b_rows = [r for n in ("core", "settlement", "landmarks", "airship", "dragonship", "colonies", "deeps", "foreign") for r in tables(f"buildings_{A.race}_{n}", "Building")]
seen = collections.Counter((r[2], r[3]) for r in b_rows)
test("cost and turns of every building row exist in the raw tables", not seen - raw, f"{len(b_rows)} levels in the files, {len(levels)} in the tables, chains with the same table are printed once, levels without a name are left out")
names = {r["key"]: r["text"] for r in T("building_culture_variants", "text/db/{}__.loc.tsv")}
no_name = [b["level_name"] for b in levels if not any(k.startswith("building_culture_variants_name_" + b["level_name"]) and v for k, v in names.items())]
test("levels that are left out have no name in the game or a twin", len(levels) - len(b_rows) <= len(no_name) + 40, f"{len(levels) - len(b_rows)} not printed, {len(no_name)} without a name")

# 3. technologies
node_set = {"dwf": "dwf_mil", "hef": "hef_mil"}[A.code]
hidden = {t["key"] for t in T("technologies") if t["is_hidden"] == "true"}
nodes = [n for n in T("technology_nodes") if n["technology_node_set"] == node_set and n["campaign_key"] in ("", CAMPAIGN) and n["technology_key"] not in hidden]
t_rows = tables(f"technologies_{A.race}", "Technology")
cost = sum(int(re.match(r"\d+", r[1]).group()) for r in t_rows)
test("every technology is there once and the research points add up", len(t_rows) == len(nodes) and cost == sum(int(n["research_points_required"]) for n in nodes), f"{len(t_rows)} technologies, {cost} points")

# 4. forge
if A.code == "dwf":
    payload = {r["payload"]: r["ancillary"] for r in T("ritual_payload_ancillaries")}
    crafts = [r for r in T("rituals") if r["category"] == "CRAFTING_RITUAL" and "dwf" in r["key"] and r["completion_payload"] in payload]
    gold = {r["resource_cost"]: -int(float(r["amount"])) for r in T("resource_cost_pooled_resource_junctions") if "oathgold" in r["pooled_resource_factor"]}
    raw = sum(gold.get(r["expended_resources"], 0) for r in crafts)
    rows = [r for r in tables(f"items_{A.race}", "Item") if len(r) == 5 and (re.match(r"\d+ Oathgold", r[2]) or r[2] == "-")]
    said = sum(int(m.group(1)) for r in rows for m in [re.match(r"(\d+) Oathgold", r[2])] if m)
    test("forge: number of items and sum of the Oathgold", len(rows) == len(crafts) and said == raw, f"{len(rows)} of {len(crafts)} items, {said} of {raw} Oathgold")
    copies = collections.Counter(r["payload"] for r in T("ritual_payload_ancillaries"))
    want = collections.Counter(f"once, {copies[r['completion_payload']]} cop" + ("y" if copies[r["completion_payload"]] == 1 else "ies") if int(r["cooldown_time"]) > 1000 else "any number" for r in crafts)
    test("forge: how often each item can be made", collections.Counter(r[4] for r in rows) == want, str(dict(want)))

# 5. settlements and start positions
owner = {r["region"]: r["owning_faction"] for r in T("start_pos_regions") if r["campaign"] == CAMPAIGN}
regions = {r["region"] for r in T("region_to_province_junctions") if f"{CAMPAIGN}_region_" in r["region"]} & set(owner)
s_rows = tables("map_settlements", "Province")
test("every settlement of the map is there once", len(s_rows) == len(regions) == len({(r[0], r[1]) for r in s_rows}), f"{len(s_rows)} settlements")
clim = collections.Counter(r["climate_type"] for r in T("campaign_map_settlements") if any(r["settlement_id"].endswith(x) for x in regions))
blank = [r[1] for r in s_rows if r[2] == "not in the tables"]
test("climate of every settlement", sum(clim.values()) + len(blank) >= len(s_rows) - 1 and len(blank) < 5, f"{len(s_rows) - len(blank)} with a climate, not in the tables: {', '.join(blank)}")
fid = {r["ID"]: r["faction"] for r in T("start_pos_factions") if r["campaign"] == CAMPAIGN}
fname = {r["key"].replace("factions_screen_name_", ""): r["text"] for r in T("factions", "text/db/{}__.loc.tsv")}
c1 = collections.Counter(fid.get(owner[r], "") for r in regions)
c2 = collections.Counter(r[3] for r in s_rows)
top = [k for k, _ in c1.most_common(12) if k]
test("settlements per faction", all(c2[fname[k].replace("\u2019", "'")] >= c1[k] for k in top), f"for example {fname[top[0]]}: {c1[top[0]]}")

# missions that a script starts on turn 1, and the bundles of Karak Eight Peaks: every number of the raw tables stands in the file
if A.race == "dwarfs":
    start = open(f"{A.dump}/script/campaign/wh3_campaign_grudges_starting_missions.lua", encoding="utf-8").read().split("wh3_main_chaos")[0]
    title = {r["key"].replace("missions_localised_title_", ""): r["text"] for r in T("missions", "text/db/{}__.loc.tsv")}
    parts = {re.match(r"[^\n]*?: ([^\n]+)", x)[1]: x for x in re.split(r"\n## ", text["factions_dwarfs.md"])[1:] if re.match(r"[^\n]*?: [^\n]+", x)}
    pays, lost, n = collections.defaultdict(list), [], 0
    for r in T("cdir_events_mission_payloads"):
        pays[r["mission_key"]].append(r["value"])
    eff = collections.defaultdict(list)
    for r in T("effect_bundles_to_effects_junctions"):
        eff[r["effect_bundle_key"]].append((r["effect_key"], "%g" % float(r["value"])))
    for fac, keys in re.findall(r"(\w+) = \{\s*((?:\"\w+\",?\s*)+)\}", start):
        part = parts.get(fname[fac], "")
        for k in re.findall(r'"(\w+)"', keys) if part else []:
            n += 1
            row = next((l for l in part.split("\n") if l.startswith("| 1 |") and l.split(" | ")[1] == re.sub(r"\{\{tr:missions_localised_title_(\w+)\}\}", lambda m: title[m[1]], title[k]).replace("\u2019", "'")), "")
            nums = [x for v in pays[k] for x in re.findall(r"AMOUNT\[(\d+)\]", v)] + [v for p in pays[k] for b in re.findall(r"KEY\[(\w+)\]", p) for e, v in eff[b] if "hidden" not in e]
            if not row or any(x not in row for x in nums):
                lost.append(k)
    test("missions of turn 1 with their rewards", n > 4 and not lost, f"{n} missions" + (f", wrong: {lost}" if lost else ""))
    own = parts["Clan Angrund"]
    wrong = [e for b in ("wh_dlc06_rival_hidden_boost", "wh_dlc06_belegar_karak_owned_false") for e, v in eff[b] if v != "1" and not re.search(rf"(?<!\d)[+-]?{re.escape(v.lstrip('-'))}(?!\d)", own)]
    test("Karak Eight Peaks: hidden boost and loss", not wrong, str(wrong) if wrong else "")

# 6. links inside the data
defined = set(re.findall(r"^\| (U\d+) \|", "".join(t for n, t in text.items() if A.race in n and "lookup" in n), re.M))
used = set(re.findall(r"\[(U\d+)\]", "".join(mine.values())))
test("every unit list used is defined", used <= defined, f"{len(used)} lists used, {len(defined)} defined" + (f", missing {sorted(used - defined)[:5]}" if used - defined else ""))
flat = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
have = {flat(re.sub(r' \(in effects: ".*"\)$', "", n)) for t in (t for n, t in text.items() if "lookup" in n and A.race in n) for n in re.findall(r"^\| ([^|]+?)(?: \[T\])? \| [^|]+ \| (?:passive|lasts|recharge|reach|first)", t, re.M)}
have |= {flat(x) for t in text.values() for x in re.findall(r'\(in effects: "(.*?)"\)', t)}
want = {n for t in mine.values() for n in re.findall(r'(?:^|[ |])(?:[Pp]assive ability|[Aa]rmy ability|Ability): "([^"]+)"', t)}
gone = sorted(n for n in want if flat(n) not in have)
test("every ability named has numbers", len(gone) == 0, f"{len(want)} abilities" + (f", without: {', '.join(gone)}" if gone else ""))
links = {(n, x) for n, t in {**mine, **shared, "README.md": text["README.md"]}.items() for x in re.findall(r"`([a-z_0-9]+\.md)`", t)}
dead = sorted(x for x in links if x[1] not in text)
test("every file named in a file exists", not dead, str(dead[:4]) if dead else f"{len(links)} links")

# 7. form
for group in (mine, shared):
    junk = [(n, m) for n, t in group.items() for m in re.findall(r"\{\{|\{%|\[\[|_onscreen_|_localised_|HIDDEN|\[PH|laceholder|\| +\||%\+?n\b|\\\\n|[\u2013\u2014\u2019]", t)]
    test("no leftover codes, empty cells or long dashes" + (" (shared files)" if group is shared else ""), not junk, str(junk[:5]) if junk else f"{len(group)} files")
    big = [(n, round(os.path.getsize(f"{A.data}/{n}") / 1024, 1)) for n in group if os.path.getsize(f"{A.data}/{n}") > A.max_kb * 1024]
    test(f"every file is under {A.max_kb:g} KB" + (" (shared files)" if group is shared else ""), not big, str(big) if big else f"largest {max(os.path.getsize(f'{A.data}/{n}') for n in group) / 1024:.1f} KB")
sys.exit(1 if bad else 0)
