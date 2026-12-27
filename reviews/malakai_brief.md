# Check of the Malakai brief

Gemini's brief `strategy/malakai.md` against patch 9.0.6. Facts only, no judgement of the strategy.

- First answer, 2026-12-26: the whole brief. Its text is in the git history of the file.
- Second answer, 2026-12-26: sections 1, 4, 5, 6, 7 and 10 anew. They replace the old ones word for word. The "Reasons for changes" stand at the end of section 2.

- Third answer, 2026-12-26: the 34 rows and lines that were left. **All five points below are settled, the brief is clean.**

- Fourth answer, 2026-12-26: the five newer parts and the open questions about the map, saved as `strategy/malakai_additions.md`. **On the page.**

## Fourth answer: passed

- `tools/check_brief.py`: no fault. 24 control groups, every army adds up to 20, skirmish is on nowhere it does not exist. 20 abilities, 11 swaps, 4 holding armies, 7 cases, 10 tiers: every name exists.
- Read by hand: about 35 enemy units with armour, health, resistances and Regeneration, all right. Fire Bombs burn, Spear of Grungni does not. Improved Engine Output does stop the Spirit of Grungni from leaving the battle.
- Climate, owner on turn 1, province and walls of all ten settlements, the Grudges The Umgi of Chaos, The Fallen Ones and Retake the Realms, the trait of Sayl the Faithless, commandments, Repurposed Counting Room, airship buildings: all as in the data.
- Not in the data, so not checked: guard mode, fire at will, and what the AI does.

## Fourth answer: open or not exact, all settled on 2026-12-27

