# Skill data

Total War: WARHAMMER III, Vanilla, patch 9.0.6. Built 2026-12-26 by `tools/build_skills.py`. Do not edit these files by hand.

| File | Contents | Size |
|---|---|---|
| `skills_dwarfs_heroes.md` | Garagrim Ironfist, Dramar Hammerfist, Halkenhaf Stonebeard, Hans Valhirsson, King Lunn Ironhammer, Throni Ironbrow, Dragon Slayer, Master Engineer, Runesmith, Thane | 11 KB |
| `skills_dwarfs_lookup.md` | Exact unit lists, ability numbers | 18 KB |
| `skills_dwarfs_lords.md` | Belegar Ironhammer, Grombrindal (The White Dwarf), Malakai Makaisson, Thorek Ironbrow, Thorgrim Grudgebearer, Ungrim Ironfist, Mikael Leadstrong, Daemon Slayer, Lord, Runelord | 23 KB |
| `skills_dwarfs_shared.md` | How to read, standard lines, shared skills | 24 KB |
| `skills_gotrek_felix_ulrika.md` | Gotrek (lord and hero), Felix, Ulrika | 24 KB |

## Rules for an AI that uses these files

1. For one character, read the race's `_shared` file, then `_lords` or `_heroes`, then `_lookup` for unit lists and ability numbers.
2. Copy skill names exactly. If a skill is not in these files, that race cannot spend points on it. Say so, do not invent a replacement.
3. Check a build against the 49 point budget, the Rank and Needs columns, and the choices that lock each other.
4. Rows marked `[T]` have one source. Rows marked `[CHECK]` have two sources that disagree: mention that to the user.
5. Anything that is not here (quest items, faction effects, starting units, technologies, random starting traits of generic characters) needs its own source.

Raw link once a file is on the main branch: `https://raw.githubusercontent.com/Easpeak/wh3-playbooks/main/data/<file>`
