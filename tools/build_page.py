#!/usr/bin/env python3
"""Builds the page of a lord from Gemini's checked brief, the game data and the lord's page file.

  python3 -B tools/build_page.py --lord malakai --icons <folder with Lucide svg files>

- strategy/<lord>.md     every table, choice and reason. The text goes in as it is, only our own marks ([a], [U17], [NO DATA]) and shorthand (MD, BvL) are written out.
- data/                  Adventures, ranges, health, traits, unit lists, skill lines
- strategy/<lord>_additions.md  optional: control groups, abilities, swaps, holding armies, what if. The page shows these parts only when they are there
- tools/page/<lord>.py   theme, short lines for the first page, icons, positions on the battle map
- tools/page/page.css, page.js, fonts/, icons.json: the same for every lord
It runs check_brief.py first and stops when the brief has an error. --icons is only needed when a new icon is used.
"""
import argparse, base64, contextlib, glob, html, importlib.util, io, json, os, re, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--lord", required=True)
ap.add_argument("--icons")
A = ap.parse_args()
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location("lordfile", f"{HERE}/page/{A.lord}.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
M = L.META
BRIEF = f"{ROOT}/strategy/{A.lord}.md"
sys.argv = ["check_brief.py", "--brief", BRIEF, "--race", M["race"], "--lord", M["lord"]]
with contextlib.redirect_stdout(io.StringIO()) as said:
    import check_brief as cb                                # runs every test of the brief
if cb.bad:
    raise SystemExit(said.getvalue() + "\nthe brief has errors, no page built")
B = open(BRIEF, encoding="utf-8").read()                   # the additions come through cb.extra
DATA = {os.path.basename(p)[:-3]: open(p, encoding="utf-8").read() for p in sorted(glob.glob(f"{ROOT}/data/*.md"))}


def need(ok, what):
    if not ok:
        raise SystemExit("missing: " + what)


# ------------------------------------------------------------ the brief
HEADS = {1: "Overview", 2: "Changes from", 3: "Skill build", 4: "Armies", 5: "Formation", 6: "Heroes", 7: "Defence", 8: "Empire", 9: "Story", 10: "Data requests", 11: "Questions"}
SEC, cur = {0: []}, 0
for line in B.split("\n"):
    m = re.match(r"(\d+)\. (.+)$", line)
    if m and int(m[1]) in HEADS and m[2].startswith(HEADS[int(m[1])]):
        cur = int(m[1])
        SEC[cur] = []
        continue
    SEC[cur].append(line)
cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]


SEP = lambda l: l.startswith("|") and re.fullmatch(r"[|\s:-]+", l)


def tables(lines):
    """[(text line above the table, header, rows)]"""
    out, i = [], 0
    while i < len(lines):
        if lines[i].startswith("|") and i + 1 < len(lines) and SEP(lines[i + 1]):
            head, j = cells(lines[i]), i + 2
            while j < len(lines) and lines[j].startswith("|") and not (j + 1 < len(lines) and SEP(lines[j + 1])):
                j += 1                                      # two tables can follow each other without an empty line
            out.append((lines[i - 1] if i else "", head, [cells(l) for l in lines[i + 2:j]]))
            i = j
        else:
            i += 1
    return out


def table(sec, first):
    hit = [t for t in tables(SEC[sec]) if t[1][0].startswith(first)]
    need(hit, f"table {first} in section {sec}")
    return hit[0][2]


def bullets(sec, after=None):
    ls = SEC[sec]
    i = next((k + 1 for k, l in enumerate(ls) if after and l.startswith(after)), 0)
    need(i or not after, f"heading {after}")
    out = []
    for l in ls[i:]:
        if l.startswith(" * "):
            out.append(l[3:].strip())
        elif out:
            break
    return out


def para(sec, after):
    ls = SEC[sec]
    i = next((k + 1 for k, l in enumerate(ls) if l.startswith(after)), None)
    need(i, f"heading {after}")
    return ls[i]


# ------------------------------------------------------------ text for the page
SHORT = [(r"(\d)-MD\b", r"\1 melee defence"), (r"\bMD\b", "melee defence"), (r"\bMA\b", "melee attack"), (r"\bBvL\b", "bonus vs large"), (r"\bWS\b", "weapon strength"), (r"\bMS\b", "missile strength"),
         (r"\bHP/s\b", "health per second"), (r"\bHP\b", "health"), (r"\b0-WoM\b", "0 Winds of Magic"), (r"\bXP\b", "experience"), (r"\bDPS\b", "damage")]
NODATA = [(r"\[NO DATA\] on ([^)|.;]+)", r"\1: not in the game files"), (r"\bis \[NO DATA\]", "is not in the game files"), (r"\bare \[NO DATA\]", "are not in the game files"), (r" ?\[NO DATA\]", ": not in the game files")]
USED = set()


def plain(t):
    for a, b in NODATA + SHORT:
        t = re.sub(a, b, t)
    t = re.sub(r" \[(?:[a-d])\]", "", t)                     # our own letters for skills with the same name
    return t.replace(" [CHECK]", "").replace("[CHECK]", "a point to check")


