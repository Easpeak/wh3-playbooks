#!/usr/bin/env python3
"""Writes one text file with which Gemini can add newer parts to a finished brief. --part five: control groups, abilities and Runes, what if,
army swaps, holding armies. --part places: front line of each army, missing places, steps against one enemy. --part gaps: what the page of a finished brief still lacks, places against one enemy, the step Contact, and the questions in ASK of the lord file. --part late: what changes against late enemies, and friends who become enemies (two files: the task, and the numbers of the enemies). --part builds: builds of the main lord and of the generic lords, with armies by stage, level paths, gear, traits and swaps. It holds the task, the tables to fill in, and the facts from data/ and the brief that they need.
The answer is saved unchanged as strategy/<lord>_additions.md. Then check_brief.py and build_page.py read it with the brief.

  python3 -B tools/make_additions.py --lord malakai --out ../upload --part builds
"""
import argparse, contextlib, io, os, re, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--lord", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--part", choices=("five", "builds", "late", "places", "gaps"), default="five")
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



def builds():
    """The task and the skill trees, with every line written out and the effect of each skill."""
    who = bp.L.LEVELS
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
        now = ("In your brief now, " + str(sum(int(x[1][0]) for x in job["s"])) + " points: " + ", ".join(f"{x[0]} {x[1]}" for x in job["s"])) if job else "In your brief now: 49 points and the variants below." if name == bp.M["lord"] else "Not in your brief yet."
        trees.append(f"### {name}\n\n{now}\n\n" + "".join(f"Pick only one of: {', '.join(l)}\n\n" for l in locks) + tab(["Line", "Needs", "Skill", "Points", "From rank", "Effect"], rs))
    lists = []
    for u in sorted(used, key=lambda x: int(x[1:])):
        for f, t in cb.MINE.items():
            m = re.search(rf"^\| {u} \|[^\n]*", t, re.M)
            if m:
                lists.append([c.strip() for c in m[0].strip("|").split("|")][:3])
                break
    now = "\n\n".join(f"### {next(x[1] for x in bp.ARMIES if x[0] == a['id'])}\n\nUnits: " + ", ".join(f"{u['c']} {u['n']}" for u in a["u"]) for a in D["armies"])
    gear_now = [r for r in bp.table(6, "Character")]
    items = "\n\n".join(re.sub(r"^(Game|Built|Source): [^\n]*\n", "", t, flags=re.M).replace("\n## ", "\n#### ").replace("# ", "### ", 1).strip() for f, t in sorted(bp.DATA.items()) if re.fullmatch(rf"items_({bp.M['race']}(_\d)?|common)", f))
    pool = [[n, *bp.PRICE[n][:2]] for f, t in bp.DATA.items() if re.fullmatch(rf"units_{bp.M['race']}(_special)?(_\d)?", f) for n in bp.PRICE if re.search(rf"^\| {re.escape(n)} \|", t, re.M) and n != "The Spirit of Grungni"]
    pool = [[*p, re.sub(r"<[^>]+>|which\?", "", bp.html.unescape(bp.PRICE[p[0]][2])) or ("Malakai's Adventures" if "Adventures" in p[0] else "-")] for p in {p[0]: p for p in pool}.values()]
    runs = lambda rs: ", ".join(f"{r[0]} {r[1]} {r[3]}" for r in rs)      # straight from the brief, with the letters behind skills that share a name
    mine = "\n\n".join(f"{'Main build' if not i else above.split(', replaces')[0].rstrip(':')}. Rank, skill and points: {runs(rs)}" for i, (above, _, rs) in enumerate(bp.main))
    prizes = [r for r in cb.rows(cb.MINE["traits_defeated_lords"]) if len(r) == 4 and r[0] != "Beaten lord" and set(r[0]) != {"-"}]
    text = f"""BUILDS FOR {bp.M['lord'].upper()} AND FOR THE GENERIC LORDS

The user found a gap in his guide. You decide the content, because it is strategy. Your brief stays as it is: do not send it again.

What is missing:
- {bp.M['brand']} has one main build and three variants that differ only in the last points. They share the same armies, the same gear and the same traits. He has no army for the mid game.
- The armies of the Runelord have no early and no mid stage.
- Your hero lists in section 6 spend 23 to 38 of 49 points and name no ranks. Skills and gear are the same in every army.
- The generic Lord and the Daemon Slayer have no build at all.

If you have already answered the older file {A.lord}_8_lords_and_heroes.txt, keep what is still right and bring it into the tables below.

What the user wants:
{chr(10).join('- ' + w for w in bp.L.LEVEL_WISH)}

Read this file up to its END line. If you cannot see that line, say so and stop.

===== THE TASK =====

{part('6. **Builds**', '7. **Late enemies**')}

For enemies use the data files you already have in this chat. If they are not here, ask the user for the full upload before you write swaps.

Send the answer in {len(bp.L.LEVEL_PARTS)} parts, so that nothing is cut off. Wait for the user between them. Every part has only its tables, with the header row, and the sentences below them:

{chr(10).join(f'- Answer {i}: {x}' for i, x in enumerate(bp.L.LEVEL_PARTS, 1))}

===== THE TABLES TO FILL IN =====

{part('| Build | Lord | Label |', 'The gear of the main lord and the banners:')}

{part('| Enemy race | Army | Out | In | Why |', '## 5. Formation and battle')}

===== YOUR ARMIES NOW =====

{now}

===== YOUR SKILL BUILD OF {bp.M['lord'].upper()} NOW =====

{mine}

===== YOUR SWAPS NOW =====

{tab(['Enemy race', 'Army', 'Out', 'In'], [[r['name'], r['army'], r['out'], r['in']] for r in cb.extra['Enemy race']])}

===== YOUR GEAR NOW, THE SAME IN EVERY ARMY =====

{tab(['Character', 'Slot', 'Item or rune', 'Cost', 'Why'], gear_now)}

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

===== FACTS: ITEMS AND RUNES =====

{items}

===== FACTS: TRAITS FOR BEATEN LORDS =====

{tab(['Beaten lord', 'Faction and settlements on turn 1', 'Trait', 'Effects'], prizes)}

===== FACTS: UNITS FOR A NEW ARMY, PRICE, UPKEEP AND FIRST BUILDING =====

{tab(['Unit', 'Recruitment', 'Upkeep', 'First building that gives it'], pool)}

===== END OF BUILDS =====
"""
    assert not re.search("[\u2013\u2014]", text), "a long dash in the text"
    os.makedirs(A.out, exist_ok=True)
    out = f"{A.out}/{A.lord}_8_builds.txt"
    open(out, "w", encoding="utf-8").write(text)
    print(f"{os.path.basename(out)}: {len(text.encode()) / 1024:.0f} KB, {len(trees)} skill trees, {len(lists)} unit lists")


