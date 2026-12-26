#!/usr/bin/env python3
"""Writes one text file with which Gemini can add newer parts to a finished brief. --part five: control groups, abilities and Runes, what if,
army swaps, holding armies. --part levels: the way of every hero and second lord to rank 50. It holds the task, the tables to fill in, and the facts from data/ and the brief that they need.
The answer is saved unchanged as strategy/<lord>_additions.md. Then check_brief.py and build_page.py read it with the brief.

  python3 -B tools/make_additions.py --lord malakai --out ../upload --part levels
"""
import argparse, contextlib, io, os, re, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--lord", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--part", choices=("five", "levels"), default="five")
A = ap.parse_args()
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.argv = ["build_page.py", "--lord", A.lord]
with contextlib.redirect_stdout(io.StringIO()):
    import build_page as bp                                 # reads the brief and the data the same way as the page
cb, D, B = bp.cb, bp.D, bp.B
G = open(f"{ROOT}/GEMINI.md", encoding="utf-8").read()
part = lambda a, b: G[G.index(a):G.index(b)].strip()
row = lambda c: "| " + " | ".join(str(x) for x in c) + " |"
tab = lambda head, rows: "\n".join([row(head), "|" + "---|" * len(head)] + [row(r) for r in rows])



def levels():
    """The task and the skill trees, with every line written out and the effect of each skill."""
    who = [x for g in bp.L.LEVELS for x in g]
    trees, used = [], set()
    for name in dict.fromkeys(cb.TREE(x) for x in who):
        S, _, locks = cb.tree(name)
        home = next(f for f, t in cb.MINE.items() if f.startswith("skills_") and re.search(rf"^### {re.escape(name)}$", t, re.M))
        text = {}
        for f in [home] + [f for f in cb.MINE if f.startswith("skills_") and f != home]:
            for r in cb.rows(cb.MINE[f]):
                if len(r) == 4 and re.fullmatch(r"\d", r[1]):
                    text.setdefault(r[0], r[3])
        rs = []
        for n, s in S.items():
            used |= set(re.findall(r"U\d+", text[n]))
            rk = "/".join(str(x) for x in s["rank"]) if len(set(s["rank"])) > 1 else str(s["rank"][0])
            rs.append([s["line"], s["needs"], n, "free" if s["auto"] else s["max"], "auto " + rk if s["auto"] else rk, text[n]])
        job = next((h for h in D["heroes"] if h["n"].split(" (")[0] == name.split(" (")[0]), None)
        now = ("In your brief now, " + str(sum(int(x[1][0]) for x in job["s"])) + " points: " + ", ".join(f"{x[0]} {x[1]}" for x in job["s"])) if job else "Not in your brief yet."
        trees.append(f"### {name}\n\n{now}\n\n" + "".join(f"Pick only one of: {', '.join(l)}\n\n" for l in locks) + tab(["Line", "Needs", "Skill", "Points", "From rank", "Effect"], rs))
    lists = []
    for u in sorted(used, key=lambda x: int(x[1:])):
        for f, t in cb.MINE.items():
            m = re.search(rf"^\| {u} \|[^\n]*", t, re.M)
            if m:
                lists.append([c.strip() for c in m[0].strip("|").split("|")][:3])
                break
    text = f"""LEVEL PATHS FOR {bp.M['lord'].upper()}

The user found a gap in his guide: it does not say how to level heroes and generic lords. Your lists in section 6 spend 23 to 38 of 49 points and name no ranks. You decide the skills, because it is strategy. Your brief stays as it is: do not send it again.

{bp.L.LEVEL_WISH}

Read this file up to its END line. If you cannot see that line, say so and stop.

===== THE TASK =====

{part('6. **Level paths**', '## Turn numbers')}

Send the answer in two parts, so that nothing is cut off. Wait for the user between them:

- Answer 1: {', '.join(bp.L.LEVELS[0])}
- Answer 2: {', '.join(bp.L.LEVELS[1])}

===== THE TABLE TO FILL IN =====

One table for all characters of the answer:

{G[G.index('| Level path |'):].split(chr(10) + chr(10))[0]}

===== RULES OF THE SKILL TREES =====

- 49 points from rank 2 to rank 50, one per rank. A hero who is recruited at a higher rank spends his points at once, in the same order.
- "From rank" is the first rank for the skill. 8/12/16 means: point 1 from rank 8, point 2 from rank 12, point 3 from rank 16.
- "Needs" follows the game: "4 points in the group above" means 4 points in the rows directly above with one and the same entry under Needs.
- "free" skills come by themselves. Do not list them.
- Letters such as [a] separate skills with the same name. Keep them.
- Effects with slashes are the total at 1, 2 and 3 points.

===== FACTS: SKILL TREES =====

{(chr(10) * 2).join(trees)}

===== FACTS: UNIT LISTS =====

{tab(['List', 'Rank', 'Units'], lists)}

===== END OF LEVEL PATHS =====
"""
    assert not re.search("[\u2013\u2014]", text), "a long dash in the text"
    os.makedirs(A.out, exist_ok=True)
    out = f"{A.out}/{A.lord}_8_level_paths.txt"
    open(out, "w", encoding="utf-8").write(text)
    print(f"{os.path.basename(out)}: {len(text.encode()) / 1024:.0f} KB, {len(who)} paths, {len(trees)} trees, {len(lists)} unit lists")


