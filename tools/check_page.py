#!/usr/bin/env python3
"""Tests a built page against the brief it comes from. Every line must say PASS.

  python3 -B tools/check_page.py --lord malakai [--browser]

1. The page in the repo is what build_page.py makes of the brief and the data of today.
2. Every table row and list line of the brief is on the page, word for word after our marks and shorthand are written out.
3. No marks ([a], [U17], [NO DATA], [CHECK]), no long dashes, nothing loaded from another site, the save key is unchanged.
   Every settlement of the brief has a tier and a pin, and every pin stands where data/map_<lord>.md puts it.
4. --browser (needs playwright and Chromium): every page opens without an error on a desktop and a phone, no sideways scrolling, every link has a target,
   every control has a name, the map draws every pin in every view and shows the card of a pin, the page also works in a preview frame, a save of the older page still loads, a badge and an Adventure can be ticked and are still there after a reload.
"""
import argparse, html, json, math, os, re, subprocess, sys

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--lord", required=True)
ap.add_argument("--browser", action="store_true")
A = ap.parse_args()
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FILE = f"{ROOT}/{A.lord}_playbook.html"
fail = 0


def say(ok, what, extra=""):
    global fail
    fail += not ok
    print(("PASS  " if ok else "FAIL  ") + what + (f"  {extra}" if extra else ""))


page = open(FILE, encoding="utf-8").read()
subprocess.run([sys.executable, "-B", f"{HERE}/build_page.py", "--lord", A.lord], check=True, stdout=subprocess.DEVNULL)
again = open(FILE, encoding="utf-8").read()
say(page == again, "the page is up to date with the brief and the data")
page = again
data = json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', page, re.S)[1])

# ------------------------------------------------------------ the brief is on the page
sys.argv = ["build_page.py", "--lord", A.lord]
import contextlib, importlib.util, io
with contextlib.redirect_stdout(io.StringIO()):
    spec = importlib.util.spec_from_file_location("bp", f"{HERE}/build_page.py")
    bp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bp)
texts = []


def walk(x):
    if isinstance(x, str):
        texts.append(x)
    elif isinstance(x, dict):
        [walk(v) for v in x.values()]
    elif isinstance(x, list):
        [walk(v) for v in x]


walk(data)
word = lambda t: re.sub(r"[^a-z0-9%+]+", " ", html.unescape(re.sub(r"<button.*?</button>|<[^>]+>", "", t)).lower()).strip()
have = " | ".join(word(t) for t in texts)
SKIP = {"Track", "Hero", "Risk", "Unit"}                     # read below cell by cell, their first or second column is split up on the page
missing, cells = [], 0
for sec in (1, 3, 4, 5, 6, 7, 8, 9):
    for above, head, rows in bp.tables(bp.SEC[sec]):
        if sec == 3 and re.match("(Variant|Belegar)", above) and not bp.PARTS and not any(v["n"] in above for v in data["variants"] if len(v["rows"]) < 49):
            continue                                        # new builds have taken the place of the old variants
        if head[0] in bp.cb.extra:
            continue                                        # a brief in eight parts has the additions inside its sections. They are read below
        if sec == 5 and head[0] == "Unit":                  # the formation: every sentence has to stand in the table of some army
            for r in rows:
                for c in [x for k, col in enumerate(r[2:]) for x in bp.clauses(col) if k or bp.PLACEWORD.search(col) and not bp.cb.extra["Front line of"]]:      # a job that names no place stands there in the words of the army
                    if any(bp.same_unit(m, n) for m in bp.named(c)[0] if any(bp.OWNUNITS[m] & bp.OWNUNITS[x] for x in bp.named(r[0])[0]) for q in bp.cb.extra["Place of"] for _, n in bp.cb.counted(q["units"])):
                        continue                            # Place of has taken the place of this row for that unit
                    if bp.PARTS and all(bp.own_place(a["id"], u["n"]) or (a["id"], u["n"]) in bp.L.PLACE_FROM_GROUP or bp.absent(c, a["u"]) for a in data["armies"] for u in a["u"] if any(bp.same_unit(m, u["n"]) for m in bp.named(r[0])[0])):
                        continue                            # and every army has its own words for this unit
                    cells += 1
                    if word(bp.T(re.sub(r"^and |[ ,;.]+$", "", c))) not in have and "rear guns" not in c:
                        missing.append((sec, c[:80]))
            continue
        for r in rows:
            for h, c in zip(head, r):
                if re.fullmatch(r"[\d ,to]*", c) or h.startswith(("Track", "Skills in order", "Stage", "Order", "Count", "Points in this")) or h in ("Line", "Rank"):
                    continue                                # numbers and columns that the page splits up. check_brief.py tests them
                cells += 1
                if h == "Technology" and " -> " in c:       # a chain: every technology stands alone
                    missing += [(sec, x) for x in re.split(r" -> | \(and | if needed", c.rstrip(")")) if word(bp.T(x)) not in have]
                    continue
                if word(bp.T(c)) not in have and not any(c.startswith(p) for p in bp.L.PROVINCES):       # that row has a newer name
                    missing.append((sec, c[:80]))
    for l in bp.SEC[sec]:
        if l.startswith(" * "):
            cells += 1
            t = l[3:]
            parts = [t] if word(bp.T(t)) in have else t.split(":", 1)
            missing += [(sec, p[:80]) for p in parts if word(bp.T(p)) not in have]
for k, rs in bp.cb.extra.items():                            # the additions
    for r in rs:
        if k in ("Front line of", "Place of"):              # sentence by sentence, each in the row of its unit
            own_ = {n for q in bp.cb.extra["Place of"] if bp.OWN(q["name"])[0] == bp.OWN(r["name"])[0] for _, n in bp.cb.counted(q["units"])}
            own_words = bp.pieces(r["how"]) if bp.PARTS and k == "Front line of" else bp.clauses(r["how"])
            for c in own_words + bp.clauses(r["why"]):
                if k == "Front line of" and c in own_words and any(bp.same_unit(m, n) for m in bp.named(c)[0] for n in own_):
                    continue                                # Place of says it again for that unit, in more detail
                cells += 1
                if word(bp.T(re.sub(r"[ ,;.]+$", "", c))) not in have:
                    missing.append((k, r["name"], c[:80]))
            continue
        for col, c in r.items():
            if k == "Build" and col == "label":             # the user's label wins over the one of the brief
                c = getattr(bp.L, "LABELS", {}).get(r["name"], c)
            if c in getattr(bp.L, "LEFT_OUT", {}) or k == "Level path" and bp.PARTS and r["name"] == data["meta"]["lord"]:      # his reasons stand rank by rank in the skill table of the brief
                continue
            if col not in ("units", "army", "guard", "fire", "skirmish", "verdict", "out", "in", "spec", "stage", "ranks", "points", "count", "units", "to", "shape") and c and c != "Anyone":
                cells += 1
                if word(bp.T(c)) not in have:
                    missing.append((k, c[:80]))
