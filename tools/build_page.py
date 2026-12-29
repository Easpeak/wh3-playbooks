#!/usr/bin/env python3
"""Builds the page of a lord from Gemini's checked brief, the game data and the lord's page file.

  python3 -B tools/build_page.py --lord malakai --icons <folder with Lucide svg files>

- strategy/<lord>.md     every table, choice and reason. The text goes in as it is, only our own marks ([a], [U17], [NO DATA]) and shorthand (MD, BvL) are written out.
- data/                  Adventures, ranges, health, traits, unit lists, skill lines
- strategy/<lord>_additions.md  optional: control groups, abilities, swaps, holding armies, what if. The page shows these parts only when they are there
- strategy/<lord>_places.md  optional: front line of each army, places of units, steps against one enemy. What is missing is counted at the end and shows as "Not written yet"
- tools/page/<lord>.py   theme, short lines for the first page, icons, positions on the battle map
- tools/page/page.css, page.js, fonts/, icons.json: the same for every lord
It runs check_brief.py first and stops when the brief has an error. --icons is only needed when a new icon is used.
"""
import argparse, base64, contextlib, glob, html, importlib.util, io, itertools, json, math, os, re, sys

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
OPEN = getattr(L, "OPEN", {})                                # failed tests that wait for the strategist
if set(cb.bad) - set(OPEN):
    raise SystemExit(said.getvalue() + "\nthe brief has errors, no page built")
if set(OPEN) - set(cb.bad):
    raise SystemExit(f"settled, take it out of OPEN in the lord file: {sorted(set(OPEN) - set(cb.bad))}")
shut = {}                                                   # (build, stage) -> why its army is not on the page yet
for name in [n[10:] for n in OPEN if n.startswith("new army: ")]:
    shut.update({(r["name"], r["stage"].lower()): OPEN["new army: " + name] for r in cb.extra["Stage of"] if r["army"] == name})
    for t, col in (("New army", "name"), ("Stage of", "army"), ("Enemy race", "army")):
        cb.extra[t][:] = [r for r in cb.extra[t] if r[col] != name]
    del cb.fresh[name]


def one_form(t):
    """A brief with Markdown headings (## 1. Overview, since Belegar) in the form of the first one: no empty lines, no bold type, lists with a space before the star."""
    out, first = [], re.search(r"^# ", t, re.M)
    for l in t[first.start() if first else 0:].split("\n"):
        l = re.sub(r"\*\*(.+?)\*\*", r"\1", l.rstrip()).replace("`", "")
        l = re.sub(r"^Purpose and when to use it: ", "", re.sub(r"^#{2,3} (.+?)(?: \(continued\))?$", r"\1", l))
        act = re.match(r"\* (Act [IVX]+: [^:]+): (.+)$", l)
        out += [act[1], act[2]] if act else [re.sub(r"^\* ", " * ", l)] if l and not l.startswith("# ") else []
    return "\n".join(out)


B = open(BRIEF, encoding="utf-8").read()                   # the additions come through cb.extra
PARTS = bool(re.search(r"^## 1\. ", B, re.M))               # a brief in eight parts: its sections go on in the other files
if PARTS:
    B = "\n".join(one_form(open(f, encoding="utf-8").read()) for f in [BRIEF] + [f"{BRIEF[:-3]}_{x}.md" for x in ("builds", "places", "late")] if os.path.exists(f))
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
        SEC.setdefault(cur, [])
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
    """The text under a heading: one paragraph, or all of them up to the next heading, list or table."""
    ls = SEC[sec]
    i = next((k + 1 for k, l in enumerate(ls) if l.startswith(after)), None)
    need(i, f"heading {after}")
    return " ".join(itertools.takewhile(lambda l: not l.endswith(":") and l[:1] not in (" ", "|"), ls[i:])) if PARTS else ls[i]


# ------------------------------------------------------------ text for the page
SHORT = [(r"(\d)-MD\b", r"\1 melee defence"), (r"\bMD\b", "melee defence"), (r"\bMA\b", "melee attack"), (r"\bBvL\b", "bonus vs large"), (r"\bWS\b", "weapon strength"), (r"\bMS\b", "missile strength"),
         (r"\bHP/s\b", "health per second"), (r"\bHP\b", "health"), (r"\b0-WoM\b", "0 Winds of Magic"), (r"\bXP\b", "experience"), (r"\bDPS\b", "damage")]
if PARTS:                                                   # more shorthand of the newer briefs, the longer forms first
    SHORT = [(r"\bMA/MD\b", "melee attack and melee defence"), (r"\bBvI\b", "bonus vs infantry"), (r"\bK8P\b", "Karak Eight Peaks"), (r"\bAoE\b", "area damage"), (r"\bLOS\b", "line of sight"),
             (r"(?<=\d)g\b", " gold"), (r"\bon (Red|Blue|Yellow) \d+\b", r"in the \1 line"), (r"\b(Red|Blue|Yellow) (?:\d+ )?T(\d)\b", r"\1 group \2"), (r"\bpts\b", "points"), (r"\bR(\d+)\b", r"rank \1"), (r"\bNAP\b", "non-aggression pact"), (r"\bAA\b", "anti-air"), (r"\bRoR\b", "Regiments of Renown"), *SHORT, (r"\bWoM\b", "Winds of Magic")]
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
    n = [int(x) for x in re.findall(r"\d+", turns)] + [M["maxTurn"]] * turns.endswith("+")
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
# Places on the map for units without a place by hand: a swapped unit, or an army that came after the lord file. Every kind has its band and the places it likes best
BAND = {"line": (0, 60), "shot": (34, 74), "gun": (70, 150), "air": (-70, 60), "lord": (30, 60), "hero": (-14, 120)}
LIKES = {"line": [*L.ARMS, (-108, 34, -20), (108, 34, 20)], "shot": [(-44, 44, 0), (44, 44, 0), (0, 60, 0), (0, 36, 0), (-65, 46, 0), (65, 46, 0)], "gun": [(-21, 76, 0), (21, 76, 0), (-21, 90, 0), (21, 90, 0), (-64, 82, 0), (64, 82, 0)],
         "air": [(-84, -18, 0), (84, -18, 0), (-116, -4, 0), (116, -4, 0), (0, -40, 0)], "lord": [(0, 40, 0)], "hero": [(14, 40, 0), (-14, 40, 0), (0, 102, 0)]}
WIDE = [*L.ARMS, (-112.5, 16, -45), (-85.5, 16, 45), (85.5, 16, -45), (112.5, 16, 45), (-145, 36, -20), (145, 36, 20)]      # more than six units of infantry: two more tips
LINE = [(-31, 12, 0), (31, 12, 0), (-93, 16, 0), (93, 16, 0), (-31, 24, 0), (31, 24, 0), (-93, 28, 0), (93, 28, 0)]      # units that are too wide for a tip, such as Slayers, stand in a straight line
AHEAD = [(-6, -10, 0), (6, -8, 0), (-45, -10, 0), (45, -10, 0)]   # heroes of the group Front


def quad(at, w, d, room=-.4):
    r = math.radians(at[2])
    w, d = max(w, 8) + room, max(d, 8 if not w else 0) + room
    return [(at[0] + x * math.cos(r) - y * math.sin(r), at[1] + x * math.sin(r) + y * math.cos(r)) for x, y in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))]


def apart(p, q):
    for poly in (p, q):
        for i in range(4):
            nx, ny = poly[(i + 1) % 4][1] - poly[i][1], poly[i][0] - poly[(i + 1) % 4][0]
            a, b = ([x * nx + y * ny for x, y in z] for z in (p, q))
            if max(a) <= min(b) or max(b) <= min(a):
                return True
    return False


def place(taken, k, w, d, likes):
    """The first liked place that is free, or the free place nearest to one of them. taken = blocks that stand already"""
    lo, hi = BAND[k]
    free = lambda at, room=-.4: all(apart(quad(at, w, d, room), q) for q in taken)
    for at in likes + LIKES[k]:
        if free(at):
            break
    else:
        x0, y0, _ = (likes or LIKES[k])[0]
        spots = sorted(((x, y, 0) for x in range(-170, 171, 5) for y in range(lo, hi + 1, 4)), key=lambda p: (math.hypot(p[0] - x0, 1.5 * (p[1] - y0)), p))
        at = next((p for p in spots if free(p, 3)), None)
        need(at, f"a free place on the battle map for a {k}")
    taken.append(quad(at, w, d))
    return at


def unit(n, count, job, why, at, aid=""):
    need(base(n) in NUM, f"numbers of {n}")
    b, k = NUM[base(n)], kind(n)
    size = blocks(n, k)
    if (aid, n) in getattr(L, "DEEPER", {}):                # the strategist wants the line narrower and deeper, with as many models
        w = L.DEEPER[aid, n]
        size.update(w=w, d=round(size["w"] * size["d"] / w, 1), room=f"{size['room'].split(',')[0]}, line dragged to {w:g} m, normally {size['w']:g} m wide")
    return {"n": n, "c": count, "job": job, "why": why, "k": k, "hp": b["hp"], "ar": b["ar"], "sp": b["sp"], "res": b["res"],
            "r": max([r for s, r, _ in b["shots"] if not s.startswith("with ")] or [0]), "shots": reach_of(b["shots"]), "at": at, **size, "g": PRICE[n if n in PRICE else base(n)]}


def positions(rows_):
    """Places for a whole army without a map by hand: front line first, then the rest from front to rear."""
    taken, out = [], {}
    order = ["line", "gun", "shot", "lord", "hero", "air"]
    foot = [(blocks(n, "line")["w"], c) for n, c in rows_ if kind(n) == "line"]
    many, wide = sum(c for _, c in foot) > 6, sum(c for w, c in foot if w > 45) > sum(c for w, c in foot if w <= 45)
    for n, count in sorted(rows_, key=lambda r: order.index(kind(r[0]))):
        b = blocks(n, kind(n))
        back = max([p[1] for m, ps in out.items() if kind(m) == "gun" for p in ps] + [60])      # the last row of guns
        likes = L.PLACES.get(n) or (AHEAD if n in L.GROUPS["Front"] and kind(n) == "hero" else [(0, back + 12, 0)] if n in L.GROUPS["Rear"] and kind(n) == "hero" else LINE if wide and kind(n) == "line" else WIDE if many and kind(n) == "line" else [])
        out[n] = []
        for i in range(count):                               # units of one kind stand in pairs, left and right
            twin = [(-x, y, -r) for x, y, r in out[n][-1:] if x and i % 2]
            out[n].append(place(taken, kind(n), b["w"], b["d"], twin + list(likes)))
    return out


def wiring(aid, us):
    """Groups for the quick choice and the steps of a battle, by the numbers of the units in the list us. A unit with count 0 is out."""
    index_of = {u["n"]: i for i, u in enumerate(us) if u["c"]}
    pick = lambda ns: [index_of[n] for n in ns if n in index_of]
    rest = {"line": "Front", "shot": "Second row", "gun": "Rear", "air": "Air", "lord": "Second row", "hero": "Second row"}
    groups = {g: list(ns) for g, ns in L.GROUPS_OF.get(aid, L.GROUPS).items()}
    for n in index_of:                                      # a unit the lord file does not know stands with its kind
        if not any(n in ns for ns in groups.values()):
            groups.setdefault(rest[kind(n)] if rest[kind(n)] in groups else next(iter(groups)), []).append(n)
    foot = lambda g: [n for n in groups.get(g, []) if n in index_of and kind(n) == "line"]
    if "Front" in groups and foot("Flanks") and not foot("Front"):      # without Ironbreakers the largest kind of infantry on the flank is the front line
        n = max(foot("Flanks"), key=lambda n: us[index_of[n]]["c"])
        groups["Flanks"].remove(n)
        groups["Front"].append(n)
    need(all(sum(n in ns for ns in groups.values()) == 1 for n in index_of), "one group for every unit of " + aid)
    if aid in L.STEPS_OF:
        steps = [(h, p, v, ns, ab, foe) for ref, h, p, v, ns, ab, foe in short(L.STEPS_OF[aid])]
    else:
        steps = [(h, L.step_text(i, p, {u["n"]: u["c"] for u in us if u["c"]}), *st) for i, ((_, h, p), st) in enumerate(zip(L.BEATS, L.STEPS)) if i not in L.STEP_NEEDS or L.STEP_NEEDS[i] in index_of]
    known = {n.split(" (")[0] for ns in L.GROUPS.values() for n in ns}
    here = {n.split(" (")[0] for n in index_of}
    sentences = lambda p: " ".join(x for x in re.split(r"(?<=\.) ", p) if not any(re.match(rf"(Switch )?{re.escape(n)} ", x) for n in known - here))      # no sentence about a unit that this army does not have
    return {g: pick(ns) for g, ns in groups.items() if pick(ns)}, [{"h": h, "p": sentences(p), "v": v, "u": pick(ns + [n for n in groups.get("Front", []) if n not in ns] if h == "Contact" else ns), "a": ab, "f": foe} for h, p, v, ns, ab, foe in steps if (pick(ns) or h == "Contact") and (sentences(p) or h == "Contact" and "Front" in groups)]


def tier(us):
    """The highest settlement tier the units need, and which units need it. Buildings of one single settlement do not count."""
    t = {}
    for u in us:
        ns = [int(x) for part in html.unescape(u["g"][2]).split("; ") if ") in " not in part and "only" not in part for x in re.findall(r"settlement tier (\d)", part)]
        if ns:
            t.setdefault(min(ns), []).append(u["n"])
    return [max(t), " and ".join([", ".join(t[max(t)][:-1]), t[max(t)][-1]] if len(t[max(t)]) > 1 else t[max(t)])] if t else []


D["armies"] = []
sec4 = tables(SEC[4])
NEWARMY = {n: slug(n) for n in cb.fresh}                       # armies that came after the brief
ARMIES = L.ARMIES + [(i, n, n, "", "") for n, i in NEWARMY.items()]
for aid, start, name, who, foe in ARMIES:
    if aid in NEWARMY.values():
        rows, text = [[r["unit"], r["count"], r["job"], r["why"]] for r in cb.extra["New army"] if r["name"] == name], next((r["why"] for r in cb.extra["Stage of"] if cb.short_army(r["army"]) == name), "")
    else:
        i = next((k for k, l in enumerate(SEC[4]) if l.startswith(start + " (") or l == start), None)
        need(i is not None, "army " + start)
        text = SEC[4][i + 1]
        rows = next(t for t in sec4 if t[0] == text)[2]
    pos = L.MAPS.get(aid) or positions([(r[0], int(r[1])) for r in rows])
    units = []
    for n, count, job, why in rows:
        need(n in pos and len(pos[n]) == int(count), f"{count} map positions for {n} in {aid}")
        units.append(unit(n, int(count), T(job), T(why), list(pos[n]), aid))
    need(not set(pos) - {u["n"] for u in units}, f"a map position without a unit in {aid}: {set(pos) - {u['n'] for u in units}}")
    groups, steps = wiring(aid, units)
    D["armies"].append({"id": aid, "n": name, "who": who, "foe": foe, "p": T(text), "u": units, "note": L.MAP_NOTES.get(aid, L.MAP_NOTES[""] if len(pos.get("Cannons", [])) + len(pos.get("Organ Guns", [])) > 3 else ""),
                        "groups": groups, "steps": steps, "forest": L.FOREST.get(aid), "tier": tier(units), "swaps": [], "auto": aid not in L.MAPS, "fact": getattr(L, "ARMY_FACTS", {}).get(aid, "")})
start_rows = next(t for t in sec4 if t[1] == ["Unit", "Count"])[2]
D["fviews"] = [[n, *box] for n, box in L.FIELD_VIEWS]
D["start"] = [[n, int(c)] for n, c in start_rows]

# ------------------------------------------------------------ 4. battle
D["drills"] = [{**dict(zip(("h", "p", "why"), map(T, r))), **next(({"r": rs, "n": ns} for b, (rs, ns) in L.DRILL_FOR.items() if r[0].startswith(b)), {"r": [], "n": []})} for r in table(5, "When")]
need(all(any(r[0].startswith(b) for r in table(5, "When")) for b in L.DRILL_FOR), "the case behind every line of DRILL_FOR")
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
    reach.append({"n": label, "u": "Thunderbarge" if n.startswith("*") else n, "m": r, "x": ext[0] if ext else 0, "xw": ext[1] if ext else "", "f": 0})