def T(t):
    """Text of the brief as safe HTML. [U17] becomes a button that shows the exact unit list."""
    t = html.escape(plain(t), quote=False)

    def group(m):
        USED.add(m[1])
        return f'<button class="u" data-u="{m[1]}" aria-label="Which units">which?</button>'
    t = re.sub(r" ?\[(U\d+)\]", group, t)
    need("[" not in t, "a mark without a rule in: " + t[:120])
    return t


clean = lambda t: re.sub(r" \[U\d+\]", "", plain(t))         # for names and for the search
slug = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def short(rows):
    for r in rows:
        need(r[0] in B, "line of the brief behind the short text: " + r[0])
    return rows


D = {"meta": {k: M[k] for k in ("lord", "faction", "storageKey", "maxTurn", "lead")}}
D["meta"].update(patch=re.search(r"^Patch: (.+)$", B, re.M)[1], setting=re.search(r"^Difficulty: (.+)$", B, re.M)[1])

# ------------------------------------------------------------ 1. first page
bul = bullets(1, "Never do this")
need(len(bul) == len(L.NEVER), "a short line for every 'never' of the brief")
D["never"] = [{"h": h, "p": p, "more": T(next(b for b in bul if b.startswith(r)))} for r, h, p in short(L.NEVER)]
D["why"] = [{"h": h, "p": p, "go": go} for _, h, p, go in short(L.WHY)]
D["beats"] = [{"h": h, "p": p} for _, h, p in short(L.BEATS)]
D["turn"] = [{"h": h, "p": p} for _, h, p in short(L.EVERY_TURN)]
D["hard"] = [{"n": n, "p": p} for _, n, p in short(L.HARD)]
rows = bullets(1, "Memory refresh")
need(len(rows) == len(L.REFRESH), "a heading for every line of the memory refresh")
D["refresh"] = [{"h": h, "p": T(b)} for h, b in zip(L.REFRESH, rows)]
D["goal"] = [{"h": h, "p": p} for _, h, p in short(L.WIN)]
D["w"] = L.WORDS
D["byturn"] = L.ARMY_BY_TURN
D["win"] = T(para(1, "How the faction wins"))
D["cycle"] = {"mid": L.CYCLE["mid"], "nodes": [dict(zip(("h", "p", "go", "to"), n)) for n in L.CYCLE["nodes"]]}
rows = table(1, "Track")
need(len(rows) == len(L.BARS), "a short name for every bar of the timeline")
D["bars"] = []
for (track, turns, text), (name, badges) in zip(rows, L.BARS):
    n = [int(x) for x in re.findall(r"\d+", turns)]
    D["bars"].append({"t": track, "a": n[0], "b": n[-1], "s": name, "p": T(text), "w": turns, "g": badges})
D["tracks"] = L.TRACKS
rows = table(1, "Stage")
need(len(rows) == len(L.BADGE_ICONS), "an icon for every badge")
D["badges"] = [{"id": slug(n), "st": s, "n": n, "goal": T(g), "why": T(w), "gain": T(x), "ic": ic} for (s, n, g, w, x), ic in zip(rows, L.BADGE_ICONS)]
D["stages"], D["standing"] = L.STAGES, L.STANDING

# ------------------------------------------------------------ 2. numbers of units and characters
NUM = {}                                                    # name -> {hp, ar, sp, res, shots: [(label, range)]}


def numbers(text, shots_only=False):
    head = None
    name = None
    for l in text.split("\n"):
        h = re.match(r"### (.+?) \((?:lord|hero)\)", l)
        if h:
            name = h[1]
        if not l.startswith("|"):
            continue
        c = cells(l)
        if c[0] in ("Unit", "Mount"):
            head = c
            continue
        if not head or set(c[0]) <= {"-", ":"}:
            continue
        who = re.sub(r" \[(?:T|CHECK)\]", "", c[0]) if head[0] == "Unit" else name
        if head[0] == "Mount" and not c[0].startswith("on foot"):
            continue
        if "Health" in head:
            g = dict(zip(head, c))
            NUM.setdefault(who, {"shots": []}).update(hp=g["Health"], ar=g["Armour"], sp=g["Speed"], res=g["Resistance"])
        elif "Range" in head:
            g = dict(zip(head, c))
            NUM.setdefault(who, {"shots": []})["shots"].append((g.get("Shot") or c[0].replace("on foot", "").strip(", ") or "standard", int(float(g["Range"])), "cannot aim at flying" in g["Notes"]))


for f, t in DATA.items():
    if re.fullmatch(rf"(units|characters)_{M['race']}(_special)?(_\d)?", f) or f.startswith("characters_gotrek"):
        numbers(t)
