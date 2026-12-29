#!/usr/bin/env python3
"""Checks a brief from Gemini against the files in data/. It tests facts, not taste: skill names, ranks, needs, locks, the 49 points,
hero builds, army sizes, technology order, item prices, and whether every name in the tables exists.

  python3 -B tools/check_brief.py --brief strategy/malakai.md --race dwarfs --lord "Malakai Makaisson"

strategy/<lord>_additions.md, if it exists, is read as a part of the brief: control groups, abilities, swaps, holding armies, what if.
strategy/<lord>_builds.md, if it exists, too: builds, stages, new armies, level paths, gear, traits, swaps for the new armies.
strategy/<lord>_late.md, if it exists, too: late enemies, what changes against them, friends who become enemies.
strategy/<lord>_places.md, if it exists, too: the front line of each army, places of units, battle steps against one enemy.
"""
import argparse, ast, collections, glob, os, re

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for a in ("brief", "race", "lord"):
    ap.add_argument("--" + a, required=True)
A = ap.parse_args()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = {os.path.basename(p)[:-3]: open(p, encoding="utf-8").read() for p in sorted(glob.glob(f"{ROOT}/data/*.md"))}
MINE = {n: t for n, t in D.items() if not n.startswith("enemies_") and (A.race in n or not re.search("dwarfs|high_elves", n))}     # a unit of an enemy is no unit of ours
ALL = "\n".join(MINE.values())
B = open(A.brief, encoding="utf-8").read()
for more in ("_additions.md", "_builds.md", "_late.md", "_places.md"):
    if os.path.exists(A.brief[:-3] + more):
        B += "\n\n" + open(A.brief[:-3] + more, encoding="utf-8").read()
bad = []


def say(ok, name, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + (f"  {detail}" if detail else ""))
    if not ok:
        bad.append(name)


def rows(text):
    return [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.split("\n") if l.startswith("|") and not re.fullmatch(r"[|\s:-]*---[|\s:-]*", l)]


# ------------------------------------------------------------ skill trees from the data
def skills_of(cell):
    out = []
    for m in re.finditer(r"(?:^|, )(.+?) (\d)(?: \((R|auto )([\d/]+)\))?(?=, |$)", cell):
        rk = [int(x) for x in m[4].split("/")] if m[4] else [1] * int(m[2])
        out.append((m[1], int(m[2]), rk + [rk[-1]] * (int(m[2]) - len(rk)), bool(m[3] and m[3].startswith("auto"))))
    return out


def standard(text):
    std = {}
    for m in re.finditer(r"\*\*((?:Red|Blue|Yellow) \d+)\*\*, used by[^\n]*\n\n((?:\|[^\n]*\n)+)", text):
        std[m[1]] = [(r[0], skills_of(r[1])) for r in rows(m[2])[1:]]
    return std


def tree(name):
    """{skill: (max points, ranks, auto, needs, group)}, groups in order, locks"""
    for f, t in MINE.items():
        m = f.startswith("skills_") and re.search(rf"^### {re.escape(name)}\n(.*?)(?=^### |^## |\Z)", t, re.S | re.M)
        if m:
            std = standard(t) or {}
            for g, x in MINE.items():
                if g.startswith(f"skills_{A.race}_shared") and "gotrek" not in f:
                    std.update(standard(x))
            table = re.search(r"\| Line \| Needs \| Skills and points \|\n((?:\|[^\n]*\n)+)", m[1])[1]
            S, groups, prev = {}, [], None
            for line, needs, cell in rows(table):
                s = re.search(r"standard line \*\*(.+?)\*\*", cell)
                part = [(n, sk) for n, sk in std[s[1]]] if s else [(needs, skills_of(cell))]
                for i, (n, sk) in enumerate(part):
                    if line and i == 0:
                        prev = None
                    gid = len(groups)
                    groups.append([x[0] for x in sk])
                    for x in sk:
                        S[x[0]] = dict(max=x[1], rank=x[2], auto=x[3], needs=n, above=prev, line=line or last, gid=gid)
                    if line:
                        last = line
                    prev = gid
            locks = [re.split(r" / ", x) for x in re.findall(r"pick one of ([^\n]+)", m[1])]
            return S, groups, locks
    raise SystemExit(f"no tree for {name}")


def walk(S, groups, locks, order, fixed):
    """order = [(rank or None, skill, point number or None)] -> list of errors, points used, first possible rank of each point"""
    have, err, at = collections.Counter(), [], []
    r_now = 1
    for rank, sk, no in order:
        if sk not in S:
            err.append(f"{sk}: not on this tree")
            r_now += 1
            continue
        s = S[sk]
        if s["auto"]:
            err.append(f"{sk}: free, needs no point")
            continue
        have[sk] += 1
        if have[sk] > s["max"]:
            err.append(f"{sk}: more than {s['max']} points")
            continue
        if no and no != have[sk]:
            err.append(f"rank {rank} {sk}: written as point {no}, is point {have[sk]}")
        need = s["rank"][have[sk] - 1]
        r_now = rank if rank else max(r_now + 1, need)
        at.append((sk, have[sk], r_now))
        if rank and rank < need:
            err.append(f"rank {rank} {sk}: point {have[sk]} needs rank {need}")
        n = s["needs"]
        if n != "-":
            m = re.match(r"(?:(.+?) and )?(\d+) points? in the group above", n)
            if m:
                got = sum(have[x] for x in groups[s["above"]])
                if got < int(m[2]):
                    err.append(f"{'rank ' + str(rank) + ' ' if rank else ''}{sk}: needs {m[2]} points in the group above, has {got}")
                if m[1] and not have[m[1]]:
                    err.append(f"{sk}: needs {m[1]}")
            elif not have[n] and not (S.get(n, {}).get("auto")):
                err.append(f"{'rank ' + str(rank) + ' ' if rank else ''}{sk}: needs {n}")
        for l in locks:
            other = [x for x in l if x != sk and have[x]]
            if sk in l and other:
                err.append(f"{sk}: locked by {other[0]}")
    return err, sum(have.values()), at