for n, _, why in bp.cb.tiers:
    cells += 1
    if word(bp.T(why)) not in have:
        missing.append((n, why[:80]))
say(not missing, f"{cells} cells and lines of the brief are on the page", str(missing[:4]) if missing else "")
heroes = sum(len(h["s"]) for h in data["heroes"])
want = sum(len(re.findall(r" \d(?=[,)]| \(|$)" if bp.PARTS else r"\(\d of \d", r[1])) for r in bp.table(6, "Hero"))
say(heroes == want, f"{want} hero skills", f"page has {heroes}")

# ------------------------------------------------------------ rules for the text
visible = " ".join(texts) + re.sub(r"<style>.*?</style>|<script.*?</script>", "", page, flags=re.S)
marks = re.findall(r"\[(?:[a-d]|U\d+|NO DATA|CHECK|T)\]", visible)
say(not marks, "no marks of ours in the text", str(marks[:5]) if marks else "")
say(not re.search(r"[\u2013\u2014]", page), "no long dashes")
say(not re.search(r"src=[\"']https?:|<link|url\(https?:|@import", page), "nothing is loaded from another site")
old = data["meta"]["storageKey"]
say(old in open(f"{ROOT}/index.html", encoding="utf-8").read(), "the start page reads the same save", old)
say(len(data["badges"]) == 16 and len({b["st"] for b in data["badges"]}) == 3, "16 badges in three stages")
say(all(sum(u["c"] for u in a["u"]) == 20 for a in data["armies"] if a["id"] not in bp.NEWARMY.values()), "every army of the brief has 20 units")


def after(a, s):
    """The units of an army after the swap s, as the page puts them together."""
    if not s:
        return a["u"]
    return [{**u, "at": s["at"].get(str(i), u["at"]), "c": len(s["at"].get(str(i), u["at"]))} for i, u in enumerate(a["u"])] + s["add"]


def steps_of(a, s):
    return [{**(a["steps"][k] if k >= 0 else {}), **d} for k, d in s["steps"]] if s else a["steps"]


wrong = []
for a in data["armies"]:
    for s in a["swaps"]:
        have, want = {u["n"]: u["c"] for u in after(a, s) if u["c"]}, {u["n"]: u["c"] for u in a["u"]}
        for n, c in s["o"]:
            want[n] -= c
        for n, c in s["i"]:
            want[n] = want.get(n, 0) + c
        if have != {n: c for n, c in want.items() if c} or sum(have.values()) != sum(u["c"] for u in a["u"]) or not all(st["u"] for st in steps_of(a, s)):
            wrong.append(f"{a['id']} against {s['r']}")
rows = len(bp.cb.extra["Enemy race"])
got = sum(bool(s["o"]) for a in data["armies"] for s in a["swaps"])
say(not wrong and got == rows, f"{rows} swaps give the army of the table", str(wrong[:3]) if wrong else f"page has {got}" if got != rows else "")
told, places = bp.cb.extra.get("Answer to", []), bp.cb.extra.get("Places against", [])
against = {bp.key(s["r"], a["n"]): s for a in data["armies"] for s in a["swaps"]}
wrong = [f"{r['army']}: {r['name']}" for r in told if (s := against.get(bp.key(r["name"], r["army"]))) is None or s.get("v") != r["verdict"] or bool(s["o"]) != (r["verdict"] in ("units", "both")) or bool(s.get("mv")) != (r["verdict"] in ("places", "both"))]
say(not wrong and sum("v" in s for s in against.values()) == len(told), f"{len(told)} answers to late enemies, each with its verdict, its swap and its new places", str(wrong[:3]) if wrong else "")
wrong = [f"{a['id']} against {s['r']}: {i}-{j}" for a in data["armies"] for s in a["swaps"] for i, j in (map(int, m.split("-")) for m in s.get("mv") or []) if i >= len(after(a, s)) or j >= after(a, s)[i]["c"]]
say(not wrong and sum(len(s.get("m") or []) for s in against.values()) == len([r for r in places if id(r) not in bp.STAYS]) + sum(map(len, getattr(bp.L, "STEP_PLACES", {}).values())), f"{len(places)} new places, every moved unit is in the army", str(wrong[:3]) if wrong else "")
say(set(data["foes"]) >= {r["name"] for r in told} and all(any(a["id"] == f["a"] for a in data["armies"]) for f in data["foes"].values()), f"{len(data['foes'])} late enemies, each with what it brings and the best army")
say({s["a"] for b in data["builds"] for s in b["st"].values()} == {a["id"] for a in data["armies"]} and all(any(u["n"] == b["lord"] for a in data["armies"] if a["id"] == s["a"] for u in a["u"]) for b in data["builds"] for s in b["st"].values()), f"{len(data['builds'])} builds, each with its lord in every army")

