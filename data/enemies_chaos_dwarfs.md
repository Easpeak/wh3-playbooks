# Chaos Dwarfs as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 20% Hashut's Dark Ravagers (Bull Centaur Renders, Dual Axes); 10% K'daai Destroyer, K'daai Fireborn
- missile: 25% Bale Taurus, Bull Centaur Renders, Bull Centaur Renders (Dual Axes), Bull Centaur Renders (Great Weapons), Bull Centaur Taur'ruk, Daemonsmith Sorcerer (Death) on bale taurus, Daemonsmith Sorcerer (Fire) on bale taurus, Daemonsmith Sorcerer (Hashut) on bale taurus, Daemonsmith Sorcerer (Metal) on bale taurus, Drazhoath the Ashen on bale taurus cinderbreath, Hashut's Dark Ravagers (Bull Centaur Renders, Dual Axes), Sorcerer-Prophet (Death) on bale taurus, Sorcerer-Prophet (Fire) on bale taurus, Sorcerer-Prophet (Hashut) on bale taurus, Sorcerer-Prophet (Metal) on bale taurus; 15% Astragoth Ironhand, Chaos Siege Giant, Daemonsmith Sorcerer (Death), Daemonsmith Sorcerer (Death) on great taurus, Daemonsmith Sorcerer (Death) on lammasu, Daemonsmith Sorcerer (Fire), Daemonsmith Sorcerer (Fire) on great taurus, Daemonsmith Sorcerer (Fire) on lammasu, Daemonsmith Sorcerer (Hashut), Daemonsmith Sorcerer (Hashut) on great taurus, Daemonsmith Sorcerer (Hashut) on lammasu, Daemonsmith Sorcerer (Metal), Daemonsmith Sorcerer (Metal) on great taurus, Daemonsmith Sorcerer (Metal) on lammasu, Drazhoath the Ashen, Gorduz Backstabber, Gorduz Backstabber on giant wolf, Great Taurus, Infernal Castellan, K'daai Destroyer, Lammasu, Overseer, Overseer on great taurus, Overseer on lammasu, Sorcerer-Prophet (Death), Sorcerer-Prophet (Death) on great taurus, Sorcerer-Prophet (Death) on lammasu, Sorcerer-Prophet (Fire), Sorcerer-Prophet (Fire) on great taurus, Sorcerer-Prophet (Fire) on lammasu, Sorcerer-Prophet (Hashut), Sorcerer-Prophet (Hashut) on great taurus, Sorcerer-Prophet (Hashut) on lammasu, Sorcerer-Prophet (Metal), Sorcerer-Prophet (Metal) on great taurus, Sorcerer-Prophet (Metal) on lammasu, Zhatan the Black, Zhatan the Black on great taurus, Zhatan the Black on lammasu
- spell: 25% Daemonsmith Sorcerer (Death) on lammasu, Daemonsmith Sorcerer (Fire) on lammasu, Daemonsmith Sorcerer (Hashut) on lammasu, Daemonsmith Sorcerer (Metal) on lammasu, Lammasu, Overseer on lammasu, Sorcerer-Prophet (Death) on lammasu, Sorcerer-Prophet (Fire) on lammasu, Sorcerer-Prophet (Hashut) on lammasu, Sorcerer-Prophet (Metal) on lammasu, Zhatan the Black on lammasu
- fire: 35% Astragoth Ironhand, Bale Taurus, Daemonsmith Sorcerer (Death) on bale taurus, Daemonsmith Sorcerer (Death) on great taurus, Daemonsmith Sorcerer (Fire) on bale taurus, Daemonsmith Sorcerer (Fire) on great taurus, Daemonsmith Sorcerer (Hashut) on bale taurus, Daemonsmith Sorcerer (Hashut) on great taurus, Daemonsmith Sorcerer (Metal) on bale taurus, Daemonsmith Sorcerer (Metal) on great taurus, Drazhoath the Ashen, Drazhoath the Ashen on bale taurus cinderbreath, Great Taurus, K'daai Destroyer, K'daai Fireborn, Overseer on great taurus, Sorcerer-Prophet (Death) on bale taurus, Sorcerer-Prophet (Death) on great taurus, Sorcerer-Prophet (Fire) on bale taurus, Sorcerer-Prophet (Fire) on great taurus, Sorcerer-Prophet (Hashut) on bale taurus, Sorcerer-Prophet (Hashut) on great taurus, Sorcerer-Prophet (Metal) on bale taurus, Sorcerer-Prophet (Metal) on great taurus, The Blazing Beards of Bazherak (Chaos Dwarf Warriors), Zhatan the Black on great taurus; 25% Bull Centaur Taur'ruk, Daemonsmith Sorcerer (Death), Daemonsmith Sorcerer (Death) on lammasu, Daemonsmith Sorcerer (Fire), Daemonsmith Sorcerer (Fire) on lammasu, Daemonsmith Sorcerer (Hashut), Daemonsmith Sorcerer (Hashut) on lammasu, Daemonsmith Sorcerer (Metal), Daemonsmith Sorcerer (Metal) on lammasu, Infernal Castellan, Infernal Guard, Infernal Guard (Fireglaives), Infernal Guard (Great Weapons), Infernal Ironsworn, Lammasu, Overseer, Overseer on lammasu, Sorcerer-Prophet (Death), Sorcerer-Prophet (Death) on lammasu, Sorcerer-Prophet (Fire), Sorcerer-Prophet (Fire) on lammasu, Sorcerer-Prophet (Hashut), Sorcerer-Prophet (Hashut) on lammasu, Sorcerer-Prophet (Metal), Sorcerer-Prophet (Metal) on lammasu, The Granite Guard (Chaos Dwarf Blunderbusses), The Immortals (Infernal Ironsworn), Zhatan the Black, Zhatan the Black on lammasu; 15% Bull Centaur Renders, Bull Centaur Renders (Dual Axes), Bull Centaur Renders (Great Weapons), Chaos Dwarf Blunderbusses, Chaos Dwarf Warriors, Chaos Dwarf Warriors (Great Weapons), Deathshrieker Rocket Launcher, Dreadquake Mortar, Hashut's Dark Ravagers (Bull Centaur Renders, Dual Axes), Iron Daemon, Iron Daemon, Dreadquake Mortar, Magma Cannon, Skullcracker, Skullcracker, Dreadquake Mortar, Supply Train, The Daemon's Tongue (Iron Daemon), The Daemon's Tongue, Dreadquake Mortar
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- tier 1: Goblin Labourers, Hobgoblin Archers, Hobgoblin Cutthroats, Hobgoblin Sneaky Gits, Orc Labourers
- tier 2: Bull Centaur Renders, Chaos Dwarf Blunderbusses, Chaos Dwarf Warriors, Chaos Dwarf Warriors (Great Weapons), Great Taurus, Hobgoblin Bolt Thrower, Hobgoblin Wolf Raiders (Bows), Hobgoblin Wolf Raiders (Spears), Iron Daemon, Magma Cannon, Skullcracker
- tier 3: Bull Centaur Renders (Dual Axes), Bull Centaur Renders (Great Weapons), Deathshrieker Rocket Launcher, Infernal Guard, Infernal Guard (Great Weapons), K'daai Fireborn, Lammasu
- tier 4: Bale Taurus, Infernal Guard (Fireglaives), Infernal Ironsworn
- tier 5: Chaos Siege Giant, Dreadquake Mortar, Iron Daemon, Dreadquake Mortar, K'daai Destroyer, Skullcracker, Dreadquake Mortar
- no ordinary building: landmark, ship, mechanic, script or battle only: Supply Train

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Goblin Labourers | melee infantry | 180 | 9000 | 0 | 0% | 32 | 33 | 12 | 16 | 6 | 16 + 4 | - | - | - | Expendable, Hide (forest), Malign Authority |
| Orc Labourers | melee infantry | 140 | 10640 | 0 | 0% | 36 | 31 | 22 | 12 | 18 | 6 + 18 | - | - | - | Expendable, Hide (forest), Malign Authority |
| Hobgoblin Cutthroats | melee infantry | 140 | 8120 | 25 | 35% | 45 | 35 | 32 | 28 | 15 | 21 + 7 | - | - | - | Hide (forest), Backstabbers, Malign Authority |
| Hobgoblin Sneaky Gits | melee infantry | 120 | 6960 | 25 | 0% | 45 | 35 | 32 | 20 | 22 | 21 + 7 | +7 infantry | - | 70 m, 12 + 3, 21 per 10 s | Fire Whilst Moving, Stalk, Vanguard Deployment, Backstabbers, Malign Authority |
| Chaos Dwarf Warriors | melee infantry | 100 | 8200 | 85 | 55% | 70 | 28 | 32 | 44 | 12 | 25 + 9 | - | 15% fire | - | Charge Defence vs. Large, Contempt, Hide (forest) |
| Chaos Dwarf Warriors (Great Weapons) | melee infantry | 100 | 8200 | 85 | 0% | 70 | 28 | 32 | 34 | 18 | 10 + 28 | - | 15% fire | - | Contempt, Hide (forest) |
| Infernal Guard | melee infantry | 100 | 9000 | 100 | 55% | 80 | 26 | 35 | 56 | 12 | 31 + 11 | - | 25% fire | - | Charge Defence vs. Large, Contempt, Hide (forest) |
| Infernal Guard (Great Weapons) | melee infantry | 100 | 9000 | 100 | 0% | 80 | 26 | 38 | 46 | 22 | 13 + 35 | - | 25% fire | - | Charge Defence vs. Large, Contempt, Hide (forest) |
| Infernal Ironsworn | melee infantry | 100 | 10600 | 125 | 55% | 85 | 26 | 42 | 64 | 12 | 32 + 10 magical flaming | - | 25% fire | 70 m, 1 + 0, explosion 27 + 11, 43 per 10 s, flaming, cannot aim at flying units | Contempt, Expert Charge Defence, Hide (forest) |
| Hobgoblin Archers | missile infantry | 120 | 6960 | 25 | 0% | 40 | 35 | 18 | 24 | 10 | 21 + 7 | - | - | 140 m, 11 + 2, 13 per 10 s, flaming | Hide (forest), Backstabbers, Malign Authority |
| Chaos Dwarf Blunderbusses | missile infantry | 80 | 6160 | 85 | 55% | 65 | 28 | 28 | 32 | 6 | 25 + 9 | - | 15% fire | 90 m, 5 + 13, 49 per 10 s; with Double Shot: 90 m, 5 + 13, 90 per 10 s | Contempt, Hide (forest) |
| Infernal Guard (Fireglaives) | missile infantry | 80 | 6800 | 100 | 0% | 75 | 26 | 30 | 42 | 8 | 9 + 25 flaming | +5 large | 25% fire | 145 m, 6 + 24, 33 per 10 s, flaming | Charge Defence vs. Large, Contempt, Hide (forest) |
| Hobgoblin Wolf Raiders (Spears) | melee cavalry | 60 | 4260 | 45 | 35% | 45 | 92 | 26 | 26 | 40 | 21 + 7 | - | - | - | Hide (forest), Vanguard Deployment, Cowardly Despoilers, Malign Authority |
| Hobgoblin Wolf Raiders (Bows) | melee cavalry | 60 | 4140 | 45 | 0% | 40 | 92 | 18 | 18 | 20 | 21 + 3 | - | - | 140 m, 14 + 3, 17 per 10 s, flaming | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Cowardly Despoilers, Malign Authority |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bull Centaur Renders | melee cavalry | 16 | 9856 | 50 | 35% | 75 | 62 | 32 | 48 | 40 | 34 + 80 | - | 25% missile, 15% fire | - | Causes Fear, Contempt, Hide (forest), Siege Attacker |
| Bull Centaur Renders (Dual Axes) | melee cavalry | 16 | 9856 | 50 | 0% | 75 | 62 | 36 | 42 | 52 | 34 + 80 | +18 infantry | 25% missile, 15% fire | - | Causes Fear, Contempt, Hide (forest), Siege Attacker |
| Bull Centaur Renders (Great Weapons) | melee cavalry | 16 | 9856 | 50 | 0% | 75 | 62 | 34 | 36 | 46 | 34 + 80 | +25 large | 25% missile, 15% fire | - | Causes Fear, Contempt, Hide (forest), Siege Attacker |
| K'daai Fireborn | monstrous infantry | 16 | 7872 | 80 | 0% | 60 | 54 | 32 | 40 | 40 | 36 + 84 magical flaming | +20 infantry | 10% physical, 35% fire | - | Bound Fire Daemon, Causes Fear, Hell-Forged, Hide (forest), Siege Attacker, Banished!, Blazing Body, Burning Bright, Daemonic Instability |
| Great Taurus | monster | 1 | 6668 | 50 | 0% | 60 | 80 flying | 46 | 28 | 80 | 130 + 320 flaming | - | 15% missile, 35% fire | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Blazing Body |
| Lammasu | monster | 1 | 6348 | 45 | 0% | 70 | 85 flying | 36 | 44 | 40 | 270 + 180 magical | - | 15% missile, 25% spell, 25% fire | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Sorcerous Miasma, The Enfeebling Foe, The Withering |
| Bale Taurus | monster | 1 | 8258 | 60 | 0% | 60 | 90 flying | 56 | 40 | 80 | 140 + 400 flaming | - | 25% missile, 35% fire | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Blazing Body, Flaming Breath |
| Chaos Siege Giant | monster | 1 | 12620 | 110 | 60% | 100 | 35 | 70 | 34 | 45 | 200 + 500 | - | 15% missile | - | Causes Fear, Causes Terror, Directional Shield, Siege Attacker, Wallbreaker, Disembowelling Sweep, Yell and Brawl |
| K'daai Destroyer | monster | 1 | 10240 | 120 | 0% | 70 | 60 | 56 | 38 | 45 | 180 + 500 magical flaming | - | 10% physical, 15% missile, 35% fire | - | Bound Fire Daemon, Causes Fear, Causes Terror, Hell-Forged, Siege Attacker, Banished!, Blazing Body, Burning Bright, Daemonic Instability, Hellish Frenzy |
| Hobgoblin Bolt Thrower | warmachine | 56 | 5456 | 25 | 0% | 50 | 33 | 10 | 6 | 5 | 21 + 7 | - | - | 320 m, 30 + 70, 83 per 10 s, +50 vs large | Cannot Run, Hide (forest), Siege Attacker, Malign Authority |
| Supply Train | warmachine | 6 | 8580 | 120 | 0% | 100 | 55 | 30 | 25 | 50 | 70 + 180 | +20 infantry | 15% fire | - | Causes Fear, Causes Terror, Contempt, Fire Whilst Moving, Hell-Forged, Siege Attacker, Unbreakable |
| Magma Cannon | warmachine | 1 | 4510 | 70 | 0% | 55 | 20 | 20 | 10 | 5 | 130 + 40 | - | 15% fire | 380 m, 140 + 260, explosion 70 + 30, 500 per 10 s, flaming | Contempt, Hell-Forged, Siege Attacker |
| Iron Daemon | warmachine | 5 | 7570 | 120 | 0% | 100 | 60 | 30 | 25 | 50 | 70 + 180 | +20 infantry | 15% fire | 120 m, 20 + 52, 393 per 10 s | Causes Fear, Causes Terror, Contempt, Fire Whilst Moving, Hell-Forged, Siege Attacker, Unbreakable, More Power! |
| Skullcracker | warmachine | 1 | 7530 | 120 | 0% | 100 | 60 | 40 | 25 | 50 | 110 + 240 | +20 infantry | 15% fire | - | Causes Fear, Causes Terror, Contempt, Hell-Forged, Siege Attacker, Unbreakable, Wallbreaker, More Power! |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deathshrieker Rocket Launcher | warmachine | 1 | 4510 | 70 | 0% | 55 | 20 | 20 | 10 | 5 | 130 + 40 | - | 15% fire | 420 m, 36 + 96, explosion 35 + 55, 185 per 10 s, +25 vs infantry, magical, flaming, cannot aim at flying units; Demolition Rocket: 420 m, 75 + 300, explosion 30 + 90, 412 per 10 s, +500 vs large, magical, flaming | Contempt, Hell-Forged, Siege Attacker |
| Dreadquake Mortar | warmachine | 2 | 5540 | 70 | 0% | 55 | 20 | 20 | 10 | 5 | 130 + 40 | - | 15% fire | 450 m, 72 + 262, explosion 10 + 80, 177 per 10 s | Contempt, Hell-Forged, Siege Attacker |
| Iron Daemon, Dreadquake Mortar | warmachine | 8 | 7600 | 120 | 0% | 100 | 55 | 30 | 25 | 50 | 70 + 180 | +20 infantry | 15% fire | 450 m, 72 + 262, explosion 10 + 80, 177 per 10 s; 120 m, 20 + 52, 393 per 10 s | Causes Fear, Causes Terror, Contempt, Fire Whilst Moving, Hell-Forged, Siege Attacker, Unbreakable, More Power! |
| Skullcracker, Dreadquake Mortar | warmachine | 4 | 7560 | 120 | 0% | 100 | 55 | 40 | 25 | 50 | 110 + 240 | +20 infantry | 15% fire | 450 m, 72 + 262, explosion 10 + 80, 177 per 10 s | Causes Fear, Causes Terror, Contempt, Fire Whilst Moving, Hell-Forged, Siege Attacker, Unbreakable, Wallbreaker, More Power! |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Blazing Beards of Bazherak (Chaos Dwarf Warriors) | melee infantry | 100 | 8200 | 85 | 55% | 80 | 28 | 40 | 54 | 12 | 25 + 9 flaming | - | 35% fire | 70 m, 1 + 0, explosion 27 + 11, 53 per 10 s, flaming, cannot aim at flying units | Contempt, Expert Charge Defence, Hide (forest), Frenzy |
| The Immortals (Infernal Ironsworn) | melee infantry | 100 | 10600 | 125 | 0% | 95 | 26 | 52 | 60 | 26 | 36 + 18 magical flaming | +14 infantry | 25% fire | - | Contempt, Expert Charge Defence, Hide (forest), Unyielding Assault, Undying Will |
| The Granite Guard (Chaos Dwarf Blunderbusses) | missile infantry | 80 | 6800 | 100 | 0% | 75 | 26 | 38 | 46 | 18 | 13 + 35 | - | 25% fire | 90 m, 5 + 13, 73 per 10 s | Charge Defence vs. Large, Contempt, Hide (forest), Dig in! |
| Oglah Khan's Wolfboyz | melee cavalry | 60 | 4260 | 60 | 35% | 65 | 92 | 34 | 34 | 40 | 21 + 7 | - | - | 140 m, 14 + 3, 21 per 10 s, flaming | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Cowardly Despoilers, Pelt of Wulfag |
| Hashut's Dark Ravagers (Bull Centaur Renders, Dual Axes) | melee cavalry | 16 | 9856 | 50 | 0% | 85 | 62 | 46 | 52 | 52 | 34 + 80 | +18 infantry | 20% physical, 25% missile, 15% fire | 80 m, 20 + 100, 146 per 10 s | Causes Fear, Contempt, Fire Whilst Moving, Hide (forest), Siege Attacker, Guardian, Revel in Fear |
| The Daemon's Tongue (Iron Daemon) | warmachine | 5 | 7570 | 120 | 0% | 100 | 60 | 38 | 32 | 50 | 70 + 180 flaming | +20 infantry | 15% fire | 80 m, 30 + 15, explosion 30 + 10, 2764 per 10 s, flaming | Causes Fear, Causes Terror, Contempt, Fire Whilst Moving, Hell-Forged, Siege Attacker, Unbreakable, More Power! |
| The Daemon's Tongue, Dreadquake Mortar | warmachine | 8 | 7600 | 120 | 0% | 100 | 55 | 38 | 32 | 50 | 70 + 180 flaming | +20 infantry | 15% fire | 450 m, 72 + 262, explosion 10 + 80, 215 per 10 s; 80 m, 30 + 15, explosion 30 + 10, 2764 per 10 s, flaming; 1 x veh dreadquake mortar shell secondary ror: 450 m, 72 + 262, explosion 10 + 80, 215 per 10 s | Causes Fear, Causes Terror, Contempt, Fire Whilst Moving, Hell-Forged, Siege Attacker, Unbreakable, More Power! |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Astragoth Ironhand | - | lord | 6824 | 130 | 0% | 85 | 60 | 60 | 50 | 50 | 170 + 310 magical flaming | - | 15% missile, 35% fire | - | Contempt, Encourage, Hide (forest), Immune to Psychology, Siege Attacker, Wallbreaker |
| Drazhoath the Ashen | - | lord | 5520 | 125 | 0% | 85 | 32 | 45 | 65 | 30 | 300 + 130 flaming | +20 infantry | 15% missile, 35% fire | - | Contempt, Encourage, Hide (forest), Immune to Psychology, Siege Attacker |
| Drazhoath the Ashen | bale taurus cinderbreath | lord | 8664 | 80 | 0% | 85 | 90 flying | 64 | 46 | 80 | 140 + 425 flaming | - | 25% missile, 35% fire | - | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Immune to Psychology, Siege Attacker, Blazing Body, Flaming Breath |
| Overseer | - | lord | 4958 | 120 | 55% | 80 | 32 | 55 | 55 | 30 | 260 + 170 | - | 15% missile, 25% fire | - | Contempt, Encourage, Expert Charge Defence, Hide (forest) |
| Overseer | great taurus | lord | 6676 | 60 | 0% | 80 | 80 flying | 46 | 28 | 80 | 130 + 320 flaming | - | 15% missile, 35% fire | - | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Siege Attacker, Blazing Body |
| Overseer | lammasu | lord | 6356 | 60 | 0% | 80 | 85 flying | 54 | 34 | 80 | 270 + 180 magical | - | 15% missile, 25% spell, 25% fire | - | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Siege Attacker, Sorcerous Miasma, The Enfeebling Foe, The Withering |
| Sorcerer-Prophet (Death, Fire, Hashut, Metal) | - | lord | 4048 | 120 | 0% | 75 | 32 | 44 | 42 | 16 | 230 + 100 magical | - | 15% missile, 25% fire | 110 m, 22 + 64, explosion 34 + 15, 135 per 10 s, flaming | Contempt, Encourage, Hide (forest), Immune to Psychology |
| Sorcerer-Prophet (Death, Fire, Hashut, Metal) | bale taurus | lord | 8266 | 70 | 0% | 75 | 90 flying | 56 | 40 | 80 | 140 + 400 flaming | - | 25% missile, 35% fire | 110 m, 22 + 64, explosion 34 + 15, 135 per 10 s, flaming | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Immune to Psychology, Siege Attacker, Blazing Body, Flaming Breath |
| Sorcerer-Prophet (Death, Fire, Hashut) | great taurus | lord | 6676 | 60 | 0% | 75 | 80 flying | 46 | 28 | 80 | 130 + 320 flaming | - | 15% missile, 35% fire | 110 m, 22 + 64, explosion 34 + 15, 135 per 10 s, flaming | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Immune to Psychology, Siege Attacker, Blazing Body |
| Sorcerer-Prophet (Death, Fire, Hashut) | lammasu | lord | 6356 | 60 | 0% | 75 | 85 flying | 40 | 48 | 40 | 270 + 180 magical | - | 15% missile, 25% spell, 25% fire | 110 m, 22 + 64, explosion 34 + 15, 135 per 10 s, flaming | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Immune to Psychology, Siege Attacker, Sorcerous Miasma, The Enfeebling Foe, The Withering |
| Sorcerer-Prophet (Metal) | great taurus | lord | 6676 | 60 | 0% | 75 | 80 flying | 46 | 28 | 80 | 130 + 320 flaming | - | 15% missile, 35% fire | 110 m, 22 + 64, explosion 34 + 15, 135 per 10 s, flaming | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Siege Attacker, Blazing Body |
| Sorcerer-Prophet (Metal) | lammasu | lord | 6356 | 60 | 0% | 75 | 85 flying | 40 | 48 | 40 | 270 + 180 magical | - | 15% missile, 25% spell, 25% fire | 110 m, 22 + 64, explosion 34 + 15, 135 per 10 s, flaming | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Siege Attacker, Sorcerous Miasma, The Enfeebling Foe, The Withering |
| Zhatan the Black | - | lord | 5820 | 125 | 55% | 85 | 32 | 62 | 55 | 30 | 280 + 180 | - | 15% missile, 25% fire | - | Contempt, Encourage, Expert Charge Defence, Hide (forest), Siege Attacker |
| Zhatan the Black | great taurus | lord | 6676 | 60 | 0% | 85 | 80 flying | 46 | 28 | 80 | 130 + 320 flaming | - | 15% missile, 35% fire | - | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Siege Attacker, Blazing Body |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Zhatan the Black | lammasu | lord | 7156 | 60 | 0% | 85 | 85 flying | 44 | 52 | 40 | 270 + 180 magical | - | 15% missile, 25% spell, 25% fire | - | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Siege Attacker, Sorcerous Miasma, The Enfeebling Foe, The Withering |
| Bull Centaur Taur'ruk | - | hero | 6280 | 70 | 0% | 80 | 70 | 48 | 42 | 50 | 140 + 320 | +30 large | 25% missile, 25% fire | - | Causes Fear, Contempt, Encourage, Hide (forest), Siege Attacker, Guardian |
| Daemonsmith Sorcerer (Death, Fire, Hashut, Metal) | - | hero | 3748 | 120 | 0% | 70 | 32 | 38 | 36 | 16 | 220 + 90 magical | - | 15% missile, 25% fire | 110 m, 22 + 64, explosion 34 + 15, 135 per 10 s, flaming | Contempt, Encourage, Hide (forest), Immune to Psychology |
| Daemonsmith Sorcerer (Death, Fire, Hashut, Metal) | bale taurus | hero | 8266 | 70 | 0% | 70 | 90 flying | 56 | 40 | 80 | 140 + 400 flaming | - | 25% missile, 35% fire | 110 m, 22 + 64, explosion 34 + 15, 135 per 10 s, flaming | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Immune to Psychology, Siege Attacker, Blazing Body, Flaming Breath |
| Daemonsmith Sorcerer (Death, Fire, Hashut, Metal) | great taurus | hero | 6676 | 60 | 0% | 70 | 80 flying | 46 | 28 | 80 | 130 + 320 flaming | - | 15% missile, 35% fire | 110 m, 22 + 64, explosion 34 + 15, 135 per 10 s, flaming | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Immune to Psychology, Siege Attacker, Blazing Body |
| Daemonsmith Sorcerer (Death, Fire, Hashut, Metal) | lammasu | hero | 6356 | 60 | 0% | 70 | 85 flying | 40 | 48 | 40 | 270 + 180 magical | - | 15% missile, 25% spell, 25% fire | 110 m, 22 + 64, explosion 34 + 15, 135 per 10 s, flaming | Can Fly, Causes Fear, Causes Terror, Contempt, Encourage, Immune to Psychology, Siege Attacker, Sorcerous Miasma, The Enfeebling Foe, The Withering |
| Gorduz Backstabber | - | hero | 3864 | 45 | 35% | 65 | 40 | 50 | 58 | 30 | 280 + 160 | - | 15% missile | - | Encourage, Hide (forest), Crooked Dice, Lucky Git, Malign Authority |
| Gorduz Backstabber | giant wolf | hero | 4276 | 45 | 35% | 65 | 92 | 50 | 58 | 50 | 280 + 160 | - | 15% missile | - | Encourage, Hide (forest), Crooked Dice, Lucky Git, Malign Authority |
| Infernal Castellan | - | hero | 3908 | 120 | 0% | 75 | 32 | 45 | 42 | 20 | 90 + 250 flaming | +15 large | 15% missile, 25% fire | 180 m, 60 + 240, 375 per 10 s, flaming; with Explosive Bullets: 180 m, 60 + 240, explosion 12 + 5, 396 per 10 s, flaming | Charge Reflection, Contempt, Encourage, Expert Charge Defence, Hide (forest), Dig in! |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_norsca.md`: The Ice-Forged Legion (Hellcannons)
- `enemies_warriors_of_chaos_1.md` and `enemies_warriors_of_chaos_2.md`: Hellcannon, The Soul of Damnation (Hellcannon)