def army_table(a):
    rs = []
    for u in a["u"]:
        n = u["n"]
        sk = cb.SKIRMISH.get(cb.base_unit(n))
        rs.append([n, u["c"], ", ".join(f"{r} m{' ' + s if s else ''}" for s, r in u["shots"]) or "-", f"{u['arc']:g}" if u["r"] and u["arc"] else "-", "yes" if sk else "no", *u["g"][:2]])
    return tab(["Unit", "Count", "Range", "Firing arc", "Skirmish mode", "Recruitment", "Upkeep"], rs)


def unit_pool():
    other = [n for f, t in bp.DATA.items() if re.fullmatch(rf"units_{bp.M['race']}(_special)?(_\d)?", f) for n in bp.PRICE if re.search(rf"^\| {re.escape(n)} \|", t, re.M)]
    return [[n, *bp.PRICE[n][:2], max([r for s, r, _ in ((bp.NUM.get(n) or {}).get("shots") or bp.NUM.get(n.replace(" (Malakai's Adventures)", ""), {"shots": []})["shots"]) if not s.startswith("with ")] or [0]) or "-", "yes" if cb.SKIRMISH.get(n) else "no", re.sub(r"<[^>]+>|which\?", "", bp.PRICE[n][2]) or ("Malakai's Adventures" if "Adventures" in n else "see units_" + bp.M["race"] + "_special")] for n in dict.fromkeys(other) if n != "The Spirit of Grungni"]                   # that one is only summoned