# ------------------------------------------------------------ 1. the lord's build
HEAD = r"## " if len(re.findall(r"^## \d{1,2}\. ", B, re.M)) > 4 else r"(?:## )?"      # with headings, a numbered list such as "1. Only the ..." opens no section
sec = collections.defaultdict(str)                          # a brief in eight parts opens sections 4, 5 and 6 several times: all of them count
for m in re.finditer(rf"^{HEAD}(\d{{1,2}})\. [A-Z][^\n]*\n(.*?)(?=^{HEAD}\d{{1,2}}\. [A-Z]|\Z)", B, re.S | re.M):
    sec[int(m[1])] += m[2] + "\n"


def table_of(text, first):
    """The rows of every table whose first column has this name, without the head."""
    out, on = [], False
    for l in text.split("\n"):
        if not l.startswith("|"):
            on = False
        elif l.strip().strip("|").split("|")[0].strip() == first:
            on = True
        elif on and not re.fullmatch(r"[|\s:-]*---[|\s:-]*", l):
            out.append([c.strip() for c in l.strip().strip("|").split("|")])
    return out


S, G, L = tree(A.lord)
build, variants, cur = [], {}, None
for l in sec[3].split("\n"):
    m = re.match(r"(?:### )?(Variant [A-Z])", l)
    cur = m[1] if m else cur
    c = [x.strip() for x in l.strip().strip("|").split("|")]
    if l.startswith("|") and c[0].isdigit():
        n = re.match(r"(\d) of (\d)", c[3])
        (variants.setdefault(cur, []) if cur else build).append((int(c[0]), c[1], int(n[1]), int(n[2]), c[2]))


def build_ok(name, b):
    err, pts, _ = walk(S, G, L, [(r, s, n) for r, s, n, _, _ in b], True)
    err += [f"rank {r} {s}: written as {m} points, has {S[s]['max']}" for r, s, _, m, _ in b if s in S and S[s]["max"] != m]
    err += [f"rank {r} {s}: line {ln}, is {S[s]['line']}" for r, s, _, _, ln in b if s in S and S[s]["line"] != ln]
    if [r for r, *_ in b] != list(range(2, 51)):
        err.append("ranks are not 2 to 50, one each")
    say(not err, name, f"{pts} points" + ("; " + "; ".join(err) if err else ""))


build_ok(f"build of {A.lord}", build)
for v, rs in variants.items():
    new = {r[0]: r for r in rs}
    b = [new.get(r[0], r) for r in build]
    build_ok(f"build with {v}", b)

# ------------------------------------------------------------ 2. armies
name, armies = "", collections.OrderedDict()
for l in sec[4].split("\n"):
    if l.startswith("|"):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) > 1 and c[1].isdigit():
            armies.setdefault(name, []).append((c[0], int(c[1])))
    elif l.strip().rstrip("*").endswith(":") or l.startswith("#"):
        name = l.strip("#* :")
units = {r[0] for n, t in MINE.items() if n.startswith(("units_", "characters_")) for r in rows(t)} | set(re.findall(r"^### (.+?) \((?:lord|hero)\)$", ALL, re.M))
for n, us in armies.items():
    tot = sum(x for _, x in us)
    unknown = [u for u, _ in us if u not in units]
    say(tot == 20 and not unknown or "Starting" in n and not unknown, f"army: {n[:60]}", f"{tot} units" + (f", not in the data: {unknown}" if unknown else ""))

# ------------------------------------------------------------ 3. heroes
for r in table_of(sec[6], "Hero"):
    if len(r) == 4 and re.search(r"\(\d of \d", r[1]):
        who = re.sub(r" \(.*", "", r[0])
        who_tree = {"Gotrek": "Gotrek (Legendary Hero)"}.get(who, who)
        s, g, l = tree(who_tree)
        order = []
        for m in re.finditer(r"(?:^|, )(.+?) \((\d) of (\d)(?:;[^)]*)?\)", r[1]):
            order += [(None, m[1], None)] * int(m[2])
            if m[1] in s and s[m[1]]["max"] != int(m[3]):
                bad.append(m[1])
                print(f"FAIL  {who}: {m[1]} written as {m[3]} points, has {s[m[1]]['max']}")
        err, pts, at = walk(s, g, l, order, False)
        if pts > 49:
            err.append(f"{pts} points, a character has 49")
        say(not err, f"hero: {who}", f"{pts} points" + ("; " + "; ".join(err) if err else ""))
    elif len(r) == 4:                                       # short form: "Foe-Seeker 1, Scarred Veteran [b] 1, ... Scarred Veteran [b] 3", the number is the total after this step
        who = re.sub(r" \(.*", "", r[0])
        s, g, l = tree({"Gotrek": "Gotrek (Legendary Hero)"}.get(who, who))
        text = re.sub(r" \((?:or|second in army:)[^)]*\)", "", r[1])      # the other choice of another build: its Level path tests it
        names, order, err, have = sorted(s, key=len, reverse=True), [], [], collections.Counter()
        if len(re.findall(r" \d(?=[,;)]|$)", text)) < 5:
            print(f"NOTE  hero: {who} has no list of skills in this table")
            continue
        for x in re.split(r"[,;] (?=\S)", re.sub(r"^Script R2 to R5 \((.*?)\),", r"\1,", text).replace("Army of One, Slayer", "Army of One_Slayer")):
            m = re.fullmatch(r"(.+?) (\d)", x.replace("Army of One_Slayer", "Army of One, Slayer").strip())
            if not m or m[1] not in s:
                err.append(f"cannot read '{x}'" if not m else f"{m[1]}: not on this tree")
                continue
            if int(m[2]) <= have[m[1]] or int(m[2]) > s[m[1]]["max"]:
                err.append(f"{m[1]}: {m[2]} points after {have[m[1]]}, most {s[m[1]]['max']}")
            order += [(None, m[1], None)] * (int(m[2]) - have[m[1]])
            have[m[1]] = int(m[2])
        more, pts, at = walk(s, g, l, order, False)
        say(not err + more, f"hero: {who}", f"{pts} points" + ("; " + "; ".join(err + more) if err + more else ""))