# ------------------------------------------------------------ text, map and steps name the same places
def true_place(z, u, p, us, rows, forest):
    """Does the place on the map fit the word in the table? Metres from the middle of the army: y grows to the rear."""
    x, y, _ = p
    front = [q[1] for us_, z_, *_ in rows if z_ == "front" for i, at in us_ for q in [us[i]["at"][j] for j in at] if us[i]["k"] == "line" and q[1] < 100]
    guns = [q for v in us if bp.BATTERIES(v["n"]) for q in v["at"]]
    if z == "hidden":
        if not forest:                                      # in Stalk: far out on a flank, not behind the line
            return abs(x) >= 60 and y < 45
        return forest[0] - 1 <= x <= forest[0] + forest[2] + 1 and forest[1] - 1 <= y <= forest[1] + forest[3] + 1
    if z == "air":
        return u["k"] == "air"
    if z == "front":                                        # heroes and lords ahead of the infantry, a second line at most 45 m deep
        if u["k"] in ("hero", "lord"):
            return y < min(front + [q[1] for v in us if v["k"] == "shot" for q in v["at"]] + [40])
        return y < min([q[1] for q in guns] + [60]) and y < 45
    if z in ("flank", "both flanks", "left flank", "right flank"):      # outside of the middle, or a second pair that closes the back of the guns
        return abs(x) >= 60 or bool(guns) and (abs(x) + u["w"] / 2 >= max(abs(q[0]) for q in guns) or y > max(q[1] for q in guns))
    if z == "centre" and u["k"] in ("lord", "hero") and abs(x) < 20:      # in the open lane of a Chevron, or behind the middle of the line
        return y > min(front + [0]) - 20 and (not guns or y < min(q[1] for q in guns))
    if z in ("second row", "centre"):
        near = [us[i]["at"][j][1] for us_, z_, *_ in rows if z_ == "front" for i, at in us_ for j in at if us[i]["k"] == "line" and abs(us[i]["at"][j][0] - x) < 30 and us[i]["at"][j][1] < 100]
        return y > max(near + [0]) and abs(x) <= max([110] + [abs(us[i]["at"][j][0]) + us[i]["w"] / 2 for us_, z_, *_ in rows if z_ == "front" for i, at in us_ for j in at]) and (not guns or y < max(q[1] for q in guns)) or not front
    if z == "rear":
        return y >= min(60, max(front or [40]) + 20)
    return y >= 20 + max([us[i]["at"][j][1] for us_, z_, *_ in rows if z_ == "front" for i, at in us_ for j in at if us[i]["k"] == "hero"] + [-20])      # reserve


plainly = lambda t: html.unescape(re.sub(r"<[^>]+>|which\?", "", t))
once, orange, off, alone, foreign, sight, guns_, still, number_ = [], [], [], [], [], [], [], [], []
for a in data["armies"]:
    for s in [None, *a["swaps"]]:
        us, rows, steps, who = after(a, s), (s or a)["rows"], steps_of(a, s), a["id"] + (" against " + s["r"] if s else "")
        race_ = re.sub(r" \(.*", "", s["r"]) if s else ""
        ids = [(i, j) for us_, *_ in rows for i, at in us_ for j in at]
        once += [who] * (sorted(ids) != [(i, j) for i, u in enumerate(us) for j in range(u["c"])])
        orange += [who] * ({f"{i}-{j}" for us_, _, _, _, src, _ in rows if src == "foe" for i, at in us_ for j in at} != set((s or {}).get("mv") or []))
        off += [f"{who}: {us[i]['n']} is not {z}, it stands at {us[i]['at'][j]}" for us_, z, h_, *_ in rows for i, at in us_ for j in at if not (us[i]["at"][j][1] > 100 and "reserve" in data["texts"][h_] or z == "rear" and "in front and two" in data["texts"][h_] or i < len(a["u"]) and us[i]["at"][j] in a["u"][i]["at"] and any(z == z_ and i in [i_ for i_, _ in us__] for us__, z_, *_ in a["rows"])) and not true_place(z, us[i], us[i]["at"][j], us, rows, (s or {}).get("forest") or a["forest"])]
        loose = any(z == "front" and src == "foe" and us[us_[0][0]]["k"] == "line" and len(us_[0][1]) == us[us_[0][0]]["c"] and "Chevron" not in data["texts"][h] for us_, z, h, _, src, _ in rows)
        for us_, z, h, w, src, job in rows:
            for t in (h, w, job):
                mine, theirs = bp.named(plainly(data["texts"][t]))
                if src != "foe":
                    alone += [f"{who}: {m} in the row of {us[us_[0][0]]['n']}" for c in bp.clauses(plainly(data["texts"][t])) for m in bp.absent(c, us) if t != h]
                    foreign += [f"{who}: {m} in the row of {us[us_[0][0]]['n']}" for m in theirs if race_ and t == w and not any(race_ in bp.FOEWORDS[x] for x in theirs)]
                    still += [f"{who}: Chevron in the row of {us[us_[0][0]]['n']}"] * (loose and "Chevron" in data["texts"][t])
        number_ += [f"{who}: {m}" for t in [plainly(data["texts"][t]) for r in rows for t in (r[2], r[3])] + [plainly(st["p"] + " " + st.get("y", "")) for st in steps] for c in bp.clauses(t) for m in bp.stale(c, us)]
        moved = {us[i]["n"] for us_, _, _, _, src, _ in rows if src == "foe" for i, _ in us_}
        for st in steps:
            mine, theirs = bp.named(plainly(st["p"]))
            alone += [f"{who}, step {st['h']}: {m}" for m in bp.absent(plainly(st["p"]), us) if race_ != "Dwarfs" or any(bp.same_unit(m, u["n"]) for u in a["u"] if not (s and any(o[0] in u["n"] for o in s["o"])))]      # against Dwarfs the enemy has our units too
            foreign += [f"{who}, step {st['h']}: {m}" for m in theirs if race_ and race_ not in bp.FOEWORDS[m]]
            sight += [f"{who}, step {st['h']}: {c}" for c in bp.clauses(plainly(st["p"])) if s and "y" not in st and bp.PLACED.search(c) and any(bp.same_unit(m, n) for m in bp.named(c)[0] for n in moved)]
            sight += [f"{who}, step {st['h']}: row {k} is no new place" for k in st["n"] if rows[k][4] != "foe"]
            guns_ += [f"{who}, step {st['h']}: {st['f']}"] * bool(s and st["f"] and st["f"] not in dict(data["guns"][s["r"]]))
        if s and any(set(range(len(us))) & {i for i, _ in us_} for us_, _, _, _, src, _ in rows if src == "foe") and any(st["h"] == "Contact" and not st["n"] and "y" not in st and {i for us_, _, _, _, src, _ in rows if src == "foe" for i, _ in us_} & set(st["u"]) for st in steps):
            sight.append(who + ": the step Contact is silent about a new place")