def write(name, text, what):
    assert not re.search("[\u2013\u2014]", text), "a long dash in the text"
    kb = len(text.encode()) / 1024
    assert kb <= 240, f"{name} has {kb:.0f} KB, the Gemini app cuts long files"
    os.makedirs(A.out, exist_ok=True)
    open(f"{A.out}/{name}", "w", encoding="utf-8").write(text)
    print(f"{name}: {kb:.0f} KB, {what}")


def late():
    """What changes against late enemies, and friends who become enemies. The numbers of the enemies are a file of their own."""
    W, race = bp.L.LATE, bp.M["race"]
    data = lambda *stems: [(f, t) for s in stems for f, t in sorted(cb.D.items()) if re.fullmatch(re.escape(s) + r"(_\d)?", f)]
    body = lambda fs: "\n\n".join(f"===== FILE: data/{f}.md =====\n\n{t.strip()}" for f, t in fs)
    builds_ = {}                                            # late army -> its builds
    for b in D["builds"]:
        if "late" in b["st"]:
            builds_.setdefault(b["st"]["late"]["a"], []).append(b)
    armies = [a for a in D["armies"] if a["id"] in builds_]
    name = {x[0]: cb.short_army(x[1]) for x in bp.ARMIES}
    say_name = lambda a: re.sub(r" \(.*", "", name[a["id"]])
    clean = lambda t: bp.html.unescape(re.sub(r"<[^>]+>|which\?", "", t))
    blocks = [f"### {say_name(a)}\n\nLord: {builds_[a['id']][0]['lord']}. Build: {', '.join(clean(b['n']) for b in builds_[a['id']])}. Made for: {'; '.join(clean(b['f']) for b in builds_[a['id']])}\n\n" + army_table(a) for a in armies]
    mine = {name[a["id"]] for a in armies}
    old = [[r[k] for k in ("name", "army", "out", "in", "why")] for r in cb.extra["Enemy race"] if cb.short_army(r["army"]) in mine]
    who = []                                                # factions with a legendary lord, by distance
    spots = {}
    for f, t in sorted(cb.D.items()):
        if f.startswith(f"map_{A.lord}_"):
            for r in cb.rows(t):
                if len(r) == 10 and r[0] != "Settlement":
                    spots[re.sub(r" \(capital\)", "", r[0])] = r
    far = lambda r: 0 if r[2] == "start" else int(re.match(r"\d+", r[2])[0])
    for f, t in data("rivals"):
        for b in re.split(r"\n## ", t)[1:]:
            title = b.split("\n")[0]
            for r in cb.rows(b):
                if len(r) == 6 and r[0] != "Lord" and title in {*W["enemies"], *W["friends"]} and r[1] != D["meta"].get("faction"):
                    near = min((spots[s] for s in r[2].split(", ") if s in spots), key=far, default=None)
                    who.append([title, r[0], r[1], f"{near[0].replace(' (capital)', '')}, {near[2]}" if near else "further than the map file, or no settlement", *r[2:]])
    who.sort(key=lambda r: (r[0], int(re.search(r", (\d+) ", r[3])[1]) if re.search(r", (\d+) ", r[3]) else 9999))
    small = re.search(r"## Factions without a legendary lord, by race\n(.*)", "\n".join(t for _, t in data("rivals")), re.S)[1]
    small = "\n".join(l for l in small.split("\n") if any(l.startswith(f"- {r}:") for r in W["friends"]))
    near = sorted(spots.values(), key=far)[:45]
    own_text = "\n".join(open(p, encoding="utf-8").read() for p in (f"{ROOT}/strategy/{A.lord}.md", f"{ROOT}/strategy/{A.lord}_additions.md") if os.path.exists(p))
    count_on = list(dict.fromkeys(l.strip() for l in own_text.split("\n") if re.search(W["words"], l) and not re.search(r"^\| (Tab \d|\d+ \|)|\b\d of \d\b", l) and len(l) < 1500))
    ways = clean("\n".join("- " + bp.plain(f"{u}: {at}. {job}. {why}") for u, at, job, why in bp.FORM))
    drills = clean("\n".join("- " + f"{x['h']}: {x['p']} Why: {x['why']}" for x in D["drills"]))
    parts = ["tables Late enemy (all five races, and a faction only where it fights in another way) and Friend turned enemy"]
    for lord in dict.fromkeys(b["lord"] for a in armies for b in builds_[a["id"]]):
        parts.append((lord, [say_name(a) for a in armies if builds_[a["id"]][0]["lord"] == lord]))
    first, rest = parts[0], parts[1:]
    big, tail = [p for p in rest if len(p[1]) > 1], [p for p in rest if len(p[1]) == 1]
    lines = [first] + [f"tables Answer to, Enemy race and Places against for {', '.join(n)}" for _, n in big]
    if tail:
        lines.append(f"the same three tables for {', '.join(n[0] for _, n in tail)}")
    lines[-1] += f". Then {' and '.join(W['next_door'])} as enemies, only for {' and '.join(W['guards'])}"
    text = f"""LATE ENEMIES, AND FRIENDS WHO BECOME ENEMIES: {bp.M['lord'].upper()} AND THE GENERIC LORDS

The user asks you two new things. You decide the content, because it is strategy. Your brief and your builds stay as they are: do not send them again.

1. What would you change, if anything, in the formation or in the army when a late army fights against late Skaven, The Empire, Dark Elves, High Elves or Wood Elves? In general, and for one faction where it fights in another way.
2. What happens if factions that are friends by lore become enemies? It can happen because the campaign goes that way, or out of greed.

Upload this file together with {A.lord}_11_late_enemies_data.txt, which has the numbers of the enemies. Read both up to their END line. If you cannot see one of the two END lines, say so and stop.

===== THE TASK =====

{part('7. **Late enemies**', '9. **Places**')}

For the page:
- The user chooses build, stage and enemy on the Battle page. Your verdict stands there, a swap changes the army, and new places change the battle map.
- "No change" is a real answer. Do not invent a change to fill a row. Then the column What changes says what to keep in mind with the army as it is.
- A swap takes 1 or 2 units out and the same number in. Units you can swap in stand in the last table of this file.
- The armies are built around Thanes. Lowering corruption is not their job.
- For Kislev and Dwarfs give rows only for the two armies named below. If their late units need no other answer, "no change" is enough.

Send the answer in {len(lines)} parts, so that nothing is cut off. Wait for the user between them. Every part has only its tables, with the header row, and short sentences below them where something needs a word:

{chr(10).join(f'- Answer {i}: {x}.' for i, x in enumerate(lines, 1))}

===== THE TABLES TO FILL IN =====

{part('Late enemies:', '## 6. Heroes, items and runes')}

{part('| Enemy race | Army | Out | In | Why |', '## 5. Formation and battle')}

{part('Friends who become enemies, 5 to 8 cases:', '## 8. Empire')}

===== YOUR LATE ARMIES =====

Range in metres, firing arc in degrees, prices in gold before any discount.

{(chr(10) * 2).join(blocks)}

===== YOUR SWAPS FOR THESE ARMIES NOW =====

They stay unless you send a new row for the same enemy and army. A verdict has to fit them: where a swap for this enemy stands here, the verdict is `units` or `both`, or you say that the swap goes.

{tab(['Enemy race', 'Army', 'Out', 'In', 'Why'], old)}

===== YOUR FORMATION NOW =====

{ways}

===== YOUR ANSWERS INSIDE A BATTLE NOW =====

{drills}

===== ROWS OF YOUR BRIEF THAT COUNT ON A FRIEND =====

If one of these friends turns, the row no longer holds.

{chr(10).join(count_on)}

===== FACTS: WHERE THE FACTIONS START =====

Distance = straight line on the campaign map from {D['home']}, not turns.

{tab(['Race', 'Lord', 'Faction', 'Nearest settlement', 'Settlements on turn 1', 'At war with on turn 1', 'Treaties on turn 1', 'Lord effect'], who)}

Factions of these races without a legendary lord:

{small.strip()}

===== FACTS: THE 45 SETTLEMENTS AROUND {D['home'].upper()} =====

{tab(['Settlement', 'Distance and direction', 'Climate', 'Walls', 'Owner on turn 1', 'Neighbours'], [[r[0], r[2], r[4], r[5], r[8], r[9]] for r in near])}

===== FACTS: FRIENDSHIP AND TREACHERY =====

{body(data('diplomacy'))}

===== FACTS: YOUR UNITS AND CHARACTERS =====

{body(data(f'units_{race}', f'formation_{race}', f'characters_{race}'))}

===== FACTS: ALL UNITS YOU CAN SWAP IN =====

{tab(['Unit', 'Recruitment', 'Upkeep', 'Range', 'Skirmish mode', 'First building that gives it'], unit_pool())}

===== END OF LATE ENEMIES =====
"""
    write(f"{A.lord}_10_late_enemies.txt", text, f"{len(armies)} late armies, {len(who)} factions, {len(count_on)} rows that count on a friend, {len(lines)} answers")
    stems = []
    for r in W["enemies"] + W["next_door"]:
        own = {"Dwarfs": "dwarfs", "High Elves": "high_elves"}.get(r)
        stems += [f"units_{own}", f"units_{own}_special", f"characters_{own}"] if own and own != race else [] if own else [next(re.sub(r"_\d$", "", f) for f, t in cb.D.items() if f.startswith("enemies_") and re.search(rf"^# {re.escape(r)} as an opponent", t, re.M))]
    fs = data(*stems)
    text = f"""NUMBERS OF THE LATE ENEMIES: {', '.join(W['enemies'] + [r for r in W['next_door'] if r != 'Dwarfs' or race != 'dwarfs'])}

The task stands in {A.lord}_10_late_enemies.txt. This file has only facts. Each part starts with a line FILE.
Settlement tier: the list near the top of each enemies_ file. For the High Elves it stands in units_high_elves, column First building. The numbers of the Dwarfs stand in the other file.

{body(fs)}

===== END OF LATE ENEMIES DATA =====
"""
    write(f"{A.lord}_11_late_enemies_data.txt", text, f"{len(fs)} files")