for race, n in L.REACH_FOE:
    m = next((re.search(rf"^\| {re.escape(n)} \|.*?\| (?:[^|]*?: )?(\d+) m,", t, re.M) for f, t in DATA.items() if re.fullmatch(rf"enemies_{race}(_\d)?", f) and re.search(rf"^\| {re.escape(n)} \|", t, re.M)), None)
    need(m, "range of " + n)
    reach.append({"n": n, "m": int(m[1]), "x": 0, "xw": "", "f": 1})
D["reach"] = sorted(reach, key=lambda r: (-r["m"], r["f"]))

# ------------------------------------------------------------ additions
OWN = lambda t: [(next((a[0] for a in ARMIES if a[1].startswith(t) or t.startswith(a[1])), None)), t]
bill = lambda us: [sum(c * PRICE[u if u in PRICE else base(u)][i] for c, u in us) for i in (0, 1)]      # recruitment, upkeep
listed = lambda us: ", ".join(f"{c} {clean(u)}" for c, u in us)
D["ctrl"] = {}
for g in cb.extra["Control group"]:
    aid = OWN(g["army"])[0]
    need(aid, "army of the control group " + g["army"])
    us = next(a for a in D["armies"] if a["id"] == aid)["u"]
    D["ctrl"].setdefault(aid, []).append({"n": T(g["name"]), "u": [[next(i for i, u in enumerate(us) if u["n"] == n), c] for c, n in cb.counted(g["units"])], "s": [g[k].lower() for k in ("guard", "fire", "skirmish")], "p": T(g["use"]), "w": T(g["why"])})
D["abil"] = [{"n": clean(r["name"]), "who": T(r["who"]), "v": r["verdict"].lower(), "p": T(r["when"]), "x": T(r["leave"]), "w": T(r["why"]), "k": cb.ABILITY[r["name"]][0], "u": T(cb.ABILITY[r["name"]][1]), "d": T(re.sub(r" ?game notes:.*", "", cb.ABILITY[r["name"]][2]))} for r in cb.extra["Ability or Rune"]]
# ---- one enemy: a swap, new places, or both. Everything is worked out here, the page only shows it
key = lambda n, a: (n, OWN(a)[0])
for r in [*cb.extra["Front line of"], *cb.extra["Place of"]]:      # "Place stays:" answers a question of ours and is no text for the page
    r["how"] = re.sub(r"^Place stays: (\w)", lambda m: m[1].upper(), r["how"])
SWAPS = {key(r["name"], r["army"]): r for r in cb.extra["Enemy race"]}
TOLD = {key(r["name"], r["army"]): r for r in cb.extra["Answer to"]}
MOVES, STAYS = {}, set()                                     # STAYS = rows that say: the place on the map is right
for r in cb.extra["Places against"]:
    STAYS |= {id(r)} if r["how"].startswith("As it is: ") else set()      # his answer to a question of ours. The words count, nobody moves
    r["how"] = re.sub(r"^As it is: (\w)", lambda m: m[1].upper(), r["how"])
    MOVES.setdefault(key(r["name"], r["army"]), []).append(r)
number = lambda pat, t, d: int(m[1]) if (m := re.search(pat, t)) else d
BATTERIES = lambda n: "Cannon" in n or n.startswith("Organ Guns")
FARTHEST = 175                                               # half the width of the drawing for units that roam or wait far out


def spot(taken, w, d, at, room=1.5):
    """The wished place, or the nearest free ground around it. The angle stays."""
    for dx, dy in sorted(((x, y) for x in range(-130, 131, 5) for y in range(-60, 61, 4)), key=lambda p: (math.hypot(p[0], 1.4 * p[1]), p)):
        p = (round(at[0] + dx, 1), round(at[1] + dy, 1), at[2])
        if all(apart(quad(p, w, d, room), q) for q in taken):
            taken.append(quad(p, w, d))
            return p
    need(False, f"free ground near {at}")


def pair_spot(taken, w, d, at, room=1.5):
    """The wished place and its mirror image on the other side, or the nearest ground that is free on both sides. None when there is none close by."""
    side = -1 if at[0] < 0 else 1
    for dx, dy in sorted(((x, y) for x in range(-16, 31, 2) for y in range(-8, 25, 2)), key=lambda p: (math.hypot(p[0], 1.4 * p[1]), p)):
        x, y = round(abs(at[0]) + dx, 1), round(at[1] + dy, 1)
        if x >= w / 2 + 1 and all(apart(quad((s * x, y, s * side * at[2]), w, d, room), q) for q in taken for s in (-1, 1)):
            two = [(side * x, y, at[2]), (-side * x, y, -at[2])]
            taken += [quad(p, w, d) for p in two]
            return two


def first_line(us, away):
    """The infantry in the first line that holds the centre: its blocks, how far back it reaches, and the middle of the gaps in it. A Chevron has one open lane in the middle."""
    foot = [(p, x) for a, x in enumerate(us) if x["k"] == "line" for b, p in enumerate(x["at"]) if (a, b) not in away and abs(p[2]) != 90 and p[1] < 45 and abs(p[0]) - x["w"] / 2 < 45]
    foot = sorted((p, x["w"], x["d"]) for p, x in foot if p[1] <= min(q[1] for q, _ in foot) + 12)
    lanes = [0] if any(p[2] for p, *_ in foot) else [(p[0] + w / 2 + q[0] - v / 2) / 2 for (p, w, _), (q, v, _) in zip(foot, foot[1:])]
    return max(q[1] for p, w, d in foot for q in quad(p, w, d)), sorted(lanes, key=abs)


