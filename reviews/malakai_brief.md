# Check of the Malakai brief

Gemini's brief `strategy/malakai.md` against patch 9.0.6. Facts only, no judgement of the strategy.

- First answer, 2026-12-26: the whole brief. Its text is in the git history of the file.
- Second answer, 2026-12-26: sections 1, 4, 5, 6, 7 and 10 anew. They replace the old ones word for word. The "Reasons for changes" stand at the end of section 2.

- Third answer, 2026-12-26: the 34 rows and lines that were left. **All five points below are settled, the brief is clean.**

- Seventh answer, 2026-12-28: the places, four parts, saved as `strategy/malakai_places.md`. **On the page, nothing is open.**

- Sixth answer, 2026-12-28: late enemies and friends who become enemies, four parts, saved as `strategy/malakai_late.md`. **On the page, nothing goes back to Gemini.**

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

## Seventh answer, 2026-12-28: places, part 4

21 places for Irondrakes (16 battles) and Hammerers (5 battles) that come in as a swap. **Every unit of the 22 armies has a written place in all 181 cases, with and without an enemy.**

Checked and right: every count after the swap. Irondrakes reach 80 m and shoot straight. Armour and weakness to fire of every unit he names, who of them regenerates, and that Regeneration makes its owner 20% weaker to fire, so -45% for Norscan Ice Trolls. Physical Resistance of Cairn Wraiths, Spirit Host, Hexwraiths (55%), Azazel (25%) and Daemon Prince (20%). Hammerers: 0% block, no Charge Defence, 14 + 41 magical. Ironbeard gives +50% ammunition, Keeper of the Gate -33% vigour loss for Hammerers.

On the map the shooters behind the Irondrakes step back, and both sides of an army now look the same where the ground allows it.

## Seventh answer, 2026-12-28: places, part 3

29 new places in ten battles: Late Slayer Airship against The Empire, Wissenland & Nuln, High Elves and Wood Elves, Late Slayer Throng against Clan Eshin, The Empire, Wissenland & Nuln, High Elves and Wood Elves, Late Hold Bulwark against Wood Elves. Units that only come in as a swap were still open after this part. Settled in part 4.

Checked and right: all five heroes and both Slayer units can hide in a forest. Armour, speed, ranges and resistances of every enemy unit he names. Committed Blood Oath reaches 50 m and heals up to 2 allies, Guardian 35 m. Elfslayer gives missile block, and Gotrek takes it in this build. The War-Mourner covers all 4 Giant Slayers in the forest, Aura of Endurance both front Ironbreakers against Wood Elves, measured on the map.

| Where | He says | Game files say |
|---|---|---|
| Late Slayer Throng against Clan Eshin | Both Dragon Slayers have 35% missile resistance | The first one: 15% base, Toughened Skin and Rune of Grimnir. The second takes Experienced Wanderer instead of Toughened Skin, so he has 25%. Small, it changes no place |

## Seventh answer, 2026-12-28: places, part 2 of 2

Seven new front lines and 13 new or changed places for nine armies, and the step Contact in 36 battles. New rows stand in the place of the old ones, the old ones are in the git history. "Place stays:" at the start of a row answers our question and is left off the page.

**All nine points of part 1 are settled.** Measured again on the map, a unit counts when half of it is inside:

| Army | His answer | On the map |
|---|---|---|
| Mid Slayer Airship, Late Slayer Airship | Two lines of 2 Giant Slayers | The War-Mourner covers all 4 |
| Runic Steel and Grapeshot, Mid Runic Daemon Guard | Garagrim Ironfist in the middle between the tips | All 4 Ironbreakers, all 4 Longbeards. He says himself that the units behind the flanks start outside |
| Mid Slayer Hunt, Late Slayer Throng | Place stays, true number | 4 of 6 and 3 of 5 |
| Late Hold Bulwark, Mid Runic Gunline, Mid Hold Phalanx | Place stays, true number | As he says. Rune of Hearth & Home (55 m) does reach both Thanes |

**The 36 steps, checked and right:** every number of units against the army after its swap for that enemy, and every step against his own places for the same battle. Resistances of Gutter Runners, Death Runners, Eshin Triads, Mutant Rat Ogre and Doomfire Warlocks. Speed of Wild Riders and Great Stag Knights. Range of Waywatchers. Weakness of Treeman to fire. Regeneration of War Hydra and Hell Pit Abomination, and that fire halves it. Amethyst Outriders cannot aim at flying units. Directional Shield of the Steam Tank.

**Not exact, the fact stands beside the text or is small:**