# ------------------------------------------------------------ 4. technologies in order
tech = {r[0]: r[2] for n, t in MINE.items() if n.startswith("technologies_") for r in rows(t) if len(r) == 4}
done, err = [], []
for r in [[t.strip(), r[1]] for r in table_of(sec[8], "Technology") for t in re.sub(r" \(.*?\)$", "", r[0]).split(" -> ")]:      # one technology in a row, or a chain with arrows
    if r[1]:
        t = r[0]
        if t not in tech:
            err.append(f"{t}: not in the data")
            continue
        n = tech[t]
        m = re.match(r"any (\d+) of: (.+)", n)
        if m:
            got = [x for x in m[2].split(", ") if x in done]
            if len(got) < int(m[1]):
                err.append(f"{t}: needs {m[1]} of its group, has {len(got)}")
        elif n != "-" and n not in done:
            err.append(f"{t}: needs {n} first")
        done.append(t)
say(not err, "technology order", f"{len(done)} technologies" + ("; " + "; ".join(err) if err else ""))

# ------------------------------------------------------------ 5. items: exact name and price
items = {}                                                  # name -> its rows. Two items can share a name: Rune of Might from the forge and another one without a source
for n, t in MINE.items():
    if n.startswith("items_"):
        for r in rows(t):
            if len(r) >= 3:
                items.setdefault(r[0], []).append(r)


def gear_errors(table):
    """table = rows of (character, slot, item, cost, why)"""
    err = []
    for r in table:
        for part in re.split(r" \((?:or|upgrade to|unique upgrade:|unique:) |, or |, ", r[2].replace(")", "")):
            if part.strip() and part not in items:
                err.append(f"{part}: not in the item files")
        first = re.split(r" \(|, ", r[2])[0]
        m = re.match(r"([\d,]+) Oathgold(?:, ([^(]+))?", r[3])
        if first in items and m:
            fits = lambda want: want.startswith(m[1] + " Oathgold") and not (m[2] and {x.strip() for x in m[2].split(",")} != {x.strip() for x in want.split(",")[1:]})
            want = " or ".join(r[2] for r in items[first])
            if not any(fits(r[2]) for r in items[first]):
                err.append(f"{first}: written {m[0].strip()}, data {want}")
    return err


gear = [r for r in table_of(sec[6], "Character") if len(r) == 5]
err = gear_errors(gear)
say(not err, "items and prices", f"{len(gear)} rows" + ("; " + "; ".join(err) if err else ""))

# ------------------------------------------------------------ 6. additions: tables that a brief can have, known by their first column
EXTRA = {"Control group": ("army", "units", "guard", "fire", "skirmish", "use", "why"), "Ability or Rune": ("who", "verdict", "when", "leave", "why"), "Enemy race": ("army", "out", "in", "why"),
         "Holding army": ("when", "where", "units", "job", "why"), "What happens": ("sign", "do", "give", "why"),
         "Specialisation": ("lord", "units", "field", "when", "why"), "Build": ("lord", "label", "field", "when", "why"), "Stage of": ("stage", "army", "turns", "why"), "New army": ("unit", "count", "job", "why"),
         "Level path": ("spec", "ranks", "skill", "points", "why"), "Gear of": ("spec", "slot", "item", "cost", "why"), "Gear until Wine": ("spec", "slot", "item", "cost", "why"), "Trait of": ("spec", "trait", "beat", "why"), "Rune": ("copies", "first", "then", "why"),
         "Late enemy": ("faction", "brings", "hurts", "first", "best", "why"), "Answer to": ("army", "verdict", "change", "why"), "Places against": ("army", "units", "to", "how", "why"),
         "Friend turned enemy": ("how", "sign", "lose", "gain", "do", "worth", "why"),
         "Front line of": ("shape", "how", "why"), "Place of": ("units", "to", "how", "why"), "Step against": ("army", "step", "do", "why")}