n_ = sum(1 + len(a["swaps"]) for a in data["armies"])
cut_ = sorted({plainly(data["texts"][t])[:120] for a in data["armies"] for x in [a, *a["swaps"]] for r in x["rows"] for t in (r[2], r[3]) if re.search(r"^[a-z]|\. (?:and|while|or|but) ", plainly(data["texts"][t]))})
say(not cut_, "every sentence of the table of places is whole", str(cut_[:4]) if cut_ else "")
for bad_, text in ((once, "every unit has exactly one row in the table of places"), (orange, "the orange units on the map are those of the orange rows"), (off, "every unit stands on the map where the table says"), (still, "no Chevron in the words when the line spreads out"),
                   (alone, "no place and no step names a unit the army does not have"), (foreign, "no step and no reason is about another enemy"), (sight, "no step keeps the old place of a unit that has a new one"), (guns_, "the gun on the map belongs to the chosen enemy"),
                   (sorted(set(number_)), "every number of units in the table and the steps fits the army")):
    say(not bad_, f"{n_} armies: {text}", f"{len(bad_)}: {bad_[:4]}" if bad_ else "")

land = {r[0]: r for r in data["land"]}
where = {m[0]: (int(m[1]), int(m[2])) for f, t in bp.DATA.items() if f.startswith(f"map_{A.lord}") for m in re.findall(r"^\| ([^|]+?)(?: \(capital\))? \| [^|]+ \| [^|]+ \| (\d+) (\d+) \|", t, re.M)}
say(len(where) == len(land) and all(where[n] == (r[1], r[2]) for n, r in land.items()), f"{len(land)} settlements stand where the data puts them")
say(all(p["t"] in data["tiers"] and p["pins"] and p["v"] for p in data["places"]), f"{len(data['places'])} rows of the brief have a tier, a pin and a value")

def corners(u, at):
    a = math.radians(at[2])
    return [(at[0] + x * math.cos(a) - y * math.sin(a), at[1] + x * math.sin(a) + y * math.cos(a)) for x, y in ((-u["w"] / 2, -u["d"] / 2), (u["w"] / 2, -u["d"] / 2), (u["w"] / 2, u["d"] / 2), (-u["w"] / 2, u["d"] / 2))]


def overlap(p, q):
    """Do two blocks cover each other by more than half a metre? Checked along the sides of both."""
    for poly in (p, q):
        for i in range(4):
            nx, ny = poly[(i + 1) % 4][1] - poly[i][1], poly[i][0] - poly[(i + 1) % 4][0]
            n = math.hypot(nx, ny) or 1
            a, b = ([(x * nx + y * ny) / n for x, y in z] for z in (p, q))
            if min(max(a), max(b)) - max(min(a), min(b)) < .5:
                return False
    return True


clash = []
for name, us in [(a["id"], a["u"]) for a in data["armies"]] + [(f"{a['id']} against {s['r']}", after(a, s)) for a in data["armies"] for s in a["swaps"]]:
    bl = [(u["n"], corners(u, at)) for u in us if u["w"] and u["k"] != "air" for at in u["at"]]
    clash += [f"{name}: {m} and {n}" for i, (m, p) in enumerate(bl) for n, q in bl[i + 1:] if overlap(p, q)]
say(not clash, "no ground unit stands on another in its true size, swaps included", str(clash[:3]) if clash else "")
say(all(u["w"] or u["k"] in ("lord", "hero") for a in data["armies"] for u in a["u"]) and all(u["arc"] for a in data["armies"] for u in a["u"] if u["r"] and u["k"] != "hero"), "every unit has its size, every shooter its firing arc")