| Where | He says | Game files and map |
|---|---|---|
| Skaven, Runic Steel and Grapeshot | Garagrim Ironfist covers all 4 spread Ironbreakers | 2 of 4 when they spread with 15 m gaps. Beside the text |
| Runic Steel and Grapeshot against Clan Eshin, Dark Elves, Knights of Caledor and Wood Elves (sixth answer) | Giant Slayers beside the guns stand inside his 55 m | None of the 2. The guns are too far behind him. We had missed this. Beside the text |
| Organ Guns 30 m apart, five battles (sixth answer) | Inside the 35 m of the Master Engineer | Only one end of each battery. Beside the text |
| Dark Elves, Late Blackpowder Gunline | Thunderers outrange Scourgerunner Chariots | 145 m against 150 m, or 174 m with two technologies. The other guns do outrange them |

Open after part 2: where heroes, Doomseekers and one Lord stand in ten battles in which the infantry hides, holds back or goes to the guns. Settled in part 3.

On the page: the Lord of Late Hold Bulwark stands behind the guns against Clan Eshin, because the step says so (`STEP_PLACES` in the lord file).

## Seventh answer, 2026-12-28: places, part 1 of 2

20 front lines and 31 places. `tools/check_brief.py`: no fault in names, counts, shapes and places. The map draws his gaps and distances.

Read by hand and right: armour, speed, bonus vs large and reach of Slayers, Giant Slayers, Doomseekers, Dragon Slayer, Daemon Slayer, Slayer Pirates, Miners (Blasting Charges), Quarrellers, Hammerers and the Lord. The radius of every aura he names. The Lord of this build does wear Gatekeeper's Helm. The Doomseekers of his late answers do turn back against Skaven, Dark Elves and Wood Elves.

**Went back to Gemini, settled in part 2: the aura does not cover what the reason says.** Slayers and Giant Slayers are 60 m wide in their first formation, four of them with gaps of 10 m make a line of 270 m. A circle of 55 m is 110 m wide. Measured on the map, a unit counts when half of it is inside. The tables do not say how much of a unit has to be inside.

| Army | Who, ability | The answer says | On the map |
|---|---|---|---|
| Mid Slayer Airship, Late Slayer Airship | Garagrim Ironfist, The War-Mourner, 55 m | All four Giant Slayers inside | 2 of 4. The outer two start 64 m and 88 m from him |
| Runic Steel and Grapeshot | The same | Ironbreakers and Giant Slayers inside | 2 of 4 Ironbreakers, none of the 2 Giant Slayers. He stands on one tip |
| Mid Runic Daemon Guard | The same | Longbeards and both Slayers inside | 2 of 4 Longbeards, none of the 2 Slayers |
| Mid Slayer Hunt | Daemon Slayer, Glorious Death, 55 m | Over all 6 Slayers | 4 of 6. The outer two of the first line start 76 m away |
| Late Slayer Throng | The same | Over all 5 Giant Slayers and nearby Doomseekers | 3 of 5, the outer two by a fifth. None of the 4 Doomseekers, 89 m and more |
| Late Hold Bulwark | Lord, Aura of Endurance, 35 m | Within 35 m of both Thanes, covers the entire holding core | No Thane, 59 m. 2 of 6 Ironbreakers, both Hammerers |
| Mid Runic Gunline | Runelord, 35 m | Within 35 m of both Thanes | 40 m, a near miss. 2 of 6 Longbeards |
| Mid Hold Phalanx | Lord, Aura of Endurance, 35 m | Across the line | Both Thanes, 2 of 6 Longbeards |

Also: Glorious Death is no lasting aura. It is pressed, lasts 40 s and comes back after 120 s. In Mid Runic Gunline the reason counts on Stand Your Ground!, which this Runelord takes at rank 29.

Settled in part 2, see above. `covered()` in `tools/build_page.py` measures every such reason for the army and for each enemy, from `REACH_CLAIMS` in `tools/page/malakai.py`, and the page says so when he is not right. The build stops when his words change, so no old note can stay.

## Sixth answer, 2026-12-28: late enemies and friends who become enemies

Four parts, saved as `strategy/malakai_late.md` (left out: only the last line of each part, which announces the next one). 11 late enemies, 85 answers for the nine late armies, 188 new places, 8 friends who can become enemies.

`tools/check_brief.py`: no fault. Every name exists, every swap keeps 20 units, every verdict fits its swap and its places, and every late army answers all five races the user asked for.

**Two old rows are gone.** Gemini wrote new swaps against Skaven for the Spirit of Grungni Flagship and the Late Slayer Airship. They replace the rows in `malakai_additions.md` and `malakai_builds.md`.

Part 1, checked against the data, and right: every unit name, range, armour, resistance and health, the tier of each unit (all 3 to 5, or a unit of the faction), the units of the five armies he recommends, eight traits, seven landmarks, the values for treaties, gifts and treachery, climates, and the missions of Malakai's Adventures.

