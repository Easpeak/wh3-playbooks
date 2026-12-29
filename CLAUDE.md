# Working rules for Claude

Playbooks for Total War: WARHAMMER III, Vanilla, Immortal Empires. GitHub Pages serves this repo, so everything here is public.

## Roles (decided by the user, do not reopen)

- **Claude**: archivist and developer. Repo, game data, tests, HTML pages.
- **Gemini**: strategist. Armies, skill builds, tactics, empire building, and the reasons. Its instructions are in `GEMINI.md`.
- **User**: plays, tests, decides, carries text between the two.

Check Gemini for facts, not taste. Do not write or rewrite strategy. Do not use the `tww3-faction-playbook` skill for it.

## Order of work (do not skip ahead)

1. **Data.** Build what is needed to check the four playbooks. Dwarfs first, then High Elves.
2. **Revision.** Gemini rewrites what is wrong. Order: Malakai, Belegar, Thorgrim, Tyrion (changed by the user on 2026-12-28). A playbook starts only when its race's data is on `main`.
3. **Pages.** Check each revised brief, then update its HTML.
4. **New factions.** Only after all four are corrected and the user says so.

**Status, 2026-12-29:** Malakai is through phase 2 and 3. His brief in `strategy/malakai.md` is clean, with the five newer parts in `strategy/malakai_additions.md` and the nine builds in `strategy/malakai_builds.md`, and all of it is on the page. Late enemies and friends who become enemies are in `strategy/malakai_late.md`, checked and on the page too. Places are complete in `strategy/malakai_places.md`, in four answers, checked and on the page. Nothing is open with Gemini. The fixes of the audit are under "Easier to use" in the page rules. Belegar is through phase 2 and 3: his brief came on 2026-12-29 in eight parts, saved in `strategy/belegar.md`, `belegar_builds.md`, `belegar_places.md` and `belegar_late.md`, checked in `reviews/belegar_brief.md`, and all of it is on his page. His answer to the gaps came on the same day: `strategy/belegar_additions.md`, checked and on the page. Nothing is open with Gemini. Next: Thorgrim, workflow step 1 and 2. Update this line when the phase changes.

## Repo

| Path | Content | Who writes |
|---|---|---|
| `data/` | Generated game data. `data/README.md` lists every file | Only the scripts in `tools/` |
| `tools/` | Scripts and tests. `skill_reference_plan.md` is the older plan, this file wins | Claude |
| `reviews/<lord>.md` | Mismatches between a playbook and the data. Format: `reviews/README.md` | Claude |
| `reviews/<lord>_brief.md` | Result of the check of Gemini's brief | Claude |
| `strategy/<lord>.md` | Gemini's brief, saved exactly as written | Gemini, saved by Claude |
| `strategy/<lord>_additions.md` | Optional: control groups, abilities and Runes, what if, swaps, holding armies, if Gemini sends them after the brief. Saved exactly as written. The page shows each part only when it is there | Gemini, saved by Claude |
| `strategy/<lord>_builds.md` | Optional: builds, stages, new armies, level paths, gear, traits, swaps for the new armies. Saved as written. Corrections go into the rows they replace, with a note in the review | Gemini, saved by Claude |
| `strategy/<lord>_late.md` | Optional: late enemies, what changes against them, friends who become enemies. Saved as written | Gemini, saved by Claude |
| `strategy/<lord>_places.md` | Optional: front line of each army, places of units, battle steps against one enemy. Saved as written | Gemini, saved by Claude |
| `strategy/malakai_map.md` | Tiers from Gemini's older map. Used only while the brief has no Tier column | Gemini, saved by Claude |
| `*_playbook.html`, `index.html` | The pages. `malakai_playbook.html` and `belegar_playbook.html` are generated, never edit them by hand | Claude, phase 3 only |
| `tools/page/` | Style, logic, fonts and icons of the new pages, and one file per lord with theme, short lines and map positions | Claude |

## Workflow for each playbook

