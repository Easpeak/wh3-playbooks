# Dwarfs: special units

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
All numbers are base values on Ultra unit size, before skills, technologies, difficulty and rank. Damage is normal + armour piercing.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values for this unit, `[T]` = not on the site, `[CHECK]` = the site has another value. Health and strength per 10 seconds are worked out from those values with the formulas of the site.

## Regiments of Renown

Rank = the character rank the tables ask for before the regiment can be hired.

| Unit | Cost | Upkeep | Rank |
|---|---|---|---|
| Ekrund Miners (Miners, Blasting Charges) | 600 | 150 | 10 |
| Warriors of Dragonfire Pass (Dwarf Warriors) | 700 | 175 | 13 |
| The Grumbling Guard (Longbeards, Great Weapons) | 1000 | 250 | 20 |
| Dragonback Slayers (Slayers) | 1150 | 300 | 16 |
| Peak Gate Guard (Hammerers) | 1550 | 388 | 23 |
| The Brotherhood of Grimnir (Doomseekers) | 1600 | 400 | 20 |
| Norgrimlings Ironbreakers (Ironbreakers) | 1650 | 413 | 26 |
| Ulthar's Raiders (Rangers, Great Weapons) | 750 | 188 | 23 |
| Long Drong's Slayer Pirates | 900 | 225 | 13 |
| The Grimdelvers (Thunderers) | 950 | 237 | 15 |
| The Skolder Guard (Irondrakes) | 1050 | 263 | 26 |
| Gob-Lobbers (Grudge Throwers) | 900 | 225 | 16 |
| Skyhammer Squadron (Gyrobombers) | 1400 | 350 | 30 |
| The Spirit of Grungni | 3600 | 0 | no rank in the tables |

### Numbers

| Unit | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ekrund Miners (Miners, Blasting Charges) | 100 | 7600 | 80 | 0% | 78 | 28 | 29 | 24 | 12 | 5 + 17 | - | 35% spell |
| Warriors of Dragonfire Pass (Dwarf Warriors) | 100 | 7800 | 85 | 55% | 80 | 28 | 29 | 50 | 12 | 22 + 6 flaming | +6 infantry | 35% spell |
| The Grumbling Guard (Longbeards, Great Weapons) | 100 | 8600 | 100 | 0% | 90 | 26 | 38 | 48 | 18 | 10 + 26 | - | 35% spell |
| Dragonback Slayers (Slayers) | 80 | 8640 | 0 | 30% | 100 | 40 | 48 | 41 | 26 | 32 + 16 | +24 large | 20% physical, 35% spell |
| Peak Gate Guard (Hammerers) | 100 | 10000 | 100 | 0% | 90 | 28 | 57 | 48 | 24 | 14 + 41 magical | - | 35% spell |
| The Brotherhood of Grimnir (Doomseekers) | 32 | 8960 | 0 | 0% | 100 | 40 | 66 | 59 | 40 | 17 + 38 magical | +15 infantry | 35% spell |
| Norgrimlings Ironbreakers (Ironbreakers) | 120 | 11520 | 125 | 55% | 95 | 26 | 43 | 79 | 8 | 22 + 10 | - | 35% spell |
| Ulthar's Raiders (Rangers, Great Weapons) | 80 | 5440 | 40 | 0% | 70 | 33 | 29 | 27 | 16 | 8 + 24 | - | 35% spell |
| Long Drong's Slayer Pirates | 80 | 8640 | 0 | 0% | 100 | 40 | 48 | 41 | 26 | 23 + 9 | - | 35% spell |
| The Grimdelvers (Thunderers) | 80 | 5680 | 80 | 35% | 74 | 28 | 27 | 36 | 4 | 21 + 7 | - | 35% spell |
| The Skolder Guard (Irondrakes) | 28 | 3584 | 125 | 0% | 95 | 26 | 27 | 35 | 6 | 17 + 3 | - | 20% physical, 35% spell, 40% fire |
| Gob-Lobbers (Grudge Throwers) | 32 | 4576 | 40 | 0% | 74 | 28 | 22 | 27 | 2 | 21 + 7 | - | 35% spell |
| Skyhammer Squadron (Gyrobombers) | 4 | 4248 | 100 | 0% | 76 | 90 flying | 50 | 6 | 30 | 68 + 20 | - | 35% spell |
| The Spirit of Grungni | 29 | 12580 | 80 | 0% | 100 | 30 flying | 20 | 4 | 15 | 150 + 350 | - | 15% missile, 35% spell |

