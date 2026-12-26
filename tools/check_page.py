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
        for r in rows:
            for h, c in zip(head, r):
                if re.fullmatch(r"[\d ,to]*", c) or h.startswith(("Track", "Skills in order", "Stage", "Order", "Count", "Points in this")) or h in ("Line", "Rank"):
                    continue                                # numbers and columns that the page splits up. check_brief.py tests them
                cells += 1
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
        for col, c in r.items():
            if col not in ("units", "army", "guard", "fire", "skirmish", "verdict", "out", "in"):
                cells += 1
                if word(bp.T(c)) not in have:
                    missing.append((k, c[:80]))
for n, _, why in bp.cb.tiers:
    cells += 1
    if word(bp.T(why)) not in have:
        missing.append((n, why[:80]))
say(not missing, f"{cells} cells and lines of the brief are on the page", str(missing[:4]) if missing else "")
heroes = sum(len(h["s"]) for h in data["heroes"])
want = sum(len(re.findall(r"\(\d of \d", r[1])) for r in bp.table(6, "Hero"))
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
say(all(sum(u["c"] for u in a["u"]) == 20 for a in data["armies"]), "every army has 20 units")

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
for a in data["armies"]:
    bl = [(u["n"], corners(u, at)) for u in a["u"] if u["w"] and u["k"] != "air" for at in u["at"]]
    clash += [f"{a['id']}: {m} and {n}" for i, (m, p) in enumerate(bl) for n, q in bl[i + 1:] if overlap(p, q)]
say(not clash, "no ground unit stands on another in its true size", str(clash[:3]) if clash else "")
say(all(u["w"] or u["k"] in ("lord", "hero") for a in data["armies"] for u in a["u"]) and all(u["arc"] for a in data["armies"] for u in a["u"] if u["r"] and u["k"] != "hero"), "every unit has its size, every shooter its firing arc")

# ------------------------------------------------------------ in a browser
if A.browser:
    from playwright.sync_api import sync_playwright
    url = "file://" + FILE
    save = {"checked": [2, 3, 4], "flexMode": "anvil", "rosterPreset": "malakai", "mapPreset": "x", "openerDone": ["op1"], "traitsDone": ["tr1"], "advDone": ["adv1"], "rpActsDone": ["act1"], "rpOathsActive": ["oath2"], "unlockedLHs": ["ulrika"], "somethingelse": 7}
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
            got = pg.evaluate("() => ({rank: document.querySelector('#rankout').textContent, v: document.querySelector('#variants [aria-pressed=true]').dataset.var, m: document.querySelector('#adv1 .tag').textContent, t: document.querySelectorAll('[data-f]:checked').length})")
            say(got["rank"] == "4" and got["v"] == "A" and got["m"] == "Finished" and got["t"] == 11, f"{name}: a save of the older page loads", str(got))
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
            say(s["badges"] == [first["id"]] and s["turn"] == 2 and "adv2" in s["advDone"] and s["somethingelse"] == 7, f"{name}: badge, turn and Adventure are saved, unknown fields stay")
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
            pg.goto(f"{url}#command")
            wrong = []
            for t in data["teams"]:
                pg.locator(f'#teams [data-team="{t["id"]}"]').click()
                shown = pg.evaluate("[...document.querySelectorAll('#team .leader h3')].map(e => e.textContent.replace(/^\\d+ x /, ''))")
                text = pg.locator("#team").inner_text()
                if shown != [x["n"] for x in t["l"]] or any(x["n"] != data["meta"]["lord"] and any(g["n"].split(" or ").count(x["n"]) for g in data["gear"]) and "Gear" not in text for x in t["l"]):
                    wrong.append(t["id"])
            pg.goto(f"{url}#hero-garagrim-ironfist")
            say(not wrong and pg.locator("#hero-garagrim-ironfist").is_visible() if any(x["n"] == "Garagrim Ironfist" for t in data["teams"] for x in t["l"]) else not wrong, f"{name}: every army shows its lord and heroes, and a link to a hero opens his army", str(wrong[:3]) if wrong else "")
            pg.goto("about:blank")
            pg.goto(f"{url}#battle-map")
            bad = []
            for a in data["armies"]:
                pg.locator(f'#armies [data-army="{a["id"]}"]').click()
                for i, st in enumerate(a["steps"]):
                    pg.locator(f'[data-bstep="{i}"]').evaluate("b => b.click()")
                    if pg.locator('.slot[aria-pressed="true"]').count() != sum(a["u"][j]["c"] for j in st["u"]):
                        bad.append(f"{a['id']} step {i + 1}")
                pg.locator('[data-group="*"]').evaluate("b => b.click()")
                if pg.locator('.slot[aria-pressed="true"]').count() != sum(u["c"] for u in a["u"] if u["r"]):
                    bad.append(a["id"] + " all who shoot")
            say(not bad, f"{name}: the steps and groups of every army select the right units", str(bad[:3]) if bad else "")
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