SHAPES = ("Chevron", "Straight line", "Two lines", "Refused flanks", "No front line")      # shapes the battle map can draw
TO = {"front", "centre", "second row", "rear", "left flank", "right flank", "both flanks", "air", "reserve", "hidden"}
counted = lambda t: [(int(n), u.strip()) for n, u in re.findall(r"(\d+) (.+?)(?=, \d+ |$)", t.strip().rstrip("."))]
SKIRMISH = {r[0]: r[5] == "yes" for n, t in MINE.items() if n.startswith("formation_") for r in rows(t) if len(r) == 6}
SHOOTS = {r[0] for n, t in MINE.items() if n.startswith("formation_") for r in rows(t) if len(r) == 6 and r[4] != "-"}
ABILITY = {}                                                # name -> [type, use, what it does]
for n, t in MINE.items():
    for m in re.finditer(r"^\| Ability \| Type \| Use \| What it does \|\n\|[-|]+\n((?:\|[^\n]*\n?)+)", t, re.M):
        for r in rows(m[1]):
            ABILITY.setdefault(r[0], r[1:])
extra, tiers = {k: [] for k in EXTRA}, []                  # tiers = later answers about the map: (settlement, tier, reason)
APART = re.sub(r"^(\|[^\n]*\n)(\|[ ]*:?-[-:| ]+\|[ ]*\n)", r"\n\1\2", B, flags=re.M)      # two tables can follow each other without an empty line
for m in re.finditer(r"^\|([^\n]*)\|[ ]*\n\|[-:| ]+\|[ ]*\n((?:\|[^\n]*\n?)+)", APART, re.M):
    first = m[1].split("|")[0].strip()
    if [c.strip() for c in m[1].split("|")] == ["Settlement", "Tier", "Reason"]:
        tiers += [(r[0], r[1].replace("Tier ", ""), r[2]) for r in rows(m[2])]
    if first in EXTRA:
        for r in rows(m[2]):
            if len(r) == len(EXTRA[first]) + 1:
                extra[first].append(dict(zip(("name",) + EXTRA[first], r)))
            else:
                say(False, f"{first}: {r[0]}", f"{len(r)} columns instead of {len(EXTRA[first]) + 1}")
for r in extra["Specialisation"]:                           # the form of an older task: one army per lord, no stages. Read as a build with a late army
    a = next((k for k in armies if "Starting" not in k and k.startswith(r["name"])), None)
    extra["Build"].append({k: r.get(k, "") for k in ("name", "lord", "label", "field", "when", "why")})
    extra["Stage of"].append({"name": r["name"], "stage": "late", "army": r["name"], "turns": "", "why": ""})
    if a and collections.Counter({u: c for c, u in counted(r["units"])}) != collections.Counter({u: c for u, c in armies[a]}):
        say(False, f"specialisation: {r['name']}", "differs from the army of the brief")
    extra["New army"] += [] if a else [{"name": r["name"], "unit": u, "count": str(c), "job": "", "why": ""} for c, u in counted(r["units"])]
fresh = collections.OrderedDict()                          # new armies of the additions: name -> [(unit, count)]. They count as armies of the brief from here on
for r in extra["New army"]:
    fresh.setdefault(r["name"], []).append((r["unit"], int(r["count"]) if r["count"].isdigit() else 0))
for a, us in fresh.items():
    n, twice = sum(c for _, c in us), [u for u, k in collections.Counter(u for u, _ in us).items() if k > 1]
    err = [f"{u}: not in the data" for u, _ in us if u not in units] + ([f"{n} units, must be 10 to 20"] if not 10 <= n <= 20 else []) + [f"{u}: written twice" for u in twice] + ([f"the brief has an army with this name"] if a in armies else [])
    say(not err, f"new army: {a}", f"{n} units" + ("; " + "; ".join(err) if err else ""))
armies.update(fresh)
short_army = lambda a: a if a in armies else next((k for k in armies if "Starting" not in k and k.startswith(a)), None) if a else None
base_unit = lambda u: u if u in SKIRMISH else u.replace(" (Malakai's Adventures)", "")
if extra["Control group"]:
    err, seen = [], collections.defaultdict(collections.Counter)
    for g in extra["Control group"]:
        a, us = short_army(g["army"]), counted(g["units"])
        if not a or not us:
            err.append(f"{g['name']}: {'no army ' + g['army'] if not a else 'units need a count, such as 2 Cannons'}")
            continue
        for c, u in us:
            seen[a][u] += c
        for k in ("guard", "fire", "skirmish"):
            if g[k].lower() not in ("on", "off", "none"):
                err.append(f"{g['name']}, {a[:30]}: {k} is '{g[k]}', must be on, off or none")
        if g["skirmish"].lower() == "on" and not all(SKIRMISH.get(base_unit(u)) for _, u in us):
            err.append(f"{g['name']}, {a[:30]}: no skirmish mode for {[u for _, u in us if not SKIRMISH.get(base_unit(u))]}")
        if g["fire"].lower() == "on" and not any(base_unit(u) in SHOOTS for _, u in us):
            err.append(f"{g['name']}, {a[:30]}: nobody in it can shoot")
    for a, have in seen.items():
        want = collections.Counter()
        for u, c in armies[a]:
            want[u] += c
        if have != want:
            err.append(f"{a[:40]}: missing {dict(want - have)}, too many {dict(have - want)}")
    say(not err, "control groups", f"{len(extra['Control group'])} groups in {len(seen)} armies" + ("; " + "; ".join(err) if err else ""))
if extra["Ability or Rune"]:
    err = [f"{r['name']}: not in the ability tables" for r in extra["Ability or Rune"] if r["name"] not in ABILITY] + [f"{r['name']}: verdict '{r['verdict']}'" for r in extra["Ability or Rune"] if r["verdict"].lower() not in ("core", "situational", "ignore")]
    say(not err, "abilities and Runes", f"{len(extra['Ability or Rune'])} rows" + ("; " + "; ".join(err) if err else ""))