| Unit | Shot | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|---|
| Ekrund Miners (Miners, Blasting Charges) | standard | 55 | 1 + 0 | 18 + 4, radius 3 m | 31 | 7.4 | 3 | flaming, cannot aim at flying units, minimum range 7 m |
| Norgrimlings Ironbreakers (Ironbreakers) | standard | 60 | 1 + 0 | 27 + 11, radius 3 m | 53 | 7.4 | 2 | cannot aim at flying units, minimum range 7 m |
| Ulthar's Raiders (Rangers, Great Weapons) | standard | 80 | 6 + 26 | - | 49 | 6.6 | 12 | - |
| Long Drong's Slayer Pirates | standard | 90 | 10 + 12 | - | 54 | 4.1 | 8 | - |
| The Grimdelvers (Thunderers) | standard | 90 | 4 + 11 | - | 46 | 9.8 | 22 | 3 projectiles per volley |
| The Skolder Guard (Irondrakes) | standard | 100 | 5 + 10 | 12 + 28, radius 3 m | 84 | 6.6 | 25 | minimum range 5 m |
| Gob-Lobbers (Grudge Throwers) | standard | 440 | 30 + 140 | 50 + 70, radius 4 m | 177 | 16.4 | 22 | minimum range 40 m |
| Gob-Lobbers (Grudge Throwers) | with Flakkson's Rune of Seeking | 440 | 30 + 140 | 50 + 70, radius 4 m | 177 | 16.4 | 22 | +30 vs large, minimum range 40 m |
| Skyhammer Squadron (Gyrobombers) | standard | 130 | 4 + 16 | 14 + 4, radius 3 m | 618 | 4.9 | 240 | 8 projectiles per volley |
| The Spirit of Grungni | 2 x cannon | 100 | 64 + 286 | - | 318 | 11 | 40 | minimum range 10 m |
| The Spirit of Grungni | 2 x cinderblast bomb | 100 | 1 + 0 | 60 + 15, radius 4 m | 190 | 4 | 40 | minimum range 5 m |
| The Spirit of Grungni | 12 x grudge raker | 100 | 8 + 24 | - | 480 | 4 | 50 | 6 projectiles per volley, minimum range 5 m |
| The Spirit of Grungni | with Flaming | 100 | 32 + 143 | 5 + 2, radius 5 m | 827 | 11 | 40 | flaming, 5 projectiles per volley, minimum range 10 m |

### Attributes and abilities

