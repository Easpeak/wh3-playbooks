# Dwarfs: room on the battlefield and firing arcs

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Units, and the lords and heroes who shoot (on foot).
Line = width x depth in metres of the first formation on Ultra unit size: models per rank times the spacing of the tables. In battle the player can drag a unit wider or deeper, the area stays about the same.
Guns stand side by side here. The tables give their spacing, but not the number of rows. The depth of a row of guns is the spacing too, because the crew stands around them.
Firing arc = degrees in front of the unit, the whole angle. 360 = to all sides. A unit without guard mode turns by itself.
Skirmish = the game table gives the unit a skirmish mode, in which it backs away from an enemy by itself. The tables start no unit in guard mode, and they say nothing about fire at will.
`[T]` for the whole file: only the game tables (unit_spacings, land_units, battle_entities), no second source.

| Unit | Models | Ranks | Line in m | Firing arc | Skirmish |
|---|---|---|---|---|---|
| Bolt Throwers | 8 guns | 1 | 80 x 10 | 60 | no |
| Bugman's Rangers | 80 models | 4 | 31 x 6.4 | 70 | yes |
| Cannons | 4 guns | 1 | 40 x 10 | 50 | no |
| Cannons (Malakai's Adventures) | 4 guns | 1 | 40 x 10 | 50 | no |
| Doomseekers | 32 models | 3 | 38.5 x 7.5 | - | no |
| Dragonback Slayers (Slayers) | 80 models | 4 | 60 x 9.2 | - | no |
| Dramar Hammerfist | 1 model | 1 | 1.2 x 1.2 | 60 | yes |
| Dwarf Warriors | 100 models | 5 | 29 x 7.5 | - | no |
| Dwarf Warriors (Great Weapons) | 100 models | 5 | 31 x 8 | - | no |
| Ekrund Miners (Miners, Blasting Charges) | 100 models | 6 | 26.4 x 9.6 | 70 | no |
| Flame Cannons | 4 guns | 1 | 40 x 10 | 60 | no |
| Flame Cannons (Grudge Settlers) | 4 guns | 1 | 40 x 10 | 60 | no |
| Flame Cannons (Malakai's Adventures) | 4 guns | 1 | 40 x 10 | 60 | no |
| Giant Slayers | 80 models | 4 | 60 x 9.2 | - | no |
| Gob-Lobbers (Grudge Throwers) | 4 guns | 1 | 40 x 10 | 50 | no |
| Goblin Hewers | 4 guns | 1 | 40 x 10 | 60 | no |
| Goblin Hewers (Malakai's Adventures) | 4 guns | 1 | 40 x 10 | 60 | no |
| Grudge Throwers | 4 guns | 1 | 40 x 10 | 50 | no |
| Grudge Throwers (Grudge Settlers) | 4 guns | 1 | 40 x 10 | 50 | no |
| Gyrobombers | 4 models | 1 | 28 x 7 | 60 | yes |
| Gyrobombers (Malakai's Adventures) | 4 models | 1 | 28 x 7 | 60 | yes |
| Gyrocopters | 12 models | 1 | 84 x 7 | 60 | yes |
| Gyrocopters (Brimstone Guns) | 12 models | 1 | 84 x 7 | 60 | yes |
| Gyrocopters (Brimstone Guns) (Malakai's Adventures) | 12 models | 1 | 84 x 7 | 60 | yes |
| Gyrocopters (Malakai's Adventures) | 12 models | 1 | 84 x 7 | 60 | yes |
| Gyrocopters (Trollhammers, Grudge Settlers) | 12 models | 1 | 84 x 7 | 60 | yes |
| Hammerers | 100 models | 5 | 32 x 8.5 | - | no |
| Hammerers (Grudge Settlers) | 100 models | 5 | 32 x 8.5 | - | no |
| Ironbreakers | 100 models | 5 | 30 x 8 | 60 | no |
| Irondrakes | 28 models | 2 | 26.6 x 3.6 | 70 | yes |
| Irondrakes (Grudge Settlers) | 28 models | 2 | 26.6 x 3.6 | 70 | yes |
| Irondrakes (Trollhammer Torpedoes) | 28 models | 2 | 26.6 x 3.6 | 70 | yes |
| Long Drong's Slayer Pirates | 80 models | 4 | 60 x 9.2 | 60 | no |
| Longbeards | 100 models | 5 | 29 x 7.5 | - | no |
| Longbeards (Great Weapons) | 100 models | 5 | 30 x 8 | - | no |
| Longbeards (Great Weapons, Grudge Settlers) | 100 models | 5 | 30 x 8 | - | no |
| Malakai Makaisson | 1 model | 1 | 1.2 x 1.2 | 60 | no |
| Master Engineer | 1 model | 1 | 1.2 x 1.2 | 60 | yes |
| Miners | 100 models | 5 | 31 x 8 | - | no |
| Miners (Blasting Charges) | 100 models | 5 | 31 x 8 | 70 | no |

| Unit | Models | Ranks | Line in m | Firing arc | Skirmish |
|---|---|---|---|---|---|
| Norgrimlings Ironbreakers (Ironbreakers) | 120 models | 6 | 30 x 9.6 | 60 | no |
| Organ Guns | 4 guns | 1 | 40 x 10 | 50 | no |
| Organ Guns (Malakai's Adventures) | 4 guns | 1 | 40 x 10 | 50 | no |
| Peak Gate Guard (Hammerers) | 100 models | 5 | 32 x 8.5 | - | no |
| Quarrellers | 80 models | 4 | 31 x 6.4 | 70 | yes |
| Quarrellers (Great Weapons) | 80 models | 4 | 31 x 6.4 | 70 | yes |
| Quarrellers (Great Weapons, Grudge Settlers) | 80 models | 4 | 31 x 6.4 | 70 | yes |
| Rangers | 80 models | 4 | 31 x 6.4 | 70 | yes |
| Rangers (Great Weapons) | 80 models | 4 | 31 x 6.4 | 70 | yes |
| Skyhammer Squadron (Gyrobombers) | 4 models | 1 | 28 x 7 | 60 | yes |
| Slayer Pirates | 80 models | 4 | 60 x 9.2 | 60 | no |
| Slayers | 80 models | 4 | 60 x 9.2 | - | no |
| Slayers (Grudge Settlers) | 80 models | 4 | 60 x 9.2 | - | no |
| The Brotherhood of Grimnir (Doomseekers) | 32 models | 3 | 38.5 x 7.5 | - | no |
| The Grimdelvers (Thunderers) | 80 models | 3 | 41.9 x 4.8 | 70 | yes |
| The Grumbling Guard (Longbeards, Great Weapons) | 100 models | 5 | 30 x 8 | - | no |
| The Skolder Guard (Irondrakes) | 28 models | 2 | 26.6 x 3.6 | 70 | yes |
| The Spirit of Grungni | 1 model | 1 | 32 x 32 | 360 | no |
| Thunderbarge | 1 model | 1 | 28 x 28 | 360 | no |
| Thunderbarge (Malakai's Adventures) | 1 model | 1 | 28 x 28 | 360 | no |
| Thunderers | 80 models | 3 | 41.9 x 4.8 | 70 | yes |
| Thunderers (Grudge-Rakers) | 80 models | 3 | 41.9 x 4.8 | 70 | yes |
| Ulrika Magdova | 1 model | 1 | 1.4 x 1.4 | 360 | yes |
| Ulthar's Raiders (Rangers, Great Weapons) | 80 models | 4 | 31 x 6.4 | 70 | yes |
| Warriors of Dragonfire Pass (Dwarf Warriors) | 100 models | 5 | 29 x 7.5 | - | no |
| Yoked Carnosaur | 1 model | 1 | 8 x 8 | - | no |