base = lambda n: n if n in NUM else n.replace(" (Malakai's Adventures)", "")
KIND = {"lord": "lord", "hero": "hero"}
chars = {re.match(r"### (.+?) \(", l)[1]: re.search(r"\((lord|hero)\)", l)[1] for f, t in DATA.items() if f.startswith("characters_") for l in t.split("\n") if re.match(r"### .+ \((lord|hero)\)", l)}
utype = {}
for f, t in DATA.items():
    if re.fullmatch(rf"units_{M['race']}(_\d)?", f):
        for l in t.split("\n"):
            c = cells(l) if l.startswith("|") else []
            if len(c) == 5 and re.fullmatch(r"\d+", c[2]):
                utype[c[0]] = c[1]


def kind(n):
    if n in chars:
        return chars[n]
    t, b = utype.get(base(n), ""), NUM[base(n)]
    if "flying" in b["sp"]:
        return "air"
    return "gun" if t == "warmachine" else "shot" if t == "missile infantry" else "line"


def reach_of(shots):
    """One line per different range. The tables repeat the normal shot in the list of every special shot."""
    out = {}
    for s, r, _ in shots:
        out.setdefault(r, s)
    return [["" if len(out) == 1 or s == "standard" else s, r] for r, s in out.items()]


ROOM = {}                                                   # name -> (models, ranks, width, depth, arc) of data/formation_<race>.md
for l in DATA[f"formation_{M['race']}"].split("\n"):
    c = cells(l) if l.startswith("|") else []
    if len(c) == 6 and " x " in c[3]:
        ROOM[c[0]] = (c[1], c[2], *map(float, c[3].split(" x ")), 0 if c[4] == "-" else float(c[4]))
PRICE = {}                                                  # name -> [cost, upkeep, first building]
for f, t in DATA.items():
    if re.fullmatch(rf"units_{M['race']}(_special)?(_\d)?", f):
        head = []
        for l in t.split("\n"):
            c = cells(l) if l.startswith("|") else []
            head = c if c and c[0] == "Unit" else head
            if len(head) > 2 and "Cost" in head and "Upkeep" in head and c != head and len(c) == len(head) and c[0][0] != "-":
                g = dict(zip(head, c))
                PRICE.setdefault(re.sub(r" \[(?:T|CHECK)\]", "", c[0]), [int(g["Cost"]), int(g["Upkeep"]), T(g.get("First building that gives it", ""))])
    if f.startswith("characters_"):
        for m in re.finditer(r"^### (.+?) \((?:lord|hero)\)\n\nRecruitment (\d+), upkeep (\d+)", t, re.M):
            PRICE.setdefault(m[1], [int(m[2]), int(m[3]), ""])
SKILLTEXT = "\n".join(DATA.values())


def ability(n):
    """Radius or reach of an ability and what it does, from the ability tables."""
    need(n in B, f"ability {n} in the brief")
    m = re.search(rf"^\| {re.escape(n)} \| ([^|]*) \| ([^|]*(?:reach|radius) \d+ m[^|]*) \| ([^|]*) \|", SKILLTEXT, re.M)
    need(m, "ability " + n)
    size = {k: int(v) for k, v in re.findall(r"(reach|radius) (\d+) m", m[2])}
    need(size, "radius of " + n)
    now = "passive" in m[2]
    return {"n": n, "r": size["radius"] if now or "reach" not in size else size["reach"], "k": "radius" if now or "reach" not in size else "reach", "now": now, "p": T(re.sub(r" game notes:.*", "", m[3])), "u": T(m[2])}


D["auras"] = {n: [ability(a) for a in al] for n, al in L.AURAS.items()}