if A.part == "levels":
    levels()
    sys.exit()
armies = []
for a in D["armies"]:
    start = next(x[1] for x in bp.L.ARMIES if x[0] == a["id"])
    rs = []
    for u in a["u"]:
        n = u["n"]
        sk = cb.SKIRMISH.get(cb.base_unit(n))
        rs.append([n, u["c"], ", ".join(f"{r} m{' ' + s if s else ''}" for s, r in u["shots"]) or "-", f"{u['arc']:g}" if u["r"] and u["arc"] else "-", "yes" if sk else "no", *u["g"][:2]])
    armies.append(f"### {start}\n\n" + tab(["Unit", "Count", "Range", "Firing arc", "Skirmish mode", "Recruitment", "Upkeep"], rs))

owners = {}                                                 # ability -> who has it, as far as the unit tables say
for f, t in bp.DATA.items():
    if re.match(rf"units_{bp.M['race']}", f):
        for m in re.finditer(r"^\| Unit \| Attributes \| Abilities \|\n\|[-|]+\n((?:\|[^\n]*\n?)+)", t, re.M):
            for n, _, ab in cb.rows(m[1]):
                for x in ab.split(", "):
                    owners.setdefault(x, []).append(n)
used = {cb.base_unit(u["n"]) for a in D["armies"] for u in a["u"]}
abil = []
for n, (k, use, does) in sorted(cb.ABILITY.items()):
    own = [x for x in owners.get(n, []) if x in used]
    if re.search(rf"(?<![\w']){re.escape(n)}(?![\w'])", B) or own:
        abil.append([n, k, use, re.sub(r"\s*game notes:.*", "", does) or "see " + bp.M["race"] + " ability file", ", ".join(own) or "see the skills and items of your brief"])
other = [n for f, t in bp.DATA.items() if re.fullmatch(rf"units_{bp.M['race']}(_special)?(_\d)?", f) for n in bp.PRICE if re.search(rf"^\| {re.escape(n)} \|", t, re.M)]
pool = [[n, *bp.PRICE[n][:2], max([r for s, r, _ in ((bp.NUM.get(n) or {}).get("shots") or bp.NUM.get(n.replace(" (Malakai's Adventures)", ""), {"shots": []})["shots"]) if not s.startswith("with ")] or [0]) or "-", "yes" if cb.SKIRMISH.get(n) else "no", re.sub(r"<[^>]+>|which\?", "", bp.PRICE[n][2]) or ("Malakai's Adventures" if "Adventures" in n else "see units_" + bp.M["race"] + "_special")] for n in dict.fromkeys(other) if n != "The Spirit of Grungni"]                   # that one is only summoned
old = f"{ROOT}/strategy/{A.lord}_map.md"
open_map = re.search(r"## Open for Gemini\n\n(.*?)(?=\n## |\Z)", open(old, encoding="utf-8").read(), re.S)[1].strip() if os.path.exists(old) else ""

text = f"""ADDITIONS TO THE BRIEF OF {bp.M['lord'].upper()}

The user wants five more parts on his page. You decide the content, because it is strategy. Your brief stays as it is: do not send it again.

Your answer: only the five tables below with their headings, all rows filled in, and after them the answers to the map questions. Plain text, no other changes.

Read this file up to its END line. If you cannot see that line, say so and stop.
For enemies, buildings and garrisons use the data files you already have in this chat. If they are not here, ask the user for the full upload.

===== THE FIVE PARTS =====

{part('## The six newer parts', '6. **Level paths**')}

===== THE TABLES TO FILL IN =====

{part('Control groups, one row', '## 6. Heroes, items and runes')}

{part('Swaps for one enemy, 1 or 2 units each way', '## 5. Formation and battle')}

{part('Holding armies, before and after the conquest that changes the map:', '## 8. Empire')}

===== QUESTIONS ABOUT THE MAP =====

If you have answered these already in this chat, skip them. Give each answer as a row: Settlement | Tier | Reason.

{open_map or 'None.'}

===== FACTS: YOUR ARMIES =====

Range in metres, firing arc in degrees, prices in gold before any discount.

""" + "\n\n".join(armies) + f"""

===== FACTS: ABILITIES AND RUNES THAT YOUR BRIEF NAMES =====

{tab(['Ability', 'Type', 'Use', 'What it does', 'Units that have it'], abil)}

===== FACTS: ALL UNITS YOU CAN SWAP IN OR USE IN A HOLDING ARMY =====

{tab(['Unit', 'Recruitment', 'Upkeep', 'Range', 'Skirmish mode', 'First building that gives it'], pool)}

===== END OF ADDITIONS =====
"""
os.makedirs(A.out, exist_ok=True)
out = f"{A.out}/{A.lord}_7_additions.txt"
open(out, "w", encoding="utf-8").write(text)
assert not re.search("[\u2013\u2014]", text), "a long dash in the text"
print(f"{os.path.basename(out)}: {len(text.encode()) / 1024:.0f} KB, {len(armies)} armies, {len(abil)} abilities, {len(pool)} units")