1. Compare every tab with the data and write `reviews/<lord>.md`: what the page says, what the data says, which tab. If a skill name is unclear, list the possible matches. Do not guess and do not fix.
2. Pack the lord for Gemini and send the user all files: `python3 -B tools/make_upload.py --lord malakai --out ../upload`. He uploads them into a new Gemini chat, with a screenshot of turn 1. Gemini writes a revised brief with the reason for each change. Do not use the GitHub import of the Gemini app: on 2026-12-26 it showed Gemini only the file names, not the text. The app also cuts a long text file without a warning: on 2026-12-26 a file of 544 KB ended at 384 KB. The script splits at 240 KB. Together the files need about 370 thousand tokens, so the chat must hold 1 million. The brief comes back in eight parts, see `GEMINI.md`: parts 1, 2 and 8 go into `strategy/<lord>.md`, parts 3, 5 and 6 into `_builds`, part 4 into `_places`, part 7 into `_late`. Do not commit the packed files. After a change, pack again and start a new chat.
3. The user pastes the brief. Save it unchanged, then check every name, number, rank, lock, the "Needs" of each skill and the 49 points. `python3 -B tools/check_brief.py --brief strategy/malakai.md --race dwarfs --lord "Malakai Makaisson"` does the countable part. Read the rest by hand, above all the reasons and every claim about an enemy unit: compare it with the `enemies_` file of that race. Write the result to `reviews/<lord>_brief.md`.
4. If an error is left that changes the build or its reasoning, write a short message the user can paste to Gemini. Do not correct strategy yourself.
5. When the brief is clean, build the page. Copy `tools/page/malakai.py` to `tools/page/<lord>.py` and change the theme, the short lines of the first tab, and the battle map: positions, groups, auras and steps. Every short line names the line of the brief it stands for, and the build stops when that line is gone. Then:

   ```bash
   python3 -B tools/build_page.py --lord malakai          # --icons <Lucide folder> only for a new icon, npm package lucide-static
   python3 -B tools/check_page.py --lord malakai --browser   # needs playwright, every line must say PASS
   ```

   Look at the page yourself, on a desktop and a phone size. In `index.html` set `checkedPatch`, `maxBadges` and the highlights of the lord. After a change of the brief or the data, build again.
6. The five newer parts (chosen by the user on 2026-12-26): control groups, abilities and Runes, what if, swaps for one enemy, holding armies. They are strategy, so Gemini writes them. New briefs have them in the template. For a brief that is already finished: `python3 -B tools/make_additions.py --lord malakai --out ../upload` writes one file for Gemini with the task, the tables and the facts. Save the answer as `strategy/<lord>_additions.md`, run `check_brief.py`, build the page. The same file can hold a table Settlement, Tier, Reason with later answers about the map: they win over older tiers and add settlements. Where a reason of Gemini is not exact, do not rewrite it: put the fact beside it with `FACTS` or `LAND_NOTES` in the lord file. A sixth part are the builds: `--part builds` writes that file for Gemini, with the tables Build, Stage of, New army, Level path, Gear of, Trait of and swaps for the new armies. `check_brief.py` tests units and counts, every rank, need and lock, items, prices and traits. Save it as `strategy/<lord>_builds.md`. The answer can come in pieces: what is missing shows as "Not written yet". A test that fails and waits for Gemini goes into `OPEN` in the lord file: the page is then built without that army and says what is open. The build stops when an entry in `OPEN` is settled. The table Rune, Copies, First, Then, Why says who gets the few copies first, and stands under the gear of each build. Facts beside a reason: `ARMY_FACTS`, `SWAP_FACTS` and `HERO_FACTS` in the lord file. A seventh and an eighth part are the late enemies and the friends who become enemies (user, 2026-12-28): `--part late` writes two files for Gemini, the task with the facts about his own side, and the numbers of the enemies. Tables Late enemy, Answer to, Places against, Friend turned enemy, and new rows of Enemy race. Which races and friends: `LATE` in the lord file. Save it as `strategy/<lord>_late.md`. `check_brief.py` tests names, factions, units, and that each verdict fits the swaps and the new places. A new swap for an army and enemy that already had one replaces the old row: delete it in the older file and say so in the review. `moved()` in `build_page.py` turns the words of Places against into metres. Look at every army and enemy after a change. Facts beside a reason: `FOE_FACTS` and `FRIEND_FACTS` in the lord file. A ninth part are the places (user, 2026-12-28): `--part places` writes one file with the gaps that `GAPS` in `build_page.py` finds, tables Front line of, Place of, Step against. Save it as `strategy/<lord>_places.md`. Until the table Build is there, `BUILDS` in the lord file says which army belongs to which build. A new army gets its places on the battle map from `positions()` in `build_page.py`, a swapped unit from `place()`. The best places by unit are in `PLACES` in the lord file. To set a whole army by hand, add it to `MAPS`. The user does not want movable units on the battle map, nor battle scenarios by the second.
7. What the page still lacks after all of this goes into one file: `python3 -B tools/make_additions.py --lord belegar --part gaps --out ../upload`. It lists the places that are our own guess, the battles without a step Contact, and the questions in `ASK` in the lord file. Do not commit it. Save the answer as `strategy/<lord>_additions.md`. A place that starts with "As it is:" says that the map is right: the words count, the unit gets no orange edge. A row for Anyone that comes later replaces the older one: delete it there and say so in the review. Empty `ASK` and `ASK_STEPS` when the answer is in.