Parts 2 to 4, read by hand against the enemy files, and right: Kislev (Little Grom 420 m, War Bear Riders, Elemental Bear, By Our Blood), Eagle Claw Bolt Throwers 380 m, 40% fire resistance of Irondrakes, 55% physical resistance of the Ancestor Heroes, the anti-large and anti-infantry bonuses of Giant Slayers, Dragon Slayers and Doomseekers, the ammunition of the Ironbeard, magical attacks of Hammerers and Doomseekers, and which units the airship can recruit.

Facts that go beside his text on the page. None of them changes a verdict:

| Place | Gemini says | Data says |
|---|---|---|
| Reikland | Greed for the Stolen Flame of Ulric in Middenheim | On turn 1 Middenheim belongs to Middenland (Boris Todbringer), not to Reikland |
| Knights of Caledor | Darkhold as a prize of the war with Imrik | On turn 1 Darkhold belongs to Dark Land Orcs. Imrik holds The Fortress of Vorag. He starts at war with Clan Helhein, a Dwarf faction |
| Gyrobombers against Clan Eshin, Dark Elves and Wood Elves | They spot units with Stalk | The tables give them the same spotting values as every other Dwarf unit. Their speed is the advantage: they can fly close |
| The Great Orthodoxy | -60 relations with friends if you destroy his faction | The table has the value, not who sees it |
| Ursun Revivalists, The Ice Court | A sold settlement gives +40 relations | The table has +40 for a gift of a settlement. Whether a sale counts too needs a look in the game |
| Kislev | It has no flying units at all | Daughters of the Forest can recruit Cave Bats, which fly. All other Kislev factions have none |
| High Elves | 25% to 40% fire resistance on Phoenixes | Arcane Phoenix and Flamespyre Phoenix 40%, Frostheart Phoenix none |

Not in the data, so not checked: where a unit should stand, what the AI recruits late, and when it breaks a treaty. The guide gives places in words, such as "both flanks" or "behind the Cannons". The page turns them into metres.

## Fifth answer, 2026-12-27: nine builds

Seven parts, saved as `strategy/malakai_builds.md` (left out: only the last line of each part, which announces the next one). They close the gap the user found: one skill list and one set of gear for every army, no build for the generic Lord and the Daemon Slayer.

Checked against the data, and right:

- 23 level paths with 49 points each: ranks, needs, locks, and every number in the reasons.
- 123 gear rows: names, prices, effects, who may wear the item. 29 traits: names, beaten lords, effects.
- 24 stages, 17 new armies, 51 new swaps: unit names, counts, first buildings, ranges, health, armour. All enemy units in the swaps: resistances, regeneration, ranges, speed.

Sent to Gemini in `malakai_9_corrections.txt` (not in the repo), answered on the same day, saved as Answer 8. **All seven points are settled:**

| Point | Before | Gemini's correction | Checked |
|---|---|---|---|
| Mid Shieldwall Hold | 21 units | 1 Gyrocopters out | 20 units, its three swaps fit |
| Runes | Rune of Luck 4 or 5 times in one army. Each Rune can be forged once: 3 copies, Master Runes 1. This was missing in our data until 2026-12-27, so it was our gap | 49 new Rune rows for all characters, and a table with 17 rows that says who gets the copies first | No army needs more than there are, nobody has more than 3 Runes (Ulrika Magdova 1), copies as in the data |
| Ring of Grimnir | Daemon Slayer and Garagrim Ironfist, 1 copy | Garagrim Ironfist wears Dragon Slayer's Fang | Name, price and effect right, the forge makes any number |
| Cannons (Malakai's Adventures) | Malakai's early army and Early Runic Frontier need 4, there are 3 | Early Runic Frontier has 1 and a third Thunderers | 2 + 1 = 3. The page names the limit at each of the four early armies |
| Ironbreaker Anvil | "Unbreakable heavy infantry frontline" | "Heavy-armour infantry frontline" | Right |
| Trollhammer Torpedoes, two reasons | "regenerating Trolls and Mammoths" | Trolls regenerate, War Mammoths do not | Right |
| Early Northern Crusher | Turns 1 to 25 in the brief, 1 to 20 in the table | Turns 1 to 20 | Changed in section 4 of the brief |

Two small things follow from the corrections. The page puts the fact beside the text, nothing goes back to Gemini:

- Early Runic Frontier against Warriors of Chaos: "doubles direct-fire AP gunline volume" was right with 2 Thunderers. Now the swap takes them from 3 to 5.
- Runesmith in Hold Warden Throng: his Rune of Iron is only free if he takes the place of a Thane, because the Lord and two Thanes wear all 3 copies.

Rune slots, which Gemini marked as missing: 3 for every lord and hero, Ulrika Magdova 1 (`mechanics_dwarfs.md`). His lists fit.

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
