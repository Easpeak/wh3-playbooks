# Dwarfs: units

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
All numbers are base values on Ultra unit size, before skills, technologies, difficulty and rank. Damage is normal + armour piercing.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values for this unit, `[T]` = not on the site, `[CHECK]` = the site has another value. Health and strength per 10 seconds are worked out from those values with the formulas of the site.

## Recruitable units

| Unit | Type | Cost | Upkeep | First building that gives it |
|---|---|---|---|---|
| Miners | melee infantry | 325 | 81 | any settlement building |
| Dwarf Warriors | melee infantry | 450 | 113 | Sparring Chamber (settlement tier 1); Bunks (airship, needs Basic Airship Frame) |
| Miners (Blasting Charges) | melee infantry | 450 | 112 | Sparring Chamber (settlement tier 1); Basic Airship Frame (airship) |
| Dwarf Warriors (Great Weapons) | melee infantry | 500 | 125 | Sparring Chamber (settlement tier 1); Bunks (airship, needs Basic Airship Frame) |
| Longbeards | melee infantry | 700 | 175 | Runestones of the Upland Plateau (settlement tier 2) in Karak Zorn; Mustering Hall (settlement tier 3); Barracks (airship, needs Rune Inscribed Frame) |
| Longbeards (Great Weapons) | melee infantry | 750 | 188 | Runestones of the Upland Plateau (settlement tier 2) in Karak Zorn; Mustering Hall (settlement tier 3); Barracks (airship, needs Rune Inscribed Frame) |
| Slayers | melee infantry | 900 | 225 | Slayer Shrine (settlement tier 3); Slayer Shrine of Karak Kadrin (settlement tier 2) in Karak Kadrin; Hardened Hull (airship) |
| Giant Slayers | melee infantry | 1200 | 300 | Monument of Grimnir (settlement tier 4); Grimnir's Monument of Karak Kadrin (settlement tier 4) in Karak Kadrin; Rune Inscribed Frame (airship) |
| Hammerers | melee infantry | 1200 | 300 | Gromril Forge (settlement tier 3) |
| Ironbreakers | melee infantry | 1250 | 313 | Runeforge (settlement tier 4) |
| Doomseekers | melee infantry | 1350 | 338 | Monument of Grimnir (settlement tier 4); Grimnir's Monument of Karak Kadrin (settlement tier 4) in Karak Kadrin; Rune Inscribed Frame (airship) |
| Rangers | missile infantry | 525 | 131 | Bugman's Brewery (settlement tier 3) in Karag Dromar; Ranger Outpost (settlement tier 1), only Clan Angrund; Ranger Outpost (settlement tier 2) |
| Quarrellers | missile infantry | 550 | 138 | Clan Barracks (settlement tier 2); Billets (airship, needs Hardened Hull) |
| Quarrellers (Great Weapons) | missile infantry | 575 | 144 | Clan Barracks (settlement tier 2); Billets (airship, needs Hardened Hull) |
| Rangers (Great Weapons) | missile infantry | 600 | 150 | Bugman's Brewery (settlement tier 3) in Karag Dromar; Ranger Outpost (settlement tier 1), only Clan Angrund; Ranger Outpost (settlement tier 2) |
| Irondrakes | missile infantry | 700 | 175 | Arms Forge (settlement tier 2); Arms Store (airship, needs Hardened Hull) |
| Thunderers | missile infantry | 700 | 175 | Arms Forge (settlement tier 2); Arms Store (airship, needs Hardened Hull) |
| Slayer Pirates | missile infantry | 750 | 188 | Slayer Shrine (settlement tier 3); Slayer Shrine of Karak Kadrin (settlement tier 2) in Karak Kadrin; Hardened Hull (airship) |
| Bugman's Rangers | missile infantry | 800 | 200 | Bugman's Brewery (settlement tier 3) in Karag Dromar; Ranger Barracks (settlement tier 3), only Clan Angrund; Ranger Barracks (settlement tier 3) |
| Thunderers (Grudge-Rakers) | missile infantry | 850 | 212 | Arms Foundry (settlement tier 3); Arms Locker (airship, needs Rune Inscribed Frame) |
| Irondrakes (Trollhammer Torpedoes) | missile infantry | 900 | 225 | Arms Foundry (settlement tier 3); Arms Locker (airship, needs Rune Inscribed Frame) |
| Bolt Throwers | warmachine | 700 | 175 | Siege Workshop (settlement tier 2); Compact Forge (airship, needs Hardened Hull) |
| Grudge Throwers | warmachine | 700 | 175 | Siege Workshop (settlement tier 2); Compact Forge (airship, needs Hardened Hull) |
| Cannons | warmachine | 800 | 200 | Gunsmith's Forge (settlement tier 3); Streamlined Smelters (airship, needs Rune Inscribed Frame) |
| Gyrocopters | warmachine | 800 | 200 | Tinker's Den (settlement tier 2); Engineering Workbench (airship, needs Rune Inscribed Frame) |
| Gyrocopters (Brimstone Guns) | warmachine | 850 | 212 | Engineer's Workshop (settlement tier 3); Engineering Workbench (airship, needs Rune Inscribed Frame) |
| Goblin Hewers | warmachine | 950 | 237 | Gunsmith's Forge (settlement tier 3); Grimnir's Monument of Karak Kadrin (settlement tier 4) in Karak Kadrin; Streamlined Smelters (airship, needs Rune Inscribed Frame) |
| Organ Guns | warmachine | 1000 | 250 | Foundry (settlement tier 4); Automated Foundry (airship, needs Reinforced Airship Frame) |
| Flame Cannons | warmachine | 1100 | 275 | Foundry (settlement tier 4); Automated Foundry (airship, needs Reinforced Airship Frame) |
| Gyrobombers | warmachine | 1150 | 288 | Engineers' Guild Hall (settlement tier 4); Engineer's Compartment (airship, needs Reinforced Airship Frame) |
| Thunderbarge | warmachine | 3200 | 800 | Guild Masters' Council (settlement tier 5); Assembly Line (airship, needs Rune-Etched Hull) |