def places():
    """The front line of each army, the places nobody has written, and the step Contact where it no longer fits."""
    clean = lambda t: bp.html.unescape(re.sub(r"<[^>]+>|which\?", "", t))
    army = {a["id"]: a for a in D["armies"]}
    name = {x[0]: re.sub(r" \(.*", "", cb.short_army(x[1])) for x in bp.ARMIES}
    text_ = lambda i: clean(D["texts"][i])
    G_ = bp.GAPS
    sizes = lambda a: tab(["Unit", "Count", "Job", "Width and depth of one unit", "Range", "Speed", "Armour"], [[u["n"], u["c"], clean(u["job"]), f"{u['w']:g} x {u['d']:g} m" if u["w"] else "one model", f"{u['r']} m" if u["r"] else "-", re.sub(r"<[^>]+>", "", u["sp"]), u["ar"]] for u in a["u"]])
    lines = [[name[i], us, shape] for i, us, shape in G_["line"]]
    missing = [[name[i], f"{c} {n}", job, z] for i, n, c, job, z in G_["place"]]
    steps = []
    for i, foe, h in G_["step"]:
        if h != "Contact":
            continue
        s = next(s for s in army[i]["swaps"] if s["r"] == foe)
        st = next(({**(army[i]["steps"][k] if k >= 0 else {}), **d} for k, d in s["steps"] if d.get("h", army[i]["steps"][k]["h"] if k >= 0 else "") == "Contact"), None)
        if not st:                                          # an army without words of its own for this step: asked once, against Anyone
            assert i in G_["contact"], (i, foe)
            continue
        us = [{**u, "at": s["at"].get(str(k), u["at"]) if isinstance(next(iter(s["at"]), 0), str) else s["at"].get(k, u["at"])} for k, u in enumerate(army[i]["u"])] + s["add"]
        new = "; ".join(f"{', '.join(f'{len(at)} ' + us[k]['n'] for k, at in s['rows'][r][0])}: {s['rows'][r][1]}. {text_(s['rows'][r][2])}" for r in st["n"])
        steps.append([foe, name[i], clean(st["p"]) or "nothing", new])
    steps += [["Anyone", name[i], "nothing", "no words for this army yet"] for i in G_["contact"]]
    blocks = [f"### {name[a['id']]}\n\n{clean(a['p'])}\n\n{sizes(a)}" for a in D["armies"]]
    ways = "\n".join("- " + bp.plain(f"{u}: {at}. {job}. {why}") for u, at, job, why in bp.FORM)
    text = f"""PLACES: {bp.M['lord'].upper()} AND THE GENERIC LORDS

The user found that the formation on the page did not match your tactics against some enemies, and he is right. You wrote one formation table for your first five armies. {len(bp.NEWARMY)} armies and the advice against late enemies came later. The page now builds the table of places, the battle map and the steps of the battle from the same rows. Your words for one enemy win over the general table.

Three gaps are left. You decide them, because it is strategy. Everything else you wrote stays as it is: do not send it again.

1. The shape of the front line of each army. A Chevron may be wrong for Slayers.
2. The place of {len(missing)} kinds of units that no table of yours names.
3. The step Contact in {len(steps)} battles, where the units now stand in other places.

Read this file up to its END line. If you cannot see that line, say so and stop.

===== THE TASK =====

{part('9. **Places**', 'The assessment of threats in sections 1, 7 and 8')}

Rules for this answer:
- Use the exact names of units and armies from the tables below.
- "As it is" is a real answer: if the shape or the place the page shows now is right, write it down with your reason. Do not invent a change.
- The shapes and the words in the column To are fixed, because the battle map draws them.
- A place has to fit your advice against the late enemies, your jobs for the units and their ranges.
- Short sentences. No long dashes.

Send the answer in 2 parts, so that nothing is cut off, and wait for the user between them. Only tables with their header row:

- Answer 1: tables Front line of ({len(lines)} rows) and Place of ({len(missing)} rows).
- Answer 2: table Step against ({len(steps)} rows).

===== THE TABLES TO FILL IN =====

{part('| Front line of | Shape | How | Why |', 'Control groups, one row per group')}

===== GAP 1: FRONT LINES =====

{tab(['Army', 'Infantry in the front line', 'What the page draws now'], lines)}

===== GAP 2: PLACES NOBODY HAS WRITTEN =====

{tab(['Army', 'Units', 'Your job for them', 'Where the page puts them now, our own guess'], missing)}

===== GAP 3: THE STEP CONTACT =====

What is left of the old step, and your new places, which the page shows beside it. Write one step that says both.

{tab(['Enemy', 'Army', 'What the step still says', 'Your new places'], steps)}

===== YOUR GENERAL FORMATION TABLE =====

{ways}

===== YOUR ARMIES =====

{(chr(10) * 2).join(blocks)}

===== END OF PLACES =====
"""
    write(f"{A.lord}_12_places.txt", text, f"{len(lines)} front lines, {len(missing)} places, {len(steps)} steps")