| Where | Answer says | Game files say | Settled |
|---|---|---|---|
| Map, Norscan Mountain Holds | Tier B, and "take cheaply in mid-game" | No question of data: B means leave it to an ally, C means only if it is easy | C, by the user: take and sell |
| Map, Karak Vlag | "beside Kraka Drak" | The settlements do not touch, but their provinces do: Sjoktraken borders Frozen Landing | Gemini is right. The note was ours and is gone |
| Map, Northern Chaos Wastes | Three provinces "directly north of Kraka Drak" | One north, one east, one west | North enough on the scale of the map, says the user. The note is gone |
| What if, Control below 50 | A Thane or a Runesmith until corruption clears | The Runesmith lowers corruption by 2. The Thane adds 1 Control | The fact stands beside the text |
| What if, Age of Reckoning | Delay the next age for recovery | Script: the target after it rises by 20%, but the delayed age ends at level 0, without a penalty. A played age below 25% doubles the upkeep of Grudge Settler units, below 50% it adds half | Delaying has a price and a use. Both are on the page |
| Holding army Northern Cauldron Defender | 2 Cannons (Malakai's Adventures) | Dragonsbane gives 3 in all, the Early Northern Crusher uses 2 | The fact stands beside the text |

## Gap found by the user on 2026-12-27

The lists of section 6 spend 23 to 38 of 49 points, name no ranks and are the same in every army, gear included. The generic Lord and the Daemon Slayer have no build. Malakai has a main build and three variants, but they share two armies, one set of gear and one list of traits. No build has a mid army, and the brief names no stage for the three armies of the Runelord.

The user wants builds: the army decides the levels, the gear, the traits and the heroes, for Malakai and for the generic lords, each on a page of its own. Gemini writes them, the task is in `malakai_8_builds.txt` (made by `tools/make_additions.py --part builds`, not in the repo). Until then the page shows the lists of the brief under every build and says so.

## Third answer: passed

- Thunderbarges now wait beyond 420 m, or beyond 450 m if a Dreadquake Mortar is there.
- Physical Resistance, anti-large shots, Cannonball: corrected in every section.
- The ten airship rows of section 8: every frame, price, unit and effect is as in `buildings_dwarfs_airship.md`.
- One thing for a look in the game: the brief gives Ulrika Magdova a Rune of Luck. The tables give her one slot of the kind that Runes use and do not shut her out, but only the game can show that she takes a Rune.

## Second answer: passed

- `tools/check_brief.py`: no fault. All five armies have 20 units, also the rebuilt "Sky Fleet Supreme" and "Runic Steel and Grapeshot".
- Read by hand: about 60 enemy units with health, armour, speed, resistances and ranges. All numbers are right.
- Settled: airship frames in sections 1 and 4, Guild Foundries, Khorne, Chaos Dwarfs, health of the Thunderbarge.
- "Fire counters Regeneration" is right. In the words of the game a burning unit heals at half the usual rate, and the ability makes its owner 20% weaker to fire.

## Second answer: still wrong

| Where in the brief | Brief says | Game files say | Changes the build? |
|---|---|---|---|
| Section 4 (Sky Fleet Supreme, Thunderbarge), section 5 (Fighting Chaos Dwarfs), section 7 (Thunderbarge losses) | Hold the Thunderbarges at 300 m, outside the Demolition Rockets, until the enemy missiles are gone | The Demolition Rocket of the Deathshrieker Rocket Launcher reaches 420 m and can aim at flying units. Warp Lightning Cannons reach 430 m, Dreadquake Mortars 450 m. 300 m is inside all three | Yes, the position |
| Section 5 (Fighting Khorne Daemons) | Trollhammers and Fire Bombs hit at full strength | No loss from fire resistance, but both are non-magical. The 20% to 25% Physical Resistance of Daemons still cuts them, as section 4 says itself | Yes, the reason |
| Sections 1, 2, 5 and 7 | Infernal Guard (Fireglaives), Infernal Castellan and Warplock Jezzails are anti-large missiles | +5 and +15 vs large belong to the melee attack. Their shots have no such bonus. Of the units named, only Demolition Rockets (+500) and Warp Lightning Cannons (+70) have it. Our file did not say that the column is for melee, it does now | Small |
| Section 8, building table | Reinforced Airship Frame unlocks tier 4 compartments, and tier numbers for all compartments | The section was not sent again. The numbers count from 0: 1 Hardened Hull, 2 Rune Inscribed Frame, 3 Reinforced Airship Frame, 4 Rune-Etched Hull | Yes, it contradicts section 1 |
| Sections 4 and 5 | Solid Shot | The ammunition is called Cannonball | No, name only |

## Data requests that the files answer

| Question | Answer |
|---|---|
| Rune slots of Malakai | 3, so his three Runes fit. Ulrika Magdova has 1 |
| Do Gotrek, Felix and Ulrika use Hero capacity? | No, and neither does Garagrim Ironfist |

## First answer: passed

`tools/check_brief.py` finds no fault in these parts:

- the main build and variants A, B and C: 49 points each, every rank, "Needs", lock and line
- the hero skill lists, the five armies (20 units each) and the starting army
- the 33 technologies and their order, all items with their prices, all unit list letters such as [U17]

Read by hand and correct: climates, settlement owners on turn 1, prices and mission counts of Malakai's Adventures, garrisons, Legendary Grudges, Age of Reckoning, confederation price, upkeep of the starting army, numbers of the abilities.

## First answer: wrong, and it changes the build or its reasons

| Where in the brief | Brief says | Game files say | Source |
|---|---|---|---|
| Achievement "Flying Fortress Frame", building table (Basic Airship Frame) | Reinforced Airship Frame opens Assembly Line and Larger Propellers, and with them the Thunderbarge | These need Rune-Etched Hull, one frame later (10000 gold, 16 growth). Reinforced Airship Frame opens Automated Foundry, Air Distillery, Storage Hold, Engineer's Compartment and Signals Network. Our file showed only a number that counts from 0, so the mistake started with our data. The file now names the frame | `buildings_dwarfs_airship.md` |
| First tab, what never to do | Never build Guild Foundries or Ornate Guild Foundries in a wide empire, because of -5% income per settlement | That is half of the rule. The other half is +5% per turn number. Turn 40 with 10 settlements gives +150%. It is a loss only while the faction owns more settlements than the turn number. The Deeps section of the brief has the full rule, so the brief contradicts itself | `mechanics_dwarfs.md`, `buildings_dwarfs_deeps.md` |
| Army "Cold Steel and Grapeshot", counter "Khorne fire resistance cutting DPS" | Khorne Daemons resist fire, so non-flaming units do full damage | None of the 58 Khorne unit entries has fire resistance. Bloodletters, Bloodcrushers and Skullcannons have 20% Physical Resistance and Bloodthirsters 25%, which lowers all non-magical damage, flaming or not | `enemies_khorne.md` |
| Army "Sky Fleet Supreme" against Chaos Dwarfs | Flaming units are used, fire resistance is not mentioned | Chaos Dwarfs are the race that has it: Dreadquake Mortar, Iron Daemon and Chaos Dwarf Warriors 15%, Infernal Guard 25%, Bale Taurus, Great Taurus and K'daai 35%. Hobgoblins and labourers have none | `enemies_chaos_dwarfs.md` |

## First answer: smaller points

| Where in the brief | Point |
|---|---|
| Field Engineers [U42] | Does not cover Thunderbarge (Malakai's Adventures), the version the brief recommends |
| Improved Gyrocopter Engines [U53] | Does not cover Gyrobombers (Malakai's Adventures) |
| Gyrobombers, "Clattergun" | This name is nowhere in the text of the game |
| Sealed Tombs | Takes 10 turns, and the Undead try to stop it. The brief does not say so |
| Enemy units: Bloodthirsters, Hell Pit Abominations, Hellcannons | Not in the data Gemini had. The `enemies_` files have them now. Trolls and Hell Pit Abominations do have Regeneration. Menace Below is an ability of an army, still not in `data/` |
| Thunderbarge | Our file gave it 328744 health, a mistake of our script. It has 11560. The brief names no health for it, but its value may have been judged by that number |
| Sjoktraken, Dwarf Wharf | Correct. The tables do not say which settlements have a port, the user confirmed the port slot in the game on 2026-12-26 |
