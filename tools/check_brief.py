#!/usr/bin/env python3
"""Checks a brief from Gemini against the files in data/. It tests facts, not taste: skill names, ranks, needs, locks, the 49 points,
hero builds, army sizes, technology order, item prices, and whether every name in the tables exists.

  python3 -B tools/check_brief.py --brief strategy/malakai.md --race dwarfs --lord "Malakai Makaisson"
"""
import argparse, collections, glob, os, re

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for a in ("brief", "race", "lord"):
    ap.add_argument("--" + a, required=True)
A = ap.parse_args()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = {os.path.basename(p)[:-3]: open(p, encoding="utf-8").read() for p in sorted(glob.glob(f"{ROOT}/data/*.md"))}
MINE = {n: t for n, t in D.items() if not n.startswith("enemies_") and (A.race in n or not re.search("dwarfs|high_elves", n))}     # a unit of an enemy is no unit of ours
ALL = "\n".join(MINE.values())
B = open(A.brief, encoding="utf-8").read()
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
sec = {int(m[1]): m[2] for m in re.finditer(r"^(?:## )?(\d{1,2})\. [A-Z][^\n]*\n(.*?)(?=^(?:## )?\d{1,2}\. [A-Z]|\Z)", B, re.S | re.M)}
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
for r in rows(sec[6]):
    if len(r) == 4 and "of" in r[1]:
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

# ------------------------------------------------------------ 4. technologies in order
tech = {r[0]: r[2] for n, t in MINE.items() if n.startswith("technologies_") for r in rows(t) if len(r) == 4}
done, err = [], []
for r in rows(sec[8]):
    if len(r) == 3 and r[1].isdigit():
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
items = {r[0]: r for n, t in MINE.items() if n.startswith("items_") for r in rows(t) if len(r) >= 3}
err = []
for r in rows(sec[6]):
    if len(r) == 5 and r[0] != "Character":
        for part in re.split(r" \((?:or|upgrade to|unique upgrade:|unique:) |, or |, ", r[2].replace(")", "")):
            if part.strip() and part not in items:
                err.append(f"{part}: not in the item files")
        first = re.split(r" \(|, ", r[2])[0]
        m = re.match(r"([\d,]+) Oathgold(?:, ([^(]+))?", r[3])
        if first in items and m:
            want = items[first][2]
            if not want.startswith(m[1] + " Oathgold") or (m[2] and {x.strip() for x in m[2].split(",")} != {x.strip() for x in want.split(",")[1:]}):
                err.append(f"{first}: written {m[0].strip()}, data {want}")
say(not err, "items and prices", "; ".join(err))

# ------------------------------------------------------------ 6. unit lists such as [U17]
ids = set(re.findall(r"^\| (U\d+) \|", ALL, re.M))
say(not set(re.findall(r"\[(U\d+)\]", B)) - ids, "every unit list exists")

print("\n" + (f"{len(bad)} tests with errors" if bad else "no errors found"))
