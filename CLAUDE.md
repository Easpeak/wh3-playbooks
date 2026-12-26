# Working rules for Claude

Playbooks for Total War: WARHAMMER III, Vanilla, Immortal Empires. GitHub Pages serves this repo, so everything here is public.

## Roles (decided by the user, do not reopen)

- **Claude**: archivist and developer. Repo, game data, tests, HTML pages.
- **Gemini**: strategist. Armies, skill builds, tactics, empire building, and the reasons. Its instructions are in `GEMINI.md`.
- **User**: plays, tests, decides, carries text between the two.

Check Gemini for facts, not taste. Do not write or rewrite strategy. Do not use the `tww3-faction-playbook` skill for it.

## Order of work (do not skip ahead)

1. **Data.** Build what is needed to check the four playbooks. Dwarfs first, then High Elves.
2. **Revision.** Gemini rewrites what is wrong. Order: Malakai, Thorgrim, Belegar, Tyrion. A playbook starts only when its race's data is on `main`.
3. **Pages.** Check each revised brief, then update its HTML.
4. **New factions.** Only after all four are corrected and the user says so.

**Status, 2026-12-26:** phase 2, Malakai. Dwarf and High Elf data are on `main`. Gemini's brief is saved in `strategy/malakai.md` and checked in `reviews/malakai_brief.md`: four errors change the build or its reasons. The units of every other race are in `data/enemies_*` since then. Next: the user gives Gemini `5_enemies_3`, the part that was cut off, and brings back the corrected sections. Update this line when the phase changes.

## Repo

| Path | Content | Who writes |
|---|---|---|
| `data/` | Generated game data. `data/README.md` lists every file | Only the scripts in `tools/` |
| `tools/` | Scripts and tests. `skill_reference_plan.md` is the older plan, this file wins | Claude |
| `reviews/<lord>.md` | Mismatches between a playbook and the data. Format: `reviews/README.md` | Claude |
| `reviews/<lord>_brief.md` | Result of the check of Gemini's brief | Claude |
| `strategy/<lord>.md` | Gemini's brief, saved exactly as written | Gemini, saved by Claude |
| `*_playbook.html`, `index.html` | The pages | Claude, phase 3 only |

## Workflow for each playbook

1. Compare every tab with the data and write `reviews/<lord>.md`: what the page says, what the data says, which tab. If a skill name is unclear, list the possible matches. Do not guess and do not fix.
2. Pack the lord for Gemini and send the user all files: `python3 -B tools/make_upload.py --lord malakai --out ../upload`. He uploads them into a new Gemini chat, with a screenshot of turn 1. Gemini writes a revised brief with the reason for each change. Do not use the GitHub import of the Gemini app: on 2026-12-26 it showed Gemini only the file names, not the text. The app also cuts a long text file without a warning: on 2026-12-26 a file of 544 KB ended at 384 KB. The script splits at 240 KB. Together the files need about 310 thousand tokens, so the chat must hold 1 million. Do not commit the packed files. After a change, pack again and start a new chat.
3. The user pastes the brief. Save it unchanged, then check every name, number, rank, lock, the "Needs" of each skill and the 49 points. `python3 -B tools/check_brief.py --brief strategy/malakai.md --race dwarfs --lord "Malakai Makaisson"` does the countable part. Read the rest by hand, above all the reasons and every claim about an enemy unit: compare it with the `enemies_` file of that race. Write the result to `reviews/<lord>_brief.md`.
4. If an error is left that changes the build or its reasoning, write a short message the user can paste to Gemini. Do not correct strategy yourself.
5. When the brief is clean, update the HTML page.

## Naming rule

Every skill has its exact in-game name, its line, the points spent and the rank. No nicknames or labels such as "Red Opener". The same goes for units, buildings, items and technologies. Letters such as `[a]` in `data/` are ours: keep them in briefs, leave them off the pages.

## Page rules

- First tab: a condensed overview. How to play the faction, a memory refresh after a break, what never to do.
- Always show cause and effect: the why behind each action and choice.
- Strong core structure, not turn-by-turn orders. Events are too random to script.
- Top of the first tab: the timeline mini game with achievements. The user finds it fun, so every playbook gets it.
  - Timeline: bars per track (opening, threats, faction mechanic, research, army) over the campaign turns. They are usual windows, not deadlines.
  - Achievements: about 16 named badges in three stages. The player ticks a badge once the thing has happened in the game. A short message then says what was gained, and the page shows the next goal. Progress is saved in the browser.
  - Model: the user's artifact "Malakai Makaisson Tactical & Empire Playbook" of 2026-12-25. Copy its first page, not its facts: it still has the old skill names. The four pages in this repo only have a checklist of five steps.
- Every page has a theme from the lord's own lore, in the title, the headings, the badge names and the look. The user finds this immersive: keep the Eight Peaks theme of Belegar and the airship and engineering theme of Malakai. The theme is decoration. It never replaces an exact in-game name.
- Plain English, no em or en dashes.
- Do not change the `storageKey` of a page. Saved progress in the user's browser depends on it.

