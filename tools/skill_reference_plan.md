> **Older plan, kept for its method (sections 3 to 6 and 9).** `CLAUDE.md` wins where the two differ:
> - Sections 7 and 8, order of work: finish the four existing playbooks first (Malakai, Thorgrim, Belegar, Tyrion). High Elves come right after Dwarfs. No other race until the user says so.
> - Section 8, who corrects: Gemini rewrites the playbooks. Claude lists mismatches and does not propose replacements.
> - Section 8, Belegar: the wrong Quartermaster advice is in Tab 1 (twice) and Tab 7. Tab 8 has a wrong Wary tip.

# Plan: skill reference for the WH3 playbooks

Target: Total War: WARHAMMER III, Vanilla, patch 9.0.6 (8 December 2026). Repo: `https://github.com/Easpeak/wh3-playbooks`.

## 1. Goal

One set of small Markdown files in `/data/` that Claude and Gemini read before they write a playbook. Every skill name, point limit, rank, unlock condition and number comes from the game's own tables.

**Core idea:** a script writes the files. An AI runs the script, checks the result and explains it. An AI never types skill data by hand: the current playbooks contain names and numbers that the game does not have, and hand-typed data has no test that would catch them.

## 2. Status

| Part | State |
|---|---|
| Script `tools/build_skills.py` | Works |
| Dwarfs: 6 legendary lords, 4 other lords, 10 heroes | Built, all tests pass |
| Gotrek, Felix, Ulrika in one shared file | Built, all tests pass |
| Five checks in the game (section 6) | Open, only the user can do these |
| Other races | Trial run done, see section 7 |
| Correcting the existing playbooks | Not started, see section 8 |

## 3. Rules

1. **Vanilla only.** Never use SFO, Radious or Warhammer II data.
2. **Order of sources.** Game tables first, then `totalwarhammerplanner.com/planner/vanilla3/` as cross-check, then a look in the game. If the first two disagree, mark the row `[CHECK]` and ask the user to look in the game. Never pick one silently.
3. **No data from memory.** If the tables do not have it, write that it is missing.
4. **Characters come from the data, not from a list in a prompt.** A hand-written list already missed Boris Todbringer, Bhashiva and the Sea Helm.
5. **Names or numbers in a prompt are claims to test.** Example: "Ballistic Instructor" is on no skill tree in 9.0.6.
6. **Exceptions are marked on the row itself**, not in a footer. An AI that reads half a file must still see the warning.
7. **Do not edit generated files by hand.** Change the script and run it again.
8. **One AI writes at a time**, on its own branch with a pull request. Never commit straight to `main`. Do not change any `.html` file in this task.

## 4. Files

| File | Contents |
|---|---|
| `data/README.md` | File list, sizes, rules for an AI reader |
| `data/skills_<race>_shared.md` | How to read, skill lines that several characters share, shared skills |
| `data/skills_<race>_lords.md` | One section per lord: tree, choices that lock each other, own skills |
| `data/skills_<race>_heroes.md` | The same for heroes |
| `data/skills_<race>_lookup.md` | Exact unit lists behind each skill, ability numbers |
| `data/skills_gotrek_felix_ulrika.md` | Characters that several races can use |

- Largest size per file: 28 KB. Split a file rather than shorten it.
- Points are written as 1, 2 or 3. Effects are written per level, for example `+4/+4/+6`.
- Quest items, faction effects, starting units and technologies are not skills. They get their own files later.

## 5. Steps for each race

1. Update the table source: `https://github.com/Shazbot/WH3-Dump`. Confirm that its last commit names the patch you want.
2. Run `python3 tools/build_skills.py --dump ../WH3-Dump --race <race> --patch 9.0.6 --out data`.
3. Run `tools/planner_check.js` in a browser on the planner site, then run step 2 again with `--planner planner_check.json`.
4. Run `python3 tools/check_files.py --dump ../WH3-Dump --data data --race <race> --code <code>`. Codes: Dwarfs `dwf`, High Elves `hef`, Empire `emp`, Cathay `cth`, Kislev `ksl`, Lizardmen `lzd`, Bretonnia `brt`, Tomb Kings `tmb`.
5. Fix the script until every test passes. Open a pull request with the test output in the description.
6. **Stop and wait for the user's OK** before the next race.

### Done means

| Test | Passes when |
|---|---|
| Characters | Every skill tree of the race in the tables is in the files |
| Skills | The number of skills and the sum of points match the tables for every character |
| Descriptions | Every skill in a tree has exactly one description with the same points |
| Units and abilities | Every `[U..]` mark and every named ability is explained in the lookup file |
| Planner | No `[CHECK]` rows left, or the user has settled them in the game |
| Size | No file above 28 KB |

## 6. Pilot check in the game (user, about 10 minutes)

The tables and the planner agree on all of these. The point is to confirm that the game shows the same.

- [ ] Malakai, blue line: Route Marcher gives +5% campaign movement.
- [ ] Runelord at rank 8: taking one "Invoke Runes" skill locks the other two.
- [ ] Thane at rank 8: Wanderer gives Snipe to Rangers.
- [ ] Gotrek: the last skill of his combat line is Colossal Strike, not Deadly Onslaught.
- [ ] Malakai, Fire & Fury: do his Cannons get the bonus? The text names only Irondrakes and Flame Cannons, but the tables include his version of the Cannon.

If one of these is wrong, stop and find the cause before building another race.

## 7. Order of the other races

The trial run built all seven from the tables. Names, skill counts and points passed for every race. What is left is file size, a few ability names, and the planner check.

| Order | Race | Lords in `index.html` | Trees | Work left |
|---|---|---|---|---|
| 1 | Bretonnia | 1 | 13 | Planner check only |
| 2 | High Elves | 4 | 60 | Split files (largest 68 KB), 2 ability names. Many characters have a separate version per faction |
| 3 | Empire | 3 | 30 | Split files (largest 53 KB) |
| 4 | Cathay | 2 | 21 | Split files (largest 41 KB), 2 ability names |
| 5 | Kislev | 1 | 21 | Split files (largest 30 KB) |
| 6 | Lizardmen | 1 | 41 | Split files (largest 57 KB), 1 ability name |
| 7 | Tomb Kings | 0 | 25 | Split files (largest 67 KB). Only when the user wants the race |

Bretonnia goes first because it proves that a second race works without changes. After that, races with more lords on the site come first. Every other race waits for the user's request.

## 8. Correct the existing playbooks

Start when the Dwarf files are on `main`. This is a separate task, because it changes `.html` files.

1. List every skill name, point limit and number in a playbook that is not in `/data/`.
2. Show the user the list with a proposed replacement and the reason. A wrong skill can change the build, so do not swap names blindly.
3. Recount the 49 points after each change.
4. Check all tabs, not only the levelling table. Belegar's table is right, but Tab 8 still says to rush Quartermaster.

Known errors: Malakai uses Quartermaster and Wary, which no Dwarf has, and shows Route Marcher as +10%. Order of work: Malakai, Thorgrim, Tyrion (after the High Elf files), Belegar.

## 9. After each game patch

1. Update the tables and run the script for every finished race.
2. Read the git difference. From 9.0.5 to 9.0.6 only three skill tables changed.
3. For each changed skill, list the playbooks that mention it.
4. If the table source stops being updated, export the same tables from your own game with RPFM, a free tool that saves them as text files.