def gaps():
    """What a finished page still shows as our own guess or as Not written yet. One file, one answer."""
    clean = lambda t: bp.html.unescape(re.sub(r"<[^>]+>|which\?", "", t or ""))
    name = {x[0]: re.sub(r" \(.*", "", cb.short_army(x[1])) for x in bp.ARMIES}
    text_ = lambda i: clean(D["texts"][i])
    L = bp.L
    place_, step_, used = [], [], []
    for a in D["armies"]:
        base = next((clean(s["p"]) for s in a["steps"] if s["h"] == "Contact"), "")
        lone = []                                           # battles without moves whose step is gone: one row for Anyone answers them all
        for s in a["swaps"]:
            us = a["u"] + s["add"]
            for u, z, h, w, src, job in s["rows"]:
                if src == "ours":
                    ps = [p for k, at in u for x in at for p in [(s["add"][int(k) - len(a["u"])]["at"] if int(k) >= len(a["u"]) else {str(q): v for q, v in s["at"].items()}.get(str(k), us[int(k)]["at"]))[x]]]
                    front = min(p[1] for x in us if x["k"] == "line" for p in x["at"])
                    place_.append([s["r"], name[a["id"]], ", ".join(f"{len(at)} {us[int(k)]['n']}" for k, at in u), f"{z}: " + " and ".join(dict.fromkeys(f"{p[1] - front:.0f} m behind the first infantry, " + (f"{abs(p[0]):.0f} m from the middle" if abs(p[0]) > 2 else "in the middle") for p in ps)), clean(s.get("w")) or clean(s.get("c"))])
            st = next(({**(a["steps"][k] if k >= 0 else {}), **d} for k, d in s["steps"] if d.get("h", a["steps"][k]["h"] if k >= 0 else "") == "Contact"), None)
            says = clean(st["p"]) if st else ""
            if says and not (a["id"] in getattr(L, "ASK_STEPS", {}) and says != base):
                continue
            moves = "; ".join(f"{', '.join(f'{c} {bp.html.unescape(n)}' for n, c in m['u'])}: {m['to']}. {clean(m['h'])}" for m in s.get("m", []))
            if moves:
                step_.append([s["r"], name[a["id"]], says or "nothing", moves])
            else:
                lone.append(s["r"])
        if lone:
            step_.append(["Anyone", name[a["id"]], "nothing for " + ", ".join(lone), "no new places. The step of the brief names units of other enemies: " + base])
        if any(name[a["id"]] in x[1:2] for x in place_ + step_):
            used.append(a)
    why_ = "\n".join(f"- {name[k]}: {v}" for k, v in getattr(L, "ASK_STEPS", {}).items())
    ask = getattr(L, "ASK", [])
    base_ = lambda a: [[", ".join(f"{len(at)} {a['u'][int(k)]['n']}" for k, at in u), z, text_(h), ", ".join(f"{a['u'][int(k)]['r']} m" if a["u"][int(k)]["r"] else "-" for k, _ in u)] for u, z, h, *_ in (e if isinstance(e, list) else [list(e["u"].items()), e["z"], bp.keep_text(e["h"])] for e in a["rows"])]
    armies_ = [f"### {name[a['id']]}\n\n{clean(a['p'])}\n\n" + tab(["Units", "To", "How", "Range"], base_(a)) for a in used]
    text = f"""GAPS: {bp.M['lord'].upper()} AND THE GENERIC LORDS

Your brief is checked and on the page. This file asks for the little that is still missing. You decide it, because it is strategy. Everything else stays as it is: do not send it again.

1. {len(place_)} places of units against one enemy. Today the page shows a place that we chose, or that your words no longer explain.
2. {len(step_)} times the step Contact. Your general step names units that stand somewhere else in that battle, so the page leaves the sentence out.
3. {len(ask)} question{'s' if len(ask) != 1 else ''} about gear.

Read this file up to its END line. If you cannot see that line, say so and stop.
It needs no other file. If you want to look up a unit or an enemy, use the data files you already have in this chat.

===== THE TASK =====

- Send one answer with only the tables below, with their header row, and nothing else.
- Use the exact names of units, armies and enemies from the tables below.
- The words in the column To are fixed, because the battle map draws them: front, centre, second row, rear, left flank, right flank, both flanks, air, reserve, hidden.
- "As it is" is a real answer: if the place in the column "Now" is right, write it down with your reason. Do not invent a change.
- How has distances in metres where they matter: how far behind or beside which unit.
- What to do has one or two short sentences: who holds, who strikes and who fires when the lines meet. It must fit the places of that battle. Name nobody at a place he has left.
- Short sentences. No long dashes. Finish with the line END OF GAPS.

===== THE TABLES TO FILL IN =====

| Places against | Army | Units | To | How | Why |
|---|---|---|---|---|---|
| ... | ... | ... | ... | ... | ... |

| Step against | Army | Step | What to do | Why |
|---|---|---|---|---|
| ... | ... | Contact | ... | ... |

{(chr(10) * 2).join(x[2] for x in ask)}

===== GAP 1: PLACES AGAINST ONE ENEMY, {len(place_)} ROWS =====

{tab(['Enemy', 'Army', 'Units', 'Now', 'Your words about this battle'], place_)}

===== GAP 2: THE STEP CONTACT, {len(step_)} ROWS =====

{why_}

{tab(['Enemy', 'Army', 'What the step still says', 'Your places in this battle'], step_)}

===== GAP 3: QUESTIONS =====

{(chr(10) * 2).join(x[0] + chr(10) + chr(10) + x[1] + (chr(10) * 2 + tab(["Item", "Type", "Price", "What it does", "Copies"], [c[:5] for f, t in bp.DATA.items() if re.match(rf"items_{bp.M['race']}", f) for c in cb.rows(t) if len(c) == 5 and re.search(x[3], " | ".join(c))]) if len(x) > 3 else "") for x in ask)}

===== YOUR ARMIES, AS THEY STAND WITHOUT A CHOSEN ENEMY =====

{(chr(10) * 2).join(armies_)}

===== END OF GAPS =====
"""
    write(f"{A.lord}_13_gaps.txt", text, f"{len(place_)} places, {len(step_)} steps, {len(ask)} questions, {len(used)} armies")


