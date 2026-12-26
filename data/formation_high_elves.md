# High Elves: room on the battlefield and firing arcs

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Units, and the lords and heroes who shoot (on foot).
Line = width x depth in metres of the first formation on Ultra unit size: models per rank times the spacing of the tables. In battle the player can drag a unit wider or deeper, the area stays about the same.
Guns stand side by side here. The tables give their spacing, but not the number of rows. The depth of a row of guns is the spacing too, because the crew stands around them.
Firing arc = degrees in front of the unit, the whole angle. 360 = to all sides. A unit without guard mode turns by itself.
Skirmish = the game table gives the unit a skirmish mode, in which it backs away from an enemy by itself. The tables start no unit in guard mode, and they say nothing about fire at will.
`[T]` for the whole file: only the game tables (unit_spacings, land_units, battle_entities), no second source.

| Unit | Models | Ranks | Line in m | Firing arc | Skirmish |
|---|---|---|---|---|---|
| Alith Anar | 1 model | 1 | 1.4 x 1.4 | 360 | yes |
| Alith Anar, Decoy | 1 model | 1 | 1.4 x 1.4 | 360 | yes |
| Arcane Phoenix | 1 model | 1 | 4 x 4 | - | no |
| Archers | 90 models | 4 | 34 x 6.4 | 60 | yes |
| Archers (Light Armour) | 90 models | 4 | 34 x 6.4 | 60 | yes |
| Athel Tamarha Faithbearers | 120 models | 7 | 31.5 x 12.6 | - | no |
| Blades of Hoeth (Swordmasters of Hoeth) | 100 models | 5 | 35 x 9 | - | no |
| Bruwor, Protector of Life | 1 model | 1 | 8.8 x 8.8 | - | no |
| Company of the Kalendirian (Ship's Company) | 120 models | 6 | 35 x 10.8 | - | no |
| Dragon Princes | 60 models | 4 | 45 x 16.4 | - | no |
| Dryads | 100 models | 5 | 54 x 13.5 | - | no |
| Eagle Claw Bolt Throwers | 4 guns | 1 | 40 x 10 | 50 | no |
| Ellyrian Reaver Archers | 60 models | 3 | 60 x 12.3 | 360 | yes |
| Ellyrian Reavers | 60 models | 3 | 60 x 12.3 | - | no |
| Everqueen's Court Guards (Sisters of Avelorn) | 80 models | 4 | 28 x 6.8 | 60 | yes |
| Flamespyre Phoenix | 1 model | 1 | 4 x 4 | - | no |
| Forest Dragon | 1 model | 1 | 8.8 x 8.8 | - | no |
| Frostheart Phoenix | 1 model | 1 | 4 x 4 | - | no |
| Gate Guard | 90 models | 4 | 34 x 6.4 | 60 | yes |
| Gordinar, Champion of the Flame | 1 model | 1 | 7.4 x 7.4 | - | no |
| Great Eagle | 1 model | 1 | 4 x 4 | - | no |
| Hand of the Shadow Crown | 1 model | 1 | 1.4 x 1.4 | 360 | no |
| Handmaiden of the Everqueen | 1 model | 1 | 1.4 x 1.4 | 360 | yes |
| Heralds of the Wind (Ellyrian Reavers, Bows) | 60 models | 3 | 60 x 12.3 | 360 | yes |
| Ithilmar Chariots | 4 guns | 1 | 40 x 10 | - | no |
| Keepers of the Flame (Phoenix Guard) | 100 models | 5 | 35 x 9 | - | no |
| Knights of Tor Gaval | 4 models | 1 | 52 x 9 | - | no |
| Lamoureux the Frozen Breath | 1 model | 1 | 8 x 8 | - | no |
| Lion Chariots of Chrace | 4 guns | 1 | 40 x 10 | - | no |
| Lothern Sea Guard | 90 models | 4 | 37.9 x 7 | 60 | yes |
| Lothern Sea Guard (Shields) | 90 models | 4 | 37.9 x 7 | 60 | yes |
| Lothern Skycutters | 12 models | 1 | 120 x 14 | 360 | yes |
| Lothern Skycutters (Bolt Throwers) | 8 models | 1 | 80 x 14 | 50 | yes |
| Merwyrm | 1 model | 1 | 18 x 18 | - | no |
| Militia | 90 models | 4 | 34 x 6.4 | - | yes |
| Moon Dragon | 1 model | 1 | 8 x 8 | - | no |
| Oceanids | 16 models | 3 | 30 x 12 | - | no |
| Omen of Asuryan (Arcane Phoenix) | 1 model | 1 | 4 x 4 | - | no |
| Phoenix Guard | 100 models | 5 | 35 x 9 | - | no |
| Princess | 1 model | 1 | 4.8 x 4.8 | 120 | yes |

| Unit | Models | Ranks | Line in m | Firing arc | Skirmish |
|---|---|---|---|---|---|
| Rahagra's Pride (War Lions of Chrace) | 24 models | 3 | 28.8 x 15.6 | - | no |
| Rangers | 120 models | 8 | 42 x 20.8 | - | no |
| Rhuagh | 1 model | 1 | 12 x 12 | - | no |
| Sea Elemental | 1 model | 1 | 7.6 x 7.6 | - | no |
| Sentinels of Astaril | 80 models | 6 | 24.5 x 10.8 | 60 | yes |
| Shackolot the Calamity | 1 model | 1 | 8 x 8 | - | no |
| Shadow Warriors | 80 models | 4 | 56 x 10.4 | 360 | yes |
| Shadow-walkers | 60 models | 4 | 42 x 10.4 | 360 | yes |
| Ship's Company | 120 models | 6 | 29.6 x 9.6 | - | no |
| Silak One-eye (Merwyrm) | 1 model | 1 | 18 x 18 | - | no |
| Silver Helms | 60 models | 4 | 45 x 16.4 | - | no |
| Silver Helms (Shields) | 60 models | 4 | 45 x 16.4 | - | no |
| Silverin Guard | 120 models | 8 | 22.2 x 12.8 | - | no |
| Sisters of Avelorn | 80 models | 4 | 29.6 x 6.4 | 60 | yes |
| Sons of Kalagan (Lothern Skycutter) | 8 models | 1 | 80 x 14 | - | no |
| Spearmen | 120 models | 6 | 29.6 x 9.6 | - | no |
| Spire Guard of Tor Yvresse | 80 models | 4 | 35 x 7.2 | 60 | yes |
| Star Dragon | 1 model | 1 | 9 x 9 | - | no |
| Sun Dragon | 1 model | 1 | 7.4 x 7.4 | - | no |
| Swordmasters of Hoeth | 100 models | 5 | 35 x 9 | - | no |
| Talons of Tor Caleda (Archers, Light Armour) | 90 models | 4 | 34 x 6.4 | 60 | yes |
| The Fireborn (Dragon Princes) | 60 models | 4 | 45 x 16.4 | - | no |
| The Grey (Shadow Warriors) | 80 models | 4 | 56 x 10.4 | 360 | yes |
| The Puremane Company (White Lions of Chrace) | 100 models | 5 | 40 x 10 | - | no |
| The Scions of Mathlann (Spearmen) | 120 models | 6 | 29.6 x 9.6 | - | no |
| The Skyhawks | 60 models | 4 | 26.2 x 7.2 | 360 | yes |
| The Storm Riders (Lothern Sea Guard) | 90 models | 4 | 37.9 x 7 | 60 | yes |
| Tiranoc Chariots | 4 guns | 1 | 40 x 10 | 360 | yes |
| Tree Kin | 16 models | 3 | 36 x 18 | - | no |
| Treeman | 1 model | 1 | 4.4 x 4.4 | - | no |
| Ulrika Magdova | 1 model | 1 | 1.4 x 1.4 | 360 | yes |
| War Lions of Chrace | 24 models | 3 | 28.8 x 15.6 | - | no |
| White Lions of Chrace | 100 models | 5 | 40 x 10 | - | no |
| Ymwrath the Eternal | 1 model | 1 | 9 x 9 | - | no |
