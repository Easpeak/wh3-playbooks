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

**Status, 2026-12-26:** phase 1. Dwarf skills are done. The list of other data to build is in the description of the pull request that added this file and waits for the user's OK. Update this line when the phase changes.

## Repo

| Path | Content | Who writes |
|---|---|---|
| `data/` | Generated game data | Only the scripts in `tools/` |
| `tools/` | Scripts and tests. `skill_reference_plan.md` is the older plan, this file wins | Claude |
| `reviews/<lord>.md` | Mismatches between a playbook and the data. Format: `reviews/README.md` | Claude |
| `strategy/<lord>.md` | Gemini's brief, saved exactly as written | Gemini, saved by Claude |
| `*_playbook.html`, `index.html` | The pages | Claude, phase 3 only |

## Workflow for each playbook

1. Compare every tab with the data and write `reviews/<lord>.md`: what the page says, what the data says, which tab. If a skill name is unclear, list the possible matches. Do not guess and do not fix.
2. The user imports the repo into a new Gemini chat. Gemini writes a revised brief with the reason for each change. The Gemini app keeps the copy it imported, so changes must be on `main` first and each round needs a new import.
3. The user pastes the brief. Save it unchanged, then check every name, number, rank, lock, the "Needs" of each skill and the 49 points.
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

Build and test the Dwarf skills, from the root of this repo:

```bash
python3 -B tools/build_skills.py --dump ../WH3-Dump --race dwarfs --patch 9.0.6 \
  --planner tools/planner_check_dwarfs.json --absent "Quartermaster,Wary,Ballistic Instructor" --out data
python3 -B tools/check_files.py --dump ../WH3-Dump --data data --race dwarfs --code dwf
```

Cross-check for skills: `tools/planner_check.js` in a browser on totalwarhammerplanner.com, Vanilla 3 only. The steps are in the file.

After a game patch: update the dump, rebuild every finished race, read the git difference, and list the playbooks that use a changed fact.

## Open points

Remove a line when it is settled.

- Five checks in the game, open until the user confirms them:
  - [ ] Malakai, Blue line: Route Marcher gives +5% campaign movement.
  - [ ] Runelord at rank 8: taking one "Invoke Runes" skill locks the other two.
  - [ ] Thane at rank 8: Wanderer gives Snipe to Rangers.
  - [ ] Gotrek: the last skill of his combat line is Colossal Strike, not Deadly Onslaught.
  - [ ] Malakai, Fire & Fury: do his Cannons get the bonus? The text names only Irondrakes and Flame Cannons, the tables include his version of the Cannon.
- High Elf skills: trial run only. Left to do: split three files (shared 68 KB, lords 53 KB, lookup 50 KB), fix the ability names "Mistwalker Barrage" and "Walk Between Worlds Upgraded", run the planner check.
- Belegar page: Quartermaster, which no Dwarf has, is still recommended in Tab 1 (twice) and Tab 7. Wary, which no Dwarf has either, is in Tabs 5 and 8.
- `index.html` lists Belegar as PLANNED although his page exists, and all pages name patch 9.0.5.