Block = chance to block a missile with the shield. Strength per 10 s = all shots of one model, with explosion, as on the unit card. Bonus vs = melee attacks only, a bonus of a shot stands in its notes. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.

### Numbers

| Unit | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Miners | 100 | 7600 | 80 | 0% | 68 | 28 | 20 | 18 | 12 | 5 + 17 | - | 35% spell |
| Dwarf Warriors | 100 | 7800 | 85 | 55% | 70 | 28 | 22 | 40 | 12 | 21 + 7 | - | 35% spell |
| Miners (Blasting Charges) | 100 | 7600 | 80 | 0% | 68 | 28 | 20 | 18 | 12 | 5 + 17 | - | 35% spell |
| Dwarf Warriors (Great Weapons) | 100 | 7800 | 85 | 0% | 70 | 28 | 24 | 30 | 18 | 8 + 24 | - | 35% spell |
| Longbeards | 100 | 8600 | 100 | 55% | 80 | 26 | 30 | 48 | 10 | 25 + 7 | - | 35% spell |
| Longbeards (Great Weapons) | 100 | 8600 | 100 | 0% | 80 | 26 | 30 | 38 | 18 | 10 + 26 | - | 35% spell |
| Slayers | 80 | 8640 | 0 | 30% | 100 | 40 | 38 | 32 | 26 | 32 + 16 | +24 large | 35% spell |
| Giant Slayers | 80 | 10400 | 0 | 0% | 100 | 40 | 48 | 34 | 30 | 16 + 36 | +30 large | 35% spell |
| Hammerers | 100 | 10000 | 100 | 0% | 80 | 28 | 46 | 38 | 24 | 14 + 41 magical | - | 35% spell |
| Ironbreakers | 100 | 9600 | 125 | 55% | 85 | 26 | 34 | 66 | 8 | 22 + 10 | - | 35% spell |
| Doomseekers | 32 | 8960 | 0 | 0% | 100 | 40 | 54 | 48 | 40 | 17 + 38 magical | +15 infantry | 35% spell |
| Rangers | 80 | 5440 | 40 | 35% | 60 | 33 | 18 | 26 | 4 | 21 + 7 | - | 35% spell |
| Quarrellers | 80 | 5600 | 80 | 35% | 64 | 28 | 18 | 28 | 4 | 21 + 7 | - | 35% spell |
| Quarrellers (Great Weapons) | 80 | 5600 | 80 | 0% | 64 | 28 | 24 | 22 | 16 | 8 + 24 | - | 35% spell |
| Rangers (Great Weapons) | 80 | 5440 | 40 | 0% | 60 | 33 | 22 | 20 | 16 | 8 + 24 | - | 35% spell |
| Irondrakes | 28 | 3584 | 125 | 0% | 85 | 26 | 20 | 27 | 6 | 17 + 3 | - | 35% spell, 40% fire |
| Thunderers | 80 | 5680 | 80 | 35% | 64 | 28 | 20 | 28 | 4 | 21 + 7 | - | 35% spell |
| Slayer Pirates | 80 | 8640 | 0 | 0% | 100 | 40 | 38 | 32 | 26 | 23 + 9 | - | 35% spell |
| Bugman's Rangers | 80 | 6400 | 40 | 35% | 75 | 33 | 24 | 38 | 10 | 23 + 9 | - | 35% spell |
| Thunderers (Grudge-Rakers) | 80 | 5680 | 80 | 35% | 64 | 28 | 20 | 28 | 4 | 21 + 7 | - | 35% spell |
| Irondrakes (Trollhammer Torpedoes) | 28 | 3584 | 125 | 0% | 85 | 26 | 20 | 27 | 6 | 17 + 3 | - | 35% spell, 40% fire |