# ------------------------------------------------------------ in a browser
if A.browser:
    from playwright.sync_api import sync_playwright
    url = "file://" + FILE
    adv, was = data["adv"], next(k for k, v in data["oldbuilds"].items() if v != "main")      # does this lord have Adventures, and the name of a build in the older page
    save = {"checked": [2, 3, 4], "flexMode": was, "rosterPreset": "malakai", "mapPreset": "x", "openerDone": ["op1"], "traitsDone": ["tr1"], "advDone": ["adv1"], "rpActsDone": ["act1"], "rpOathsActive": ["oath2"], "unlockedLHs": [data["legends"][-1]["id"]], "somethingelse": 7}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, w, h in (("desktop", 1440, 900), ("side panel", 820, 900), ("phone", 390, 844), ("small phone", 340, 700)):
            c = b.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce")
            pg, errs = c.new_page(), []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("request", lambda r: errs.append("request to " + r.url[:80]) if r.url.startswith("http") else None)
            pg.goto(url)
            pg.evaluate("s => localStorage.setItem(s[0], s[1])", [old, json.dumps(save)])
            wide = []
            for x in ("overview", "battle", "lord", "command", "goals", "empire", "lore"):
                pg.goto("about:blank")
                pg.goto(f"{url}#{x}")
                pg.evaluate("document.querySelectorAll('.page.on details').forEach(d => d.open = true)")
                if pg.evaluate("document.documentElement.scrollWidth > innerWidth"):
                    wide.append(x)
            say(not wide, f"{name}: no sideways scrolling", ", ".join(wide))
            dead = pg.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].map(a => a.hash.slice(1)).filter(h => !document.getElementById(h) && !document.getElementById('p-' + h))")
            say(not dead, f"{name}: every link has a target", str(dead[:5]) if dead else "")
            mute = pg.evaluate("[...document.querySelectorAll('button,input,a')].filter(e => !(e.textContent.trim() || e.ariaLabel || e.placeholder || e.closest('label'))).length")
            say(not mute, f"{name}: every control has a name", str(mute) if mute else "")
            pg.goto("about:blank")
            pg.goto(url)
            got = pg.evaluate("() => ({rank: document.querySelector('#rankout').value, v: document.querySelector('#lord-pick [aria-pressed=true]').dataset.pick, m: (document.querySelector('#adv1 .tag') || {}).textContent, t: document.querySelectorAll('[data-f]:checked').length})")
            say(got["rank"] == "4" and got["v"] == (data["oldbuilds"][was] if any(b["id"] == data["oldbuilds"][was] for b in data["builds"]) else "main") + "||" and got["m"] == ("Finished" if adv else None) and got["t"] == 4 + (len(next(a for a in adv if a["id"] == "adv1")["m"]) if adv else 0), f"{name}: a save of the older page loads", str(got))
            pg.locator("#where input.check").first.click()
            toast = pg.locator("#toast").inner_text()
            pg.locator('[data-step="turn1"]').click()
            pg.goto(f"{url}#goals-adventures")
            pg.evaluate("document.querySelectorAll('#advs details').forEach(d => d.open = true)")
            for i in range(pg.locator('[data-id^="adv2-"]').count()):
                pg.locator(f'[data-id="adv2-{i}"]').click()
            pg.reload()
            s = json.loads(pg.evaluate("k => localStorage.getItem(k)", old))
            first, second = data["badges"][:2]
            say(s["badges"] == [first["id"]] and s["turn"] == 2 and ("adv2" in s["advDone"] or not adv) and s["somethingelse"] == 7, f"{name}: badge, turn and Adventure are saved, unknown fields stay")
            say(first["n"] in toast and "Next goal: " + second["n"] in toast, f"{name}: the message names the gain and the next goal")
            pg.goto("about:blank")
            pg.goto(url)
            pg.locator("#opensearch").click()
            pg.locator("#q").fill("wrath & ruin")
            hit = pg.locator("#res button").first.inner_text() if pg.locator("#res button").count() else ""
            say("Wrath & Ruin" in hit, f"{name}: the search finds a skill", hit.split("\n")[0])
            pg.goto("about:blank")
            pg.goto(f"{url}#empire-places")
            seen = []
            for v in range(len(data["views"])):
                pg.locator(f'[data-view="{v}"]').click()
                _, ax, ay, aw, ah = data["views"][v]
                x, y, vw, vh = (float(n) for n in pg.locator("#land").get_attribute("viewBox").split())
                pins = sum(x < data["land"][i][1] < x + vw and y < data["land"][i][2] < y + vh for p in data["places"] for i, _ in p["pins"])
                seen.append(pg.locator("#land g[data-pin]").count() == pins and x <= ax + 1 and y <= ay + 1 and x + vw >= ax + aw - 1 and y + vh >= ay + ah - 1)
            pg.locator('[data-view="0"]').click()
            wrong = []
            for i, p in enumerate(data["places"]):
                pg.locator(f'button[data-pin="{i}"]').first.evaluate("b => b.click()")
                if p["n"].split(" (")[0] not in html.unescape(pg.locator("#landcard h3").first.inner_text()):
                    wrong.append(p["n"])
            say(all(seen) and not wrong, f"{name}: the map shows every pin and its card", str(wrong[:3]) if wrong else "")
            wrong = []
            for g, v, fits in [("t", t, lambda p, i, pt, t=t: pt == t) for t in {x[1] for p in data["places"] for x in p["pins"]}] + [("k", k, lambda p, i, pt, k=k: k in [v[0] for v in p["v"]]) for k in data["kinds"]] \
                    + [("c", str(n), lambda p, i, pt, n=n: data["land"][i][3] == n) for n in range(3)] + [("w", "1", lambda p, i, pt: data["land"][i][4] == "yes")]:
                pill = pg.locator(f'#filters [data-filter="{g}"][data-v="{v}"]')
                if not pill.count():
                    continue
                pill.click()
                want = [i for i, p in enumerate(data["places"]) if any(fits(p, *x) for x in p["pins"])]
                got = pg.evaluate("[...document.querySelectorAll('#places .fold:not([hidden])')].map(e => +e.id.slice(6)).sort((a, b) => a - b)")
                if got != want:
                    wrong.append(f"{g}={v}")
                pill.click()
            say(not wrong and pg.locator("#places .fold:not([hidden])").count() == len(data["places"]), f"{name}: every filter shows the right settlements", str(wrong[:4]) if wrong else "")
            for page_id, svg in (("empire-map", "land"), ("battle-map", "map")):
                pg.goto("about:blank")
                pg.goto(f"{url}#{page_id}")
                pg.locator(f"#{svg}").scroll_into_view_if_needed()
                pg.wait_for_timeout(400)
                box = lambda: [float(x) for x in pg.locator(f"#{svg}").get_attribute("viewBox").split()]
                r = pg.locator(f"#{svg}").bounding_box()
                mx, my, first, card = r["x"] + r["width"] / 2, r["y"] + r["height"] / 2, box(), pg.locator(".page.on .insp").inner_text()
                pg.mouse.move(mx, my)
                pg.mouse.down()
                pg.mouse.move(mx - 40, my - 30, steps=4)
                pg.mouse.move(mx - 80, my - 60, steps=4)
                pg.mouse.up()
                pg.wait_for_timeout(120)
                moved = box()
                pg.mouse.wheel(0, -300)
                pg.wait_for_timeout(120)
                near = box()
                pg.locator(f'[data-cam="{svg}"][data-do="out"]').click()
                far = box()
                pg.locator(f'[data-cam="{svg}"][data-do="home"]').click()
                say(moved[0] > first[0] + 5 and moved[1] > first[1] + 5 and abs(moved[2] - first[2]) < 1 and near[2] < moved[2] * .95 and far[2] > near[2] and max(abs(a - b) for a, b in zip(box(), first)) < 1, f"{name}: {svg} can be dragged, zoomed and sent back")
                say(pg.locator(".page.on .insp").inner_text() == card, f"{name}: a drag on {svg} selects nothing")
                share = r["width"] / w
                say(r["height"] >= 330 and share >= (.68 if w > 1099 else .85), f"{name}: {svg} is large", f"{r['width']:.0f} x {r['height']:.0f} px")
                pg.locator(f'[data-cam="{svg}"][data-do="big"]').click()
                r2, vb = pg.locator(f"#{svg}").bounding_box(), box()
                pg.keyboard.press("Escape")
                say(r2["width"] * r2["height"] > r["width"] * r["height"] and abs(vb[2] / vb[3] - r2["width"] / r2["height"]) < .02 and not pg.locator(".field.big").count() and abs(pg.locator(f"#{svg}").bounding_box()["width"] - r["width"]) < 1, f"{name}: {svg} opens large and closes with Escape", f"{r2['width']:.0f} x {r2['height']:.0f} px")
            pg.goto("about:blank")
            wrong = []
            for page_id, leg in (("lord", True), ("command", False)):
                pg.goto("about:blank")
                pg.goto(f"{url}#{page_id}")
                for x in (x for x in data["builds"] if x["leg"] == leg):
                    pg.locator(f'#{page_id}-pick [data-pick="{x["id"]}||"]').click()
                    want = list(dict.fromkeys(u["n"] for s in x["st"].values() for u in next(a for a in data["armies"] if a["id"] == s["a"])["u"] if u["k"] == "hero"))
                    shown = pg.evaluate(f"[...document.querySelectorAll('#{page_id}-with .hero h3')].map(e => e.textContent.replace(/^\\d+ x /, ''))")
                    cards = pg.locator(f"#{page_id}-head a[data-pick]").count()
                    empty = [k for k in ("lv", "kit", "with") if len(pg.locator(f"#{page_id}-{k}").inner_text()) < 40]
                    bare = [h for h in shown if any(h in g["n"].split(" or ") for g in data["gear"]) and "Gear and Runes" not in pg.evaluate("s => document.getElementById(s).textContent", f"{page_id}-hero-" + re.sub(r"[^a-z0-9]+", "-", h.lower()))]
                    people = [x["lord"]] + want
                    runes = [r["n"] for r in data["prio"] if any(g["i"] == r["n"] and g["who"] in people and ("*" in g["in"] or x["id"] in g["in"]) for g in data["kit"])]
                    order = pg.evaluate(f"[...document.querySelectorAll('#{page_id}-runes tbody th')].map(e => e.textContent)")
                    if order != runes:
                        wrong.append((x["id"], "Rune order", order, runes))
                    if shown != want or cards != len(x["st"]) or empty or bare or (x["lord"] == data["meta"]["lord"]) != (pg.locator(f"#{page_id} #skills, #p-{page_id} #skills").count() == 1):
                        wrong.append((x["id"], shown, empty, bare))
            say(not wrong and not any(u["n"] == data["meta"]["lord"] for x in data["builds"] if not x["leg"] for s in x["st"].values() for a in data["armies"] if a["id"] == s["a"] for u in a["u"]), f"{name}: every build shows its levels, gear, heroes and armies", str(wrong[:2]) if wrong else "")
            pg.goto(f"{url}#hero-garagrim-ironfist")
            one = pg.locator(".page.on .hero[id$='-hero-garagrim-ironfist']")
            say(one.count() == 1 and one.is_visible() and "Gear" in one.inner_text() if any(u["n"] == "Garagrim Ironfist" for a in data["armies"] for u in a["u"]) else True, f"{name}: a link to a hero opens the build that has him")
            pg.goto("about:blank")
            pg.goto(f"{url}#battle-map")
            bad = []
            slots = lambda: pg.evaluate("[...document.querySelectorAll('#slots .slot')].map(e => e.title).sort()")
            for x in data["builds"]:
                pg.locator(f'#choose [data-pick="{x["id"]}||"]').click()
                for k, s in x["st"].items():
                    pg.locator(f'#choose [data-pick="{x["id"]}|{k}|"]').click()
                    a = next(a for a in data["armies"] if a["id"] == s["a"])
                    for foe in [None] + a["swaps"]:
                        if foe and not pg.locator(f'#choose [data-pick="||{foe["r"]}"]').count():      # a faction has its button once its race is chosen
                            pg.locator("#choose .pills:not(.kin) button", has_text=re.compile("^" + re.escape(foe["r"].split(" (")[0]) + "$")).click()
                        pg.locator(f'#choose [data-pick="||{foe["r"] if foe else "-"}"]').first.click()
                        us, what = after(a, foe) if foe else a["u"], f"{x['id']} {k} {foe['r'] if foe else ''}"
                        if slots() != sorted(u["n"] for u in us for _ in range(u["c"])) or pg.locator("#slots .new").count() != (sum(c for _, c in foe["i"]) if foe else 0) or pg.locator("#swapbox .swapin").count() != bool(foe and foe["o"]):
                            bad.append(what + ": wrong units")
                        if foe and (pg.locator("#swapbox .moves li").count() != len(foe.get("m") or []) or foe.get("v") and not pg.locator("#swapbox .told .tag").count()):
                            bad.append(what + ": wrong answer")
                        up = int(pg.locator("#armyfacts b").first.inner_text())
                        if up != sum(u["g"][1] * u["c"] for u in us):
                            bad.append(what + ": wrong upkeep")
                        steps, rows = steps_of(a, foe), (foe or a)["rows"]
                        guns = data["guns"][foe["r"]] if foe else [[r["n"], r["m"]] for r in data["reach"] if r["f"]]
                        seen = pg.evaluate("""() => ({rows: document.querySelectorAll('#who tbody tr').length, hot: document.querySelectorAll('#who tbody tr.np').length, steps: document.querySelectorAll('#steps li').length, np: document.querySelectorAll('#steps .np').length,
                          guns: document.querySelectorAll('#reach .foe').length, options: document.querySelectorAll('#foe option').length - 1, cases: [...document.querySelectorAll('#drills > details:not(#drills-off) h3')].map(e => e.textContent)})""")
                        here = [d["h"] for d in data["drills"] if all(any(u["c"] and u["n"] == n for u in us) for n in d["n"]) and (not d["r"] or not foe or foe["r"].split(" (")[0] in d["r"])]
                        if seen["rows"] != len(rows) or seen["hot"] != sum(r[4] == "foe" for r in rows) or seen["steps"] != len(steps) or seen["np"] != sum(len(st["n"]) for st in steps) or seen["guns"] != len(guns) or seen["options"] != len(guns) or sorted(html.unescape(h) for h in here) != sorted(seen["cases"]):
                            bad.append(f"{what}: places, steps, guns or cases {seen}")
                        for k in range(len(rows)):
                            pg.locator(f'[data-who="{k}"]').evaluate("b => b.click()")
                            if pg.locator('#slots .slot[aria-pressed="true"]').count() != sum(len(at) for _, at in rows[k][0]):
                                bad.append(f"{what} row {k + 1}")
                        for i, st in enumerate(steps):
                            pg.locator(f'[data-bstep="{i}"]').evaluate("b => b.click()")
                            if pg.locator('#slots .slot[aria-pressed="true"]').count() != sum(us[j]["c"] for j in st["u"]):
                                bad.append(f"{what} step {i + 1}")
                        pg.locator('[data-group="*"]').evaluate("b => b.click()")
                        if pg.locator('#slots .slot[aria-pressed="true"]').count() != sum(u["c"] for u in us if u["r"]):
                            bad.append(what + " all who shoot")
                        if pg.locator("#ctrl [data-ctrl]").count():
                            n = 0
                            for i in range(pg.locator("#ctrl [data-ctrl]").count()):
                                pg.locator(f'#ctrl [data-ctrl="{i}"]').evaluate("b => b.click()")
                                n += pg.locator('#slots .slot[aria-pressed="true"]').count()
                            if n != sum(u["c"] for u in us) - (sum(c for _, c in foe["i"]) if foe else 0):
                                bad.append(what + f" control groups hold {n}")
            pg.reload()
            kept = pg.locator("#choose [aria-pressed=true]").first.get_attribute("data-pick")
            say(kept == data["builds"][-1]["id"] + "||", f"{name}: the chosen build is still there after a reload", str(kept))
            pg.locator("#opensearch").click()
            foe = next(((a, s) for a in data["armies"] for s in a["swaps"] if s["o"]), None)
            if foe:
                pg.locator("#q").fill("against " + foe[1]["r"])
                pg.locator("#res button").first.click()
                say(pg.locator("#swapbox .swapin").count() == 1 and foe[1]["r"] in pg.locator("#swapbox").inner_text(), f"{name}: the search opens a swap in its army")
            # ---- the turn decides the stage, the enemy stays, the bar leads to the advice
            fresh = lambda h="", s=None: (pg.goto("about:blank"), pg.goto(url), pg.evaluate("s => s ? localStorage.setItem(s[0], s[1]) : localStorage.clear()", [old, json.dumps(s)] if s else None), pg.goto("about:blank"), pg.goto(url + h), pg.wait_for_timeout(60))
            chosen = lambda: pg.evaluate("[...document.querySelectorAll('#choose [aria-pressed=true]')].map(e => e.dataset.pick)")
            typed = lambda n: (pg.goto(f"{url}#overview"), pg.locator("#turnout").fill(str(n)), pg.locator("#turnout").press("Enter"), pg.goto(f"{url}#battle"))
            main, starts, stages = data["builds"][0], [x[0] for x in data["byturn"]], ["early", "mid", "late"]
            fresh()
            got = []
            for i, n in enumerate(starts):
                for t in {n, (starts[i + 1] if i + 1 < len(starts) else 200) - 1}:
                    typed(t)
                    got.append(chosen()[1] == f"{main['id']}|{stages[i]}|" and pg.locator("#choose .nowtag").count() == 1)
            pg.locator(f'#choose [data-pick="{main["id"]}|early|"]').click()
            pg.reload()
            got.append(chosen()[1] == f"{main['id']}|early|")
            typed(starts[1])
            got.append(chosen()[1] == f"{main['id']}|mid|")
            say(all(got), f"{name}: Battle opens on the stage of the turn, and a choice by hand stays until the next stage", str(got) if not all(got) else "")
            here = {k: next(a for a in data["armies"] if a["id"] == v["a"]) for k, v in main["st"].items()}
            named = next((s["r"] for s in here["late"]["swaps"] if " (" in s["r"] and s["r"].split(" (")[0] in [x["r"] for x in here["mid"]["swaps"]] and s["r"] not in [x["r"] for x in here["mid"]["swaps"]]), None) or next(s["r"] for s in here["late"]["swaps"] if " (" in s["r"])
            race_ = named.split(" (")[0]
            fresh("#battle", {"turn": 60})
            pg.evaluate("([b, r]) => pick(b, 'late', r)", [main["id"], named])
            pg.reload()
            got = [f"||{named}" in chosen()]
            pg.evaluate("b => pick(b, 'mid', '')", main["id"])
            known = [x["r"] for x in here["mid"]["swaps"]]
            got.append((f"||{named}" if named in known else f"||{race_}" if race_ in known else "||-") in chosen())
            pg.evaluate("b => pick(b, 'late', '')", main["id"])
            got.append(f"||{named}" in chosen())
            say(all(got), f"{name}: the enemy is still there after a reload and after a look at another army", f"{named} {got}" if not all(got) else "")
            sight = lambda q: pg.evaluate("q => { const r = document.querySelector(q).getBoundingClientRect(); return r.height > 0 && r.top >= 60 && r.top < innerHeight - 150; }", q)
            pg.evaluate("scrollTo(0, 0)")
            pg.wait_for_timeout(150)
            bar, got = pg.locator("#pickbar"), []
            if w < 900:
                got += [bar.is_visible(), main["n"] in bar.inner_text() and "Late" in bar.inner_text() and race_ in bar.inner_text()]
                bar.locator("button").click()
                pg.wait_for_timeout(200)
                got += [sight("#swapbox")]
            else:
                got += [not bar.is_visible()]
            pg.evaluate("document.querySelector('#battle-map').scrollIntoView()")
            pg.wait_for_timeout(200)
            got += [bar.is_visible() and bar.locator("button").inner_text() == "Change" and main["n"] in bar.inner_text()]
            bar.locator("button").click()
            pg.wait_for_timeout(200)
            got += [sight("#choose")]
            say(all(got), f"{name}: the bar says what is chosen, leads to the advice and back", str(got) if not all(got) else "")
            # ---- the strip of the turns, ticks for technologies and levels, badges, search, words
            fresh()
            pg.evaluate("document.querySelector('#planbox').scrollLeft = 0")
            box = pg.locator("#sky").bounding_box()
            pg.mouse.click(box["x"] + box["width"] * 9 / (data["meta"]["maxTurn"] - 1), box["y"] + 20)
            got = [pg.locator("#turnout").input_value()]
            pg.locator("#sky").focus()
            pg.keyboard.press("ArrowRight")
            got.append(pg.locator("#turnout").input_value())
            pg.locator("#rankout").fill("70")
            pg.locator("#rankout").press("Enter")
            got.append(pg.locator("#rankout").input_value())
            say(got == ["10", "11", "50"], f"{name}: a tap on the strip, an arrow key and a typed number set turn and rank", str(got))
            fresh("#empire-tech")
            pg.locator("#tech .check").nth(2).click()
            pg.locator("#tech .u").first.evaluate("b => b.click()")
            pg.goto(f"{url}#command-skills")
            gen = next(x for x in data["builds"] if not x["leg"])
            steps = pg.locator("#command-skills .path").first.locator("[data-lv]")
            steps.nth(4).click()
            five = [steps.nth(i).is_checked() for i in range(7)]
            pg.reload()
            again = [steps.nth(i).is_checked() for i in range(7)]
            steps.nth(2).click()
            back = [steps.nth(i).is_checked() for i in range(4)]
            s = json.loads(pg.evaluate("k => localStorage.getItem(k)", old))
            say(five == again == [True] * 5 + [False] * 2 and back == [True, True, False, False] and len(s["techDone"]) == 1 and pg.locator("#tech .check:checked").count() == 1, f"{name}: ticks for technologies and levels are saved", str([five, again, back, s["techDone"]]))
            text = pg.evaluate("() => JSON.stringify(S)")
            pg.goto(f"{url}#overview")
            pg.locator('[data-act="reset"]').click()
            pg.locator('[data-act="reallyreset"]').click()
            gone = pg.evaluate("() => [S.techDone.length, Object.keys(S.ranks).length, document.querySelectorAll('#tech .check:checked, [data-lv]:checked').length]")
            pg.locator('[data-act="restore"]').click()
            pg.locator("#paste").fill(text)
            pg.locator('[data-act="load"]').click()
            back = pg.evaluate("() => [S.techDone.length, Object.keys(S.ranks).length, document.querySelectorAll('#tech .check:checked').length, document.querySelectorAll('#command-skills [data-lv]:checked').length]")
            say(gone == [0, 0, 0] and back == [1, 1, 1, 2], f"{name}: clearing and loading progress take technologies and levels along", f"{gone} {back}")
            pg.goto(f"{url}#goals")
            say(pg.locator(".goal .donebtn").count() == len(data["badges"]) and pg.locator(".goal .donebtn").first.inner_text() == "Mark as done", f"{name}: every badge has a button that says what it does")
            pg.locator(".goal .donebtn").first.click()
            say("Done" in pg.locator(".goal .donebtn").first.inner_text() and json.loads(pg.evaluate("k => localStorage.getItem(k)", old))["badges"] == [data["badges"][0]["id"]], f"{name}: the button earns the badge")
            miss = []
            for text, want in [x for x in (("steam tanks", "Steam Tank"), ("clan eshin", "Clan Eshin"), ("clan mors", "Clan Mors"), ("helstorm rocket batteries", "Helstorm Rocket Batteries")) if x[1] in json.dumps(data["foes"]) + json.dumps(data["guns"])] + [(x[0].lower(), x[0]) for x in data["words"]] + [(html.unescape(t["h"]), t["h"]) for t in data["trouble"]]:
                pg.evaluate("t => { const q = document.querySelector('#q'); q.value = t; search(); }", text)
                if want not in pg.evaluate("[...document.querySelectorAll('#res b')].map(e => e.innerHTML).join('|')"):
                    miss.append(text)
            say(not miss, f"{name}: the search finds enemies, their units, words and troubles", str(miss) if miss else "")
            pg.goto(f"{url}#empire-whatif")
            say(pg.locator("#empire-defence").is_visible() and pg.locator("#empire-defence .casebox").count() == len(data["risks"]) + len(data["whatif"]) and pg.locator("#empire-defence .fold").count() == len(data["trouble"]), f"{name}: every risk and every what if stands once, an old link still leads there")
            if data["air"]:
                cells = pg.evaluate("[...document.querySelectorAll('.airrow summary>span')].map(e => [e.firstChild.textContent, e.dataset.l])")
                say(sorted(cells) == sorted([[html.unescape(n), html.unescape(data["air"]["f"][k][0])] for r in data["air"]["r"] for n, k, *_ in r["c"]]), f"{name}: the airship shows every compartment under its frame")
            if data["first"]:
                m = next((x for x in data["first"] if x["i"] >= 0), data["first"][0])
                pg.goto(f"{url}#goals-first")
                card = pg.locator(f"#first-{m['id']}")
                card.locator(".check").click()
                pg.reload()
                got = [pg.locator(".firstm").count() == len(data["first"]), card.is_visible() and card.locator(".check").is_checked(), html.unescape(m["n"]) in card.inner_text() and all(html.unescape(x) in card.inner_text() for x in m["r"])]
                if m["i"] >= 0:
                    card.locator("button").last.click()
                    pg.wait_for_timeout(200)
                    got += [pg.locator("#empire-map").is_visible() and data["land"][m["i"]][0] in pg.locator("#landcard").inner_text()]
                    pg.keyboard.press("Tab")
                pg.evaluate("t => { const q = document.querySelector('#q'); q.value = t; search(); }", html.unescape(m["n"]).lower())
                got += [f"first-{m['id']}" in pg.evaluate("[...document.querySelectorAll('#res button')].map(e => e.dataset.go)")]
                say(all(got), f"{name}: missions from turn 1 stand on Goals, can be ticked, lead to the map and are found", str(got) if not all(got) else "")
            pg.goto(f"{url}#battle")
            few = []
            for a in data["armies"]:
                for x in a["swaps"]:
                    n = sum(c for _, c in x["i"])
                    if n:
                        pg.evaluate("([a, r]) => { chooseArmy(a); S.foe = r; pick(); }", [a["id"], x["r"]])
                        if pg.locator('#map .plus').count() != n or pg.locator("#edges .edge").count() < 1:
                            few.append(f"{a['id']} against {x['r']}")
            say(not few, f"{name}: every new unit has its plus on the map", str(few[:4]) if few else "")
            say(not bad, f"{name}: every build, stage and enemy shows the right 20 units, upkeep, steps and groups", str(bad[:3]) if bad else "")
            say(not errs, f"{name}: no errors", str(errs[:3]) if errs else "")
            c.close()
        for rights in ("allow-scripts", "allow-scripts allow-same-origin"):       # the preview of a chat app: a frame without an address, sometimes without storage
            pg, errs = b.new_page(), []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.set_content(f'<iframe id="f" style="width:1200px;height:800px" sandbox="{rights}"></iframe>')
            pg.evaluate("t => document.getElementById('f').srcdoc = t", page)
            pg.wait_for_timeout(800)
            fr = pg.frames[-1]
            for x in ("battle", "lord", "command", "goals", "empire", "lore", "overview"):
                fr.locator(f'.nav a[href="#{x}"]').click()
                say(fr.evaluate("document.querySelector('.page.on').id") == "p-" + x, f"preview frame ({rights}): {x} opens") if fr.evaluate("document.querySelector('.page.on').id") != "p-" + x else None
            say(not errs, f"preview frame ({rights}): all tabs open, no errors", str(errs[:2]) if errs else "")
            pg.close()
        b.close()
print("\n" + ("no errors found" if not fail else f"{fail} FAILED"))
sys.exit(bool(fail))