if extra["Enemy race"]:
    err = []
    for r in extra["Enemy race"]:
        a, o, i = short_army(r["army"]), counted(r["out"]), counted(r["in"])
        if not a:
            err.append(f"{r['name']}: no army {r['army']}")
            continue
        left = collections.Counter()
        for u, c in armies[a]:
            left[u] += c
        err += [f"{r['name']}: {c} {u} are not in {a[:30]}" for c, u in o if left[u] < c] + [f"{r['name']}: {u} not in the data" for _, u in i if u not in units]
        if sum(c for c, _ in o) != sum(c for c, _ in i) or not o:
            err.append(f"{r['name']}: takes out {sum(c for c, _ in o)}, puts in {sum(c for c, _ in i)}")
        if sum(short_army(x["army"]) == a and x["name"] == r["name"] for x in extra["Enemy race"]) > 1:
            err.append(f"{r['name']}: two rows for {a[:30]}")
    say(not err, "army swaps", f"{len(extra['Enemy race'])} rows" + ("; " + "; ".join(err) if err else ""))
if extra["Late enemy"] or extra["Answer to"] or extra["Places against"] or extra["Friend turned enemy"]:
    read_ = lambda f: open(f, encoding="utf-8").read()
    here_ = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
    RACES_ = {re.search(r"^# (.+?) as an opponent", read_(p), re.M)[1] for p in glob.glob(f"{here_}/enemies_*.md")} | {"Dwarfs", "High Elves"}
    PEOPLE = {r[1] for p in glob.glob(f"{here_}/rivals*.md") for r in rows(read_(p)) if len(r) == 6} | {r[3] for p in glob.glob(f"{here_}/map_settlements*.md") for r in rows(read_(p)) if len(r) == 4}
    ALWAYS = {"Skaven", "The Empire", "Dark Elves", "High Elves", "Wood Elves"}      # part 7 of GEMINI.md: these need an answer from every late army

    def foe(n):
        """'The Empire' or 'The Empire (Wissenland & Nuln)'. Returns what is wrong with it."""
        m = re.fullmatch(r"(.+?) \((.+)\)", n)
        return [f"no race '{m[1] if m else n}'"] * ((m[1] if m else n) not in RACES_) + [f"no faction '{m[2]}'" for _ in [0] if m and m[2] not in PEOPLE]
    late_ = {short_army(x["army"]) for x in extra["Stage of"] if x["stage"].lower() == "late"}
    swap_ = {(x["name"], short_army(x["army"])): x for x in extra["Enemy race"]}
    err = [e for r in extra["Late enemy"] for e in foe(r["name"]) + [f"no faction '{r['faction']}'" for _ in [0] if r["faction"].lower() != "any" and r["faction"] not in PEOPLE] + [f"{r['name']}: no army '{r['best']}'" for _ in [0] if not short_army(r["best"])]]
    err += [f"{n}: no row with the faction any" for n in {r["name"] for r in extra["Late enemy"]} if not any(r["name"] == n and r["faction"].lower() == "any" for r in extra["Late enemy"])]
    say(not err, "late enemies", f"{len(extra['Late enemy'])} rows" + ("; " + "; ".join(err) if err else ""))
    err, told_ = [], collections.Counter((r["name"], short_army(r["army"])) for r in extra["Answer to"])
    moved = {(r["name"], short_army(r["army"])) for r in extra["Places against"]}
    for r in extra["Answer to"]:
        k, v = (r["name"], short_army(r["army"])), r["verdict"].lower()
        err += foe(r["name"]) + [f"{k[0]}: no army '{r['army']}'" for _ in [0] if not k[1]] + [f"{k}: verdict '{v}'" for _ in [0] if v not in ("no change", "places", "units", "both")]
        err += [f"{k}: verdict '{v}', but {'no' if v in ('units', 'both') else 'a'} swap" for _ in [0] if (k in swap_) != (v in ("units", "both"))]
        err += [f"{k}: verdict '{v}', but {'no' if v in ('places', 'both') else 'some'} new places" for _ in [0] if (k in moved) != (v in ("places", "both"))]
    err += [f"{k}: two answers" for k, c in told_.items() if c > 1] + [f"{k}: new places without an answer" for k in moved if k not in told_ and not (k in swap_ and all(u in [n for _, n in counted(swap_[k]["in"])] for r in extra["Places against"] if (r["name"], short_army(r["army"])) == k for _, u in counted(r["units"])))]      # the place of a unit that comes in as a swap needs none
    err += [f"{n}: no answer for {a}" for n in sorted(ALWAYS) for a in sorted(x for x in late_ if x) if extra["Answer to"] and (n, a) not in told_]
    say(not err, "answers to late enemies", f"{len(extra['Answer to'])} rows" + ("; " + "; ".join(err) if err else ""))
    err, sent = [], collections.defaultdict(collections.Counter)
    for r in extra["Places against"]:
        k, us = (r["name"], short_army(r["army"])), counted(r["units"])
        err += foe(r["name"]) + [f"{k}: place '{r['to']}'" for _ in [0] if r["to"].lower() not in TO] + [f"{k}: no units in '{r['units']}'" for _ in [0] if not us]
        for c, u in us:
            sent[k][u] += c
    for k, us in sent.items():
        have = collections.Counter({u: 0 for u, _ in armies.get(k[1], [])})
        for u, c in armies.get(k[1], []):
            have[u] += c
        for col, f in (("out", -1), ("in", 1)):
            for c, u in counted(swap_[k][col]) if k in swap_ else []:
                have[u] += f * c
        err += [f"{k}: moves {c} {u}, the army has {have[u]}" for u, c in us.items() if c > have[u]]
    say(not err, "new places against late enemies", f"{len(extra['Places against'])} rows" + ("; " + "; ".join(err) if err else ""))
    err = [f"no faction '{r['name']}'" for r in extra["Friend turned enemy"] if r["name"] not in PEOPLE | RACES_] + ([] if not extra["Friend turned enemy"] or 5 <= len(extra["Friend turned enemy"]) <= 8 else ["5 to 8 cases"])
    say(not err, "friends who become enemies", f"{len(extra['Friend turned enemy'])} cases" + ("; " + "; ".join(err) if err else ""))
