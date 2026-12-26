#!/usr/bin/env python3
"""Acceptance test for the generated files. Reads the Markdown back and recounts it against the raw tables.
Uses its own small reader, not the generator, so a bug in the generator can show up here.

  python3 tools/check_files.py --dump ../WH3-Dump --data data --race dwarfs --code dwf
"""
import argparse, collections, csv, glob, os, re, sys

ap = argparse.ArgumentParser()
for a in ("dump", "data", "race", "code"):
    ap.add_argument("--" + a, required=True)
ap.add_argument("--max-kb", type=float, default=28)
A = ap.parse_args()


def tsv(path):
    with open(f"{A.dump}/{path}", encoding="utf-8") as fh:
        rd = csv.reader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)
        head = next(rd)
        return [dict(zip(head, r)) for r in rd if r and not r[0].startswith("#")]


T = lambda t: tsv(f"db/{t}_tables/data__.tsv")
bad = []


def test(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + (f"  {detail}" if detail else ""))
    if not ok:
        bad.append(name)


# raw side: per character the number of visible skills and the sum of their levels
nodes = {n["key"]: n for n in T("character_skill_nodes")}
levels = collections.defaultdict(int)
for e in T("character_skill_level_to_effects_junctions"):
    levels[e["character_skill_key"]] = max(levels[e["character_skill_key"]], int(e["level"]))
auto = {r["character_skill"] for r in T("character_skills_to_level_reached_criterias")}
hidden = {r["key"].replace("character_skills_localised_name_", "") for r in tsv("text/db/character_skills__.loc.tsv") if "[hidden]" in r["text"].lower()}
raw = {}
sets = {s["key"]: s["agent_subtype_key"] for s in T("character_skill_node_sets")}
for i in T("character_skill_node_set_items"):
    sub, n = sets.get(i["set"], ""), nodes.get(i["item"])
    if not n or i["mod_disabled"] == "true" or n["visible_in_ui"] != "true" or n["subculture"] or n["faction_key"] or n["character_skill_key"] in hidden:
        continue
    if f"_{A.code}_" in sub or "_neu_" in sub:
        c = raw.setdefault(i["set"], [0, 0, 0])
        k = n["character_skill_key"]
        c[0] += 1
        c[1] += levels[k] or 1
        c[2] += 0 if k in auto else levels[k] or 1

# file side
names = [f"skills_{A.race}_{p}.md" for p in ("shared", "lords", "heroes", "lookup")] + ["skills_gotrek_felix_ulrika.md"]
on_disk = {f: sorted(glob.glob(f"{A.data}/{f[:-3]}_[0-9].md")) or [f"{A.data}/{f}"] for f in names}         # a big file is split into _1, _2 ...
text = {f: "\n".join(open(p, encoding="utf-8").read() for p in on_disk[f]) for f in names}
ITEM = re.compile(r"(.+?) (\d)(?: \((?:R|auto )[\d/]+\))?(?:, |$)")


def std_lines(t):
    out = {}
    for m in re.finditer(r"^\*\*((?:Red|Blue|Yellow|Other) \d+)\*\*, used by.*?\n\n((?:\|.*\n)+)", t, re.M):
        out[m.group(1)] = [r.split("|")[2].strip() for r in m.group(2).splitlines()[2:]]
    return out


def definitions(t, head):
    out = {}
    for block in re.findall(r"^\| " + head + r" \|.*\n\|[-|]+\n((?:\|.*\n?)+)", t, re.M):
        for r in block.splitlines():
            c = [x.strip() for x in r.strip("|").split("|")]
            out.setdefault(re.sub(r" \[(T|CHECK)\]$", "", c[0]), []).append(int(c[1]))
    return out


race_files = [f"skills_{A.race}_{p}.md" for p in ("shared", "lords", "heroes")]
found = {}
for group in (race_files, ["skills_gotrek_felix_ulrika.md"]):
    std, shared = {}, {}
    for f in group:
        std.update(std_lines(text[f]))
        shared.update(definitions(text[f], "Skill"))
    for f in group:
        for sec in re.split(r"^### ", text[f], flags=re.M)[1:]:
            key = re.search(r"Key: `([^`]+)`", sec)
            if not key:
                continue
            sec = sec.split("\n## ")[0]
            own = definitions(sec, "Own skill")
            cells = [r.split("|")[3].strip() for r in re.findall(r"^\| (?:Red|Yellow|Blue|Other| ).*\|$", sec, re.M) if r.count("|") == 4]
            items = []
            for c in cells:
                m = re.match(r"standard line \*\*(.+?)\*\*", c)
                for part in (std[m.group(1)] if m else [c]):
                    items += [(a, int(b)) for a, b in ITEM.findall(part)]
            said = int(re.search(r"(\d+) points on offer", sec).group(1))
            missing = [a for a, b in items if (own.get(a) or shared.get(a)) != [b]]
            found[key.group(1)] = (len(items), sum(b for _, b in items), said, missing)

test("every character tree of the tables is in the files", set(raw) == set(found), f"{len(found)} trees")
test("number of skills per character", all(raw[k][0] == found[k][0] for k in raw if k in found), f"{sum(v[0] for v in found.values())} skill entries")
test("sum of points per character", all(raw[k][1] == found[k][1] for k in raw if k in found))
test("points on offer without automatic skills", all(raw[k][2] == found[k][2] for k in raw if k in found))
miss = {k: v[3] for k, v in found.items() if v[3]}
test("every skill has exactly one description with the same points", not miss, str(miss)[:300] if miss else "")

lookup = text[f"skills_{A.race}_lookup.md"]
defined = set(re.findall(r"^\| (U\d+) \|", lookup, re.M))
used = set(re.findall(r"\[(U\d+)\]", "".join(text[f] for f in race_files[0:3])))
test("every unit group used is defined", used - {"U6"} <= defined and defined <= used, f"{len(defined)} groups")
for fs, src in ((race_files, lookup), (["skills_gotrek_felix_ulrika.md"], text["skills_gotrek_felix_ulrika.md"])):
    have = {re.sub(r"[^a-z0-9]", "", n.lower()) for r in re.findall(r"^\| ([^|]+?)(?: \[T\])? \| [^|]+ \| (?:passive|lasts|recharge|reach)", src, re.M)
            for n in (re.sub(r' \(in effects: ".*"\)$', "", r), *re.findall(r'\(in effects: "(.*)"\)$', r))}
    want = {n for f in fs for n in re.findall(r'(?:[Aa]bility|Magic|spell|Spell):? "([^"]+)"', text[f])}
    gone = sorted(n for n in want if re.sub(r"[^a-z0-9]", "", n.lower()) not in have)
    test("every ability named has numbers" + (" (shared heroes)" if len(fs) == 1 else ""), not gone, ", ".join(gone))
junk = [(f, m) for f in names for m in re.findall(r"\{\{|\[\[|_onscreen_|_localised_|\[HIDDEN|%\+?n|\\\\|[\u2013\u2014\u2019]", text[f])]
test("no leftover codes or long dashes", not junk, str(junk[:5]) if junk else "")
marks = sum(t.count("[CHECK]") for t in text.values()) - 2
test("no [CHECK] rows, tables and planner agree", marks == 0, f"{marks}")
for p in (p for f in names for p in on_disk[f]):
    kb = os.path.getsize(p) / 1024
    test(f"size of {os.path.basename(p)}", kb <= A.max_kb, f"{kb:.1f} KB")
sys.exit(1 if bad else 0)
