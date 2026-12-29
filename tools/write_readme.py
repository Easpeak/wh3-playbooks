"""Writes data/README.md: one line per file, then the rules for an AI that reads the data."""
import datetime, glob, os, re

WHAT = [  # start of the file name, race specific or not, contents
    ("skills_gotrek", "Skills of Gotrek (lord and hero), Felix and Ulrika"),
    ("skills_*_shared", "How to read the skill files, standard lines, skills that several characters share"),
    ("skills_*_lords", "Skill trees of the lords"),
    ("skills_*_heroes", "Skill trees of the heroes"),
    ("skills_*_lookup", "Exact unit lists and ability numbers for the skill files"),
    ("units_*_special", "Regiments of Renown, reward units, summoned units"),
    ("units_", "Every recruitable unit: price, building, numbers, shots, attributes, abilities"),
    ("formation_*", "Room a unit takes on the battlefield, its firing arc and skirmish mode"),
    ("characters_gotrek_felix_ulrika", "Gotrek, Felix and Ulrika: numbers on foot and mounted"),
    ("characters_", "Lords and heroes: numbers on foot and on every mount"),
    ("buildings_*_core", "Military, support and economy buildings"),
    ("buildings_*_settlement", "Settlements, garrisons, ports, trade goods"),
    ("buildings_*_landmarks", "Landmarks and special settlements"),
    ("buildings_*_airship", "Buildings of the Spirit of Grungni, only Malakai"),
    ("buildings_*_dragonship", "Buildings of the Dragonships, only Sea Lord Aislinn"),
    ("buildings_*_deeps", "The Deeps: gate, buildings, finds"),
    ("buildings_*_colonies", "Elven Colonies and Sea Patrol Outposts, only Sea Lord Aislinn"),
    ("buildings_*_foreign", "Outposts and buildings in settlements of others"),
    ("technologies_", "Every technology: price, what it needs, effects"),
    ("items_common", "Items every race can find"),
    ("items_", "Quest items with rank, forge or rare items, followers, banners"),
    ("factions_", "Start position, lord effect, victory conditions with rewards, climates"),
    ("mechanics_", "Faction mechanics with their numbers, legendary heroes"),
    ("lookup_*_groups", "Unit lists that the skill files do not use"),
    ("lookup_*_abilities", "Abilities of units, items and buildings"),
    ("map_settlements", "Every settlement on turn 1: province, climate, owner"),
    ("map_malakai", "The land around Malakai's start: distance, climate for him, walls, resources, landmarks, neighbours"),
    ("map_belegar", "The land around Belegar's start: the same, and Kraka Drak in the far north"),
    ("traits_defeated_lords", "Trait and effect for each beaten legendary lord, with his faction and its settlements on turn 1"),
    ("campaign_rules", "Difficulty effects and supply lines"),
    ("rivals", "Every legendary lord and his faction: start, wars and treaties on turn 1, lord effect"),
    ("diplomacy", "Base relations between races, what each deed costs or gives, what counts as treachery"),
]
RACES = (("dwarfs", "Dwarfs"), ("high_elves", "High Elves"))


def write(out, patch):
    files = [os.path.basename(p) for p in sorted(glob.glob(f"{out}/*.md")) if not p.endswith("README.md")]
    enemy = [f for f in files if f.startswith("enemies_")]
    left = [f for f in files if f not in enemy]

    def lines(race):
        rows = []
        for pat, text in WHAT:
            if ("*" in pat or pat.endswith("_")) != bool(race):
                continue
            rx = re.compile("^" + pat.replace("*", race or "") + ((race or "") if pat.endswith("_") else "") + r"(_\d+)?\.md$")
            if pat.startswith("skills_gotrek"):
                rx = re.compile(r"^skills_gotrek")
            hit = [f for f in left if rx.match(f)]
            for f in hit:
                left.remove(f)
            if hit:
                kb = sum(os.path.getsize(f"{out}/{f}") for f in hit) / 1024
                name = f"`{hit[0]}`" + (f" to `{hit[-1]}`" if len(hit) > 1 else "")
                rows.append(f"| {name} | {text} | {kb:.0f} KB |")
        return rows
    t = ["# Game data", "", f"Total War: WARHAMMER III, Vanilla, Immortal Empires, patch {patch}. Built {datetime.date.today().isoformat()} by the scripts in `tools/`. Do not edit these files by hand.", ""]
    head = ["| File | Contents | Size |", "|---|---|---|"]
    for key, name in RACES:
        rows = lines(key)
        if rows:
            t += [f"## {name}", ""] + head + rows + [""]
    rows = lines(None)
    if rows:
        t += ["## All races", ""] + head + rows + [""]
    if enemy:
        races = {}
        for f in enemy:
            races.setdefault(re.sub(r"(_\d+)?\.md$", "", f), []).append(f)
        t += ["## Every other race, as an opponent", "", "Numbers, resistances, shots, attributes and ability names of all units, lords and heroes, and the settlement tier each unit needs. No skills, buildings or technologies. Dwarfs and High Elves have their own `units_` and `characters_` files.", "",
              "| File | Race | Size |", "|---|---|---|"]
        for fs in races.values():
            title = re.search(r"^# (.+?) as an opponent", open(f"{out}/{fs[0]}", encoding="utf-8").read(), re.M)[1]
            t.append(f"| `{fs[0]}`" + (f" to `{fs[-1]}`" if len(fs) > 1 else "") + f" | {title} | {sum(os.path.getsize(f'{out}/{f}') for f in fs) / 1024:.0f} KB |")
        t.append("")
    if left:
        t += ["Other files: " + ", ".join(f"`{f}`" for f in left) + ".", ""]
    t += ["## Rules for an AI that uses these files", "",
          "1. For the skills of one character, read the race's `_shared` files, then `_lords` or `_heroes`, then `_lookup` for unit lists and ability numbers.",
          "2. Copy names exactly: skills, units, buildings, items, technologies. If a name is not in these files, say so. Do not invent a replacement.",
          "3. Check a build against the 49 point budget, the Rank and Needs columns, and the choices that lock each other.",
          "4. `[T]` = one source, the game tables. No mark = a second source shows the same. `[CHECK]` = two sources disagree: mention that to the user.",
          "5. Unit lists such as [U4] are exact. A bonus counts only for the units on the list, whatever the name in the text suggests.",
          "6. All numbers are base values. Skills, technologies, items, difficulty and rank change them.",
          "7. Not in these files: skills, buildings and technologies of races without a playbook, starting armies, travel times, what the AI does, auto-resolve results. Do not state them as facts.", "",
          "Raw link once a file is on the main branch: `https://raw.githubusercontent.com/Easpeak/wh3-playbooks/main/data/<file>`", ""]
    with open(f"{out}/README.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(t))