if extra["Front line of"] or extra["Place of"]:              # who stands where, for armies the formation table does not cover
    err = [f"no army '{r['name']}'" for k in ("Front line of", "Place of") for r in extra[k] if not short_army(r["name"])] + [f"{r['name']}: shape '{r['shape']}'" for r in extra["Front line of"] if r["shape"] not in SHAPES]
    err += [f"{n}: two front lines" for n, c in collections.Counter(short_army(r["name"]) for r in extra["Front line of"]).items() if c > 1]
    sent = collections.defaultdict(collections.Counter)
    for r in extra["Place of"]:
        err += [f"{r['name']}: place '{r['to']}'" for _ in [0] if r["to"].lower() not in TO] + [f"{r['name']}: no units in '{r['units']}'" for _ in [0] if not counted(r["units"])]
        for c, u in counted(r["units"]):
            sent[short_army(r["name"])][u] += c
    for a, us in sent.items():
        have = collections.Counter()
        for u, c in armies.get(a, []):
            have[u] += c
        err += [f"{a}: places {c} {u}, the army has {have[u]}" for u, c in us.items() if c != have[u]]
    err += [f"{a}: two rows for {u}" for (a, u), c in collections.Counter((short_army(r["name"]), u) for r in extra["Place of"] for _, u in counted(r["units"])).items() if c > 1]
    say(not err, "front lines and places", f"{len(extra['Front line of'])} front lines, {len(extra['Place of'])} places" + ("; " + "; ".join(err) if err else ""))
if extra["Step against"]:
    err = [f"{r['name']}: no army '{r['army']}'" for r in extra["Step against"] if not short_army(r["army"])] + [f"{k}: written twice" for k, c in collections.Counter((r["name"], short_army(r["army"]), r["step"].lower()) for r in extra["Step against"]).items() if c > 1]
    say(not err, "battle steps against one enemy", f"{len(extra['Step against'])} rows" + ("; " + "; ".join(err) if err else ""))
if extra["Holding army"]:
    err = []
    for r in extra["Holding army"]:
        us = counted(r["units"])
        err += [f"{r['name']}: {u} not in the data" for _, u in us if u not in units] + ([f"{r['name']}: {sum(c for c, _ in us)} units"] if not 1 <= sum(c for c, _ in us) <= 20 else [])
    say(not err, "holding armies", f"{len(extra['Holding army'])} armies" + ("; " + "; ".join(err) if err else ""))
if extra["What happens"]:
    say(all(r["do"] and r["why"] for r in extra["What happens"]), "what if", f"{len(extra['What happens'])} cases")

TREE = lambda who: {"Gotrek": "Gotrek (Legendary Hero)"}.get(re.sub(r" \(.*", "", who), re.sub(r" \(.*", "", who))
armies_of = lambda t: ["*"] if t.strip().lower() == "all" else [x.strip() for x in t.split(",")]      # "all" or names of builds or armies
builds = collections.OrderedDict((r["name"], r) for r in extra["Build"])


def label_errors(told, main):
    """A label says what a build is for (user, 2026-12-29). told: build -> (lord, label)."""
    err = [f"{n}: '{x}' does not say what for" for n, (_, x) in told.items() if x.lower() in ("", "most efficient", "best option")]
    err += [f"{l}: two builds are '{x}'" for l, x in dict.fromkeys(told.values()) if sum(v == (l, x) for v in told.values()) > 1]
    for who, group in (("the lord", [x for l, x in told.values() if l == main]), ("the generic lords", [x for l, x in told.values() if l != main])):
        if group and group.count("All-rounder") != 1:
            err.append(f"{who}: {group.count('All-rounder')} builds are 'All-rounder', one must be")
    return err + ([] if any(x == "Lore friendly" for _, x in told.values()) else ["no build is 'Lore friendly'"])