| Unit | Shot | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|---|
| Miners (Blasting Charges) | standard | 55 | 1 + 0 | 18 + 4, radius 3 m | 26 | 9 | 1 | flaming, cannot aim at flying units, minimum range 7 m |
| Ironbreakers | standard | 60 | 1 + 0 | 27 + 11, radius 3 m | 43 | 9 | 2 | cannot aim at flying units, minimum range 7 m |
| Rangers | standard | 160 | 18 + 6 | - | 18 | 13 | 18 | - |
| Quarrellers | standard | 160 | 18 + 6 | - | 18 | 13 | 22 | - |
| Quarrellers (Great Weapons) | standard | 160 | 18 + 6 | - | 18 | 13 | 22 | - |
| Rangers (Great Weapons) | standard | 80 | 6 + 26 | - | 40 | 8 | 12 | - |
| Irondrakes | standard | 80 | 8 + 4 | 15 + 6, radius 3 m | 147 | 9 | 100 | flaming, 4 projectiles per volley |
| Thunderers | standard | 145 | 5 + 17 | - | 17 | 13 | 22 | - |
| Slayer Pirates | standard | 90 | 10 + 12 | - | 44 | 5 | 8 | - |
| Bugman's Rangers | standard | 160 | 18 + 6 | - | 18 | 13 | 20 | - |
| Thunderers (Grudge-Rakers) | standard | 90 | 2 + 6 | - | 60 | 8 | 44 | 6 projectiles per volley |
| Irondrakes (Trollhammer Torpedoes) | standard | 170 | 20 + 75 | 4 + 10, radius 1 m | 54 | 20 | 18 | +20 vs large, flaming |

### Attributes and abilities

| Unit | Attributes | Abilities |
|---|---|---|
| Miners | Hide (forest), Vanguard Deployment | - |
| Dwarf Warriors | Charge Defence vs. Large, Hide (forest) | - |
| Miners (Blasting Charges) | Hide (forest), Vanguard Deployment | - |
| Dwarf Warriors (Great Weapons) | Hide (forest) | - |
| Longbeards | Charge Defence vs. Large, Encourage, Hide (forest), Immune to Psychology | - |
| Longbeards (Great Weapons) | Charge Defence vs. Large, Encourage, Hide (forest), Immune to Psychology | - |
| Slayers | Hide (forest), Slayer, Unbreakable | Deathblow |
| Giant Slayers | Hide (forest), Slayer, Unbreakable | Deathblow |
| Hammerers | Hide (forest) | - |
| Ironbreakers | Expert Charge Defence, Hide (forest) | - |
| Doomseekers | Hide (forest), Slayer, Unbreakable, Vanguard Deployment | Deathblow, Wards of Grimnir, Whirlwind of Death |
| Rangers | Hide (forest), Stalk, Vanguard Deployment | - |
| Quarrellers | Hide (forest) | - |
| Quarrellers (Great Weapons) | Hide (forest) | - |
| Rangers (Great Weapons) | Hide (forest), Stalk, Vanguard Deployment | - |
| Irondrakes | Hide (forest) | - |
| Thunderers | Hide (forest) | - |
| Slayer Pirates | Fire Whilst Moving, Hide (forest), Slayer, Unbreakable, Vanguard Deployment | Deathblow |
| Bugman's Rangers | Charge Defence vs. Large, Hide (forest), Immune to Psychology, Stalk, Vanguard Deployment | Liquid Fortification |
| Thunderers (Grudge-Rakers) | Hide (forest) | - |
| Irondrakes (Trollhammer Torpedoes) | Hide (forest) | - |

### Numbers

