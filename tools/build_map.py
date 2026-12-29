#!/usr/bin/env python3
"""The land around one lord: how far, which climate, walls or not, resources, landmarks, neighbours. Writes data/map_<lord>.md.

  python3 -B tools/build_map.py --dump ../WH3-Dump --lord malakai --patch 9.0.6 --out data     (after build_data.py)

- Game files: climate, owner, province, and which settlements lie in a homeland where main buildings add no walls.
- tools/map_positions.json: positions, neighbours and resources. The game tables of the dump do not hold them. They come from
  https://twdatabase.com/map, which reads them from the game's map files. Read once for all settlements, so every lord can use them.
"""
import argparse, collections, functools, json, math, os, re, glob
import build_data as bd

LORDS = {  # lord: (race, faction, name of the start capital in the regions table, radius on the map, places further away that his plan names)
    "malakai": ("dwarfs", "wh3_dlc25_dwf_malakai", "kraka_drak", 585),
    "belegar": ("dwarfs", "wh_main_dwf_karak_izor", "zarakzil", 460, "kraka_drak"),      # up to Zharr-Naggrund and Hell Pit
}
NO_WALLS = {"wh_dlc05_sc_wef_wood_elves": "Wood Elf", "wh3_main_sc_ogr_ogre_kingdoms": "Ogre", "wh_dlc08_sc_nor_norsca": "Norscan"}      # condition WallEffect in building_effect_context_expressions
fnv = lambda s: "%08x" % functools.reduce(lambda h, c: ((h ^ ord(c)) * 0x01000193) & 0xffffffff, s, 0x811C9DC5)


def positions(keys):
    """region key -> (x, y, [resources], {neighbours}). Stops when the copy or the list of settlements has changed."""
    P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "map_positions.json")))
    keys = sorted(keys)
    if [fnv("|".join(keys)), fnv(P["xy"]), fnv(P["resources"]), fnv(P["neighbours"])] != P["sums"]:
        raise SystemExit("map_positions.json does not fit the settlements of this patch: read the site again")
    xy = [tuple(map(int, p.split(","))) for p in P["xy"].split()]
    rs = [[] if r == "-" else [P["names"][ord(c) - 97] for c in r] for r in P["resources"].split()]
    nb = collections.defaultdict(set)
    for i, s in enumerate(P["neighbours"].split(",")):
        for d in [] if s == "-" else s.split():
            nb[i].add(i + int(d))
            nb[i + int(d)].add(i)
    return {k: (*xy[i], rs[i], {keys[j] for j in nb[i]}) for i, k in enumerate(keys)}, P


def compass(dx, dy):
    return ["E", "SE", "S", "SW", "W", "NW", "N", "NE"][round(math.degrees(math.atan2(dy, dx)) / 45) % 8]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dump", required=True)
    ap.add_argument("--lord", required=True, choices=sorted(LORDS))
    ap.add_argument("--patch", required=True)
    ap.add_argument("--out", default="data")
    a = ap.parse_args()
    race, fac, home, radius, *far = LORDS[a.lord]
    g = bd.Game(a.dump, race)
    f = bd.Files(g, bd.meta_of(a), None)
    f.world()
    origin = {r["region"]: r["cultural_originator"] for r in g.T("start_pos_regions") if r["campaign"] == bd.CAMPAIGN}
    pos, P = positions(origin)
    home = f"{bd.CAMPAIGN}_region_{home}"
    hx, hy = pos[home][:2]
    fit = {c: v[1].capitalize() for c, v in f.climates(fac).items()}
    marks = collections.defaultdict(list)
    for p in sorted(glob.glob(f"{a.out}/buildings_{race}_landmarks*.md")):
        for m in re.finditer(r"^### (.+?): ([^:\n]+)$", open(p, encoding="utf-8").read(), re.M):
            for place in m[2].split(", "):
                marks[place].append(m[1].split(" to ")[-1])
    rows = []
    for k, (x, y, res, nb) in pos.items():
        d = math.hypot(x - hx, y - hy)
        if d > radius and k not in [f"{bd.CAMPAIGN}_region_{x}" for x in far]:
            continue
        c = f.climate.get(k, "")
        n = g.region(k)
        wall = "no, minor" if k not in f.capital else f"no, {NO_WALLS[origin[k]]} homeland" if origin[k] in NO_WALLS else "yes"
        rows.append((d, [n + (" (capital)" if k in f.capital else ""), f.province(f.prov.get(k, "")) or "-", "start" if k == home else f"{d:.0f} {compass(x - hx, y - hy)}", f"{x} {y}", f"{f.climate_name(c)}, {fit[c].lower()}" if c in fit else "not in the tables", wall,
                         ", ".join(res) or "-", ", ".join(dict.fromkeys(marks.get(n, []))) or "-", g.faction(f.owner[k]) if f.owner[k] else "nobody (ruins)", f"{len(nb)}" + (": " if nb else "") + ", ".join(sorted(g.region(q) for q in nb))]))
    rows.sort(key=lambda r: r[0])
    cols = ["Settlement", "Province", "Distance and direction", "x y", "Climate", "Walls", "Resource", "Landmarks for this race", "Owner on turn 1", "Neighbours"]
    blocks = [bd.table(cols, [r for _, r in rows[i:i + 20]]) + [""] for i in range(0, len(rows), 20)]
    note = [f"Every settlement up to {radius} from {g.region(home)}, nearest first" + "".join(f", and {g.region(f'{bd.CAMPAIGN}_region_{x}')} further away, because the plan names it" for x in far) + f". {len(rows)} settlements.",
            "Distance = straight line on the campaign map, with the whole map 1374 wide. It is not a number of turns: mountains, seas and roads are not in it. x grows to the east, y to the south.",
            f"Climate = for {g.faction(fac)}. Suitable has no penalty. What the others cost stands in `factions_{race}.md`.",
            "Walls = can the main settlement building give walls? It does so only in a province capital, and never in Wood Elf, Ogre or Norscan homeland. A garrison building such as Guard Hall adds defenders, but the battle stays unwalled. Special settlements with a chain of their own: see the landmarks files.",
            "Neighbours = regions that touch, some across water. Few neighbours means few ways in, so a settlement that is easier to hold. Which of them are enemies changes during a campaign.",
            f"Climate, owner, walls: game files, `[T]`. Position, neighbours, resource: {P['source']}, patch {P['patch']}, read {P['read']}, `[T]`. The list of settlements is the same in both patches.",
            "Landmarks: names only, the numbers stand in the landmarks files."]
    out = bd.cut(f"map_{a.lord}", f"The land around {g.region(home)}, start of {g.faction(fac)}", bd.meta_of(a), note, blocks)
    for p in glob.glob(f"{a.out}/map_{a.lord}.md") + glob.glob(f"{a.out}/map_{a.lord}_[0-9].md"):
        os.remove(p)
    for n, ls in out.items():
        t = "\n".join(ls).replace("build_data.py", "build_map.py").rstrip().replace("\u2013", "-").replace("\u2014", "-") + "\n"
        open(f"{a.out}/{n}", "w", encoding="utf-8").write(t)
        print(f"{n:30} {len(t.encode()) / 1024:6.1f} KB")
    import write_readme
    write_readme.write(a.out, a.patch)


if __name__ == "__main__":
    main()