if builds:
    own_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "page", os.path.basename(A.brief)[:-3] + ".py")      # labels the user has changed stand in the lord file
    own_ = re.search(r"^LABELS = (\{.*?\})", open(own_, encoding="utf-8").read(), re.M | re.S) if os.path.exists(own_) else None
    own_ = ast.literal_eval(own_[1]) if own_ else {}
    err = label_errors({n: (r["lord"], own_.get(n, r["label"])) for n, r in builds.items()}, A.lord)
    say(not err, "labels of the builds", f"{len(builds)} builds" + (f", {len(own_)} labels from the lord file" if own_ else "") + ("; " + "; ".join(err) if err else ""))
    err = [f"{n}: written twice" for n in builds if sum(r["name"] == n for r in extra["Build"]) > 1] + [f"{r['name']}: no lord '{r['lord']}' in the data" for r in builds.values() if r["lord"] not in units] + [f"{n}: a comma in the name" for n in builds if "," in n] + [f"{n}: no stage" for n in builds if not any(x["name"] == n for x in extra["Stage of"])]
    for r in extra["Stage of"]:
        a, b, s1 = short_army(r["army"]), builds.get(r["name"]), r["stage"].lower()
        err += ([f"stage of '{r['name']}': no build with this name"] if not b else []) + ([f"{r['name']}: stage '{r['stage']}', must be early, mid or late"] if s1 not in ("early", "mid", "late") else []) + ([f"{r['name']}, {s1}: no army '{r['army']}'"] if not a else [])
        if a and b and b["lord"] not in [u for u, _ in armies[a]]:
            err.append(f"{r['name']}, {s1}: {b['lord']} is not in {a[:40]}")
        if a and s1 == "late" and sum(c for _, c in armies[a]) != 20:
            err.append(f"{r['name']}, late: {sum(c for _, c in armies[a])} units, must be 20")
        if sum(x["name"] == r["name"] and x["stage"].lower() == s1 for x in extra["Stage of"]) > 1:
            err.append(f"{r['name']}: {s1} written twice")
    err += [f"army '{a}' has no build" for a in fresh if not any(short_army(x["army"]) == a for x in extra["Stage of"])]
    say(not err, "builds and their stages", f"{len(builds)} builds, {len(extra['Stage of'])} stages" + ("; " + "; ".join(dict.fromkeys(err)) if err else ""))
known = lambda x: x == "*" or x in builds or short_army(x)
paths = collections.OrderedDict()                           # (character, armies) -> [(first rank, last rank, skill, points after this row, line, why)]
for r in extra["Level path"]:
    m, p = re.fullmatch(r"(\d+)(?: to (\d+))?", r["ranks"]), re.fullmatch(r"(\d) of (\d)", r["points"])
    if m and p:
        paths.setdefault((r["name"], r["spec"]), []).append([int(m[1]), int(m[2] or m[1]), r["skill"], int(p[1]), int(p[2]), r["why"]])
    else:
        say(False, f"level path of {r['name']}", f"cannot read '{r['ranks']}' or '{r['points']}'")
for (who, where) in paths:
    if not all(known(x) for x in armies_of(where)):
        say(False, f"level path of {who}", f"no build or army '{where}'")
whole = collections.OrderedDict()                           # a path can come in shares: rows for all builds, and rows for some of them. Each build then gets its own path
for who in dict.fromkeys(w for w, _ in paths):
    mine = {where: rs for (w, where), rs in paths.items() if w == who}
    if all(sorted(k for a, b, *_ in rs for k in range(a, b + 1)) == list(range(2, 51)) for rs in mine.values()):
        whole.update({(who, where): rs for where, rs in mine.items()})
        continue
    named = list(dict.fromkeys(x for where in mine for x in armies_of(where) if x != "*"))
    for b in named or ["*"]:
        rs = sorted((r for where, x in mine.items() if {b, "*"} & set(armies_of(where)) for r in x), key=lambda r: r[0])
        whole[(who, b)] = rs
for (who, where), rs in whole.items():
    s, g, l = tree(TREE(who))
    order, err, have = [], [], collections.Counter()
    for a, b, sk, after, most, _ in rs:
        order += [(k, sk, None) for k in range(a, b + 1)]
        have[sk] += b - a + 1
        if sk in s and s[sk]["max"] != most:
            err.append(f"{sk}: written as {most} points, has {s[sk]['max']}")
        if have[sk] != after:
            err.append(f"rank {b} {sk}: written as point {after}, is point {have[sk]}")
    if [k for k, _, _ in order] != list(range(2, 51)):
        err.append("ranks are not 2 to 50, one each")
    more, pts, _ = walk(s, g, l, order, True)
    say(not err + more, f"level path: {who}, {where}", f"{pts} points" + ("; " + "; ".join(err + more) if err + more else ""))

if extra["Gear of"]:
    err = gear_errors([[r[k] for k in ("name", "slot", "item", "cost", "why")] for r in extra["Gear of"]]) + [f"no build or army '{r['spec']}'" for r in extra["Gear of"] if not all(known(x) for x in armies_of(r["spec"]))]
    say(not err, "gear for each army", f"{len(extra['Gear of'])} rows" + ("; " + "; ".join(err) if err else ""))

if extra["Gear until Wine"]:                                 # what a character wears while the item he should have waits for a resource nobody can count on
    late_kit = lambda r: any(re.search(r"\bWine\b", x["cost"]) and x["slot"] == r["slot"] and re.sub(r" \(.*", "", x["name"]) == r["name"] and (set(armies_of(x["spec"])) & set(armies_of(r["spec"])) or "*" in armies_of(x["spec"]) + armies_of(r["spec"])) for x in extra["Gear of"])
    err = gear_errors([[r[k] for k in ("name", "slot", "item", "cost", "why")] for r in extra["Gear until Wine"]]) + [f"no build or army '{r['spec']}'" for r in extra["Gear until Wine"] if not all(known(x) for x in armies_of(r["spec"]))]
    err += [f"{r['item']} is no {r['slot']}" for r in extra["Gear until Wine"] if not any(x[1] == r["slot"] for x in items.get(r["item"], []))] + [f"{r['item']} needs Wine itself" for r in extra["Gear until Wine"] if "Wine" in r["cost"]]
    err += [f"{r['name']} has nothing that needs Wine there" for r in extra["Gear until Wine"] if not late_kit(r)]
    say(not err, "gear until there is Wine", f"{len(extra['Gear until Wine'])} rows" + ("; " + "; ".join(err) if err else ""))