| Unit | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bolt Throwers | 56 | 6928 | 40 | 0% | 64 | 28 | 16 | 20 | 2 | 21 + 7 | - | 35% spell |
| Grudge Throwers | 32 | 4576 | 40 | 0% | 64 | 28 | 16 | 20 | 2 | 21 + 7 | - | 35% spell |
| Cannons | 32 | 4476 | 40 | 0% | 64 | 28 | 16 | 20 | 2 | 21 + 7 | - | 35% spell |
| Gyrocopters | 12 | 4248 | 100 | 0% | 64 | 100 flying | 30 | 6 | 25 | 38 + 12 | - | 35% spell |
| Gyrocopters (Brimstone Guns) | 12 | 4248 | 100 | 0% | 64 | 100 flying | 30 | 6 | 25 | 38 + 12 | - | 35% spell |
| Goblin Hewers | 40 | 6420 | 0 | 30% | 100 | 40 | 38 | 32 | 26 | 32 + 16 | +24 large | 35% spell |
| Organ Guns | 32 | 4476 | 40 | 0% | 64 | 28 | 16 | 20 | 2 | 21 + 7 | - | 35% spell |
| Flame Cannons | 32 | 4476 | 40 | 0% | 64 | 28 | 16 | 20 | 2 | 21 + 7 | - | 35% spell |
| Gyrobombers | 4 | 4248 | 100 | 0% | 64 | 90 flying | 40 | 4 | 30 | 68 + 20 | - | 35% spell |
| Thunderbarge | 29 | 11560 | 80 | 0% | 100 | 30 flying | 20 | 4 | 15 | 150 + 350 | - | 15% missile, 35% spell |

| Unit | Shot | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|---|
| Bolt Throwers | standard | 340 | 20 + 90 | - | 61 | 18 | 22 | +50 vs large, minimum range 8 m |
| Bolt Throwers | with Rune of Burning | 340 | 20 + 90 | 4 + 10, radius 3 m | 69 | 18 | 22 | +50 vs large, flaming, minimum range 8 m |
| Grudge Throwers | standard | 440 | 30 + 140 | 50 + 70, radius 4 m | 145 | 20 | 22 | minimum range 40 m |
| Grudge Throwers | with Flakkson's Rune of Seeking | 440 | 30 + 140 | 50 + 70, radius 4 m | 145 | 20 | 22 | +30 vs large, minimum range 40 m |
| Cannons | Cannonball | 440 | 84 + 336 | - | 191 | 22 | 22 | minimum range 10 m |
| Cannons | with Explosive | 440 | 84 + 336 | 90 + 30, radius 5 m | 245 | 22 | 22 | minimum range 10 m |
| Cannons | with Grapeshot | 440 | 84 + 336 | - | 191 | 22 | 22 | minimum range 10 m |
| Cannons | with Grapeshot | 200 | 18 + 80 | - | 223 | 22 | 22 | 5 projectiles per volley |
| Gyrocopters | standard | 100 | 8 + 18 | 2 + 4, radius 3 m | 40 | 8 | 25 | - |
| Gyrocopters (Brimstone Guns) | standard | 60 | 14 + 4 | 10 + 2, radius 3 m | 133 | 9 | 60 | flaming, 4 projectiles per volley |
| Goblin Hewers | standard | 80 | 6 + 26 | - | - | 0 | 152 | +10 vs large, 38 projectiles per volley |
| Organ Guns | standard | 300 | 22 + 68 | - | 300 | 12 | 96 | 4 projectiles per volley |
| Flame Cannons | Single-Shot Projectile | 280 | 45 + 25 | 12 + 5, radius 5 m | 522 | 10 | 150 | flaming, 6 projectiles per volley, minimum range 7 m |
| Gyrobombers | standard | 130 | 4 + 16 | 14 + 4, radius 3 m | 507 | 6 | 240 | 8 projectiles per volley |
| Thunderbarge | 2 x cannon | 100 | 64 + 286 | - | 318 | 11 | 40 | minimum range 10 m |
| Thunderbarge | 2 x cinderblast bomb | 100 | 1 + 0 | 60 + 15, radius 4 m | 190 | 4 | 40 | minimum range 5 m |
| Thunderbarge | 12 x grudge raker | 100 | 8 + 24 | - | 274 | 7 | 50 | 6 projectiles per volley, minimum range 5 m |
| Thunderbarge | with Flaming | 100 | 32 + 143 | 5 + 2, radius 5 m | 827 | 11 | 40 | flaming, 5 projectiles per volley, minimum range 10 m |

### Attributes and abilities

| Unit | Attributes | Abilities |
|---|---|---|
| Bolt Throwers | Cannot Run, Hide (forest), Siege Attacker | - |
| Grudge Throwers | Cannot Run, Siege Attacker | - |
| Cannons | Cannot Run, Siege Attacker | - |
| Gyrocopters | Can Fly | Gyrocopter Bomb |
| Gyrocopters (Brimstone Guns) | Can Fly | Gyrocopter Bomb |
| Goblin Hewers | Hide (forest), Siege Attacker, Slayer, Unbreakable | Deathblow |
| Organ Guns | Cannot Run, Siege Attacker | - |
| Flame Cannons | Cannot Run, Siege Attacker | - |
| Gyrobombers | Can Fly | Gyrobomber Bomb |
| Thunderbarge | Always Flying, Encourage, Fire Whilst Moving, Gunship, Immune to Psychology, Siege Attacker | Spear of Grungni, Thunderburner |