def blocks(n, k):
    """Size of the block on the map. Flyers stand in rows of four, because a line of 12 Gyrocopters would be 84 m wide."""
    b = base(n) if base(n) in ROOM else n
    if b not in ROOM:
        return {"w": 0, "d": 0, "arc": 0, "room": ""}
    models, ranks, w, d, arc = ROOM[b]
    c = int(models.split()[0])
    if k == "air" and c > 1:
        gap = w / c
        return {"w": gap * min(4, c), "d": gap * -(-c // 4), "arc": arc, "room": f"{models}, drawn in rows of 4"}
    return {"w": w if c > 1 else 0 if k in ("lord", "hero") else w, "d": d if c > 1 else 0 if k in ("lord", "hero") else d, "arc": arc,
            "room": "" if c == 1 else f"{models}, line {w:g} m wide" + (f" and {d:g} m deep" if "guns" not in models else "")}


# ------------------------------------------------------------ 3. armies
D["armies"] = []
sec4 = tables(SEC[4])
for aid, start, name, who, foe in L.ARMIES:
    i = next((k for k, l in enumerate(SEC[4]) if l.startswith(start + " (")), None)
    need(i is not None, "army " + start)
    text = SEC[4][i + 1]
    rows = next(t for t in sec4 if t[0] == text)[2]
    units, pos = [], L.MAPS[aid]
    for n, count, job, why in rows:
        need(base(n) in NUM, f"numbers of {n}")
        need(n in pos and len(pos[n]) == int(count), f"{count} map positions for {n} in {aid}")
        b = NUM[base(n)]
        units.append({"n": n, "c": int(count), "job": T(job), "why": T(why), "k": kind(n), "hp": b["hp"], "ar": b["ar"], "sp": b["sp"], "res": b["res"],
                      "r": max([r for s, r, _ in b["shots"] if not s.startswith("with ")] or [0]), "shots": reach_of(b["shots"]), "at": pos[n], **blocks(n, kind(n)), "g": PRICE[n if n in PRICE else base(n)]})
    need(not set(pos) - {u["n"] for u in units}, f"a map position without a unit in {aid}: {set(pos) - {u['n'] for u in units}}")
    D["armies"].append({"id": aid, "n": name, "who": who, "foe": foe, "p": T(text), "u": units, "note": L.MAP_NOTES.get(aid, L.MAP_NOTES[""] if len(pos.get("Cannons", [])) + len(pos.get("Organ Guns", [])) > 3 else "")})
    groups = L.GROUPS_OF.get(aid, L.GROUPS)
    need(all(sum(u["n"] in g for g in groups.values()) == 1 for u in units), "one group for every unit of " + aid)
    index_of = {u["n"]: i for i, u in enumerate(units)}
    pick = lambda ns: [index_of[n] for n in ns if n in index_of]
    D["armies"][-1]["groups"] = {g: pick(ns) for g, ns in groups.items() if pick(ns)}
    if aid in L.STEPS_OF:
        steps = [(h, p, v, us, ab, foe) for ref, h, p, v, us, ab, foe in short(L.STEPS_OF[aid])]
    else:
        steps = [(h, p if L.STEP_NEEDS[3] in index_of else L.STEP_ALT.get(i, p), *st) for i, ((_, h, p), st) in enumerate(zip(L.BEATS, L.STEPS)) if i not in L.STEP_NEEDS or L.STEP_NEEDS[i] in index_of]
    D["armies"][-1]["steps"] = [{"h": h, "p": p, "v": v, "u": pick(us), "a": ab, "f": foe} for h, p, v, us, ab, foe in steps]
    D["armies"][-1]["forest"] = L.FOREST.get(aid)
start_rows = next(t for t in sec4 if t[1] == ["Unit", "Count"])[2]
D["fviews"] = [[n, *box] for n, box in L.FIELD_VIEWS]
D["start"] = [[n, int(c)] for n, c in start_rows]

# ------------------------------------------------------------ 4. battle
D["formation"] = [dict(zip(("u", "at", "job", "why"), map(T, r))) for r in table(5, "Unit")]
D["drills"] = [dict(zip(("h", "p", "why"), map(T, r))) for r in table(5, "When")]
spear = re.search(r"^\| Spear of Grungni .*?reach (\d+) m", "\n".join(DATA.values()), re.M)
reach = []
for n, shot, label, ext in L.REACH_OWN:
    if n.startswith("*"):
        r = int(spear[1])
    else:
        s = [x for x in NUM[n]["shots"] if shot is None and not x[0].startswith("with ") or shot and shot in x[0]]
        need(s, f"range of {label}")
        r = (max if shot != "Grapeshot" else min)(x[1] for x in s)
    if ext:
        need(ext[0] == round(r * {"+15%": 1.15, "x1.4": 1.4, "+20%": 1.2}[ext[1].split()[-1]]), f"extended range of {label}: {r}")
    reach.append({"n": label, "m": r, "x": ext[0] if ext else 0, "xw": ext[1] if ext else "", "f": 0})
for race, n in L.REACH_FOE:
    m = next((re.search(rf"^\| {re.escape(n)} \|.*?\| (?:[^|]*?: )?(\d+) m,", t, re.M) for f, t in DATA.items() if re.fullmatch(rf"enemies_{race}(_\d)?", f) and re.search(rf"^\| {re.escape(n)} \|", t, re.M)), None)
    need(m, "range of " + n)
    reach.append({"n": n, "m": int(m[1]), "x": 0, "xw": "", "f": 1})
D["reach"] = sorted(reach, key=lambda r: (-r["m"], r["f"]))

# ------------------------------------------------------------ additions
OWN = lambda t: [(next((a[0] for a in L.ARMIES if a[1].startswith(t) or t.startswith(a[1])), None)), t]
bill = lambda us: [sum(c * PRICE[u if u in PRICE else base(u)][i] for c, u in us) for i in (0, 1)]      # recruitment, upkeep
listed = lambda us: ", ".join(f"{c} {clean(u)}" for c, u in us)
D["ctrl"] = {}
for g in cb.extra["Control group"]:
    aid = OWN(g["army"])[0]
    need(aid, "army of the control group " + g["army"])
    us = next(a for a in D["armies"] if a["id"] == aid)["u"]
    D["ctrl"].setdefault(aid, []).append({"n": T(g["name"]), "u": [[next(i for i, u in enumerate(us) if u["n"] == n), c] for c, n in cb.counted(g["units"])], "s": [g[k].lower() for k in ("guard", "fire", "skirmish")], "p": T(g["use"]), "w": T(g["why"])})
D["abil"] = [{"n": clean(r["name"]), "who": T(r["who"]), "v": r["verdict"].lower(), "p": T(r["when"]), "x": T(r["leave"]), "w": T(r["why"]), "k": cb.ABILITY[r["name"]][0], "u": T(cb.ABILITY[r["name"]][1]), "d": T(re.sub(r" ?game notes:.*", "", cb.ABILITY[r["name"]][2]))} for r in cb.extra["Ability or Rune"]]
D["swap"] = []
for r in cb.extra["Enemy race"]:
    o, i = cb.counted(r["out"]), cb.counted(r["in"])
    D["swap"].append({"n": T(r["name"]), "a": next(a["n"] for a in D["armies"] if a["id"] == OWN(r["army"])[0]), "o": listed(o), "i": listed(i), "w": T(r["why"]), "up": bill(i)[1] - bill(o)[1]})
D["holding"] = [{"n": T(r["name"]), "t": T(r["when"]), "at": T(r["where"]), "u": listed(cb.counted(r["units"])), "c": sum(c for c, _ in cb.counted(r["units"])), "p": T(r["job"]), "w": T(r["why"]), "g": bill(cb.counted(r["units"])), "f": L.FACTS.get(r["name"], "")} for r in cb.extra["Holding army"]]
D["whatif"] = [{"h": T(r["name"]), "sign": T(r["sign"]), "p": T(r["do"]), "x": T(r["give"]), "w": T(r["why"]), "f": L.FACTS.get(r["name"], "")} for r in cb.extra["What happens"]]
need(all(any(r["name"] == n for k in ("Holding army", "What happens") for r in cb.extra[k]) for n in L.FACTS), "the row behind every fact")

# ------------------------------------------------------------ 5. skills, heroes, gear
S, groups, locks = cb.tree(M["lord"])


def skill_rows(rs):
    return [{"r": int(r), "n": clean(n), "l": line, "pt": p, "why": T(w)} for r, n, line, p, w in rs]


main = [t for t in tables(SEC[3]) if t[1][0] == "Rank"]
D["skills"] = skill_rows(main[0][2])
need([s["r"] for s in D["skills"]] == list(range(2, 51)), "one skill for every rank from 2 to 50")
D["variants"] = []
for above, _, rs in main[1:]:
    m = re.match(r"(Variant [A-Z]), ([^(]+) \((.+)\):?", above)
    need(m, "name of a variant: " + above)
    D["variants"].append({"id": m[1][-1], "n": m[2].strip(), "w": T(m[3][0].upper() + m[3][1:]), "rows": skill_rows(rs)})
need(D["variants"] and all(v["rows"] for v in D["variants"]), "rows of the variants")
_, h, p = short([L.MAIN_BUILD])[0]
D["variants"].insert(0, {"id": "main", "n": h, "w": p, "rows": []})
D["oldbuilds"] = L.OLD_BUILDS
note = next(l for l in SEC[3] if l.startswith("Note on auto skills"))
D["skillnote"] = T(re.sub(r" Note on \[CHECK\]:.*", "", note).replace("Note on auto skills: ", ""))
D["skip"] = [T(b) for b in bullets(3, "Skills to skip")]
tree_name = {"Gotrek": "Gotrek (Legendary Hero)"}
D["heroes"] = []
for name, sk, job, why in table(6, "Hero"):
    who = re.sub(r" \(.*", "", name)
    S, _, _ = cb.tree(tree_name.get(who, who))
    items = []
    for m in re.finditer(r"([^,(][^()]*?) \((\d) of (\d)[^)]*\)", sk):
        n = m[1].strip(" ,")
        need(n in S, f"skill {n} of {name}")
        items.append([clean(n), f"{m[2]} of {m[3]}", S[n]["line"], S[n]["rank"][0]])
    extra = re.search(r"; (or .+? on the second .+?, as they lock each other)", sk)
    D["heroes"].append({"n": clean(name), "s": items, "job": T(job), "why": T(why), "alt": T(re.sub(r" \d of \d", "", extra[1])) if extra else ""})
D["levels"] = []
IN = lambda t: ["*" if x == "*" else OWN(x)[0] or x for x in cb.armies_of(t)]      # ids of the armies, or the name of a new specialisation
for (who, where), rs in cb.paths.items():
    S, _, _ = cb.tree(cb.TREE(who))
    D["levels"].append({"n": clean(who), "who": re.sub(r" \(.*", "", who), "in": IN(where), "s": [{"a": a, "b": b, "n": clean(sk), "l": S[sk]["line"], "pt": f"{p} of {m}", "w": T(why)} for a, b, sk, p, m, why in rs]})
gear = {}
for who, slot, item, cost, why in table(6, "Character"):
    gear.setdefault(who, []).append({"slot": slot, "i": T(item), "c": T(cost), "w": T(why)})
D["gear"] = [{"n": n, "s": s} for n, s in gear.items() if not (len(s) == 1 and s[0]["slot"] == "Banner")]
D["gear"].append({"n": "Banners for units", "s": [{**s[0], "slot": n} for n, s in gear.items() if len(s) == 1 and s[0]["slot"] == "Banner"]})
D["kit"] = [{"who": re.sub(r" \(.*", "", r["name"]), "n": clean(r["name"]), "in": IN(r["spec"]), "slot": r["slot"], "i": T(r["item"]), "c": T(r["cost"]), "w": T(r["why"])} for r in cb.extra["Gear of"]]
# the armies seen from their leaders: one lord with one speciality, and the heroes who serve him
legend = " ".join(re.findall(r"^ \* ([^:]+):", "\n".join(SEC[9]), re.M))
lead = lambda n, c, job, why: {"n": n, "c": c, "k": chars[n], "leg": n in legend, "job": job, "why": why}
D["teams"] = []
for a in D["armies"]:
    sp = next((r for x, r in cb.specs.items() if OWN(x)[0] == a["id"]), None)
    D["teams"].append({"id": a["id"], "n": a["n"], "who": a["who"], "foe": a["foe"], "own": a["u"][0]["n"] == M["lord"], "f": T(sp["field"]) if sp else "", "t": T(sp["when"]) if sp else "", "w": T(sp["why"]) if sp else "",
                       "l": [lead(u["n"], u["c"], u["job"], u["why"]) for u in a["u"] if u["k"] in ("lord", "hero")]})
for n, r in cb.specs.items():                               # a specialisation without a battle map
    if not OWN(n)[0]:
        D["teams"].append({"id": n, "n": T(n), "who": T(r["lord"]), "foe": "", "own": False, "f": T(r["field"]), "t": T(r["when"]), "w": T(r["why"]), "u": listed(r["list"]), "g": bill(r["list"]), "l": [lead(u, c, "", "") for c, u in r["list"] if u in chars]})
D["traits"] = []
for tid, lord, why in L.TRAITS:
    r = next((cells(l) for l in DATA["traits_defeated_lords"].split("\n") if l.startswith(f"| {lord} |")), None)
    need(r, "trait of " + lord)
    D["traits"].append({"id": tid, "n": lord, "where": T(re.sub(r": no settlement in the tables", "", r[1])), "t": r[2], "e": T(r[3]), "w": why})

# ------------------------------------------------------------ 6. adventures
mech = DATA[f"mechanics_{M['race']}"]
D["adv"] = []
if getattr(L, "ADV", None):
    order = next(b for b in bullets(8, "Faction mechanics") if b.startswith("Malakai's Adventures"))
    price = {c[0]: c for l in mech.split("\n") if l.startswith("|") for c in [cells(l)] if len(c) == 3 and c[0] in L.ADV}
    place = {m[2].strip(): int(m[1]) for m in re.finditer(r"(\d)\. ([A-Z][A-Za-z' ]+?) \(", order)}
    need(set(place) == set(L.ADV), f"order of the adventures, found {sorted(place)}")
    for n in sorted(L.ADV, key=place.get):
        sec = re.search(rf"^### {re.escape(n)}\n(.*?)(?=^### |^## )", mech, re.S | re.M)[1]
        ms = [cells(l) for l in sec.split("\n") if l.startswith("|")][2:]
        D["adv"].append({"id": L.ADV[n][0], "ic": L.ADV[n][1], "n": n, "price": price[n][1], "units": T(price[n][2]), "m": [["Final battle" if a == "battle" else "Mission " + a, T(b), T(c.replace("*)", ")"))] for a, b, c in ms]})
    D["advnote"] = [T(l[2:]) for l in re.search(r"### How an adventure starts\n(.*?)\n\|", mech, re.S)[1].split("\n") if l.startswith("- ")]

# ------------------------------------------------------------ 7. empire
land = {}                                                   # name -> row of data/map_<lord>.md: [name, province, distance, x y, climate, walls, resource, landmarks, owner, neighbours]
for f, t in DATA.items():
    if re.fullmatch(rf"map_{A.lord}(_\d)?", f):
        for l in t.split("\n"):
            c = cells(l) if l.startswith("|") else []
            if len(c) == 10 and re.fullmatch(r"\d+ \d+", c[3]):
                land[c[0].replace(" (capital)", "")] = c
need(land, f"data/map_{A.lord}")
index = {n: i for i, n in enumerate(land)}
FIT = ["suitable", "unsuitable", "uninhabitable"]
D["land"] = [[n, *map(int, c[3].split()), next((FIT.index(w) for w in FIT if c[4].endswith(", " + w)), 1), c[5], c[4], c[6], c[8], c[2], c[1], c[9]] for n, c in land.items()]
D["mesh"] = sorted({tuple(sorted((index[n], index[q]))) for n, c in land.items() for q in c[9].partition(": ")[2].split(", ") if q in index})
old = f"{ROOT}/strategy/{A.lord}_map.md"                     # tiers of an older map, only while the brief has none
tiers = [cells(l) for l in (open(old, encoding="utf-8").read() if os.path.exists(old) else "").split("\n") if re.match(r"\| [^|]+ \| [SABCD-] \|", l)]
D["tiers"] = {k: {"n": n, "c": c} for k, (n, c) in L.TIERS.items()}
D["kinds"] = L.KIND_NAMES
middle = lambda ns: [round(sum(int(land[n][3].split()[i]) for n in ns) / len(ns)) for i in (0, 1)]
D["areas"] = [[n, *middle(ns)] for n, ns in L.AREAS]
D["views"] = [[n, *box] for n, box in L.VIEWS]
D["route"] = []
for a, b, proof in L.ROUTE:
    need(proof in "\n".join(SEC[9]), f"way from {a} to {b} in the story")
    D["route"].append([index[a], index[b]])
D["home"] = next(n for n, c in land.items() if c[2] == "start")
D["places"] = []
places = next(t for t in tables(SEC[8]) if t[1][0].startswith("Settlement"))
later = {n: (t, why) for n, t, why in cb.tiers}              # answers that came after the brief: a new tier, or a settlement the brief does not have
fresh = [n for n in later if not any(r[0].startswith(n) for r in places[2])]
area = lambda p: [n for n, c in land.items() if c[1] == p]
for r in places[2] + [[n, "", "", later[n][1]] for n in fresh]:
    own_tier = None
    if "Tier" in places[1] and r[0] not in later:           # newer briefs carry the tier themselves
        own_tier = r.pop(places[1].index("Tier"))
    n, do, build, why = r
    k = [p for p in L.LAND if n.startswith(p)]
    need(len(k) == 1, "value of " + n)
    pins, side, value = L.LAND[k[0]]
    told = next((v for x, v in later.items() if n.startswith(x)), None)
    open_ = L.TIER_OPEN.get(k[0])                           # the letter and the reason of the answer do not fit together
    own = L.TIER_PLAYER.get(k[0])                           # the player has decided: (tier, his reason)
    tier = own[0] if own else "-" if open_ else told[0] if told else own_tier or next((c[1] for c in tiers if n.startswith(c[0].split(" and ")[0]) or c[0].startswith(k[0])), None)
    if k[0] in L.PROVINCES:                                 # a row that stands for whole provinces
        need(told and all(p in told[1] for p in L.PROVINCES[k[0]]), "provinces of " + n)
        pins = [s for p in L.PROVINCES[k[0]] for s in area(p)]
        n = f"{k[0]} ({', '.join(L.PROVINCES[k[0]])})"
    need(tier in L.TIERS, "tier of " + n)
    for p in pins:
        need(p in land, "position of " + p)
        need(p in n or k[0] in L.PROVINCES, f"{p} in the row of {n}")
    for kind_, _, proof in value:
        need(kind_ in L.KIND_NAMES, "kind " + kind_)
        need(any(proof[1:] in land[p][5] for p in pins) if proof[0] == "*" else own and proof[1:] in own[1] if proof[0] == "!" else proof in do + build + why, f"proof '{proof}' for {n}")
    pt = []
    for p in pins:
        t, proof = L.PIN_TIER.get(p, (tier, ""))
        need(proof in do, f"proof '{proof}' for the pin {p}")
        pt.append([index[p], t])
    D["places"].append({"n": clean(n), "do": T(do), "t": tier, "pins": pt, "side": side, "v": [[a, b] for a, b, _ in value], "b": T(build), "w": T(why), "r": T(told[1]) if told and n not in fresh else "", "me": own[1] if own else "", "note": open_ or L.LAND_NOTES.get(k[0], "")})
D["ship"], D["build"] = [], []
for n, where, when, why in table(8, "Building"):
    (D["ship"] if where == "Spirit of Grungni" else D["build"]).append({"n": T(n), "where": T(where), "when": T(when), "w": T(why)})
D["tech"] = [{"n": T(n), "w": T(w)} for n, _, w in table(8, "Technology")]
D["mech"] = [{"h": T(b.split(":")[0]), "p": T(b.split(":", 1)[1].strip())} for b in bullets(8, "Faction mechanics")]
D["risks"] = [dict(zip(("h", "sign", "p", "why"), map(T, r))) for r in table(7, "Risk")]
D["garrison"] = T(para(7, "Garrison or defence army"))

# ------------------------------------------------------------ 8. story
D["theme"] = T(re.sub(r" The theme stays [^.]*\.", "", para(1, "Theme from the lore")))   # that sentence is a note for us, not for the player
acts = [(l, SEC[9][i + 1]) for i, l in enumerate(SEC[9]) if re.match(r"Act [IVX]+: ", l)]
D["acts"] = [{"id": i, "h": T(h), "p": T(p)} for i, (h, p) in zip(L.ACT_IDS, acts)]
D["oaths"] = [{"id": i, "h": T(b.split(":")[0]), "p": T(b.split(":", 1)[1].strip())} for i, b in zip(L.OATH_IDS, bullets(9, "Optional rules"))]
D["legends"] = [{"id": i, "h": T(b.split(":")[0]), "p": T(b.split(":", 1)[1].strip())} for i, b in zip(L.LEGEND_IDS, bullets(9, "Legendary heroes"))]
D["checks"] = [T(re.sub(r" \(since \[U7\][^)]*\)+\)", "", b)) for b in bullets(11) if not b.startswith(tuple(L.CHECKS_SKIP))] + L.CHECKS_EXTRA

# ------------------------------------------------------------ unit lists behind [U17]
lists, D["groups"] = {}, {}
for f, t in DATA.items():
    if re.fullmatch(rf"skills_{M['race']}_lookup(_\d)?|lookup_{M['race']}_groups", f):
        for l in t.split("\n"):
            m = re.match(r"\| (U\d+) \| ([^|]+) \| ([^|]+) \| ([^|]*) \|", l)
            if m:
                lists[m[1]] = [x.strip() for x in m.groups()[1:]]
for u in sorted(USED):
    need(u in lists, "unit list " + u)
    rank, units, _ = lists[u]
    same = re.match(r"same units as (U\d+)", units)
    if same:
        units = lists[same[1]][1]
    D["groups"][u] = ("Rank 7 and above: " if rank == "from rank 7" else "") + units

# ------------------------------------------------------------ icons, fonts, page
FIXED = {"overview": "compass", "battle": "swords", "lord": "user-round", "command": "users-round", "goals": "flag", "empire": "castle", "lore": "book-open", "search": "search", "home": "locate-fixed", "big": "maximize-2", "small": "minimize-2",
         "k-lord": "crown", "k-hero": "star", "k-line": "shield", "k-shot": "crosshair", "k-gun": "bomb", "k-air": "plane"}
want = {v: v for v in [b["ic"] for b in D["badges"]] + [a["ic"] for a in D["adv"]]} | FIXED
store = f"{HERE}/page/icons.json"
have = json.load(open(store)) if os.path.exists(store) else {}
for name in sorted(set(want.values())):
    if name not in have:
        need(A.icons, f"icon {name}: run again with --icons")
        have[name] = re.sub(r"\s+", " ", re.search(r"<svg[^>]*>(.*)</svg>", open(f"{A.icons}/{name}.svg").read(), re.S)[1]).strip()
json.dump(dict(sorted(have.items())), open(store, "w"), indent=0)
symbols = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{have[v]}</symbol>' for k, v in sorted(want.items()))
font = lambda fam, w, f: f'@font-face{{font-family:"{fam}";font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode(open(f"{HERE}/page/fonts/{f}-latin-{w}-normal.woff2", "rb").read()).decode()}) format("woff2")}}'
fonts = "\n".join([font("Barlow", 400, "barlow"), font("Barlow", 600, "barlow"), font("Barlow Semi Condensed", 600, "barlow-semi-condensed"), font("Big Shoulders Display", 800, "big-shoulders-display")])
theme = ":root{color-scheme:dark;" + "".join(f"--{k}:{v};" for k, v in L.THEME.items()) + '--Blue:#3987e5;--Red:#d95926;--Yellow:#c98500;--fit0:#4aa581;--fit1:#b98f3c;--fit2:#a04a4a;--k-lord:#ff8f52;--k-hero:#e9c46a;--k-line:#8fb3cf;--k-shot:#5b9bd5;--k-gun:#d55181;--k-air:#63d8a2;' \
        '--disp:"Big Shoulders Display","Arial Narrow",Impact,sans-serif;--body:"Barlow",system-ui,"Segoe UI",Roboto,sans-serif;--cond:"Barlow Semi Condensed","Barlow",system-ui,sans-serif;--top:56px;--foot:0px}'
css, js = (open(f"{HERE}/page/{n}", encoding="utf-8").read() for n in ("page.css", "page.js"))
shell = open(f"{HERE}/page/shell.html", encoding="utf-8").read()
blob = json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
page = shell
for k, v in {"TITLE": f"{M['lord']}: campaign playbook", "DESC": html.escape(M["description"]), "CSS": fonts + "\n" + theme + "\n" + css, "SYMBOLS": symbols, "SHIP": L.SHIP, "BRAND": M["brand"], "LORD": M["lord"], "DATA": blob, "JS": js}.items():
    page = page.replace(f"<!--{k}-->", v)
need("<!--" not in page.replace("<!-- ", ""), "every slot of the shell is filled")
bad = re.findall(r"[\u2013\u2014]", page)
need(not bad, "no long dashes")
out = f"{ROOT}/{A.lord}_playbook.html"
open(out, "w", encoding="utf-8").write(page)
print(f"{os.path.basename(out)}: {len(page.encode()) / 1024:.0f} KB, {len(D['badges'])} badges, {len(D['skills'])} skill points, {len(D['armies'])} armies, {len(D['groups'])} unit lists")