A brief in eight parts, as `GEMINI.md` asks for since Belegar, is found by its headings `## 1.` and so on (`PARTS` in `build_page.py`). It needs more in the lord file, all explained there. `tools/page/belegar.py` is the model for the next lord:

| Name in the lord file | What it does |
|---|---|
| `SET_BY_HAND`, `MAPS` | Every army stands in `MAPS` in metres. `by_words()` in `build_page.py` then turns the words of Places against into new places. The build stops at a sentence it cannot read |
| `SWAP_PLACES` | Our own places for units that come in as a swap and have no words yet |
| `FIRST_PLAN` | What the brief says about the missions of turn 1, and a fact beside it |
| `SKILL_FACTS`, `KIT_FACTS`, `OATH_FACTS` | Facts beside a skill, an item, an oath |
| `ASIDE` | A paragraph of the brief that belongs to no table |
| `LEFT_OUT`, `COUNT_OK` | Sentences that are no advice, and numbers that mean a part of the units |
| `ASK`, `ASK_STEPS` | Questions for the file with the gaps |
| `STEP_FACTS`, `STEP_WHY` | A fact beside the reason of a step, and his older reason when the newer one is no reason |
| `GIVES_WAY` | General steps that go when his step against one enemy says the opposite |
| `LABELS` | What each build is for, where the user has changed the label of the brief. Malakai has it too |
| `MARKER`, `CSS` | The symbol that travels along the turns, and drawings of the theme |

## Naming rule

Every skill has its exact in-game name, its line, the points spent and the rank. No nicknames or labels such as "Red Opener". The same goes for units, buildings, items and technologies. Letters such as `[a]` in `data/` are ours: keep them in briefs, leave them off the pages.

## Page rules