## Working rules

- Vanilla only, no mods.
- No data from memory. If it is missing, say so.
- Order of sources: game files, then a second source as cross-check, then a look in the game by the user. If two sources disagree, mark the row `[CHECK]` and ask. Never pick one silently.
- Names and numbers in a prompt or a playbook are claims to test.
- Work on a branch with a pull request. Merge nothing without the user's OK.
- Files in `data/` stay under 28 KB. Split a file rather than shorten it. No double curly brackets in Markdown, they can break the GitHub Pages build.

## Game files

Source: `https://github.com/Shazbot/WH3-Dump` (public, about 600 MB, one commit per patch). Clone it next to this repo and check that the last commit names the live patch. The pilot used commit `ca81f8b` of 2026-12-09, "9.0.6 hotfix".

| Where in the dump | What it has |
|---|---|
| `db/` with `text/db/` | Skills, units, buildings, technologies, items, traits, faction effects, difficulty, settlement owners at the start, climates |
| `script/campaign/main_warhammer/victory_objectives_config.lua` | Victory conditions per faction |
| `script/campaign/` | Faction mechanics, supply lines (`wh_campaign_setup.lua`), legendary hero unlocks, Malakai's Adventures, The Deeps, grudges |
| Not in the dump | Starting armies, travel time on the map, what the AI does, auto-resolve results |

Build everything, from the root of this repo. Needs `pip install lupa`, which reads the campaign scripts. High Elves first, because both races write the shared files:

```bash
python3 -B tools/build_skills.py --dump ../WH3-Dump --race high_elves --patch 9.0.6 \
  --planner tools/planner_check_high_elves.json tools/planner_check_dwarfs.json --out data
python3 -B tools/build_skills.py --dump ../WH3-Dump --race dwarfs --patch 9.0.6 \
  --planner tools/planner_check_dwarfs.json --absent "Quartermaster,Wary,Ballistic Instructor" --out data
python3 -B tools/build_data.py --dump ../WH3-Dump --race high_elves --patch 9.0.6 --stats tools/stats_check.json --out data
python3 -B tools/build_data.py --dump ../WH3-Dump --race dwarfs --patch 9.0.6 --stats tools/stats_check.json --out data
python3 -B tools/build_enemies.py --dump ../WH3-Dump --patch 9.0.6 --stats tools/stats_check.json --out data
```

Test, once per race (`--race dwarfs --code dwf` and `--race high_elves --code hef`). Every line must say PASS, and a second build must change nothing but the date:

```bash
python3 -B tools/check_files.py --dump ../WH3-Dump --data data --race dwarfs --code dwf
python3 -B tools/check_data.py --dump ../WH3-Dump --data data --race dwarfs --code dwf
python3 -B tools/check_enemies.py --dump ../WH3-Dump --data data        # once, for all other races
```

Second sources, read in a browser. The steps are at the top of each file:

| Script | Site | What it compares |
|---|---|---|
| `tools/planner_check.js` | totalwarhammerplanner.com, Vanilla 3 only | Skills, skill trees, abilities |
| `tools/stats_check.js` | twwstats.com, the official patch only, no mod | Unit numbers of all races, traits for beaten lords, difficulty effects |

Both sites read the same game files. They catch mistakes of our scripts, not mistakes of the game's own tables. Buildings, technologies, items, victory conditions and mechanics have no second source, so they are marked `[T]`.

After a game patch: update the dump, rebuild every finished race, read the git difference, and list the playbooks that use a changed fact.

## Open points

Remove a line when it is settled.

- Malakai, Fire & Fury: does his own Cannon, the version from Malakai's Adventures, get the bonus? The user confirmed Flame Cannons and Flame Cannons (Grudge Settlers) in the game. The text of the skill names no Cannon, the tables include this one.
- Malakai's Adventures: how many final battles open each locked adventure, and whether missions stay open after the final battle. The script never cancels them. Airship Traversal: can it be intercepted? All three need a look in the game.
- Starting armies of Malakai, Thorgrim, Belegar and Tyrion: not in the tables. They need a screenshot of turn 1 from the user.
- Difficulty: the tables do not say which step of the AI effects belongs to which campaign difficulty. Marked `[CHECK]` in `data/campaign_rules.md`.
- Belegar page: Quartermaster, which no Dwarf has, is still recommended in Tab 1 (twice) and Tab 7. Wary, which no Dwarf has either, is in Tabs 5 and 8.
- `index.html` lists Belegar as PLANNED although his page exists, and all pages name patch 9.0.5.

Confirmed by the user in the game on 2026-12-26, all as in `data/`:

- Malakai, Blue line: Route Marcher gives +5% campaign movement.
- Runelord at rank 8: one "Invoke Runes" skill locks the other two.
- Thane at rank 8: Wanderer gives Snipe to all Ranger units.
- Gotrek: the last skill of his combat line is Colossal Strike.
- Sjoktraken has a port slot. The tables do not say which settlements have one.