def moved(us, rows_, forest):
    """Sets the units of the rows of Places against on the map. The words of the strategist give the place, the metres are ours.
    Returns the ids of the units that moved, the forest, whether something stands closer than the words say, and the ids behind each row."""
    todo, ids, closer = [], [], False
    for r in rows_:
        (c, n), = cb.counted(r["units"])
        i = next(i for i, u in enumerate(us) if u["n"] == n and u["c"])
        done = {x for a, js in todo for x in js if a[0] == i} if todo else set()
        free = [j for j in range(us[i]["c"]) if j not in done]
        js = sorted(free, key=lambda j: (-abs(us[i]["at"][j][0]), -us[i]["at"][j][1], us[i]["at"][j][0]))[:c]      # the outer ones leave the line first, of two lines the second
        need(len(js) == c, f"{c} {n} to move")
        todo.append(((i, r), sorted(js, key=lambda j: (us[i]["at"][j][0], us[i]["at"][j][1]))))
    away = {(i, j) for (i, _), js in todo for j in js}
    taken = [quad(p, u["w"], u["d"]) for i, u in enumerate(us) for j, p in enumerate(u["at"]) if (i, j) not in away]
    hidden = [((i, r), js) for (i, r), js in todo if r["to"].lower() == "hidden"]
    air = lambda i: us[i]["k"] == "air"
    rank = lambda x: (["rear", "front", "both flanks", "left flank", "right flank", "second row", "centre", "hidden", "air", "reserve"].index(x[0][1]["to"].lower()) + 10 * air(x[0][0]), not BATTERIES(us[x[0][0]]["n"]))
    lead = [0]                                               # y of the first flyers, for those who follow them
    for (i, r), js in sorted(todo, key=rank):
        u, to, how, c = us[i], r["to"].lower(), r["how"], len(js)
        w, d = max(u["w"], 8), max(u["d"], 8 if not u["w"] else 0)
        guns = [(p, x) for a, x in enumerate(us) if BATTERIES(x["n"]) for b, p in enumerate(x["at"]) if (a, b) not in away or (a, b) in ids]
        bx, by0, by1 = (max(abs(p[0]) + x["w"] / 2 for p, x in guns), min(p[1] for p, _ in guns), max(p[1] + x["d"] / 2 for p, x in guns)) if guns else (30, 76, 96)
        mid, side = (by0 + by1) / 2, [-1 if k < c / 2 else 1 for k in range(c)]
        row = lambda y, gap, per=9: [((k % per - (min(per, c - k // per * per) - 1) / 2) * (w + gap), y + k // per * (d + 8), 0) for k in range(c)]
        behind_ = number(r"(\d+) m behind the (?!heroes)", how, 0)
        if "replacing the" in how:                           # a new unit in the place of the one that goes out
            at = [us[i]["at"][j] for j in js]
        elif to == "reserve" and u["k"] == "line" and behind_:      # behind the middle of the line, on both sides of the lord
            y = first_line(us, away)[0] + behind_ + d / 2
            xs = [(-1 if k % 2 == 0 else 1) * (w / 2 + 8 + k // 2 * (w + 6)) for k in range(c)]
            rest = [(a, b) for a, x in enumerate(us) if x["k"] in ("shot", "gun", "hero") for b, p in enumerate(x["at"]) if (a, b) not in away and p[1] > 0]
            first = [quad(us[a]["at"][b], us[a]["w"], us[a]["d"]) for a, b in rest if us[a]["at"][b][1] < y]
            y = next((y + k / 2 for k in range(13) if all(apart(quad((x, y + k / 2, 0), w, d, .2), q) for x in xs for q in first)), y)      # who stands before them stays, who stands behind them steps back
            at = [(x, round(y, 1), 0) for x in xs]
            rest = [(a, b) for a, b in rest if us[a]["at"][b][1] >= y]
            step = max([y + d / 2 + 2 - (us[a]["at"][b][1] - us[a]["d"] / 2) for a, b in rest if us[a]["w"] and abs(us[a]["at"][b][0]) - us[a]["w"] / 2 < max(xs) + w / 2] + [0])
            for a, b in rest if step else ():
                p = us[a]["at"][b]
                taken.remove(quad(p, us[a]["w"], us[a]["d"]))
                us[a]["at"][b] = (p[0], round(p[1] + step, 1), p[2])
                taken.append(quad(us[a]["at"][b], us[a]["w"], us[a]["d"]))
        elif to == "second row" and u["k"] == "shot" and behind_:      # short range: right behind the gaps. Who stood there steps back, or aside when the words say beside
            back, lanes = first_line(us, away)
            y, turn = back + behind_ + d / 2, 15 if "angled" in how else 0
            at = [(lanes[0], y, 0)] if c == 1 else [(-w / 2 - 1, y, turn), (w / 2 + 1, y, -turn)] if abs(lanes[0]) < 2 else [(x, y, 0) for x in sorted(lanes[:2])]
            near, far = ({n_ for n_ in {x["n"] for x in us} for t in re.findall(rf"\b{word_} the ((?:[^,.;]|, and )*)", how) if any(same_unit(w_, n_) for w_ in named(t)[0])} for word_ in ("beside", "ahead of"))
            rest = [(a, b) for a, x in enumerate(us) for b in range(x["c"]) if (a, b) not in away and (x["k"] in ("shot", "gun", "lord") or x["k"] == "hero" and x["at"][b][1] > back) and x["n"] not in near and abs(x["at"][b][0]) < 100 and x["at"][b][1] > back - 4]
            room = number(r"(\d+) m ahead of", how, 4)
            tops = [us[a]["at"][b][1] - us[a]["d"] / 2 - (room if us[a]["n"] in far else 4) for a, b in rest if us[a]["n"] in far or us[a]["k"] in ("shot", "lord")]
            step = max(0, y + d / 2 - min(tops)) if tops else 0
            blocks_ = [quad(p, w, d, 1.5) for p in at]
            for a, b in rest:
                p = us[a]["at"][b]
                taken.remove(quad(p, us[a]["w"], us[a]["d"]))
                us[a]["at"][b] = (p[0], round(p[1] + step, 1), p[2])
            aside = [(a, b) for a, x in enumerate(us) if x["n"] in near for b, p in enumerate(x["at"]) if (a, b) not in away and not all(apart(quad(p, x["w"], x["d"]), q) for q in blocks_)]
            for a, b in aside:
                taken.remove(quad(us[a]["at"][b], us[a]["w"], us[a]["d"]))
            twins = {}                                      # both sides stay the same where the ground allows it
            for a, b in rest:
                x, p = us[a], us[a]["at"][b]
                if (a, b) in twins:
                    x["at"][b] = twins[a, b]
                    continue
                other = next((e for a_, e in rest if a_ == a and e > b and p[0] and abs(x["at"][e][0] + p[0]) < .2 and abs(x["at"][e][1] - p[1]) < 5 and (a, e) not in twins), None)
                full = taken + blocks_
                two = pair_spot(full, x["w"], x["d"], p, .5) if other is not None else None
                if two:
                    x["at"][b], twins[a, other] = two
                    taken += full[-2:]
                else:
                    x["at"][b] = spot(full, x["w"], x["d"], p, .5)
                    taken.append(quad(x["at"][b], x["w"], x["d"]))
            edge = max(p[0] for p in at) + w / 2 + 3
            for a, b in aside:
                x, p = us[a], us[a]["at"][b]
                x_ = (-1 if p[0] < 0 else 1) * (edge + x["w"] / 2)      # beside, or as little behind as the infantry on the flanks allows
                x["at"][b] = next((q for q in ((round(x_, 1), round(y + k, 1), 0) for k in range(0, 40, 2)) if all(apart(quad(q, x["w"], x["d"], 1), z) for z in taken + blocks_)), None) or spot(taken + blocks_, x["w"], x["d"], (x_, y, 0))
                taken.append(quad(x["at"][b], x["w"], x["d"]))
        elif to == "hidden" and forest:                      # the whole group goes deeper into the corner
            dx, dy = -26, 34
            at = [(us[i]["at"][j][0] + dx, us[i]["at"][j][1] + dy - (8 if u["k"] == "shot" else 0), 0) for j in js]
        elif to == "hidden":                                 # a wood on the left flank, one behind the other
            troops = [(a, len(x)) for (a, _), x in hidden if us[a]["k"] not in ("hero", "lord")]
            before = sum(x for a, x in troops[:[a for a, _ in troops].index(i)]) if u["k"] not in ("hero", "lord") else 0
            edge = max([abs(p[0]) + x["w"] / 2 for a, x in enumerate(us) if x["k"] != "air" for b, p in enumerate(x["at"]) if (a, b) not in away] + [60])
            at = [(-(edge + 62), -6 + (before + k) * 19, 0) for k in range(c)]
            if u["k"] in ("hero", "lord"):                   # beside the middle of the largest unit that hides with them, one behind the other
                people, big = [(a, x) for (a, _), js_ in hidden if us[a]["k"] in ("hero", "lord") for x in js_], max(range(len(troops)), key=lambda q: troops[q][1])
                first = sum(x for _, x in troops[:big])
                chief = [p for p in people if us[p[0]]["k"] == "lord"]      # the lord in the middle of his heroes
                people = [p for p in people if p not in chief]
                people = people[:len(people) // 2] + chief + people[len(people) // 2:] if chief else people
                at = [(-(edge + 24), -6 + (first + (troops[big][1] - 1) / 2) * 19 + (people.index((i, j)) - (len(people) - 1) / 2) * 9.5, 0) for j in js]
        elif to == "rear" and BATTERIES(u["n"]):
            y = min(us[i]["at"][j][1] for j in js)
            at = row(y, number(r"(\d+) m apart", how, 15))
        elif to == "front" and u["k"] in ("hero", "lord") and "ahead of the reserve" in how:      # they wait alone in front of infantry that holds back
            near = next((us[a]["at"][b] for a, b in ids if us[a]["k"] in ("hero", "lord") and re.search(rf"(?:within \d+ m of|side of the) {re.escape(us[a]['n'])}\b", how)), None)
            m = number(r"(\d+) m (?:off|of|on either side)", how, 0)
            last_ = max([us[a]["at"][b][0] for a, b in ids if us[a]["k"] in ("hero", "lord")] + [0])
            at = [(near[0] - m, -10, 0), (near[0] + m, -10, 0)] if near and c == 2 else [(near[0] + m - 1, -10, 0)] if near else [(last_ + m, -10, 0)] if " off " in how else [(-5 if "beside" in how else 0, -10, 0)]
        elif to == "front" and u["k"] == "hero":
            at = [(p[0], p[1], 0) for p in (AHEAD[2:] + AHEAD[:2])[:c]] if c < 3 else row(-10, 20)
        elif to == "front":
            back = number(r"back (\d+) m", how, 0)
            at = row(12, number(r"(\d+) m gaps", how, 15))
            at = [(x, y + (back if back and k in (0, c - 1) else 0), (-24 if not k else 24) if back and k in (0, c - 1) else 0) for k, (x, y, _) in enumerate(at)]
            new = [quad(p, w, d) for p in at]
            for a, x in enumerate(us):                       # infantry that stands in the way of the wider line closes up at its ends
                for b, p in enumerate(x["at"]):
                    if x["k"] == "line" and a != i and (a, b) not in away and not all(apart(quad(p, x["w"], x["d"]), q) for q in new):
                        taken.remove(quad(p, x["w"], x["d"]))
                        s_ = -1 if p[0] < 0 else 1
                        x["at"][b] = spot(taken + new, x["w"], x["d"], (s_ * (max(q[0] for z in new for q in z) + x["w"] / 2 + 6), 32, s_ * 24))
                        taken.append(quad(x["at"][b], x["w"], x["d"]))
        elif to in ("both flanks", "left flank", "right flank") and u["k"] in ("line", "hero"):
            side = [-1] * c if to == "left flank" else [1] * c if to == "right flank" else side
            shut_, n_ = bool(re.search("closed|behind", how)), {-1: 0, 1: 0}
            at = []
            for s_ in side:
                at.append((s_ * (bx + d / 2 + 9), mid + (2 if shut_ else -10), s_ * (90 if shut_ else 62)) if not n_[s_] else (s_ * (w / 2 + 5), by1 + 20, 0))
                n_[s_] += 1
        elif to in ("both flanks", "left flank", "right flank"):          # shooters who go forward on a flank
            at = [(s_ * (FARTHEST - 35 - 46 * side[:k].count(s_)), -64, -s_ * 28) for k, s_ in enumerate(side)]
        elif to == "rear":                                   # guards of the guns
            m = number(r"within (\d+) m", how, 10) * .6
            at = [(14, by1 + 8, 0)] if c == 1 and "inside" in how else [(s_ * bx * .62, by1 + m + d / 2 + 4, 0) if "behind" in how else (s_ * (bx + d / 2 + m), mid, s_ * 90) for s_ in side]
        elif to == "centre" and u["k"] == "lord":            # the words of the army and of this enemy give the same distance
            at = [us[i]["at"][j] for j in js]
        elif to in ("second row", "centre"):
            lord = next(x for x in us if x["k"] == "lord")["at"][0]
            m = number(r"(\d+) m (?:away )?from", how, 0)
            at = [(lord[0] + m, lord[1], 0)] if m and c == 1 else [(x + lord[0], y, 0) for x, y, _ in row(lord[1] + 14, 4)]
        elif to == "reserve":
            m = number(r"(\d+) m (?:back|behind)", how, 40)
            if re.search("behind (?:the )?heroes", how) and "beside" in how:
                wide_ = max(abs(us[a]["at"][b][0]) + us[a]["w"] / 2 for a, b in ids if us[a]["k"] == "line" and us[a]["at"][b][1] < 60 and "eserve" in next(r_["to"] for (a_, r_), js_ in todo if a_ == a and b in js_))
                at = [((-1 if k % 2 == 0 else 1) * (wide_ + 6 + w / 2 + k // 2 * (w + 6)), -10 + m, 0) for k in range(c)]
            elif re.search("behind (?:the )?heroes", how):
                at = row(-10 + m, 6, 2 if c == 4 else 3)
            else:
                closer |= m > 40 or "beyond" in how
                at = row(max(by1, max([p[1] for x in us if x["k"] in ("shot", "gun") for p in x["at"]] + [0])) + min(m, 40), 10)
        else:                                                # air
            after = number(r"(\d+) m behind", how, 24 if "behind" in how else 0)
            closer |= bool(re.search(r"1\d\d m |200 m |Vanguard|Fan out|Split", how))
            if after:
                y = min(lead[0] + after, 50 if forest else 34)
                at = [(-86, y, 0), (86, y, 0)] if c == 2 else row(y, 26, 4)
            else:
                pairs = [[(-1) ** (k + 1) * -1 for k in range(c)], [k // 2 for k in range(c)]]
                x0 = min(FARTHEST - w / 2, max(96, max([abs(p[0]) + x["w"] / 2 for x in us if x["k"] in ("line", "shot") for p in x["at"]] + [0]) + w / 2 + 8))
                y0 = -46 if "ahead" in how else -26
                at = [((-1 if not k % 2 else 1) * (x0 - (k // 2 % 2) * (w + 8)), y0 + (k // 4) * (d + 6), 0) if not (c % 2 and k == c - 1) else (0, y0 - 14, 0) for k in range(c)]
                lead[0] = max(lead[0] if lead[0] > 0 else -99, max(p[1] for p in at) + d / 2)
        for j, p in zip(js, at):
            tight = to == "reserve" and u["k"] == "line" and behind_ and all(apart(quad(p, u["w"], u["d"], .1), q) for q in taken)
            u["at"][j] = p if tight else spot(taken, u["w"], u["d"], p)
            taken += [quad(p, u["w"], u["d"])] * bool(tight)
            ids.append((i, j))
    if hidden:
        ps = [(us[i]["at"][j], us[i]) for (i, _), js in hidden for j in js]
        x0, x1, y0, y1 = min(p[0] - max(u["w"], 8) / 2 for p, u in ps), max(p[0] + max(u["w"], 8) / 2 for p, u in ps), min(p[1] - max(u["d"], 8) / 2 for p, u in ps), max(p[1] + max(u["d"], 8) / 2 for p, u in ps)
        forest = [round(v, 1) for v in (x0 - 5, y0 - 6, x1 - x0 + 10, y1 - y0 + 12)]
    return ids, forest, closer, [(i, js, r) for (i, r), js in todo]


# ---- who stands where. One source for the table under the map, the map and the steps of a battle. The advice against the chosen enemy comes first,
# then the places of this army, then the formation table of the brief. What nobody has written is marked, and the map shows our own place
FORM = table(5, "Unit")
ENEMY, GUNS = {}, {}                                        # enemy unit -> its races; race -> {unit: longest shot}
last, RARE = {}, {}                                         # a split file goes on where the part before it stopped: race -> its last heading, race -> units without an ordinary building
for f, t in sorted(DATA.items()):
    m = re.search(r"^# (.+?) as an opponent", t, re.M)
    if m:
        rare = RARE.setdefault(m[1], set())
        rare |= {n.strip() for l in t.split("\n") if l.startswith("- no ordinary building") for n in re.split(r", (?![^(]*\))", l.split(": ", 2)[-1])}
        part = t.split("\n## Units\n")[1].split("\n## ")[0] if "\n## Units\n" in t else t.split("\n## ")[0] if last.get(m[1]) == "Units" else ""
        last[m[1]] = (re.findall(r"^## (.+)$", t, re.M) or [last.get(m[1])])[-1]
        for l in t.split("\n"):
            c = cells(l) if l.startswith("|") else []
            if len(c) > 10 and c[0] not in ("Unit", "Name", "Lord", "Hero") and not set(c[0]) <= {"-", ":"}:
                ENEMY.setdefault(c[0], set()).add(m[1])
                r = [int(x) for x in re.findall(r"(?:^|: )(\d+) m,", c[-2])]
                if r and l in part and c[0] not in rare:
                    GUNS.setdefault(m[1], {})[c[0]] = max(r)
                elif r:
                    GUNS.setdefault("*", {})[c[0]] = max(r)
for race, stem in (("High Elves", "units_high_elves"), ("Dwarfs", "units_dwarfs")):
    home_ = set()
    for f, t in DATA.items():
        if re.fullmatch(stem + r"(_\d)?", f):
            head = []
            for l in t.split("\n"):
                c = cells(l) if l.startswith("|") else []
                head = c if c and c[0] == "Unit" else head
                if c and c != head and head and c[0][:1] not in "-:":
                    n = re.sub(r" \[(?:T|CHECK)\]", "", c[0])
                    if head[-1].startswith("First building"):
                        home_.add(n)
                        ENEMY.setdefault(n, set()).add(race)
                    if "Range" in head and n in home_:
                        GUNS.setdefault(race, {})[n] = max(GUNS.get(race, {}).get(n, 0), int(float(c[head.index("Range")])))
OWNUNITS = {n: {n} for n in [*NUM, *chars]}                  # words in a text -> names of our own units
for n in chars:
    OWNUNITS.setdefault(n.split()[0], {n}) if n.split()[0] not in getattr(L, "NO_NICK", ()) and n in L.GROUPS["Front"] + L.GROUPS["Second row"] and " " in n else None
for a, b in getattr(L, "NICK", {}).items():                 # one name, or several when the word means more than one unit
    OWNUNITS[a] = {b} if isinstance(b, str) else set(b)
for n in list(OWNUNITS):
    if n == "Slayers":                                      # "Slayer" alone is a word for half of the army
        continue
    if n.endswith("s") and f"{n}s" not in OWNUNITS:
        OWNUNITS.setdefault(n[:-1], OWNUNITS[n])
    else:
        OWNUNITS.setdefault(n + "s", OWNUNITS[n])
NICK_FOE = getattr(L, "NICK_FOE", {})
FOEWORDS = {n: r for n, r in ENEMY.items() if n not in OWNUNITS and n not in ("Master", "Engineer")} | {a: ENEMY[b] if isinstance(b, str) else type(ENEMY[b[0]])(x for n in b for x in ENEMY[n]) for a, b in NICK_FOE.items()}      # these two are also words in our own abilities
FOEWORDS |= {n + "s": r for n, r in FOEWORDS.items() if n[-1] not in "s)" and n + "s" not in FOEWORDS and n + "s" not in OWNUNITS}
WORDS = re.compile(r"(?<![\w'])(" + "|".join(re.escape(n) for n in sorted([*OWNUNITS, *FOEWORDS], key=len, reverse=True)) + r")(?![\w])(?!'s )(?! \((?=[A-Z][a-z]+ Guns\)|Blasting|Troll))")


def named(text):
    """Names in a text: (our own units, enemy units), in their order."""
    mine, theirs = [], []
    for m in WORDS.finditer(text.replace("Pit of Shades", "")):
        (theirs if m[1] in FOEWORDS else mine).append(m[1])
    return mine, theirs


MINE_ = "|".join(re.escape(n) for n in sorted(OWNUNITS, key=len, reverse=True))
CUT = re.compile(rf"(?<=[.;])(?<!vs\.) |(?<=,) (?=and (?:(?:{MINE_}) |[a-z]+ing ))|(?<=,) (?=(?:{MINE_}) (?:fires?|stands?|holds?) )")      # "a, b, and c" stays whole, "..., and Organ Guns stay ..." does not


NUMBERS = {w: k for k, w in enumerate(("One", "Two", "Three", "Four", "Five", "Six"), 1)}
AMOUNT = "|".join([r"\d+", *NUMBERS, *(w.lower() for w in NUMBERS)])
PART = r"outer|cent(?:ral|re)|front|rear|first-line|second-wave|other"      # words for a part of the units of one kind
COUNTS = re.compile(rf"(?<!tier )(?<!replacing the )(?<!speed-)\b({AMOUNT}) ((?:(?:{PART}|standard|spread|spaced|flaming|magical|fast|shielded|unshielded|Stalking|Ironbeard-boosted|Vampireslayer|Dig In!) )*)({MINE_})(?![\w])(?! \()")
number_of = lambda w: int(w) if w.isdigit() else NUMBERS[w.capitalize()]
have_ = lambda w, us: sum(u["c"] for u in us if same_unit(w, u["n"]) or base(u["n"]) in OWNUNITS[w] or u["n"].startswith(w + " (Malakai"))


def stale(c, us):
    """Numbers in a sentence that are not true for this army: "2 Cannons" when a swap has changed their number. A part of the units, such as "2 outer Longbeards", can be fewer."""
    out = []
    if any(x in c for x in getattr(L, "COUNT_OK", ())):
        return out
    if PARTS and re.search(r"\b(?:the reserve (?!Brimstone|Gyro|Thunderbarge)[A-Z]|stands? in reserve)", c) and not any(p[1] > 100 for u in us if kind(u["n"]) == "line" for p in u.get("at") or ()):
        out.append("somebody in reserve, but nobody is left there")      # "the reserve Longbeards seals rear threats", when a swap has taken them out
    for m in COUNTS.finditer(c):
        k, have = number_of(m[1]), have_(m[3], us)
        if k != have and sum(number_of(x[1]) for x in COUNTS.finditer(c) if x[3] == m[3]) != have and (k > have or not re.search(PART, m[2]) and not re.search("outer|behind|wave|two units|hold the front", c, re.I)):
            out.append(f"{m[0]}, the army has {have}")
    for w in {m[3] for m in COUNTS.finditer(c)} if re.search("first[- ]line", c) else ():      # first line and second wave together
        parts = [number_of(m[1]) for m in COUNTS.finditer(c) if m[3] == w]
        if sum(parts) > have_(w, us) > 0:
            out.append(f"{sum(parts)} {w} in all lines, the army has {have_(w, us)}")
    return out


ONLY_NAMES = re.compile(rf"(?:.*(?:while|before|;|:) )?(?:(?:the|both|two|three|four|five|six|\d+|{MINE_}),? ?)+$", re.I)


def clauses(text):
    out = []
    for c in (c.strip() for c in CUT.split(text)):
        if c and out and PARTS and out[-1].endswith(",") and ONLY_NAMES.match(out[-1]):      # "Thunderers, Trollhammers, and Organ Guns shred the lanes": a list of names is no clause
            out[-1] += " " + c
        elif c:
            out.append(c)
    return out


def joined(cs):
    """Clauses back to a text with a clean beginning and end."""
    t = " ".join(cs).strip()
    t = re.sub(r"^and ", "", t).replace("; and ", "; ").rstrip(" ,;")
    return (t[0].upper() + t[1:] if t else "") + ("." if t and t[-1] not in ".!?" else "")


same_unit = lambda word, n: base(n) in OWNUNITS[word] or n in OWNUNITS[word]
there = lambda word, us: any(u["c"] and same_unit(word, u["n"]) for u in us)
absent = lambda c, us: [w for w in named(c)[0] if not there(w, us) and not re.search(rf"before {re.escape(w)} unlock", c)]      # our own units a sentence names that this army does not have
PLACEWORD = re.compile(r"Chevron|front|\btips?\b|flank|shieldwall|wall\b|[Hh]idden|\bRear\b|ahead of|behind|centre")
ZONE = {"front": "Front", "second row": "Second row", "rear": "Rear", "flank": "Flanks", "air": "Air"}


DEPENDS = lambda c: c[0].islower() and not re.match("and [A-Z]", c) and re.search(r"\b(?:its|his|their|they|it|he)\b", c)      # "its radius" says nothing without the part of the sentence before it


def fits(text, us, chevron, n="", race_=""):
    """The part of a text that is true for this army: no unit that is not there, no Chevron where there is none, no units of another race, and with n nothing that is only about another unit."""
    keep, before = [], True                                 # before = the part of the sentence before this one stands
    for c in clauses(text):
        if "Chevron" in c and not chevron:                  # a bracket can go alone, the rest of the sentence stays whole
            c = re.sub(r" \([^()]*Chevron[^()]*\)", "", c)
        mine, theirs = named(c)
        out = (stale(c, us) or race_ and theirs and not any(race_ in FOEWORDS[w] for w in theirs) or absent(c, us) or re.search("Chevron|between the (?:two )?tips" + ("|V-(?:tip|gap|pair)" if PARTS else ""), c) and not chevron
               or n and mine and not any(same_unit(w, n) for w in mine) and WORDS.match(re.sub(r"^(?:and |while |[Ss]tandard |The |(?:One|Two|Three|Four|Five|Six) (?:central |outer )?)+", "", c))
               or not before and DEPENDS(c))
        before = not out
        if before:
            keep.append(c)
    t = joined(keep)
    return t if len(t.split()) > 3 else ""                  # two words left of a sentence are no reason


def in_step(aid, n, name):
    """Where a unit stands in the words of his step against this enemy: "the Lord anchors the centre behind 4 spread Ironbreakers"."""
    r = next((r for r in cb.extra["Step against"] if r["name"] == name and OWN(r["army"])[0] == aid), None)
    m = r and re.search(rf"(?:^|, |\bwhile |\band )((?:the )?{re.escape(n)} (?:anchors|supports|holds|hold|stands?|waits?)\b(?:[^,.;(]|\([^)]*\))*?)(?= while | and the |[,.;]|$)", r["do"])
    return joined([m[1]]) if m else ""


VERB = re.compile(r"\b(?:stands?|forms?|waits?|refuses?|anchors?|holds?|hides?|deploys?|advances?|guards?|leads?|deployed)\b")


def pieces(how):
    """The words about a front line, one piece for each subject: "Four Ironbreakers form ...", "Belegar Ironhammer stands ...", "two Hammerers wait ..."."""
    out = []
    for x in re.split(r"(?:;|,)? while (?=[a-z]* ?[A-Z])|; |, (?:and )?(?=(?:two|the|all|a) [A-Z]|[A-Z][a-z]+ )", how.rstrip(".")):
        if out and not VERB.search(out[-1]):                # "Belegar Ironhammer, King Lunn Ironhammer, and Halkenhaf Stonebeard stand": a list has one verb
            out[-1] += ", " + x
        else:
            out.append(x)
    return [re.sub(r", (?=[^,]+$)", ", and ", x, count=1) if re.match(r"[A-Z][\w ]+, [A-Z][\w ]+, [A-Z][\w ]+ (?:stand|wait|hold)", x) else x for x in out if x]


def rows_of(aid, us, groups, sent, chevron, new=(), race_="", name=""):
    """The table: [{u: {unit: its copies}, z: zone, h: how, w: why, s: source, job}]. sent = [(unit, copies, row of the strategist, source)] of moved()."""
    out, gone = [], {(i, j) for i, js, _, _ in sent for j in js}
    zone = {i: g for g, l in groups.items() for i in l}
    guns = sum(u["c"] for u in us if BATTERIES(u["n"]))
    away = {i for i, js, r, _ in sent if us[i]["k"] == "line" and r["to"].lower() != "front" and "in front" not in r["how"] and not any(j for j in range(us[i]["c"]) if (i, j) not in gone)}
    alone_ = bool(away) and not any(us[i]["k"] == "line" and zone[i] == "Front" and i not in away and us[i]["c"] for i in range(len(us)) if i in zone)      # no infantry is left in front
    for i, js, r, src in sent:
        out.append({"i": i, "at": sorted(js), "z": r["to"].lower(), "h": joined([r["how"]]), "w": "" if r["why"] in getattr(L, "LEFT_OUT", {}) else r["why"], "s": src})
    for i, u in enumerate(us):
        left = [j for j in range(u["c"]) if (i, j) not in gone]
        if not left:
            continue
        n, job, why = u["n"], html.unescape(re.sub(r"<[^>]+>|which\?", "", u["job"])), html.unescape(re.sub(r"<[^>]+>|which\?", "", u["why"]))
        e = {"i": i, "at": left, "z": {"Front": "front", "Second row": "second row", "Rear": "rear", "Flanks": "flank", "Air": "air"}.get(zone[i], "hidden"), "h": "", "w": "", "s": "ours"}
        if i in new and u["k"] == "line" and e["z"] == "front" and min(p[1] for p in u["at"]) > 45:      # it took the place of a unit that waits behind the line
            e["z"] = "flank" if min(abs(p[0]) for p in u["at"]) >= 60 else "reserve"
        general = next((r for r in FORM if r[0] == n), None) or next((r for r in FORM if any(same_unit(w, n) for w in named(r[0])[0])), None)
        most = int(m[1]) if general and (m := re.search(r"\((\d) units\)", general[0])) else 99
        g = getattr(L, "PLACE_FROM_GROUP", {}).get((aid, n))
        own, line = own_place(aid, n), line_of(aid)
        front = zone[i] == "Front" and line and (chevron or line["shape"] != "Chevron")
        piece = next((x for x in pieces(line["how"]) if (m := VERB.search(x)) and any(same_unit(w, n) for w in named(x[:m.start()])[0])), "") if line and aid in SET else ""
        mine_ = " ".join(x for x in re.split(r"(?<=\.) (?=[A-Z])|(?<=,) (?=and the [A-Z][a-z]+ holds )", line["how"]) if any(same_unit(w, n) for w in named(re.split(r"\bstands?\b|, kept\b|\bforms?\b|\bhold\b|side by side|\bin two\b|\bin the first\b", x)[0])[0])) if line else ""      # the whole sentences that are about this unit
        said_ = (joined([mine_]) if not absent(mine_, us) else fits(mine_, us, chevron)) if front and u["k"] != "shot" and (u["k"] != "line" or len(left) == u["c"] and u["c"] == sum(x["c"] for x in standard_[aid] if x["n"] == n)) else ""
        def beside(t):                                      # no place beside a unit that hides or stands with the guns now
            keep, ok = [], True
            for c in clauses(t):
                ok = not any(same_unit(w, us[k]["n"]) for w in named(c)[0] for k in away if k != i) and (ok or not DEPENDS(c))
                keep += [c] * ok
            return " ".join(keep)
        if own:
            whole = len(left) == sum(c for c, _ in cb.counted(own["units"])) or not re.search(rf"\b(?:{AMOUNT}) units\b", own["how"])      # "Two units in the first line" is wrong when some have left
            e.update(z=own["to"].lower(), h=fits(beside(own["how"]), us, chevron) if whole else "", w=fits(beside(own["why"]) if whole else "", us, chevron, "", race_), s="rule")
            if not e["h"] and name:
                e["h"] = in_step(aid, n, name)
            if not e["h"] and general and ZONE[general[1]] == zone[i] and PLACEWORD.search(general[2]):
                e.update(h=joined([", ".join(x for x in general[2].split(", ") if chevron or "Chevron" not in x)]), w=e["w"] or fits(general[3], us, chevron, n, race_))
            if not e["h"] and beside(own["how"]) == " ".join(clauses(own["how"])):      # the place is his, only the number in the sentence is not true any more
                e["h"] = joined([job]) if chevron or "Chevron" not in job else ""
            if not e["h"]:
                e.update(s="ours", job=joined([job]) if chevron or "Chevron" not in job else "")
        elif piece and fits(joined([piece]), us, chevron) and not absent(piece, us):      # his words about the front line, only the piece about this unit
            e.update(h=joined([piece]), w=(fits(general[3], us, chevron, n, race_) if general and ZONE[general[1]] == zone[i] else "") or fits(why, us, chevron, "", race_), s="rule")
        elif said_:                                         # the front line in his own words, and only the sentence about this unit
            e.update(z="front", h=said_, w=(fits(general[3], us, chevron, n, race_) if general and ZONE[general[1]] == zone[i] else "") or fits(why, us, chevron, "", race_), s="rule")
        elif general and ZONE[general[1]] == zone[i] and u["c"] <= most and not (g and aid in SET and i not in new):
            how = general[2] if PLACEWORD.search(general[2]) and not (re.search(r"all (\d)", general[2]) and int(re.search(r"all (\d)", general[2])[1]) != guns) else ""
            how = ", ".join(x for x in how.split(", ") if chevron or "Chevron" not in x)
            e.update(h=joined([how or (job if chevron or "Chevron" not in job else general[2] if "Chevron" not in general[2] else "")]), w=fits(general[3], us, chevron, n, race_) or fits(why, us, chevron, "", race_), s="rule")
        elif g:
            c = next((c for c in cb.extra["Control group"] if OWN(c["army"])[0] == aid and c["name"].startswith(f"{g[0]},")), None)
            need(c and any(x == n for _, x in cb.counted(c["units"])), f"control group {g[0]} with {n} in {aid}")
            need(g[2] in c["use"], f"the words '{g[2]}' in control group {g[0]} of {aid}")
            e.update(z=g[1], h=joined([g[2]]), w=c["why"], s="rule")
        elif PLACEWORD.search(job) and (chevron or "Chevron" not in job) and i not in new:
            e.update(h=joined([job]), w=fits(why, us, chevron, "", race_), s="rule")
        elif chevron or "Chevron" not in job:
            e["job"] = joined([job])
        if alone_ and e["z"] == "front" and u["k"] in ("hero", "lord"):      # nobody has written where heroes stand when the line in front of them hides
            e.update(s="ours", h="", job=joined([job]) if chevron or "Chevron" not in job else "")
        out.append(e)
    order = ["front", "centre", "flank", "both flanks", "left flank", "right flank", "second row", "rear", "air", "reserve", "hidden"]
    kinds = ["line", "hero", "lord", "shot", "gun", "air"]
    rows_ = []
    for e in sorted(out, key=lambda e: (order.index(e["z"]), kinds.index(us[e["i"]]["k"]), e["i"], e["at"])):      # units with the same place and the same words share a row
        i, at = e.pop("i"), e.pop("at")
        same = next((x for x in rows_ if e["h"] and all(x.get(k) == e.get(k) for k in ("z", "h", "w", "s", "job"))), None)
        if same:
            same["u"].setdefault(i, []).extend(at)
        else:
            rows_.append({"u": {i: at}, **e})
    return rows_


own_place = lambda aid, n: next((r for r in cb.extra["Place of"] if OWN(r["name"])[0] == aid and cb.counted(r["units"])[0][1] == n), None)
line_of = lambda aid: next((r for r in cb.extra["Front line of"] if OWN(r["name"])[0] == aid), None)


def arrange(a, line):
    """Sets an army on the map by the words of Front line of and Place of: gaps, distances and who stands ahead. The metres he gives are used, the rest is ours. Units he does not name stay, or step aside."""
    us, how, m = a["u"], line["how"], lambda pat, d, t=None: number(pat, line["how"] if t is None else t, d)
    zone = {i: g for g, l in a["groups"].items() for i in l}
    own = {i: own_place(a["id"], u["n"]) for i, u in enumerate(us)}
    to = lambda i: own[i]["to"].lower() if own[i] else {"Front": "front", "Flanks": "flank"}.get(zone[i], "")
    foot = [i for i, u in enumerate(us) if u["k"] == "line" and to(i) == "front"]
    ahead = [i for i, u in enumerate(us) if u["k"] in ("hero", "lord") and to(i) == "front"]
    spots, w, d = [], max(us[i]["w"] for i in foot), max(us[i]["d"] for i in foot)
    n, gap, back = sum(us[i]["c"] for i in foot), m(r"(\d+) m (?:V-)?gaps?", 10), m(r"(\d+) m (?:back|behind)", 15)
    row = lambda c, y, g=gap: [((k - (c - 1) / 2) * (w + g), y, 0) for k in range(c)]
    lean = (w + d) / 2 * math.sqrt(.5)                      # half the width of a unit at 45 degrees
    tips = [0]
    if line["shape"] == "Chevron":                          # two pairs, the gap is the open lane between them
        x1 = gap / 2 + lean
        x2 = x1 + 2 * lean + .3
        tips = [-(x1 + x2) / 2, (x1 + x2) / 2]
        spots = [(-x2, 16, -45), (-x1, 16, 45), (x1, 16, -45), (x2, 16, 45)] + [(s_ * (x2 + lean + w / 2 * .92 + 4), 16 + m(r"angle (\d+) m back", 15), s_ * 24) for s_ in (-1, 1)]
    elif line["shape"] == "Refused flanks":
        spots = row(n, 14)
        spots = sorted(spots, key=lambda p: abs(p[0]))[:n - 2] + [(p[0], p[1] + back, 0) for p in sorted(spots, key=lambda p: -abs(p[0]))[:2]]
    elif line["shape"] == "Two lines":
        first = number_of(re.match(AMOUNT, how)[0]) if re.match(AMOUNT, how) else -(-n // 2)
        spots = row(first, 14) + row(n - first, 14 + d + back)
    else:
        spots = row(n, 14)
    need(len(spots) >= n, f"a place for {n} units in the front line of {a['id']}")
    spots = sorted(spots[:n] if n > 4 or line["shape"] != "Chevron" else spots[:4], key=lambda p: (p[1] > 20, p[0]))
    for i in foot:
        us[i]["at"], spots = spots[:us[i]["c"]], spots[us[i]["c"]:]
    blocks_ = [quad(p, us[i]["w"], us[i]["d"]) for i in foot for p in us[i]["at"]]
    edge, top = max(abs(q[0]) for b in blocks_ for q in b), min(q[1] for b in blocks_ for q in b)
    middle = [b for b in blocks_ if min(abs(q[0]) for q in b) < w / 2 + gap + lean]
    first_ = min(max(q[1] for q in b) for b in middle)      # rear of the first line in the middle
    last = max(max(q[1] for q in b) for b in middle)        # rear of the last line in the middle
    outer = max(blocks_, key=lambda b: max(abs(q[0]) for q in b))
    side_y, side_rear = sum(q[1] for q in outer) / 4, max(q[1] for q in outer)
    y = top - (12 if "10 to 15 m" in how else m(r"(\d+) m ahead", 10))
    pair = [i for i in ahead if us[i]["n"] in ("Gotrek", "Felix")]
    mid_ = re.search(r"([A-Z][\w' ]+?) stands? [^.,]*between the two tips", how)      # one hero in the middle, the other one on a tip
    if mid_ and len(tips) == 2:
        one = [i for i in ahead if mid_[1].endswith(us[i]["n"])]
        need(len(one) == 1 and len(ahead) == 2, f"who stands between the tips of {a['id']}")
        seat = {i: [(0 if i in one else tips[0], y, 0)] for i in ahead}
    elif "tips" in how and len(tips) == 2 and sum(us[i]["c"] for i in ahead) > 1:   # Gotrek and Felix share a tip
        at_ = [[(tips[0] + (-6, 6)[k], y, 0)] for k in range(len(pair))] if pair else []
        rest_ = [i for i in ahead if i not in pair for _ in range(us[i]["c"])]
        free_ = [(tips[k], y, 0) for k in range(2)][len(pair) // 2:]
        seat = dict(zip(pair, at_))
        for i, p in zip(rest_, free_):
            seat.setdefault(i, []).append(p)
    else:                                                    # side by side in the middle, the lord between his heroes
        rest_ = [i for i in ahead for _ in range(us[i]["c"])]
        lords = [i for i in rest_ if us[i]["k"] == "lord"]
        heroes = [i for i in rest_ if us[i]["k"] == "hero"]
        if not lords:                                       # the one whose aura has to reach both ends stands in the middle
            lords = [i for i in heroes if any(c[0] == a["id"] and c[1] == us[i]["n"] for c in getattr(L, "REACH_CLAIMS", []))]
            heroes = [i for i in heroes if i not in lords]
        rest_ = heroes[:len(heroes) // 2] + lords + heroes[len(heroes) // 2:]
        seat = {}
        for k, i in enumerate(rest_):
            seat.setdefault(i, []).append(((k - (len(rest_) - 1) / 2) * 12, y, 0))
    for i, ps in seat.items():
        us[i]["at"] = ps
    set_ = {*foot, *seat}
    taken = blocks_ + [quad(p, 0, 0) for i in seat for p in us[i]["at"]]
    wish = {}
    for i, u in enumerate(us):
        if i in set_:
            continue
        r, c, t = own[i], u["c"], own[i]["how"] if own[i] else ""
        both = [(-1 if k % 2 == 0 else 1, k // 2) for k in range(c)]
        if u["k"] == "line" and (to(i) == "both flanks" or not r and to(i) == "flank"):
            behind = m(r"(\d+) m behind", 15, t) if "behind" in t else 15 if re.search(rf"{re.escape(u['n'])} (?:held )?behind the (?:outer )?flanks", how) else 0
            wish[i] = [(s_ * (edge + max(0, u["w"] / 2 - 17) + k * (u["w"] + 4)), side_rear + behind + u["d"] / 2, 0) for s_, k in both] if behind else [(s_ * (edge + m(r"(\d+) m outside", 6, t) + u["w"] / 2 * (1 if t else .94) + k * (u["w"] + 4)), side_y + (0 if t else 10), 0 if t else s_ * 20) for s_, k in both]
        elif u["k"] == "gun" and to(i) == "flank":
            wish[i] = [(s_ * (edge + 12 + u["w"] / 2 + k * (u["w"] + 6)), 34, 0) for s_, k in both]
        elif r and to(i) in ("second row", "reserve", "centre"):
            y = (top if "tips" in t or "inner Chevron" in t else first_ if to(i) != "second row" else last) + m(r"(\d+) m behind", 15, t) + u["d"] / 2
            named_ = [x for x in us if x["k"] == "shot" and x is not u and re.search(rf"behind the (?:\d+ )?{re.escape(x['n'])}", t)]
            y = max([y] + [max(p[1] for p in x["at"]) + x["d"] / 2 + 4 + u["d"] / 2 for x in named_])
            g_ = m(r"(\d+) m gaps", 6, t)
            wish[i] = [(0, y, 0)] if c == 1 else [(s_ * (u["w"] / 2 + 8 + k * (u["w"] + g_)), y, 0) for s_, k in both] if "beside" in t else [((k - (c - 1) / 2) * (u["w"] + g_), y, 0) for k in range(c)]
    by_hand = a["id"] in L.MAPS
    size = lambda i: (max(us[i]["w"], 8), max(us[i]["d"], 8 if not us[i]["w"] else 0))

    def stand(i, ps):
        """Copies of a unit, in pairs left and right. The second of a pair mirrors the first if that ground is free."""
        out = []
        for k, p in enumerate(ps):
            if len(out) > k:
                continue
            two = pair_spot(taken, *size(i), p) if us[i]["k"] == "shot" and p[0] and k + 1 < len(ps) and abs(p[0] + ps[k + 1][0]) < .2 and p[1] == ps[k + 1][1] else None
            if two:
                out += two
                continue
            q = (-out[-1][0], out[-1][1], -out[-1][2]) if k % 2 and p[0] and abs(p[0] + ps[k - 1][0]) < .2 else None
            if q and all(apart(quad(q, *size(i), 1.5), x) for x in taken):
                taken.append(quad(q, *size(i)))
                out.append(q)
            else:
                out.append(spot(taken, *size(i), tuple(round(v, 1) for v in p)))
        us[i]["at"] = out
    mirrored = lambda ps: [p for pair_ in zip(sorted((p for p in ps if p[0] < 0), key=lambda p: -p[0]), sorted((p for p in ps if p[0] > 0), key=lambda p: p[0])) for p in pair_] + [p for p in ps if not p[0]]
    rest = [i for i in range(len(us)) if i not in set_]
    for i in sorted((i for i in rest if i in wish), key=lambda i: us[i]["k"] == "shot"):      # his own words first
        if us[i]["k"] != "shot" or not re.search("behind the (?:\\d+ )?Thunderers", own[i]["how"] if own[i] else ""):
            stand(i, mirrored(wish[i]) if len(mirrored(wish[i])) == len(wish[i]) else wish[i])
    if not by_hand:                                          # shooters in pairs behind the line, with the lord between them
        people_ = [i for i in rest if us[i]["k"] in ("lord", "hero") and i not in wish and zone[i] != "Rear"]
        for k, i in enumerate(people_):
            stand(i, [((0, 14, -14)[k], (first_ if line["shape"] != "Two lines" else last) + 16, 0)])
        for i in sorted((i for i in rest if us[i]["k"] == "shot" and i not in wish), key=lambda i: -us[i]["c"]):
            u, y = us[i], last + 10 + us[i]["d"] / 2
            stand(i, [(s_ * (u["w"] / 2 + 7 + k * (u["w"] + 5)), y, 0) if u["c"] - 2 * k - (s_ > 0) > 0 and not (u["c"] % 2 and 2 * k == u["c"] - 1) else (0, y + 14, 0) for k in range(-(-u["c"] // 2)) for s_ in (-1, 1)][:u["c"]])
    for i in (i for i in rest if i in wish and us[i]["k"] == "shot" and re.search("behind the (?:\\d+ )?Thunderers", own[i]["how"] if own[i] else "")):
        lead = max(p[1] + x["d"] / 2 for x in us if x["n"] == "Thunderers" for p in x["at"])
        stand(i, mirrored([(p[0], max(p[1], lead + 4 + us[i]["d"] / 2), 0) for p in wish[i]]))
    for i in (i for i in rest if by_hand and i not in wish and us[i]["k"] in ("shot", "lord", "line") or by_hand and i not in wish and us[i]["k"] == "hero" and zone[i] != "Rear"):
        stand(i, us[i]["at"])
    batteries = [i for i in rest if BATTERIES(us[i]["n"]) or zone[i] == "Rear" and us[i]["k"] == "hero"]
    low = max([p[1] + u["d"] / 2 for i, u in enumerate(us) if u["k"] in ("line", "shot", "lord") for p in u["at"] if abs(p[0]) - u["w"] / 2 < 75] + [0])
    high = min(p[1] - us[i]["d"] / 2 for i in batteries for p in us[i]["at"] if us[i]["k"] == "gun")
    for i in batteries:                                      # the guns step back when the rows in front of them need the ground
        us[i]["at"] = [(p[0], p[1] + max(0, low + 8 - high), p[2]) for p in us[i]["at"]]
        taken += [quad(p, *size(i)) for p in us[i]["at"]]
    if not by_hand:                                          # flyers: pairs on both sides of the front, the odd one ahead of the centre
        flat = [(i, j) for i in rest if us[i]["k"] == "air" and us[i]["n"] not in L.PLACES for j in range(us[i]["c"])]
        for k, (i, j) in enumerate(flat):
            us[i]["at"][j] = (0, top - 58, 0) if len(flat) % 2 and k == len(flat) - 1 else ((-1 if k % 2 == 0 else 1) * (min(edge, 120) * .75 + k // 2 * 36), top - 40, 0)
        for i in (i for i in rest if us[i]["k"] == "air" and us[i]["n"] in L.PLACES):
            us[i]["at"] = list(L.PLACES[us[i]["n"]][:us[i]["c"]])
    for u in us:
        u["at"] = [tuple(round(v, 1) for v in p) for p in u["at"]]


SET = set(L.MAPS) if getattr(L, "SET_BY_HAND", False) else set()      # armies whose map stands in the lord file, unit by unit, from the metres of the strategist. arrange() and moved() leave them alone


def by_words(a, us, rows_, forest):
    """The rows of Places against for an army that is set by hand. The briefs since Belegar give a metre and a neighbour in every row, so each kind of sentence has its place here.
    Returns the same as moved(). A sentence no rule knows stops the build: a unit must never stay where the words do not leave it."""
    todo, used, closer = [], {}, False
    for r in rows_:
        (c, n), = cb.counted(r["units"])
        i = next(i for i, u in enumerate(us) if u["n"] == n and u["c"])
        free = [j for j in range(us[i]["c"]) if j not in used.setdefault(i, set())]
        js = free[-c:]
        need(len(js) == c, f"{c} {n} to move in {a['id']}")
        used[i] |= set(js)
        todo.append(((i, r), js))
    stay = lambda how: re.match(r"Focus|Held on manual|Aligned directly|Steered directly|Directed onto", how)      # an order whom to shoot or to charge, no new ground
    todo_, order = [x for x in todo if id(x[0][1]) not in STAYS and not stay(x[0][1]["how"])], ["front", "rear", "both flanks", "left flank", "right flank", "second row", "centre", "hidden", "air", "reserve"]
    away = {(i, j) for (i, _), js in todo_ for j in js}
    taken = [quad(p, u["w"], u["d"]) for i, u in enumerate(us) for j, p in enumerate(u["at"]) if (i, j) not in away]
    line = [(u, p) for u in a["u"] for p in u["at"] if u["k"] == "line" and own_place(a["id"], u["n"]) and own_place(a["id"], u["n"])["to"] == "front" and p[1] < 100]
    arms = lambda: [(u, p) for u in us for p in u["at"] if u["k"] == "line" and u["n"] in {x["n"] for x, _ in line} and p[1] < 45] or line      # where the first line stands now
    rear = lambda: max([q[1] for u, p in arms() for q in quad(p, u["w"], u["d"], 0)] + [0])
    guns = [(p, u) for u in a["u"] for p in u["at"] if u["k"] == "gun" and p[1] > 30]
    bx, by = (max(abs(p[0]) + u["w"] / 2 for p, u in guns), sum(p[1] for p, _ in guns) / len(guns)) if guns else (0, 0)
    low = max([p[1] + u["d"] / 2 for p, u in guns] + [0])
    barge = lambda: next((u for u in us if u["n"] == "Thunderbarge" and u["c"]), None)
    m = lambda pat, d, t: number(pat, t, d)
    held = {}                                                # y of the flyers that wait, one row for each kind
    for (i, r), js in sorted(todo_, key=lambda x: (order.index(x[0][1]["to"].lower()), "Giant Slayers" in x[0][1]["how"] and us[x[0][0]]["n"] != "Giant Slayers", us[x[0][0]]["k"] != "hero", us[x[0][0]]["n"] != "Thunderbarge", us[x[0][0]]["n"] != "Gyrocopters (Brimstone Guns)")):
        u, to, how, c = us[i], r["to"].lower(), r["how"], len(js)
        w, d, side = u["w"], u["d"], [-1 if k % 2 == 0 else 1 for k in range(c)]
        inner = min([round(abs(p[0]), 1) for _, p in arms()] + [999])
        flat = not any(p[2] for _, p in arms())
        at = None
        if to == "front" and "25 m gaps" in how:             # 25 m of air between all of them. The arms keep their angle when he speaks of the Chevron
            half_, t_ = ((w + d) / 2 * math.sqrt(.5), 45) if "Chevron" in how else (w / 2, 0)
            at = [(s_ * (12.5 + half_), 16, -s_ * t_) for s_ in (-1, 1)] + [(s_ * (37.5 + 3 * half_), 16, s_ * t_) for s_ in (-1, 1)]
        elif to == "front" and "Pushed" in how:              # forward, and squared to the enemy: the angle goes
            step = m(r"Pushed (\d+) m forward", 10, how)
            at = [(s_ * (abs(x) + (4 if abs(x) > inner else 0)), 16 - step, 0) for s_, x in zip((-1, -1, 1, 1), sorted((p[0] for _, p in line), key=lambda x: (x > 0, abs(x))))]
        elif to == "rear" and "2x3" in how:                 # three rows of two, 5 m between them, room for the engineer in the middle
            at = [(s_ * 24, 61 + 15 * ["Front", "Middle", "Back"].index(how.split()[0]), 0) for s_ in side]
        elif to == "rear" and "front row of" in how.lower() and u["k"] == "gun":
            top = [p for p in u["at"]]
            y = (rear() + 15 + d / 2 if "behind Ironbreakers" in how else 16 + m(r"(\d+) m behind the front line", 55, how)) if "directly in front" not in how else min(p[1] for x in us if x["n"] == "Cannons" for p in x["at"]) - 25
            at = [(s_ * 22.5, y, 0) for s_ in side]
        elif to == "rear" and "each outer corner" in how:
            at = [(s_ * (bx + w / 2 * .71 + 4), y, s_ * (45 if y < by else 135)) for y in (by - 20, by + 20) for s_ in (-1, 1)]
        elif to == "rear" and "Two in front" in how:
            at = [(s_ * 20, 16, 0) for s_ in (-1, 1)] + [(s_ * (bx + d / 2 + 4), by, s_ * 90) for s_ in (-1, 1)]
        elif to == "rear" and "inside the 2x2" in how:
            at = [(s_ * (w / 2 + 6), by, 0) for s_ in side]
        elif to == "rear" and "10 m behind the rear" in how:
            at = [(s_ * (w / 2 + 2), low + 10 + d / 2, 0) for s_ in side]
        elif to in ("rear", "both flanks") and re.search("beside|outside the left and right|both sides of the 2x2|artillery box", how):
            off, turn = m(r"(\d+) m (?:beside|outside)", 2 if re.search("tight|directly", how) else 5, how), 30 if "30 degrees" in how else 62 if "angled outward" in how else 90
            reach_ = abs(w / 2 * math.cos(math.radians(turn))) + abs(d / 2 * math.sin(math.radians(turn)))
            edge = max([bx] + [abs(p[0]) + u_["w"] / 2 for u_ in us for p in u_["at"] if "beside the two Ironbreakers" in how and u_["n"] == "Ironbreakers" and p[1] > 40])
            at = [(s_ * (edge + off + reach_), by, s_ * turn) for s_ in side]
        elif to in ("both flanks", "left flank", "right flank") and "outside the" in how:
            edge = max(abs(q[0]) for x, p in arms() for q in quad(p, x["w"], x["d"], 0))
            s1 = {"left flank": -1, "right flank": 1}.get(to)
            at = [((s1 or s_) * (edge + m(r"(\d+) m outside", 20, how) + w / 2), 16 + 14 * (k // 2 if not s1 else k), 0) for k, s_ in enumerate(side)]
        elif to == "both flanks" and "behind the outer" in how:
            x_ = max(abs(p[0]) for _, p in arms())
            at = [(s_ * x_, rear() + m(r"(\d+) m behind", 15, how) + d / 2, 0) for s_ in side]
        elif to == "second row" and u["k"] in ("hero", "lord") and re.search("moved-up Giant Slayers line", how):      # he goes with their line and keeps his place in it
            at = [(u["at"][j][0], next(p[1] for x in us if x["n"] == "Giant Slayers" for p in x["at"]), 0) for j in js]
        elif to == "second row" and u["k"] in ("hero", "lord"):
            x_ = 0 if flat or u["k"] == "lord" else inner
            y = (rear() + m(r"(\d+) m behind", 10, how) if flat or u["k"] == "lord" else 22 + m(r"(\d+) m behind", 10, how))
            left = u["n"].startswith("King Lunn") or c > 1
            at = [((-x_ if (left if c == 1 else k == 0) else x_) or (12 if u["k"] == "hero" else 0), y, 0) for k in range(c)]
        elif to == "second row" and "wo staggered rows" in how:
            one = [(-w - .6, 40, 0), (0, 40, 0), (w + .6, 40, 0)] if c == 5 else [(x * (w / 2 + .6), 40, 0) for x in (-3, -1, 1, 3)]
            at = one + [(s_ * (w / 2 + .6), 50, 0) for s_ in (-1, 1)] if c == 5 else one + [(s_ * (w + 1.2), 50, 0) for s_ in (-1, 1)]
        elif to == "second row" and "ingle staggered line" in how:
            at = [(x * (w / 2 + .6), 40 + (4 if abs(x) == 3 else 0), 0) for x in (-3, -1, 1, 3)][:c]
        elif to == "second row" and re.search("Doomseekers", how):
            y = max(p[1] + x["d"] / 2 for x in us if x["n"] == "Doomseekers" for p in x["at"]) + m(r"(\d+) m behind", 15, how) + d / 2
            if "and Giant Slayers" in how:
                y = max(p[1] + x["d"] / 2 for x in us if x["n"] == "Giant Slayers" for p in x["at"]) + m(r"(\d+) m behind", 15, how) + d / 2
            old = [(s_ * m(r"(\d+) m from the middle", 0, how), 0, 0) for s_ in side] if "from the middle" in how else u["at"] if c == u["c"] else [(s_ * (w / 2 + 2), 0, 0) for s_ in side]
            at = [(p[0], y, p[2]) for p in old]
        elif to == "second row" and c == 1 and re.search(r"beside the (?:\w+ )?Thunderers", how):      # next to the one that stands nearest to the middle, on the side of the middle
            x_, y = min((p for x in us if x["n"] == "Thunderers" for p in x["at"]), key=lambda p: abs(p[0]))[:2]
            wide = next(x["w"] for x in us if x["n"] == "Thunderers")
            at = [(x_ + (1 if x_ < 0 else -1) * (wide / 2 + w / 2 + .6), y, 0)]
        elif to == "second row" and re.search(r"\d+ m behind", how):
            n_, middle_ = m(r"(\d+) m behind", 15, how), re.search("center|centre|two visible", how)
            y = (rear() + n_ + d / 2 if u["k"] == "line" or flat else 16 + n_ + d / 2 + 1.6)
            tip = sum(abs(p[0]) for _, p in arms()) / len(arms()) if not flat else w / 2 + 2
            at = [(0, y, 0)] if c == 1 else [(s_ * (w / 2 + .6 if middle_ else tip), y, 0) for s_ in side]
        elif to == "hidden" and re.search("forward|Advanced", how):
            at = [(u["at"][j][0], u["at"][j][1] - m(r"(\d+) m", 35, how), u["at"][j][2]) for j in js]
        elif to == "hidden":                                 # an angle or a distance to the enemy that is not on this map: they stay on their flank
            at = [u["at"][j] for j in js]
        elif to == "air" and "Tight" in how:
            y = min(p[1] for u_ in a["u"] if u_["n"] == "Thunderbarge" for p in u_["at"])
            at = [(s_ * (w / 2 + 3), y - 16, 0) for s_ in side] if u["n"] == "Thunderbarge" else [(s_ * (54 + k // 2 % 2 * (w + 4)), y - 28 + k // 4 * (d + 5), 0) for k, s_ in enumerate(side)]
        elif to == "air":                                    # wings, wide on both sides and ahead of everything
            wings = c // 2
            x0 = 150 if wings > 1 else min(150, max(abs(p[0]) + x["w"] / 2 for x in us for p in x["at"] if x["k"] != "air" and p[1] < 100) + w / 2 + 14)
            at = [(s_ * (x0 - (k // 2 % 2) * (w + 5)), -58 + (k // 4) * (d + 6), 0) for k, s_ in enumerate(side)]
        elif to == "reserve" and u["k"] == "air":
            after = m(r"(\d+) m behind (?:the two )?Thunderbarges", 0, how) if "beyond" not in how else 0
            b_ = barge()
            y = max(p[1] for p in b_["at"]) + 14 + after + d / 2 if after else held.get("y", 74) + d / 2
            held["y"] = max(held.get("y", 0), y + d / 2 + 8)
            closer |= not after
            at = [((k - (c - 1) / 2) * (w + (50 if u["n"] == "Thunderbarge" else 8)), y, 0) for k in range(c)]
        need(at and len(at) == c, f"a place for {c} {u['n']} in {a['id']}: {to}, {how}")
        if to == "second row" and u["k"] == "shot" and flat and guns and at[0][1] < by:      # a short line right in front of the guns: they step back for the shooters
            step = max(0, at[0][1] + d / 2 + 3 - min(p[1] - u_["d"] / 2 for p, u_ in guns))
            for x in us:
                for j, p in enumerate(x["at"]):
                    if step and x["k"] in ("gun", "hero") and p[1] > at[0][1] and abs(p[0]) < 60 and quad(p, x["w"], x["d"]) in taken:
                        taken.remove(quad(p, x["w"], x["d"]))
                        x["at"][j] = (p[0], round(p[1] + step, 1), p[2])
                        taken.append(quad(x["at"][j], x["w"], x["d"]))
        for j, p in zip(js, at):
            u["at"][j] = spot(taken, w, d, tuple(round(v, 1) for v in p), .2)
        if to == "front" and "25 m gaps" in how:             # the line is wider now. Whoever stands by it in his words goes with it: heroes ahead of the two tips, units outside the line
            tip, end = sum(abs(p[0]) for p in at) / len(at), max(abs(p[0]) for p in at) + half_
            old = max(abs(p[0]) for _, p in line) + (w + d) / 2 * math.sqrt(.5)
            for k, x in enumerate(us):
                for j in range(x["c"]):
                    p = x["at"][j]
                    if (k, j) in away or not p[0] or not (x["k"] == "hero" and p[1] < 0 or abs(p[0]) - max(x["w"], 8) / 2 * abs(math.cos(math.radians(p[2]))) > old - 1 and p[1] < 45):
                        continue
                    taken.remove(quad(p, x["w"], x["d"]))
                    s_ = -1 if p[0] < 0 else 1
                    x["at"][j] = (round(s_ * tip, 1), p[1], p[2]) if x["k"] == "hero" else (round(p[0] + s_ * (end - old), 1), p[1], p[2])
                    taken.append(quad(x["at"][j], x["w"], x["d"]))
    ids = [(i, j) for (i, r), js in todo if id(r) not in STAYS for j in js]        # those with a new order count too: the map marks everybody the advice is about
    return ids, forest, closer, [(i, js, r) for (i, r), js in todo]


def covered(aid, us, seen):
    """What an ability of a lord or hero really covers on this map, where the strategist gives a number. seen = the words that stand on the page for this army and enemy. Inside means half of the unit or more. Nothing to say when he is right."""
    out = {}
    for army_, who, ability, names_, words in getattr(L, "REACH_CLAIMS", []):
        if army_ == aid and words in seen:
            CLAIMED.add((army_, words))
            for n, k in names_.items():
                out.setdefault((who, ability), {})[n] = max(k, out.get((who, ability), {}).get(n, 0))
    text = []
    for (who, ability), names_ in out.items():
        row = next(m[0] for t in DATA.values() for m in re.finditer(rf"^\| {re.escape(ability)}(?: \[T\])? \|.*radius (\d+) m.*$", t, re.M))
        far, him = int(re.search(r"radius (\d+) m", row)[1]), next((u for u in us if u["n"] == who and u["c"]), None)
        if not him:
            continue
        share = lambda u, p: sum(any(math.hypot(p[0] + x * math.cos(t) - y * math.sin(t) - q[0], p[1] + x * math.sin(t) + y * math.cos(t) - q[1]) <= far for q in him["at"])
                                 for t in [math.radians(p[2])] for x in [((k + .5) / 20 - .5) * u["w"] for k in range(20)] for y in [(k / 2 - .5) * u["d"] for k in range(3)]) / 60
        parts, short = [], False
        for n, said in names_.items():
            for u in us:
                if u["n"] == n and u["c"]:
                    c, ks, many = u["c"], [share(u, p) for p in u["at"]], n if n.endswith("s") else n + "s"
                    full, end = sum(k >= .5 for k in ks), sum(0 < k < .5 for k in ks)
                    short |= full < min(c, said)
                    parts.append(f"{'both' if c == 2 else 'all ' + str(c)} {many} inside" if full == c else (f"{full} of {c} {many} inside" if full else f"none of the {c} {many} inside") + (f", {end} at one end only" if end else "") + (f", {c - full - end} outside" if full + end < c and full + end else ""))
        if short:
            timed = re.search(r"lasts (\d+) s, recharge (\d+) s", row)
            text.append(f"Measured on this map, {ability} of {'' if ' ' in who and who.split()[0] in ('Garagrim', 'Malakai') else 'the '}{who} ({far} m): {'; '.join(parts)}." + (f" You press it, it lasts {timed[1]} s, then you wait {timed[2]} s." if timed else ""))
    return " ".join(text)


CLAIMED = set()
shown = lambda rows_, steps, *more: html.unescape(" ".join([x for e in rows_ for x in (e["h"], e["w"])] + [st["p"] + " " + st.get("y", "") for st in steps] + list(more)))      # every word about places and steps on the page


AT_TIPS = re.compile(r"\btips?\b|\bcent(?:er|re) while|pins? the|holds? enem|locks? the|bait|hold with")      # words that put heroes in front, in the briefs since Belegar
PLACED = re.compile(r"\b(stands?|holds? it|go(?:es)? wide|fires? through|hold the)\b", re.I)
GUNSOF = {}                                                  # enemy as on the page -> its guns, the longest first


def guns_of(name):
    """Everything this enemy can shoot 100 m or further with: what its buildings give, and what the strategist names for this faction."""
    if name not in GUNSOF:
        race_ = re.sub(r" \(.*", "", name)
        need(race_ in GUNS or race_ in {r for s_ in ENEMY.values() for r in s_}, "enemy units of " + race_)
        g = dict(GUNS.get(race_, {}))
        for r in cb.extra["Late enemy"]:
            if name == r["name"] + ("" if r["faction"].lower() == "any" else f" ({r['faction']})"):
                g.update({n: m for n, m in GUNS.get("*", {}).items() if race_ in ENEMY[n] and re.search(rf"(?<![\w'(]){re.escape(n)}(?! \()", r["brings"])})
        GUNSOF[name] = sorted(([n, m] for n, m in g.items() if m >= 100), key=lambda x: (-x[1], x[0]))
    return GUNSOF[name]


def true_steps(aid, steps, us, rows_, name=""):
    """The steps of a battle as they are for this army against this enemy. A sentence about the place of a unit that has a new place goes, and the new place stands there.
    A sentence about units of another race goes. A row Step against of the strategist takes the place of the whole text."""
    race_, out, cut, a_set = re.sub(r" \(.*", "", name), [], [], aid in SET
    fresh = {k: e for k, e in enumerate(rows_) if e["s"] == "foe"}
    alone = bool(fresh) and not any(e["z"] == "front" and us[i]["k"] == "line" for e in rows_ for i in e["u"])      # the infantry hides, so nobody stands ahead of a line
    here_ = next((r["do"] for r in cb.extra["Step against"] if r["name"] == name and OWN(r["army"])[0] == aid), "")
    steps = [st for st in steps if not (st["h"] in getattr(L, "GIVES_WAY", {}) and re.search(L.GIVES_WAY[st["h"]], here_))]      # his step against this enemy says the opposite of the general one
    for st in steps:
        say_ = {r["name"]: r for r in cb.extra["Step against"] if OWN(r["army"])[0] == aid and r["step"].lower() == st["h"].lower()}
        own, usual = say_.get(name or "Anyone"), say_.get("Anyone")
        st, text, new = dict(st), usual["do"] if usual else html.unescape(st["p"]), []
        left = a_set and any(e["z"] not in ("front", "centre") and us[i]["k"] in ("hero", "lord") for e in fresh.values() for i in e["u"])      # heroes have left the front
        if usual:
            why_, always = getattr(L, "STEP_WHY", {}).get((usual["name"], aid), (usual["why"], True)) if st["h"] == "Contact" else (usual["why"], True)
            st["y"] = "" if usual["why"] in getattr(L, "LEFT_OUT", {}) and why_ == usual["why"] or name and not always else T(joined([c for c in clauses(why_) if not (name and (stale(c, us) or absent(c, us) or left and re.search(r"\btips?\b|Ethereal heroes absorb", c)))]))
        if own:
            text = own["do"]
            fact_ = getattr(L, "STEP_FACTS", {}).get((own["name"], aid), "") if st["h"] == "Contact" else ""
            st["y"] = T(own["why"]) + (f' <span class="warn">From the game files:</span> {fact_}' if fact_ else "")
        else:
            keep = []
            if a_set and name and "followed immediately" in text and any(us[i]["k"] == "line" and " until " in e["h"] for e in fresh.values() for i in e["u"]):      # he holds back the units that this sentence sends in at once
                cut.append(st["h"])
                text = st["y"] = ""
            for c in clauses(text):
                mine, theirs = named(c)
                if absent(c, us) or usual and stale(c, us):
                    continue
                if not name:
                    keep.append(c)
                    continue
                away = [k for k, e in fresh.items() if any(same_unit(w, us[i]["n"]) for w in mine for i in e["u"])]
                if any(race_ not in FOEWORDS[w] for w in theirs):
                    cut.append(st["h"])
                    new += [k for k, e in fresh.items() if set(e["u"]) & set(st["u"])]
                elif away and PLACED.search(c) or a_set and any(fresh[k]["z"] == "reserve" or fresh[k]["z"] != "front" and AT_TIPS.search(c) for k in away) or alone and "ahead of the line" in c or any(re.search(rf"\b(?:{PART})\b", c) and fresh[k]["z"] != "front" for k in away):
                    cut.append(st["h"])
                    new += away
                else:
                    keep.append(c)
            if name and st["h"] == "Contact":
                new += [k for k, e in fresh.items() if set(e["u"]) & set(st["u"])]
            text = joined(keep)
        st["p"], st["n"] = html.escape(text, quote=False), sorted(set(new))
        if name and st["f"]:
            g = guns_of(name)
            st["f"] = "" if any(x["f"] for x in out) or not g else g[0][0]      # the gun that reaches furthest, once
        if st["p"] or st["n"]:
            out.append(st)
        else:
            cut.append(st["h"])
    return out, sorted(set(cut), key=[s_["h"] for s_ in steps].index)


TEXTS, GAPS = [], {"line": [], "place": [], "contact": [], "step": []}       # every text stands once in the page. GAPS = what the strategist has not written yet
def keep_text(t):
    if t not in TEXTS:
        TEXTS.append(t)
    return TEXTS.index(t)


packed = lambda rows_: [[[[i, at] for i, at in e["u"].items()], e["z"], keep_text(T(e["h"])), keep_text(T(e["w"])), e["s"], keep_text(T(e.get("job", "")))] for e in rows_]
standard_ = {a["id"]: [{"n": u["n"], "c": u["c"]} for u in a["u"]] for a in D["armies"]}
has_chevron = {a["id"]: "Chevron" in " ".join([u["job"] + u["why"] for u in a["u"]] + [r["use"] for r in cb.extra["Control group"] if OWN(r["army"])[0] == a["id"]]) for a in D["armies"]}
for a in D["armies"]:
    line = line_of(a["id"])
    if line:
        has_chevron[a["id"]] = line["shape"] == "Chevron"
        if a["id"] not in SET:
            arrange(a, line)
    for r in cb.extra["Place of"] if a["id"] not in SET else ():                          # a place far from the group of the unit, such as hidden: the words of Places against can draw it
        if OWN(r["name"])[0] == a["id"] and (r["to"].lower() == "hidden" and not a["forest"] or not line):
            i = next(i for i, u in enumerate(a["u"]) if u["n"] == cb.counted(r["units"])[0][1])
            if {"Front": "front", "Second row": "second row", "Rear": "rear", "Flanks": "both flanks", "Air": "air"}.get(next(g for g, l in a["groups"].items() if i in l), "hidden") != r["to"].lower():
                _, a["forest"], *_ = moved(a["u"], [r], a["forest"])
    a["rows"] = rows_of(a["id"], a["u"], a["groups"], [], has_chevron[a["id"]])
    raw = a["steps"]
    if line:
        a["line"] = [line["shape"], keep_text(T(joined([line["why"]])))]
    a["steps"], _ = true_steps(a["id"], raw, a["u"], a["rows"])
    a["reach"] = keep_text(T(covered(a["id"], a["u"], shown(a["rows"], a["steps"], line["why"] if line else ""))))
    GAPS["contact"] += [a["id"]] * (any(st["h"] == "Contact" for st in raw) and not any(st["h"] == "Contact" for st in a["steps"]))
    foot = [u for i, u in enumerate(a["u"]) if u["k"] == "line" and i in a["groups"].get("Front", [])]
    if foot and not line:
        GAPS["line"].append((a["id"], ", ".join(f"{u['c']} {u['n']}" for u in foot), ("Chevron" if any(abs(p[2]) == 45 for u in foot for p in u["at"]) else "Straight line") + ("" if has_chevron[a["id"]] else ", our own choice")))
    GAPS["place"] += [(a["id"], a["u"][i]["n"], len(at), html.unescape(a["u"][i]["job"]), e["z"]) for e in a["rows"] if e["s"] == "ours" for i, at in e["u"].items()]


def against(a, name):
    """The army a as it stands against one enemy."""
    r, told, us, at, gone, add = SWAPS.get((name, a["id"])), TOLD.get((name, a["id"])), [{**u, "at": list(u["at"])} for u in a["u"]], {}, [], []
    o, i = (cb.counted(r["out"]), cb.counted(r["in"])) if r else ([], [])
    old = len(us)
    for c, n in o:
        k = next(k for k, u in enumerate(us) if u["n"] == n)
        ps = us[k]["at"]
        cut = min(itertools.combinations(range(len(ps)), c), key=lambda q: (a["id"] in SET and us[k]["k"] == "line" and -max(ps[x][1] > 100 for x in q), abs(sum(ps[x][0] for x in q)) * (-1 if us[k]["k"] == "line" and c % 2 else 1), -sum(ps[x][1] for x in q) if us[k]["k"] == "line" and not any(p[2] for p in ps) else 0, -max(ps[x][0] for x in q)))      # both sides stay the same. A single unit of the front line leaves at the end of the line
        gone += [(us[k]["k"], ps[x]) for x in cut]
        us[k].update(at=[p for x, p in enumerate(ps) if x not in cut], c=len(ps) - c)
    line = line_of(a["id"])
    if a["id"] not in SET and line and line["shape"] != "Chevron" and any(us[k]["n"] in [n for _, n in o] and us[k]["k"] == "line" for k in a["groups"]["Front"]) and all(kind(n) != "line" for _, n in i):
        arrange({"id": a["id"], "u": us, "groups": a["groups"]}, line)      # a shorter line: those who stand beside it close up
    taken = [quad(p, u["w"], u["d"]) for u in us for p in u["at"]]
    for c, n in i:
        b, k = blocks(n, kind(n)), next((k for k, u in enumerate(us) if u["n"] == n), None)
        ground = kind(n) != "air"
        likes = sorted((p for g, p in gone if g == kind(n) != "shot" or ground and g in ("line", "shot", "gun") and BAND[kind(n)][0] <= p[1] <= BAND[kind(n)][1] and (kind(n) != "shot" or abs(p[0]) <= 90)), key=lambda p: p[0])
        flank = [r for r in FORM if r[1] == "flank" and any(same_unit(w, n) for w in named(r[0])[0])]      # the formation table wants it on the flank, so the map puts it there
        own_ = getattr(L, "SWAP_PLACES", {}).get((name, a["id"]), {}).get(n)      # by hand, from his reason for the swap
        need(not own_ or len(own_) == c and all(apart(quad(p, b["w"], b["d"]), q) for p in own_ for q in taken), f"free ground for {n} in {a['id']} against {name}")
        taken += [quad(p, b["w"], b["d"]) for p in own_ or ()]
        ps = own_ or [place(taken, kind(n), b["w"], b["d"], [(-108, 34, -20), (108, 34, 20)] if flank and n in L.GROUPS["Flanks"] and kind(n) == "line" else likes) for _ in range(c)]
        if k is None:
            us.append(unit(n, c, f"In for this enemy: {html.escape(name, quote=False)}", T(r["why"]), ps))
        else:
            us[k].update(at=us[k]["at"] + ps, c=us[k]["c"] + c)
    if a["id"] in SET:                                      # one of a pair is left: it stands in the middle, if nobody stands there
        for u, (x, y, t) in [(u, u["at"][0]) for u, old_ in zip(us, a["u"]) if u["c"] == 1 and old_["c"] == 2 and u["k"] == "shot" and u["at"]]:
            rest_ = [quad(p, v["w"], v["d"]) for v in us if v is not u for p in v["at"]]
            u["at"] = [(0, y, 0)] if all(apart(quad((0, y, 0), u["w"], u["d"]), q) for q in rest_) else u["at"]
    extra_ = [{"units": u_, "to": to_, "how": joined([w_]), "why": step_["why"]} for u_, to_, w_ in getattr(L, "STEP_PLACES", {}).get((name, a["id"]), [])
              for step_ in [next((r for r in cb.extra["Step against"] if r["name"] == name and OWN(r["army"])[0] == a["id"] and w_ in r["do"]), None)] if need(step_, f"the words of the step that give a place in {a['id']} against {name}") or True]
    ids, forest, closer, sent = by_words(a, us, MOVES.get((name, a["id"]), []) + extra_, a["forest"]) if a["id"] in SET else moved(us, MOVES.get((name, a["id"]), []) + extra_, a["forest"])
    groups, steps = wiring(a["id"], us)
    home = {i: g for g, l in a["groups"].items() for i in l}      # a swap does not change the group of a unit that was there before
    groups = {g: l for g in dict.fromkeys([*a["groups"], *groups]) if (l := [i for i in range(len(us)) if us[i]["c"] and home.get(i, next((h for h, m in groups.items() if i in m), None)) == g])}
    kin = {k: [x for x, u in enumerate(us) if u["n"] in [n for _, n in i] and u["k"] == k] for k in BAND}
    before = {st["h"]: st for st in a["steps"]}
    for st in steps:                                         # a new unit takes part in the steps of the unit of its kind that it stands in for
        lost = {us[x]["k"] for x in before.get(st["h"], {"u": []})["u"] if us[x]["n"] in [n for _, n in o]}
        st["u"] = sorted({*st["u"], *(x for k in lost for x in kin[k])})
    e = {"r": name, "o": [[clean(n), c] for c, n in o], "i": [[clean(n), c] for c, n in i], "at": {k: us[k]["at"] for k in range(old) if us[k]["at"] != a["u"][k]["at"]}, "add": us[old:]}
    if r:
        e.update(w=T(r["why"]), f=getattr(L, "SWAP_FACTS", {}).get((r["army"], name), ""), up=bill(i)[1] - bill(o)[1], buy=bill(i)[0] - bill(o)[0])
    loose = any(us[i]["k"] == "line" and r["to"].lower() == "front" and "Chevron" not in r["how"] and len(js) == us[i]["c"] for i, js, r in sent)      # a line that spreads out is no Chevron any more
    rows_ = rows_of(a["id"], us, groups, [(*s_, "rule" if id(s_[2]) in STAYS else "foe") for s_ in sent], has_chevron[a["id"]] and not loose, {x for x, u in enumerate(us) if u["n"] in [n for _, n in i]}, re.sub(r" \(.*", "", name), name)
    steps, cut = true_steps(a["id"], steps, us, rows_, name)
    e["rows"] = packed(rows_)
    line = line_of(a["id"])
    if line:                                                # the shape holds against this enemy only while the infantry of the front line stays where it is
        out_ = {us[i]["n"] for i, js, r in sent if r["to"].lower() not in ("front", "centre")} if a["id"] in SET else set()
        still_ = not any(us[i]["k"] == "line" and i in groups.get("Front", []) for i, js, r in sent)
        why_ = fits(line["why"], us, has_chevron[a["id"]], "", re.sub(r" \(.*", "", name)) if still_ else ""
        why_ = joined([c for c in clauses(why_) if not any(same_unit(w, n) for w in named(c)[0] for n in out_)]) if out_ else why_      # no reason that needs somebody who has left his place
        e["line"] = [line["shape"], keep_text(T(why_))] if still_ else 0
    e["reach"] = keep_text(T(covered(a["id"], us, shown(rows_, steps, why_ if line and still_ else ""))))
    GAPS["step"] += [(a["id"], name, h) for h in cut]
    same = {st["h"]: k for k, st in enumerate(a["steps"])}
    e["steps"] = [[same.get(st["h"], -1), {k: v for k, v in st.items() if st["h"] not in same or a["steps"][same[st["h"]]].get(k) != v}] for st in steps]      # what differs from the step of the army, -1 = only against this enemy
    if told:
        e.update(v=told["verdict"].lower(), c=T(told["change"]), y=T(told["why"]))
    if ids:
        e.update(mv=[f"{x}-{y}" for x, y in ids], far=closer, m=[{"u": [[clean(n), c] for c, n in cb.counted(m["units"])], "to": m["to"].lower(), "h": T(m["how"]), "w": "" if m["why"] in getattr(L, "LEFT_OUT", {}) else T(m["why"])} for m in MOVES.get((name, a["id"]), []) + extra_ if id(m) not in STAYS])
        if forest != a["forest"]:
            e["forest"] = forest
    return e


need(all(any(m["why"] == w for m in [*cb.extra["Places against"], *cb.extra["Step against"]]) for w in getattr(L, "LEFT_OUT", {})), "the reason behind every line of LEFT_OUT")


def claims_used():
    for c in getattr(L, "REACH_CLAIMS", []):
        need((c[0], c[4]) in CLAIMED, f"the words behind the measured reach in {c[0]}: {c[4]}")


late_of = {OWN(r["army"])[0] for r in cb.extra["Stage of"] if r["stage"].lower() == "late"}
late_text = open(f"{ROOT}/strategy/{A.lord}_late.md", encoding="utf-8").read() if os.path.exists(f"{ROOT}/strategy/{A.lord}_late.md") else ""
note_ = [s_ for s_ in re.split(r"(?<=\.) (?=[A-Z])", " ".join(l.split(": ", 1)[1] for l in late_text.split("\n") if re.match(r"Note on (?!threat)", l))) if s_]
D["foes"] = {r["name"] + ("" if r["faction"].lower() == "any" else f" ({r['faction']})"): {"b": T(r["brings"]), "h": T(r["hurts"]), "k": T(r["first"]), "a": OWN(r["best"])[0], "w": T(r["why"]), "f": getattr(L, "FOE_FACTS", {}).get(r["name"] if r["faction"].lower() == "any" else r["faction"], ""),
                                                                                       "t": " ".join(T(s_) for s_ in note_ if r["name"] in s_ and r["faction"].lower() == "any")} for r in cb.extra["Late enemy"]}
need(all(any(T(x) in f["t"] for f in D["foes"].values()) for x in note_), f"a place for every sentence of the note on an enemy: {note_}")
names = list(dict.fromkeys([r["name"] for r in cb.extra["Enemy race"]] + list(D["foes"])))
bare = lambda n: re.sub(r" \(.*", "", n)
D["races"] = list(dict.fromkeys(bare(n) for n in [*(f for f in D["foes"]), *names]))
for a in D["armies"]:
    mine = [n for n in names if (n, a["id"]) in SWAPS or (n, a["id"]) in TOLD or n in D["foes"] and a["id"] in late_of]
    a["swaps"] = [against(a, n) for n in sorted(mine, key=lambda n: (D["races"].index(bare(n)), n != bare(n), n))]
claims_used()
need(sum(bool(s_.get("v")) for a in D["armies"] for s_ in a["swaps"]) == len(TOLD) and sum(bool(s_["o"]) for a in D["armies"] for s_ in a["swaps"]) == len(SWAPS), "a place for every answer and every swap")
for a in D["armies"]:
    a["rows"] = packed(a["rows"])
    a.pop("groups")
D["texts"], D["guns"] = TEXTS, {n: guns_of(n)[:10] for n in dict.fromkeys(s_["r"] for a in D["armies"] for s_ in a["swaps"])}
threat = [l for l in late_text.split("\n") if l.startswith("Note on threat assessment: ")]
D["friends"] = [{"n": T(r["name"]), "h": T(r["how"]), "s": T(r["sign"]), "l": T(r["lose"]), "g": T(r["gain"]), "p": T(r["do"]), "v": T(r["worth"][0].upper() + r["worth"][1:]), "w": T(r["why"]), "f": getattr(L, "FRIEND_FACTS", {}).get(r["name"], "")} for r in cb.extra["Friend turned enemy"]]
D["friendnote"] = T(threat[0].split(": ", 1)[1]) if threat else ""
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
note = next(l for l in SEC[3] if l.startswith("Note on auto skills") or "Automatic 0-point unlocks" in l)
note = re.sub(r"^.*?\)\. (?=Automatic)", "", note)
D["skillnote"] = T(re.sub(r" Note on \[CHECK\]:.*", "", note).replace("Note on auto skills: ", ""))
joined_ = lambda x: joined(x)
def told_by(words, last=""):
    """A paragraph of the brief that belongs to no table: from these words on, to the end of the line or to the last words."""
    m = re.search(re.escape(words) + (r".*?" + re.escape(last) if last else r"[^\n]*"), B)
    need(m, "the words of the brief: " + words)
    return m[0]


need(all(any(r["name"] == n and OWN(r["army"])[0] == a for r in cb.extra["Step against"]) for n, a in [*getattr(L, "STEP_FACTS", {}), *getattr(L, "STEP_WHY", {})]), "the step behind every line of STEP_FACTS and STEP_WHY")
for k_, v_ in getattr(L, "ASIDE", {}).items():              # place on the page: heading, first words, last words
    D.setdefault("aside", {})[k_] = [v_[0], T(joined_([told_by(*v_[1:])]))]
D["skip"] = [T(b) for b in bullets(3, "Skills to skip")]
tree_name = {"Gotrek": "Gotrek (Legendary Hero)"}
D["heroes"] = []
for name, sk, job, why in table(6, "Hero"):
    who = re.sub(r" \(.*", "", name)
    S, _, _ = cb.tree(tree_name.get(who, who))
    items = []
    if " of " not in sk and "(" in sk or PARTS:             # "Skill [b] 3, Skill 1": points so far in this skill, the first four in a bracket when a script gives them
        for n, p in re.findall(r"((?:Army of One, )?[A-Z][^,()]*?) (\d)(?=[,)]| \(|$)", re.sub(r"Script R\d+ to R\d+ \(([^)]*)\)", r"\1", sk)):
            need(n in S, f"skill {n} of {name}")
            items.append([clean(n), f"{p} of {S[n]['max']}", S[n]["line"], S[n]["rank"][0]])
    for m in re.finditer(r"([^,(][^()]*?) \((\d) of (\d)[^)]*\)", sk):
        n = m[1].strip(" ,")
        need(n in S, f"skill {n} of {name}")
        items.append([clean(n), f"{m[2]} of {m[3]}", S[n]["line"], S[n]["rank"][0]])
    extra = re.search(r"; (or .+? on the second .+?, as they lock each other)", sk)
    D["heroes"].append({"n": clean(name), "s": items, "job": T(job), "why": T(why), "alt": T(re.sub(r" \d of \d", "", extra[1])) if extra else ""})
D["levels"] = []
def whole_paths(levels):
    """One path for each build. The strategist can write the shared ranks once for all builds and the last ranks for each build."""
    out = []
    for n in dict.fromkeys(l["n"] for l in levels):
        mine = [l for l in levels if l["n"] == n]
        spans, xs_ = {}, dict.fromkeys(x for l in mine for x in l["in"] if x != "*")
        if len(mine) == 1 or not xs_:
            out += mine
            continue
        for x in xs_:
            ls = [l for l in mine if "*" in l["in"] or x in l["in"]]
            spans.setdefault(tuple(id(l) for l in ls), (ls, []))[1].append(x)
        for ls, xs in spans.values():
            out.append({**mine[0], "in": xs, "s": sorted((s_ for l in ls for s_ in l["s"]), key=lambda s_: s_["a"])})
    for l in out:
        need([r_ for s_ in l["s"] for r_ in range(s_["a"], s_["b"] + 1)] == list(range(2, 51)), f"every rank from 2 to 50 for {l['n']} in {l['in']}")
    return out


beside = lambda fact: f' <span class="warn">From the game files:</span> {fact}' if fact else ""
SKILL_FACTS = getattr(L, "SKILL_FACTS", {})                 # (character, skill as in the data) -> what the files say beside his reason
need(all(any(re.sub(r" \(.*", "", who) == a and any(x[2] == b for x in rs) for (who, _), rs in cb.paths.items()) for a, b in SKILL_FACTS), "the skill behind every line of SKILL_FACTS")
IN = lambda t: [x if x == "*" or x in cb.builds else OWN(x)[0] for x in cb.armies_of(t)]      # ids of armies, or names of builds
for (who, where), rs in cb.paths.items():
    S, _, _ = cb.tree(cb.TREE(who))
    D["levels"].append({"n": clean(who), "who": re.sub(r" \(.*", "", who), "in": IN(where), "s": [{"a": a, "b": b, "n": clean(sk), "l": S[sk]["line"], "pt": f"{p} of {m}", "w": T(why) + beside(SKILL_FACTS.get((re.sub(r" \(.*", "", who), sk)))} for a, b, sk, p, m, why in rs]})
D["levels"] = whole_paths(D["levels"]) if PARTS else D["levels"]
gear = {}
for who, slot, item, cost, why in table(6, "Character"):
    gear.setdefault(who, []).append({"slot": slot, "i": T(item), "c": T(cost), "w": T(why)})
D["gear"] = [{"n": n, "s": s} for n, s in gear.items() if not (len(s) == 1 and s[0]["slot"] == "Banner")]
D["gear"].append({"n": "Banners for units", "s": [{**s[0], "slot": n} for n, s in gear.items() if len(s) == 1 and s[0]["slot"] == "Banner"]})
D["kit"] = [{"who": re.sub(r" \(.*", "", r["name"]), "n": clean(r["name"]), "in": IN(r["spec"]), "slot": r["slot"], "i": T(r["item"]), "c": T(r["cost"]), "w": T(r["why"]) + beside(getattr(L, "KIT_FACTS", {}).get(r["item"]))} for r in cb.extra["Gear of"]]
for r in cb.extra["Gear until Wine"]:                        # stands on the card of the item that waits for the Wine
    ks = [k for k in D["kit"] if k["who"] == r["name"] and k["slot"] == r["slot"] and "Wine" in k["c"] and ("*" in k["in"] + IN(r["spec"]) or set(k["in"]) & set(IN(r["spec"])))]
    need(ks, f"an item that needs Wine for {r['name']}")
    for k in ks:
        k["u"] = [T(r["item"]), T(r["cost"]), T(r["why"])]
need(all(any(r["item"] == i for r in cb.extra["Gear of"]) for i in getattr(L, "KIT_FACTS", {})), "the item behind every line of KIT_FACTS")
D["legendary"] = [n for n in chars if n in " ".join(re.findall(r"^ \* ([^:]+):", "\n".join(SEC[9]), re.M)) or n == M["lord"]]
D["traits"] = []
for tid, lord, why in L.TRAITS:
    r = next((cells(l) for l in DATA["traits_defeated_lords"].split("\n") if l.startswith(f"| {lord} |")), None)
    need(r, "trait of " + lord)
    D["traits"].append({"id": tid, "n": lord, "where": T(re.sub(r": no settlement in the tables", "", r[1])), "t": r[2], "e": T(r[3]), "w": why})

prize = lambda n: next((cells(l) for l in DATA["traits_defeated_lords"].split("\n") if l.startswith(f"| {n} |")), None)
ticked = {n: t for t, n, _ in L.TRAITS}
D["wish"] = [{"who": re.sub(r" \(.*", "", r["name"]), "in": IN(r["spec"]), "id": ticked.get(r["beat"], "tr-" + slug(r["beat"])), "n": r["beat"], "where": T(re.sub(r": no settlement in the tables", "", prize(r["beat"])[1])), "t": r["trait"], "e": T(prize(r["beat"])[3]), "w": T(r["why"])} for r in cb.extra["Trait of"]]

# builds: a lord, his kind of army in each stage, and what follows from it
D["builds"] = []
for bid, stages in L.BUILDS.items():
    v = next((v for v in D["variants"] if v["id"] == bid), None)
    a = next(a for a in D["armies"] if a["id"] == list(stages.values())[-1][0])
    lord_ = M["lord"] if v else next(u["n"] for u in a["u"] if u["k"] == "lord")
    D["builds"].append({"id": bid, "lord": lord_, "n": v["n"] if v else a["n"], "label": "" if not v else "Recommended" if bid == "main" else f"Variant {bid}", "f": "" if v else a["foe"], "t": "", "w": v["w"] if v else "", "st": {k: {"a": x, "t": t, "w": ""} for k, (x, t) in stages.items()}})
by_name = {}
if cb.builds:
    told = {r["lord"] for r in cb.builds.values()}
    used = {OWN(r["army"])[0] for r in cb.extra["Stage of"]}
    keep, D["builds"] = [b for b in D["builds"] if b["lord"] not in told or b["lord"] != M["lord"] and not used & {st["a"] for st in b["st"].values()}], []      # an older army that no new build uses stays a build of its own
    first = True
    for n, r in cb.builds.items():
        mine = r["lord"] == M["lord"]
        v = next((v for v in D["variants"] if mine and (v["n"].startswith(n) or n.startswith(v["n"]))), None)
        bid = by_name[n] = "main" if mine and first else v["id"] if v else slug(n)      # the ids of the brief stay, because old saves name them
        first = first and not mine
        st = {x["stage"].lower(): {"a": OWN(x["army"])[0], "t": T(x["turns"]), "w": T(x["why"])} for x in cb.extra["Stage of"] if x["name"] == n}
        D["builds"].append({"id": bid, "lord": r["lord"], "n": T(n), "label": T(getattr(L, "LABELS", {}).get(n, r["label"])), "f": T(r["field"]), "t": T(r["when"]), "w": T(r["why"]), "st": {k: st[k] for k in ("early", "mid", "late") if k in st}})
    need(set(getattr(L, "LABELS", {})) <= set(cb.builds), "a build for every name in LABELS")
    for bad in cb.label_errors({n: (r["lord"], getattr(L, "LABELS", {}).get(n, r["label"])) for n, r in cb.builds.items()}, M["lord"]):
        need(False, "labels that say what a build is for. " + bad)
    D["builds"] += keep
order = list(D["builds"])
D["builds"].sort(key=lambda b: (b["lord"] != M["lord"], b["lord"] in L.GENERIC, [x["lord"] for x in order].index(b["lord"])))
# sentences under the tables: why a build has no army for a stage, and what a hero without an army is for
said_ = " ".join(l.strip() for l in cb.B.split("\n") if l.strip() and not l.strip().startswith(("|", "#")))
for b in D["builds"]:
    name = next((n for n, i in by_name.items() if i == b["id"]), None)
    b["no"] = {s: T(t[0].upper() + t[1:] + ".") for s in ("early", "mid", "late") for t in re.findall(rf"{re.escape(name)} has no {s} stage because (.+?)\.(?= [A-Z]|$)", said_)} if name else {}
    for s, words in getattr(L, "NO_STAGE", {}).get(name, {}).items():      # one sentence of the brief for several builds: the part that is about this one
        need(words in B and s not in b["st"], f"the words that say why {name} has no {s} stage")
        b["no"][s] = T(joined([words]))
    b["open"] = {s: t for (n, s), t in shut.items() if n == name}
    b["short"] = [[i, c, cb.rare[i]] for i, c in cb.scarce.get(name, {}).items()]
    b["leg"] = b["lord"] not in L.GENERIC
    need(b["st"], "an army for the build " + b["n"])
need(len({b["id"] for b in D["builds"]}) == len(D["builds"]) and D["builds"][0]["id"] == "main", "one id for every build, the main build first")
need({st["a"] for b in D["builds"] for st in b["st"].values()} == {a["id"] for a in D["armies"]}, "a build for every army")
for l in D["levels"] + D["kit"] + D["wish"]:                 # names of builds become ids
    l["in"] = [by_name.get(x, x) for x in l["in"]]
REASON = {(x["r"], x["n"], x["pt"]): x for x in [*D["skills"], *(x for v in D["variants"] for x in v["rows"])]} if PARTS else {}
for b in D["builds"]:                                        # a full path of the main lord for one build takes the place of the rows of the brief
    l = next((l for l in D["levels"] if b["lord"] == l["who"] == M["lord"] and ("*" in l["in"] or b["id"] in l["in"])), None)
    if b["lord"] == M["lord"]:
        v = next((v for v in D["variants"] if v["id"] == b["id"]), None)
        if not v:
            v = {"id": b["id"], "rows": []}
            D["variants"].append(v)
        v.update(n=b["n"], w=b["w"])
        if l:
            v["rows"] = [REASON.get((r, s_["n"], f"{int(s_['pt'][0]) - s_['b'] + r} of {s_['pt'][-1]}")) or {"r": r, "n": s_["n"], "l": s_["l"], "pt": f"{int(s_['pt'][0]) - s_['b'] + r} of {s_['pt'][-1]}", "why": s_["w"]} for s_ in l["s"] for r in range(s_["a"], s_["b"] + 1)]
D["variants"] = [v for v in D["variants"] if any(b["id"] == v["id"] for b in D["builds"])]
D["levels"] = [l for l in D["levels"] if l["who"] != M["lord"]]
D["startarmy"] = L.START_ARMY
D["once"] = {T(i): n for i, n in cb.rare.items() if i in cb.B}      # items that the forge makes only once, and how many copies that gives
D["prio"] = [{"n": T(r["name"]), "c": r["copies"], "a": T(r["first"]), "b": T(r["then"]), "w": T(r["why"])} for r in cb.extra["Rune"]]      # who gets the copies first
D["askrunes"] = OPEN.get("one army does not need more Runes than the forge makes", "")
D["reserve"] = {n: T(t[0]) for n in cb.builds and {k[0] for k in cb.paths} for t in [re.findall(rf"(?:^|(?<=\. )){re.escape(n)} is not a permanent slot .+?\.(?= [A-Z]|$)", said_)] if t}
for n, words in getattr(L, "RESERVE", {}).items():         # heroes without an army: the sentence of the brief that says when to use them
    m = re.search(re.escape(words) + r".*?[.;](?= |\n|$)", B)
    need(m, "the sentence about " + n)
    D["reserve"][n] = T(joined([m[0]]))
for n, t in getattr(L, "HERO_FACTS", {}).items():
    need(n in D["reserve"], "the hero behind the fact: " + n)
    D["reserve"][n] += f' <span class="warn">From the game files:</span> {t}'
if cb.builds:                                                # the army of the moment on the first page follows the turns of the main build
    D["byturn"] = [[int(re.search(r"\d+", st["t"])[0]), st["a"]] for st in D["builds"][0]["st"].values()]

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
# missions that the scripts start for this faction. Facts only: when the trip pays is strategy, and nobody has written it yet
sec = re.search(rf"^## [^\n]*: {re.escape(M['faction'])}\n(.*?)(?=^## |\Z)", DATA[f"factions_{M['race']}"], re.S | re.M)
need(sec, "the faction in data/factions_" + M["race"])
sec = re.search(r"^### Missions the scripts give at the start\n(.*?)(?=^### |\Z)", sec[1] if sec else "", re.S | re.M)
def first_plan(n):
    """What the strategist says about a mission of turn 1: a sentence of the brief, or a part of one, named in FIRST_PLAN by its first and last words. The facts beside it are ours."""
    a, b, fact = getattr(L, "FIRST_PLAN", {}).get(n, ("", "", ""))
    if not a:
        return {}
    m = re.search(re.escape(a) + r".*?" + re.escape(b), B)
    need(m, f"the words about the mission {n}")
    return {"w": T(joined([m[0]])), "f": fact}


D["first"], gift_of = [], {re.sub(r' \(in effects: .*', "", k): v for k, v in cb.ABILITY.items()}
for c in [cells(l) for l in sec[1].split("\n") if l.startswith("|")][2:] if sec else []:
    goal = re.fullmatch(r"(?:Capture|Hinder the settlement|Use a Hero to successfully perform an action against the following settlement:) (.+?)(?:\. .*)?", c[2])
    gifts = re.split(r"; (?![^(]*\))", c[3])
    items = [m[1] for m in (re.match(r"item (.+?) \(", x) for x in gifts) if m]
    D["first"].append({"id": slug(c[1]), "n": T(c[1]), "t": int(c[0]), "g": T(c[2]), "r": [T(re.sub(r"^item ", "", x)) for x in gifts], "i": index.get(goal[1], -1) if goal else -1,
                       **first_plan(c[1]), "a": [T(re.sub(r"(?<=\. )[a-z]", lambda m: m[0].upper(), re.sub(r"only on: [^.]*\. | ?game notes:.*", "", ". ".join(gift_of[n])))) for n in items if n in gift_of]})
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
    if any(x.startswith("Tier") for x in places[1]) and r[0] not in later:           # newer briefs carry the tier themselves
        own_tier = r.pop(next(k for k, x in enumerate(places[1]) if x.startswith("Tier")))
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
# the airship as a drawing: five frames, and for each row of compartments the frame that opens every step
def airship():
    first, *rows_ = D["ship"]
    frames = [x for x in first["n"].split(" to ")]
    cost, part = {}, {}
    for l in DATA["buildings_%s_airship" % M.get("race", "dwarfs")].split("\n"):
        c = cells(l) if l.startswith("|") else []
        if len(c) == 5 and c[2].isdigit():
            part.setdefault(html.unescape(c[0]), (html.unescape(c[1]), int(c[2])))
        if c and html.unescape(c[0]) in [html.unescape(f) for f in frames] and c[0] not in cost:
            cost[html.unescape(c[0])] = [int(c[2]), int((re.search(r"(\d+) growth point", c[4]) or [0, 0])[1])]
    need(len(cost) == len(frames), "the price of every frame: " + ", ".join(frames))
    out = []
    for b in rows_:
        names, when = [x for x in b["n"].split(" to ")], re.findall(r"([A-Z][\w' -]+?) \(([^)]+)\)", b["when"])
        at = {n_.split(", ")[0]: (f, n_.split(", ", 1)[1:]) for f, n_ in when}
        need(list(at) == names and all(f in frames for f, _ in at.values()), "the frame of every compartment in " + b["n"])
        off = [n_ for n_ in names if part.get(html.unescape(n_), [None])[0] != html.unescape(at[n_][0])]
        need(not off, "the frame that the game files name for " + ", ".join(off))
        label = next((v for k, v in L.SHIP_ROWS.items() if b["n"].startswith(k)), None)
        need(label, "a short label for the row " + b["n"])
        out.append({"l": label, "w": b["w"], "c": [[n_, frames.index(at[n_][0]), (at[n_][1] or [""])[0], part[html.unescape(n_)][1]] for n_ in names]})
    return {"f": [[f, *cost[html.unescape(f)]] for f in frames], "w": first["w"], "when": first["when"], "r": out}


D["air"] = airship() if D["ship"] and " to " in D["ship"][0]["n"] else None
D["tech"] = []
for n, order_, w in table(8, "Technology"):
    chain = n.split(" -> ")                                 # newer briefs give a chain with one reason: every technology gets its own tick, the first one carries the reason
    if len(chain) == 1:
        D["tech"].append({"n": T(n), "w": T(w)})
        continue
    extra_ = re.search(r" \(and (.+?) (if needed)\)$", chain[-1])
    chain[-1] = re.sub(r" \(and .+? if needed\)$", "", chain[-1])
    D["tech"] += [{"n": T(x), "w": T(w) if not k else "", "g": T((re.search(r"\((.+)\)", order_) or [0, order_])[1]) if not k else ""} for k, x in enumerate(chain)] + ([{"n": T(extra_[1]), "w": T(extra_[2].capitalize() + "."), "g": ""}] if extra_ else [])
D["mech"] = [{"h": T(b.split(":")[0]), "p": T(b.split(":", 1)[1].strip())} for b in bullets(8, "Faction mechanics")]
D["risks"] = [dict(zip(("h", "sign", "p", "why"), map(T, r))) for r in table(7, "Risk")]
D["garrison"] = T(para(7, "Garrison or defence army"))
D["trouble"] = [{"h": t, "r": [next((i for i, x in enumerate(D["risks"]) if html.unescape(x["h"]).startswith(w)), None) for w in rs], "c": [next((i for i, x in enumerate(D["whatif"]) if html.unescape(x["h"]).startswith(w)), None) for w in cs]} for t, rs, cs in L.TROUBLE]
for key_, short_ in (("risks", "r"), ("whatif", "c")):
    got_ = [i for t in D["trouble"] for i in t[short_]]
    need(sorted(i for i in got_ if i is not None) == list(range(len(D[key_]))) and None not in got_, f"one place in TROUBLE for every row of {key_}: {[D[key_][i]['h'][:40] for i in range(len(D[key_])) if i not in got_]}")

# ------------------------------------------------------------ 8. story
D["theme"] = T(re.sub(r" The theme stays [^.]*\.", "", para(1, "Theme from the lore")))   # that sentence is a note for us, not for the player
acts = [(l, SEC[9][i + 1]) for i, l in enumerate(SEC[9]) if re.match(r"Act [IVX]+: ", l)]
D["acts"] = [{"id": i, "h": T(h), "p": T(p)} for i, (h, p) in zip(L.ACT_IDS, acts)]
D["oaths"] = [{"id": i, "h": T(b.split(":")[0]), "p": T(b.split(":", 1)[1].strip()) + (f' <span class="warn">Note:</span> {L.OATH_FACTS[i]}' if i in getattr(L, "OATH_FACTS", {}) else "")} for i, b in zip(L.OATH_IDS, bullets(9, "Optional rules"))]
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

said = html.unescape(re.sub(r"<[^>]+>", "", json.dumps({k: v for k, v in D.items() if k != "words"}, ensure_ascii=False))).lower()
D["words"] = [[w, T(m)] for w, m in getattr(L, "GLOSSARY", [])]
need(all(re.search(rf"(?<!\w){re.escape(w.lower())}", said) for w, _ in getattr(L, "GLOSSARY", [])), "the use of every word in GLOSSARY: " + ", ".join(w for w, _ in getattr(L, "GLOSSARY", []) if not re.search(rf"(?<!\w){re.escape(w.lower())}", said)))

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
symbols = (f'<symbol id="marker" viewBox="-4 0 110 56"><g fill="none" stroke="{L.THEME["ink"]}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{L.MARKER}</g></symbol>' if hasattr(L, "MARKER") else "") + "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{have[v]}</symbol>' for k, v in sorted(want.items()))
font = lambda fam, w, f: f'@font-face{{font-family:"{fam}";font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode(open(f"{HERE}/page/fonts/{f}-latin-{w}-normal.woff2", "rb").read()).decode()}) format("woff2")}}'
fonts = "\n".join([font("Barlow", 400, "barlow"), font("Barlow", 600, "barlow"), font("Barlow Semi Condensed", 600, "barlow-semi-condensed"), font("Big Shoulders Display", 800, "big-shoulders-display")])
theme = ":root{color-scheme:dark;" + "".join(f"--{k}:{v};" for k, v in L.THEME.items()) + '--Blue:#3987e5;--Red:#d95926;--Yellow:#c98500;--fit0:#4aa581;--fit1:#b98f3c;--fit2:#a04a4a;--k-lord:#ff8f52;--k-hero:#e9c46a;--k-line:#8fb3cf;--k-shot:#5b9bd5;--k-gun:#d55181;--k-air:#63d8a2;' \
        '--disp:"Big Shoulders Display","Arial Narrow",Impact,sans-serif;--body:"Barlow",system-ui,"Segoe UI",Roboto,sans-serif;--cond:"Barlow Semi Condensed","Barlow",system-ui,sans-serif;--top:56px;--foot:0px}'
css, js = (open(f"{HERE}/page/{n}", encoding="utf-8").read() for n in ("page.css", "page.js"))
shell = open(f"{HERE}/page/shell.html", encoding="utf-8").read()
blob = json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
page = shell
for k, v in {"TITLE": f"{M['lord']}: campaign playbook", "DESC": html.escape(M["description"]), "CSS": fonts + "\n" + theme + "\n" + css + getattr(L, "CSS", ""), "SYMBOLS": symbols, "SHIP": L.SHIP, "BRAND": M["brand"], "LORD": M["lord"], "DATA": blob, "JS": js}.items():
    page = page.replace(f"<!--{k}-->", v)
need("<!--" not in page.replace("<!-- ", ""), "every slot of the shell is filled")
bad = re.findall(r"[\u2013\u2014]", page)
need(not bad, "no long dashes")
out = f"{ROOT}/{A.lord}_playbook.html"
open(out, "w", encoding="utf-8").write(page)
print("not written yet:", {k: len(v) for k, v in GAPS.items()})
print(f"{os.path.basename(out)}: {len(page.encode()) / 1024:.0f} KB, {len(D['badges'])} badges, {len(D['skills'])} skill points, {len(D['armies'])} armies, {len(D['groups'])} unit lists")