if A.part == "gaps":
    gaps()
    sys.exit()
if A.part == "places":
    places()
    sys.exit()
if A.part == "builds":
    builds()
    sys.exit()
if A.part == "late":
    late()
    sys.exit()
armies = [f"### {next(x[1] for x in bp.ARMIES if x[0] == a['id'])}\n\n" + army_table(a) for a in D["armies"]]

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
pool = unit_pool()
old = f"{ROOT}/strategy/{A.lord}_map.md"
open_map = re.search(r"## Open for Gemini\n\n(.*?)(?=\n## |\Z)", open(old, encoding="utf-8").read() if os.path.exists(old) else "", re.S)
open_map = open_map[1].strip() if open_map else ""

text = f"""ADDITIONS TO THE BRIEF OF {bp.M['lord'].upper()}

The user wants five more parts on his page. You decide the content, because it is strategy. Your brief stays as it is: do not send it again.

Your answer: only the five tables below with their headings, all rows filled in, and after them the answers to the map questions. Plain text, no other changes.

Read this file up to its END line. If you cannot see that line, say so and stop.
For enemies, buildings and garrisons use the data files you already have in this chat. If they are not here, ask the user for the full upload.

===== THE FIVE PARTS =====

{part('## The nine newer parts', '6. **Builds**')}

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