| Unit | Attributes | Abilities |
|---|---|---|
| Ekrund Miners (Miners, Blasting Charges) | Hide (forest), Vanguard Deployment | Frenzy |
| Warriors of Dragonfire Pass (Dwarf Warriors) | Charge Defence vs. Large, Hide (forest) | - |
| The Grumbling Guard (Longbeards, Great Weapons) | Charge Defence vs. Large, Encourage, Hide (forest), Immune to Psychology | The Old Grumblers |
| Dragonback Slayers (Slayers) | Charge Defence vs. Large, Hide (forest), Slayer, Unbreakable | Deathblow, Power of the Dragonback |
| Peak Gate Guard (Hammerers) | Hide (forest), Immune to Psychology | - |
| The Brotherhood of Grimnir (Doomseekers) | Hide (forest), Slayer, Unbreakable, Vanguard Deployment | Deathblow, Endless Whirlwind of Death, Wards of Grimnir |
| Norgrimlings Ironbreakers (Ironbreakers) | Expert Charge Defence, Hide (forest), Immune to Psychology, Vanguard Deployment | - |
| Ulthar's Raiders (Rangers, Great Weapons) | Hide (forest), Stalk, Vanguard Deployment | Marked by Ulthar |
| Long Drong's Slayer Pirates | Fire Whilst Moving, Hide (forest), Slayer, Unbreakable, Vanguard Deployment | Deathblow, Dwarf Rum |
| The Grimdelvers (Thunderers) | Stalk, Strider, Vanguard Deployment | Frenzy |
| The Skolder Guard (Irondrakes) | Hide (forest) | - |
| Gob-Lobbers (Grudge Throwers) | Cannot Run, Siege Attacker | - |
| Skyhammer Squadron (Gyrobombers) | Can Fly, Fire Whilst Moving | Skyhammer Bomb |
| The Spirit of Grungni | Always Flying, Encourage, Fire Whilst Moving, Gunship, Immune to Psychology, Siege Attacker | Disengage!, Spear of Grungni, Thunderburner |

## Grudge Settlers units (reward of the Age of Reckoning)

| Unit | Cost | Upkeep |
|---|---|---|
| Longbeards (Great Weapons, Grudge Settlers) | 750 | 188 |
| Slayers (Grudge Settlers) | 900 | 225 |
| Hammerers (Grudge Settlers) | 1200 | 300 |
| Quarrellers (Great Weapons, Grudge Settlers) | 600 | 150 |
| Irondrakes (Grudge Settlers) | 700 | 175 |
| Grudge Throwers (Grudge Settlers) | 700 | 175 |
| Gyrocopters (Trollhammers, Grudge Settlers) | 1000 | 250 |
| Flame Cannons (Grudge Settlers) | 1200 | 300 |

### Numbers

| Unit | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Longbeards (Great Weapons, Grudge Settlers) | 100 | 8600 | 100 | 0% | 80 | 26 | 30 | 38 | 18 | 10 + 26 | - | 35% spell |
| Slayers (Grudge Settlers) | 80 | 8640 | 0 | 30% | 100 | 40 | 38 | 32 | 26 | 32 + 16 | +24 large | 35% spell |
| Hammerers (Grudge Settlers) | 100 | 10000 | 100 | 0% | 80 | 28 | 46 | 38 | 24 | 14 + 41 magical | - | 35% spell |
| Quarrellers (Great Weapons, Grudge Settlers) | 80 | 5600 | 80 | 0% | 64 | 28 | 24 | 22 | 16 | 8 + 24 | +8 infantry | 35% spell |
| Irondrakes (Grudge Settlers) | 28 | 3584 | 125 | 0% | 85 | 26 | 20 | 27 | 6 | 17 + 3 | - | 35% spell, 40% fire |
| Grudge Throwers (Grudge Settlers) | 32 | 4576 | 40 | 0% | 64 | 28 | 16 | 20 | 2 | 21 + 7 | - | 35% spell |
| Gyrocopters (Trollhammers, Grudge Settlers) | 12 | 4248 | 100 | 0% | 64 | 100 flying | 30 | 6 | 25 | 38 + 12 | - | 35% spell |
| Flame Cannons (Grudge Settlers) | 32 | 6276 | 125 | 0% | 85 | 28 | 20 | 27 | 6 | 17 + 3 | - | 35% spell |