rare = {n: int(re.match(r"once, (\d+)", r[4])[1]) for n, rs in items.items() for r in rs if len(r) == 5 and r[4].startswith("once")}      # item -> copies in a campaign
scarce = {}                                                 # build -> {item: how many characters of one army wear it}, where that is more than the forge gives
for b in builds:
    for st in (x for x in extra["Stage of"] if x["name"] == b and short_army(x["army"])):
        have, wear = collections.Counter(), collections.Counter()
        for u, c in armies[short_army(st["army"])]:
            have[u] += c
        for r in extra["Gear of"]:
            who, second = re.sub(r" \(.*", "", r["name"]), "second" in r["name"]
            if have[who] > second and any(x in ("*", b) or x != b and x not in builds and short_army(x) == short_army(st["army"]) for x in armies_of(r["spec"])):
                wear[r["item"]] += 1
        for i, c in wear.items():
            if c > rare.get(i, 99):
                scarce.setdefault(b, {})[i] = max(c, scarce.get(b, {}).get(i, 0))
if builds and extra["Gear of"]:
    say(not scarce, "one army does not need more Runes than the forge makes", "; ".join(f"{b}: " + ", ".join(f"{i} {c} times, {rare[i]} exist" for i, c in x.items()) for b, x in scarce.items()))

if builds and extra["Gear of"]:                              # 3 Runes each, Ulrika Magdova 1
    many = collections.Counter((r["name"], b) for r in extra["Gear of"] if r["slot"] == "Rune" for b in builds if b in armies_of(r["spec"]) or "*" in armies_of(r["spec"]))
    err = [f"{n} in {b}: {c}" for (n, b), c in many.items() if c > (1 if n == "Ulrika Magdova" else 3)]
    say(not err, "Runes for each character", "; ".join(err))
if extra["Rune"]:                                           # who gets the copies first, when several armies want them
    worn = collections.defaultdict(set)                     # who wears it in any build. A Rune with a copy for each of them needs no order
    for r in extra["Gear of"]:
        if r["item"] in rare and r["slot"] == "Rune":
            worn[r["item"]].add(r["name"])
    told = {r["name"]: r["copies"] for r in extra["Rune"]}
    gift = lambda n: len(re.findall(rf"^\| \d+ \| [^|]+ \| [^|]+ \| [^|\n]*item {re.escape(n)} \(", next((x for x in re.split(r"^## ", ALL, flags=re.M) if re.match(rf"{re.escape(A.lord)}: ", x)), ""), re.M))      # copies from missions of this faction, "2 (1 forged, 1 mission)"
    count = lambda c: (int(m[1]), int(m[2]), int(m[3])) if (m := re.fullmatch(r"(\d+) \((\d+) forged, (\d+) missions?\)", c)) else (int(c), int(c), 0) if c.isdigit() else None
    err = [f"{n}: written {c}, data {rare[n]} forged, {gift(n)} from missions" for n, c in told.items() if n in rare and (not count(c) or count(c)[1:] not in ((rare[n], gift(n)), (rare[n], 0)) or sum(count(c)[1:]) != count(c)[0])] + [f"unknown: {n}" for n in told if n not in items] + [f"no row for {n}" for n in worn if n not in told and len(worn[n]) > rare[n]]
    say(not err, "who gets a Rune first", f"{len(told)} rows" + ("; " + "; ".join(err) if err else ""))

if extra["Trait of"]:
    prize = {r[0]: r for n, t in MINE.items() if n.startswith("traits_defeated_lords") for r in rows(t) if len(r) >= 4}
    err = [f"no build or army '{r['spec']}'" for r in extra["Trait of"] if not all(known(x) for x in armies_of(r["spec"]))] + [f"{r['name']}: no trait for beating '{r['beat']}'" for r in extra["Trait of"] if r["beat"] not in prize] \
        + [f"{r['beat']}: written {r['trait']}, data {prize[r['beat']][2]}" for r in extra["Trait of"] if r["beat"] in prize and prize[r["beat"]][2] != r["trait"]]
    say(not err, "traits for each build", f"{len(extra['Trait of'])} rows" + ("; " + "; ".join(err) if err else ""))

if tiers:
    places = {re.sub(r" \(capital\)$", "", r[0]) for n, t in MINE.items() if n.startswith("map_") for r in rows(t)}
    named = [r[0] for r in rows(sec[8]) if len(r) in (4, 5)]
    err = [f"{n}: not a settlement" for n, _, _ in tiers if n not in places and not any(x.startswith(n) for x in named)] + [f"{n}: tier '{t}'" for n, t, _ in tiers if t not in ("S", "A", "B", "C", "D")]
    say(not err, "tiers of the map", f"{len(tiers)} answers" + ("; " + "; ".join(err) if err else ""))

# ------------------------------------------------------------ 7. unit lists such as [U17]
ids = set(re.findall(r"^\| (U\d+) \|", ALL, re.M))
say(not set(re.findall(r"\[(U\d+)\]", B)) - ids, "every unit list exists")

print("\n" + (f"{len(bad)} tests with errors" if bad else "no errors found"))
