#!/usr/bin/env python3
"""Packs everything Gemini needs for one lord into a few text files for upload. The GitHub import of the Gemini app shows
only the file names, so the text itself has to be uploaded. The app also cuts a
long text file without a warning (seen on 2026-12-26: a file of 544 KB ended at 384 KB), so a big part is split. Nothing is rewritten: data files go in as they are, and the
sections of other legendary lords are left out and named at the top of their file. Needs node, which reads the data blocks of the old page.

  python3 -B tools/make_upload.py --lord malakai --out ../upload
"""
import argparse, glob, html, os, re, subprocess

OTHERS = {"Belegar Ironhammer", "Grombrindal (The White Dwarf)", "Grombrindal, The White Dwarf", "Malakai Makaisson", "Thorek Ironbrow", "Thorgrim Grudgebearer", "Ungrim Ironfist"}
GHOSTS = {"Dramar Hammerfist", "Halkenhaf Stonebeard", "Hans Valhirsson", "King Lunn Ironhammer", "Throni Ironbrow"}
LORDS = {  # lord: (race, legendary characters whose sections stay, data files he does not need). Add Tyrion when his turn comes
    "malakai": ("dwarfs", {"Malakai Makaisson"}, set()),
    "thorgrim": ("dwarfs", {"Thorgrim Grudgebearer"}, {"buildings_dwarfs_airship"}),
    "belegar": ("dwarfs", {"Belegar Ironhammer"} | GHOSTS, {"buildings_dwarfs_airship"}),
}
PARTS = [
    ("2_skills", "Skills", ["skills_{r}_shared", "skills_{r}_lords", "skills_{r}_heroes", "skills_{r}_lookup", "skills_gotrek_felix_ulrika"]),
    ("3_army", "Units, characters, items, abilities", ["units_{r}", "units_{r}_special", "formation_{r}", "characters_{r}", "characters_gotrek_felix_ulrika", "items_{r}", "items_common", "lookup_{r}_groups", "lookup_{r}_abilities"]),
    ("4_empire", "Factions, mechanics, buildings, technologies, map", ["factions_{r}", "mechanics_{r}", "campaign_rules", "technologies_{r}", "buildings_{r}_airship", "buildings_{r}_core", "buildings_{r}_settlement",
                                                                      "buildings_{r}_deeps", "buildings_{r}_landmarks", "buildings_{r}_foreign", "map_settlements", "map_{lord}", "traits_defeated_lords", "rivals", "diplomacy"]),
    ("5_enemies", "Units of every other race", ["enemies"]),
]
MAX_KB = 240            # well below the 384 KB where the Gemini app cut a file; 205 KB arrived complete
READ_PAGE = r"""
const fs = require("fs"), vm = require("vm");
const code = fs.readFileSync(0, "utf8");
const any = new Proxy(function () {}, {get: (t, k) => k === Symbol.toPrimitive ? () => "" : k === Symbol.iterator ? function* () {} : any, apply: () => any, construct: () => any, set: () => true});
const names = [...code.matchAll(/^ *const ([A-Z][A-Z_]+) = [\[{]/gm)].map(m => m[1]).filter(n => n !== "LANE_META");
const box = {document: any, window: any, localStorage: any, console: {log() {}, error() {}}, setTimeout() {}, out: {}};
const presets = [...new Set([...code.matchAll(/rosterPreset === '(\w+)'/g)].map(m => m[1]))].concat("standard");
const tail = names.map(n => `try { out[${JSON.stringify(n)}] = ${n}; } catch (e) {}`).join("\n")
  + presets.map(p => `\ntry { rosterPreset = ${JSON.stringify(p)}; out["ARMY " + ${JSON.stringify(p)}] = getRosterData(); } catch (e) {}`).join("")
  + presets.map(p => `\ntry { mapPreset = ${JSON.stringify(p)}; out["CONTROL GROUPS " + ${JSON.stringify(p)}] = getMapConfig().sop; } catch (e) {}`).join("");
vm.runInNewContext(code + "\n" + tail, box);
process.stdout.write(JSON.stringify(box.out));
"""


def plain(t):
    t = re.sub(r"<(br|/p|/div|/li|/tr|/h\d|/td|/th|/button|/section|/option)[^>]*>", "\n", str(t))
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return "\n".join(re.sub(r"\s+", " ", x).strip() for x in t.split("\n") if x.strip())


def lines(v, skip=("id", "pCls", "cls", "cx", "cy", "r", "isGem", "cats", "cat", "kind")):
    """One line per entry of a data block of the page."""
    if isinstance(v, dict):
        if all(isinstance(x, (dict, list)) for x in v.values()):
            return [f"- {k}: {' / '.join(lines(x))}" for k, x in v.items()]
        return ["; ".join(f"{k}: {' / '.join(lines(x)) if isinstance(x, (dict, list)) else plain(x).replace(chr(10), ' ')}" for k, x in v.items() if k not in skip and x not in ("", None, False))]
    if isinstance(v, list):
        return [x if x.startswith("- ") else "- " + x for e in v for x in lines(e)] if v and isinstance(v[0], (dict, list)) else [", ".join(plain(x) for x in v)]
    return [plain(v)]