| Unit | Shot | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|---|
| Quarrellers (Great Weapons, Grudge Settlers) | standard | 160 | 18 + 6 | - | 18 | 13 | 22 | +8 vs infantry |
| Irondrakes (Grudge Settlers) | standard | 120 | 8 + 4 | 15 + 6, radius 3 m | 147 | 9 | 100 | flaming, 4 projectiles per volley |
| Grudge Throwers (Grudge Settlers) | standard | 440 | 40 + 180 | 60 + 100, radius 4 m | 190 | 20 | 22 | minimum range 40 m |
| Gyrocopters (Trollhammers, Grudge Settlers) | standard | 170 | 50 + 188 | 10 + 25, radius 2 m | 136 | 20 | 25 | +50 vs large, flaming |
| Flame Cannons (Grudge Settlers) | Splitting Projectile | 280 | 54 + 30 | 15 + 6, radius 5 m | 630 | 10 | 150 | flaming, 6 projectiles per volley, minimum range 7 m |

### Attributes and abilities

| Unit | Attributes | Abilities |
|---|---|---|
| Longbeards (Great Weapons, Grudge Settlers) | Encourage, Expert Charge Defence, Hide (forest), Immune to Psychology | Guardian |
| Slayers (Grudge Settlers) | Hide (forest), Slayer, Unbreakable | Extremely Daring Deathblow |
| Hammerers (Grudge Settlers) | Hide (forest) | Frenzy |
| Quarrellers (Great Weapons, Grudge Settlers) | Hide (forest) | - |
| Irondrakes (Grudge Settlers) | Hide (forest) | - |
| Grudge Throwers (Grudge Settlers) | Cannot Run, Siege Attacker | - |
| Gyrocopters (Trollhammers, Grudge Settlers) | Can Fly | Gyrocopter Bomb (Trollhammer) |
| Flame Cannons (Grudge Settlers) | Cannot Run, Siege Attacker | - |

## Units of Malakai's Adventures

| Unit | Cost | Upkeep |
|---|---|---|
| Cannons (Malakai's Adventures) | 0 | 200 |
| Flame Cannons (Malakai's Adventures) | 0 | 275 |
| Goblin Hewers (Malakai's Adventures) | 0 | 237 |
| Gyrobombers (Malakai's Adventures) | 0 | 288 |
| Gyrocopters (Brimstone Guns) (Malakai's Adventures) | 0 | 187 |
| Gyrocopters (Malakai's Adventures) | 0 | 200 |
| Organ Guns (Malakai's Adventures) | 0 | 250 |
| Thunderbarge (Malakai's Adventures) | 0 | 0 |

Base numbers, attributes and abilities are the same as those of the normal unit: Cannons (differs: shots, attributes or abilities), Flame Cannons, Goblin Hewers, Gyrobombers, Gyrocopters (Brimstone Guns), Gyrocopters, Organ Guns, Thunderbarge. The differences come from effects that name one of the two versions.

## Other units in the tables

No Dwarf building recruits these: summoned units, units from landmarks, quests or allies.

### Numbers

| Unit | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Miners (Blasting Charges) | 100 | 7600 | 80 | 0% | 68 | 28 | 20 | 18 | 12 | 5 + 17 | - | 35% spell |
| Yoked Carnosaur | 1 | 7944 | 95 | 0% | 60 | 75 | 45 | 40 | 50 | 120 + 360 | +35 large | 15% missile, 35% spell |
| Gyrocopters | 12 | 4248 | 100 | 0% | 64 | 100 flying | 30 | 6 | 25 | 38 + 12 | - | 35% spell |

| Unit | Shot | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|---|
| Miners (Blasting Charges) | standard | 55 | 1 + 0 | 18 + 4, radius 3 m | 26 | 9 | 1 | flaming, cannot aim at flying units, minimum range 7 m |
| Gyrocopters | standard | 100 | 8 + 18 | 2 + 4, radius 3 m | 40 | 8 | 25 | - |

### Attributes and abilities

| Unit | Attributes | Abilities |
|---|---|---|
| Miners (Blasting Charges) | Hide (forest), Vanguard Deployment | - |
| Yoked Carnosaur | Causes Fear, Causes Terror, Siege Attacker, Unbreakable | Frenzy, Predatory Fighter, Primal Instincts |
| Gyrocopters | Can Fly | Gyrocopter Bomb, Unbinding |
