# Check of the Malakai brief

Gemini's brief `strategy/malakai.md`, saved unchanged on 2026-12-26, against patch 9.0.6. Facts only, no judgement of the strategy.

## Passed

`tools/check_brief.py` finds no fault in these parts:

- the main build and variants A, B and C: 49 points each, every rank, "Needs", lock and line
- the hero skill lists, the five armies (20 units each) and the starting army
- the 33 technologies and their order, all items with their prices, all unit list letters such as [U17]

Read by hand and correct: climates, settlement owners on turn 1, prices and mission counts of Malakai's Adventures, garrisons, Legendary Grudges, Age of Reckoning, confederation price, upkeep of the starting army, numbers of the abilities.

## Wrong, and it changes the build or its reasons

| Where in the brief | Brief says | Game files say | Source |
|---|---|---|---|
| Achievement "Flying Fortress Frame", building table (Basic Airship Frame) | Reinforced Airship Frame opens Assembly Line and Larger Propellers, and with them the Thunderbarge | These need Rune-Etched Hull, one frame later (10000 gold, 16 growth). Reinforced Airship Frame opens Automated Foundry, Air Distillery, Storage Hold, Engineer's Compartment and Signals Network. Our file showed only a number that counts from 0, so the mistake started with our data. The file now names the frame | `buildings_dwarfs_airship.md` |
| First tab, what never to do | Never build Guild Foundries or Ornate Guild Foundries in a wide empire, because of -5% income per settlement | That is half of the rule. The other half is +5% per turn number. Turn 40 with 10 settlements gives +150%. It is a loss only while the faction owns more settlements than the turn number. The Deeps section of the brief has the full rule, so the brief contradicts itself | `mechanics_dwarfs.md`, `buildings_dwarfs_deeps.md` |
| Army "Cold Steel and Grapeshot", counter "Khorne fire resistance cutting DPS" | Khorne Daemons resist fire, so non-flaming units do full damage | None of the 58 Khorne unit entries has fire resistance. Bloodletters, Bloodcrushers and Skullcannons have 20% Physical Resistance and Bloodthirsters 25%, which lowers all non-magical damage, flaming or not | `enemies_khorne.md` |
| Army "Sky Fleet Supreme" against Chaos Dwarfs | Flaming units are used, fire resistance is not mentioned | Chaos Dwarfs are the race that has it: Dreadquake Mortar, Iron Daemon and Chaos Dwarf Warriors 15%, Infernal Guard 25%, Bale Taurus, Great Taurus and K'daai 35%. Hobgoblins and labourers have none | `enemies_chaos_dwarfs.md` |

## Smaller points

| Where in the brief | Point |
|---|---|
| Field Engineers [U42] | Does not cover Thunderbarge (Malakai's Adventures), the version the brief recommends |
| Improved Gyrocopter Engines [U53] | Does not cover Gyrobombers (Malakai's Adventures) |
| Gyrobombers, "Clattergun" | This name is nowhere in the text of the game |
| Sealed Tombs | Takes 10 turns, and the Undead try to stop it. The brief does not say so |
| Enemy units: Bloodthirsters, Hell Pit Abominations, Hellcannons | Not in the data Gemini had. The `enemies_` files have them now. Trolls and Hell Pit Abominations do have Regeneration. Menace Below is an ability of an army, still not in `data/` |
| Thunderbarge | Our file gave it 328744 health, a mistake of our script. It has 11560. The brief names no health for it, but its value may have been judged by that number |
| Sjoktraken, Dwarf Wharf | Correct. The tables do not say which settlements have a port, the user confirmed the port slot in the game on 2026-12-26 |