- First tab: a condensed overview. How to play the faction, a memory refresh after a break, what never to do.
- Always show cause and effect: the why behind each action and choice.
- Seven pages: Overview, Battle, Legendary lord, Generic lords, Goals, Empire, Lore.
- A build ties lord, army, levels, gear, traits and heroes together. The two lord pages have the same parts in the same order: build and army, levels, gear, traits, heroes. Everything on them follows the chosen build. The main lord never stands on the page of the generic lords, and the other way round.
- The Battle page has one place to choose: build, then stage (early, mid, late), then enemy. An enemy swaps up to 2 units out and 2 in, in the army itself. Everything about one army follows that choice: units, costs, map, steps, control groups, abilities, banners. No extra section for swaps, and nothing the reader does not expect in a place (user, 2026-12-27).
- The formation always matches the advice (user, 2026-12-28). `rows_of()` in `build_page.py` is the one source for the table "Who stands where", the orange units on the map, the quick selection and the new places in the steps. The advice against the chosen enemy wins, then the places of the army, then the general formation table. No text about a place stands anywhere else. Sentences about units the army does not have, about another enemy, or about a Chevron that has spread out are left out, whole sentences only: never reword Gemini. What nobody has written says "Not written yet". `check_page.py` fails when text, map and steps disagree. In the lord file: `PLACE_FROM_GROUP`, `NICK`, `DRILL_FOR`. `arrange()` draws an army from his words in Front line of and Place of, with his gaps and distances. A reason that an aura covers units is measured by `covered()`, listed in `REACH_CLAIMS` in the lord file: the page says how many it covers when he is not right, for the army and for each enemy. A step that gives a unit a place goes into `STEP_PLACES`. For the next lord ask for all of this at once: front lines, places, the step Contact, places of units that come in as a swap, and places of heroes when the infantry in front of them hides.
- Ranges, the enemy gun on the map and "What to do when" follow the chosen army and enemy.
- An enemy is a race, then "Any faction" or a named one. The box under the army says: no change, new places, swap, or both, with the reason, and beside it what this enemy brings late. Moved units have an orange edge on the map, new ones a green edge. Friends who can become enemies stand on the Empire page.
- Easier to use (audit of 2026-12-28, chosen by the user). All of it is in the shared code, so the next lord gets it for free:
  - Battle opens on the stage that fits the turn. A stage picked by hand stays until the turn reaches the next stage. The enemy stays after a reload and comes back when another army has no advice for him. `settle()`, `fitting()` and `foeHere()` in `page.js`.
  - The bar `#pickbar` says build, stage and enemy. On a phone it stands above the tabs, on a wide screen beside the links once the choice is out of sight. It leads to the advice and back.
  - Turn and rank can be typed. The strip of the airship can be tapped, dragged with a mouse and moved with the arrow keys, and says so.
  - Overview, in this order: timeline, back after a break, how it works, never do this, why, builds. The land there is one line that leads to the map.
  - Risks and "what if" are one section, "When things go wrong", grouped by `TROUBLE` in the lord file. Every risk and every case has exactly one place, or the build stops. Holding armies and garrisons are "Who guards home".
  - The airship is a drawing: frames from left to right, compartments under them, from the row "Basic Airship Frame to ..." and the rows after it in the table of buildings of the brief. The build stops when a frame does not fit `data/buildings_dwarfs_airship.md`, and takes the prices from there. Labels of the rows: `SHIP_ROWS` in the lord file.
  - Technologies and the levels of generic lords and heroes can be ticked. Badges have a button that says "Mark as done".
  - The search finds late enemies, their guns, words and troubles, and a word in the plural.
  - "Words used here" at the end of Battle explains the words of the playbook that the game does not have: `GLOSSARY` in the lord file. The build stops when a word is not used any more.
  - A new unit on the map has a dark gap, a second green edge and a plus, because a green edge on a green flyer does not show.
- Missions that the game starts on turn 1 stand on the Goals page, with goal, reward, the ability of a reward item and the facts of the place, and can be ticked. An orange circle with ! marks the goal on the map of the land when the plan has no pin there. All of it comes from the table "Missions the scripts give at the start" in `data/factions_<race>.md`, so the next lord gets it for free. Whether and when to go is strategy.
- Strong core structure, not turn-by-turn orders. Events are too random to script.
- Top of the first tab: the timeline mini game with achievements. The user finds it fun, so every playbook gets it.
  - Timeline: bars per track (opening, threats, faction mechanic, research, army) over the campaign turns. They are usual windows, not deadlines.
  - Achievements: about 16 named badges in three stages. The player ticks a badge once the thing has happened in the game. A short message then says what was gained, and the page shows the next goal. Progress is saved in the browser.
  - Belegar's marker is his banner with the four Ancestors. It travels along the turns to the Eight Peaks.
  - Model: the user's artifact "Malakai Makaisson Tactical & Empire Playbook" of 2026-12-25. Copy its first page, not its facts: it still has the old skill names. Malakai's page has it since 2026-12-26. Belegar's page has it since 2026-12-29. The other two pages still have a checklist of five steps.