def old_page(path):
    import json
    t = open(path, encoding="utf-8").read()
    body = re.sub(r"<(style|svg).*?</\1>", "", t, flags=re.S)
    code = "\n".join(re.findall(r"<script[^>]*>(.*?)</script>", body, re.S))
    data = json.loads(subprocess.run(["node", "-e", READ_PAGE], input=code, capture_output=True, text=True, check=True).stdout)
    out = ["### Text of the page", "", plain(re.sub(r"<head.*?</head>|<script.*?</script>", "", body, flags=re.S)), ""]
    for k, v in data.items():
        out += [f"### Data block {k}", ""] + lines(v) + [""]
    for fn in re.findall(r"function (set(?:Airship|Deeps)Mode)\(", code):       # text that stands inside a function
        src = code[code.index(f"function {fn}("):]
        src = src[:src.index("\n    }\n")]
        out += [f"### Text of {fn}", ""] + [plain(re.sub(r"\$\{[^}]*\}", "", x)) for x in re.findall(r"`(.*?)`", src, re.S)] + [""]
    return "\n".join(out)


def data_file(path, keep):
    """A data file without the sections of other legendary lords."""
    t = open(path, encoding="utf-8").read()
    blocks, gone, level = re.split(r"\n(?=##+ )", t), [], None
    out = []
    for b in blocks:
        m = re.match(r"(#+) (.*)", b)
        lv, name = len(m[1]), re.sub(r" \((lord|hero)\)$|: .*$", "", m[2])
        if level and lv > level:
            continue
        level = None
        if name in (OTHERS | GHOSTS) - keep and lv > 1:
            gone.append(name)
            level = lv
            continue
        out.append(b)
    return "\n".join(out).strip(), gone


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lord", required=True, choices=sorted(LORDS))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    race, keep, drop = LORDS[a.lord]
    os.makedirs(a.out, exist_ok=True)
    used, total = [], 0
    for p in glob.glob(f"{a.out}/{a.lord}_[0-9]_*.txt"):       # files of an earlier run
        os.remove(p)

    def write(part, title, sections):
        nonlocal total
        names = ", ".join(n for n, _ in sections)
        t = f"UPLOAD FILE {part} FOR {a.lord.upper()}: {title}\nContains: {names}\nEach part starts with a line FILE. Below it stands the full text of that file.\n"
        for n, x in sections:
            t += f"\n\n===== FILE: {n} =====\n\n{x.strip()}\n"
        t += f"\n===== END OF {part} =====\n"
        p = f"{a.out}/{a.lord}_{part}.txt"
        open(p, "w", encoding="utf-8").write(t)
        total += len(t)
        kb = len(t.encode()) / 1024
        assert kb <= MAX_KB, f"{p} has {kb:.0f} KB, more than {MAX_KB}"
        print(f"{os.path.basename(p):34} {kb:6.0f} KB  {len(sections)} files")

    def split(part, title, sections):
        """Even parts below the limit. A data file is never torn apart."""
        size = [len(x.encode()) + 60 for _, x in sections]
        n = -(-sum(size) // int((MAX_KB - 30) * 1024))
        if n < 2:
            return write(part, title, sections)
        groups, done = [[] for _ in range(n)], 0
        for s, z in zip(sections, size):
            groups[min(n - 1, int((done + z / 2) * n / sum(size)))].append(s)
            done += z
        for i, g in enumerate(groups, 1):
            write(f"{part}_{i}", f"{title}, part {i} of {n}", g)

    parts = []
    for part, title, stems in PARTS:
        sec = []
        for s in stems:
            s = s.format(r=race, lord=a.lord)
            fs = sorted(p for p in glob.glob(f"{root}/data/*.md") if re.fullmatch(re.escape(s) + r"(_\d)?\.md", os.path.basename(p)))
            if s == "enemies":                                              # the other race with a playbook, then all the rest
                own = [f"{k}_{r}" for r in ("dwarfs", "high_elves") if r != race for k in ("units", "characters")]
                fs = sorted(p for p in glob.glob(f"{root}/data/*.md") if re.fullmatch(f"({'|'.join(own)}|enemies_.*?)" + r"(_\d)?\.md", os.path.basename(p)))
            if s in drop or not fs:
                continue
            for p in fs:
                t, gone = data_file(p, keep)
                used.append(os.path.basename(p))
                sec.append((f"data/{os.path.basename(p)}", (f"Left out here: sections of {', '.join(gone)}. They exist in the repo.\n\n" if gone else "") + t))
        parts.append((part, title, sec))
    read = lambda p: open(f"{root}/{p}", encoding="utf-8").read()
    page = read(f"{a.lord}_playbook.html")
    if '<script type="application/json" id="data">' in page:   # built by build_page.py: its source is the last brief
        old = ("the last brief", "This is your last brief. The page of the user is built from it.\n\n" + read(f"strategy/{a.lord}.md"))
    else:
        old = (f"{a.lord}_playbook.html, text only", "This is the old playbook. It is an unverified draft with known mistakes. Never take a name or a number from here.\n\n" + old_page(f"{root}/{a.lord}_playbook.html"))
    write("1_start_here", "Instructions, review, old playbook", [("GEMINI.md", read("GEMINI.md")), ("data/README.md", read("data/README.md")), (f"reviews/{a.lord}.md", read(f"reviews/{a.lord}.md")),
          old])
    for p in parts:
        split(*p)
    want = {os.path.basename(p) for p in glob.glob(f"{root}/data/*.md") if race in p or not re.search(r"dwarfs|high_elves|map_(?!settlements|" + a.lord + ")", os.path.basename(p))} - {"README.md"}
    left = sorted(n for n in want - set(used) if not any(n.startswith(d) for d in drop))
    print(f"together {total / 1024:.0f} thousand characters, about {total / 3500:.0f} thousand tokens. Data files left out: {left or 'none'}")


main()