- Every page has a theme from the lord's own lore, in the title, the headings, the badge names and the look. The user finds this immersive: keep the Eight Peaks theme of Belegar and the airship and engineering theme of Malakai. The theme is decoration. It never replaces an exact in-game name.
- Plain English, no em or en dashes.
- Do not change the `storageKey` of a page. Saved progress in the user's browser depends on it. The same goes for the ids inside a save (`adv1`, `tr1`, `act1`, `oath1`, `gotrek_felix`): a new page keeps the ids of the old one.
- Every page has the map of the land: a tier S to D for each settlement, why it is worth holding or a trap, and the way of the campaign. The user values it highly (2026-12-26). Tiers and reasons come from Gemini. Positions, climate, walls, resources and neighbours come from `data/map_<lord>_*.md`.
- The maps are the largest thing on their tab, and text is small in wide boxes (user, 2026-12-26: maps too small, text too big for its box). Body text 14.5 px, side notes 13 to 14 px, page up to 1720 px wide, the map as high as the window allows, with a button that fills the window. `check_page.py` tests the size of the maps.
- The settlements can be filtered by tier, reason, climate and walls, on the map and in the list.
- Both maps can be dragged and zoomed freely: mouse, wheel, two fingers, buttons, arrow keys (user, 2026-12-26). They share one `camera()` in `tools/page/page.js`. A plain wheel turn while the page scrolls stays with the page.
- The battle map is to scale: size, firing arc and skirmish mode of a unit from `data/formation_<race>.md`, ranges and auras from the unit and ability tables. The steps of a battle come from the brief. `check_page.py` fails if two ground units cover each other.
- The page must work in the preview of the Claude app, a frame without an address: wrap `history` and `localStorage` in try and catch. `check_page.py` tests it.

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
| Not in the dump | Starting armies, positions of settlements, travel time on the map, what the AI does, auto-resolve results |

Build everything, from the root of this repo. Needs `pip install lupa`, which reads the campaign scripts. High Elves first, because both races write the shared files:

```bash
python3 -B tools/build_skills.py --dump ../WH3-Dump --race high_elves --patch 9.0.6 \
  --planner tools/planner_check_high_elves.json tools/planner_check_dwarfs.json --out data
python3 -B tools/build_skills.py --dump ../WH3-Dump --race dwarfs --patch 9.0.6 \
  --planner tools/planner_check_dwarfs.json --absent "Quartermaster,Wary,Ballistic Instructor" --out data
python3 -B tools/build_data.py --dump ../WH3-Dump --race high_elves --patch 9.0.6 --stats tools/stats_check.json --out data
python3 -B tools/build_data.py --dump ../WH3-Dump --race dwarfs --patch 9.0.6 --stats tools/stats_check.json --out data
python3 -B tools/build_enemies.py --dump ../WH3-Dump --patch 9.0.6 --stats tools/stats_check.json --out data
python3 -B tools/build_rivals.py --dump ../WH3-Dump --patch 9.0.6 --out data      # factions and diplomacy, after build_enemies
python3 -B tools/build_map.py --dump ../WH3-Dump --lord malakai --patch 9.0.6 --out data      # last, once per lord. A new lord needs a line in LORDS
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
| `tools/map_positions.json` | twdatabase.com/map, patch 9.0.4 | Not a comparison: the only source of positions, neighbours and resources, which the dump lacks. Read on 2026-12-26 for all 572 settlements, guarded by check sums. Its terms allow quoting with a link |
| `tools/stats_check.js` | twwstats.com, the official patch only, no mod | Unit numbers of all races, traits for beaten lords, difficulty effects |

Both sites read the same game files. They catch mistakes of our scripts, not mistakes of the game's own tables. Buildings, technologies, items, victory conditions and mechanics have no second source, so they are marked `[T]`.

After a game patch: update the dump, rebuild every finished race, read the git difference, and list the playbooks that use a changed fact.

## Open points

Remove a line when it is settled.

- Malakai, Fire & Fury (Ironbreaker Anvil and Blackpowder Gunline take it for Irondrakes, so nothing depends on this): does his own Cannon, the version from Malakai's Adventures, get the bonus? The user confirmed Flame Cannons and Flame Cannons (Grudge Settlers) in the game. The text of the skill names no Cannon, the tables include this one.
- Malakai's Adventures: how many final battles open each locked adventure, and whether missions stay open after the final battle. The script never cancels them. Airship Traversal: can it be intercepted? All three need a look in the game.
- The 17 new armies of Malakai's builds have no control groups. The page says so. If the user wants them, Gemini writes them.
- A Rune can be forged once in a campaign: 3 copies, a Master Rune 1 copy. From the tables (waiting time 9001 turns), and comments under two mods for unlimited Runes say the same. A look in the game would settle it.
- The column `tier` of `main_units` is not the settlement tier (Ironbreakers have 3 there and need tier 4). `enemies_` files use the tier of the building instead, tested on all units of the Dwarfs and High Elves.
- Selling a settlement: does it raise relations by 40 like a gift? The table only has the gift. Gemini's plan for the Chaotic Wastes counts on it. A look in the game would settle it.
- Hero capacity at the start of a campaign is not in the tables. Early Slayer Trial needs a Dragon Slayer with only Hardened Hull, which unlocks him but adds no capacity.
- Starting armies of Malakai, Thorgrim and Tyrion: not in the tables. They need a screenshot of turn 1 from the user. Belegar's stands in his brief.
- Difficulty: the tables do not say which step of the AI effects belongs to which campaign difficulty. Marked `[CHECK]` in `data/campaign_rules.md`.
- Belegar, Slayer Oathsworn against High Elves: the step Contact is not written. The general step sends the Giant Slayers in at once, his place holds them back. The page shows the place only. Ask Gemini when the next file goes to him anyway.
- Belegar: does The Dragonback Grudge still work once Ekrund is his? Does Lightning Strike keep reinforcements out of a siege? Both need a look in the game.
- Malakai: when a trip to Karak Dum pays is not written. The mission The Return to Karak Dum is on his page since 2026-12-29 with facts only, and says "Not written yet" for the time. Gemini decides if the user asks for it.
- The pages of Thorgrim and Tyrion name patch 9.0.5. The start page says so on their cards until they are revised.
- Ulrika Magdova: does her one slot take a Rune? The tables give her a slot of that kind and do not shut her out.
- Malakai: is he immortal from the start? His skill tree has no such skill.

Decided by the user on 2026-12-29:

- The label of a build says what it is for: "All-rounder" for the one to take when nothing special is ahead, "Against ..." for one kind of enemy, another job such as "Defends a hold", or "Lore friendly". "Most efficient" and "Best option" are gone, because nobody had said what they mean and Gemini used them the other way round in the two playbooks. One All-rounder for the lord, one for the generic lords. `check_brief.py` tests it. For Malakai and Belegar the labels stand in `LABELS` in the lord file, the briefs stay as written.
- Belegar: Sartosa is not part of the plan. If the campaign leads there, it is a good option. The page says so beside Gemini's tier.

Decided by the user on 2026-12-28:

- Every playbook answers what changes, if anything, in formation and army against late Skaven, The Empire, Dark Elves, High Elves and Wood Elves, in general or for one faction.
- The assessment of threats includes friends by lore who become enemies, through events or greed. This holds for all future playbooks.

Decided by the user on 2026-12-27:

- Norscan Mountain Holds are tier C: take them and sell them, for example to Kislev. Holding the land costs too much, selling pays in the mid and late game. In `TIER_PLAYER` in `tools/page/malakai.py`, it beats Gemini's letter.
- Legendary lords and generic lords are kept completely apart. The legendary lord has options too: main build, front line of Ironbreakers, gunline. Levels, gear, traits and heroes depend on the army he leads. The generic lords get optional builds with a label (for the labels see 2026-12-29). All builds can be chosen on the Battle page as early, mid and late army.
- His armies are built around Thanes, not Runesmiths. Lowering corruption is not their main job.
- Neighbours: compare provinces, not single settlements. Gianthome Mountains and Goromadny Mountains touch, so Karak Vlag does count as next to Kraka Drak. Directions on the map are meant roughly.

Confirmed by the user in the game on 2026-12-29:

- Entrenchment works on Cannons. Its condition "not manning equipment" does not shut out a gun crew.

Confirmed by the user in the game on 2026-12-26, all as in `data/`:

- Malakai, Blue line: Route Marcher gives +5% campaign movement.
- Runelord at rank 8: one "Invoke Runes" skill locks the other two.
- Thane at rank 8: Wanderer gives Snipe to all Ranger units.
- Gotrek: the last skill of his combat line is Colossal Strike.
- Sjoktraken has a port slot. The tables do not say which settlements have one.
