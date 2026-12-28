# Ogre Kingdoms as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 15% Eshin Maneater
- missile: 25% Eshin Maneater, Hunter on stonehorn, Stonehorn, Stonehorn (Harpoon Launcher), The Snowhorn of Mourn (Stonehorn), Thundertusk; 20% Sky-Striders (Crushers, Great Weapons); 15% Bragg the Gutsman, Bruiser, Butcher (Beasts), Butcher (Death), Butcher (Great Maw), Butcher (Heavens), Firebelly, Giant, Golgfag Maneater, Greasus Goldtooth, Hunter, Ogre Paymaster, Skrag the Slaughterer, Slaughtermaster (Beasts), Slaughtermaster (Death), Slaughtermaster (Great Maw), Slaughtermaster (Heavens), Tyrant
- spell: none
- fire: 40% Firebelly; -25% Yhetees
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Gnoblar Flingers, Gnoblars, Ogre Bulls
- tier 1: Blood Vultures, Gnoblar Trappers, Ogre Bulls (Dual Weapons), Ogre Bulls (Ironfists), Pigback Riders, Sabretusk Pack
- tier 2: Giant, Gnoblar Scraplauncher, Gorgers, Ironguts, Leadbelchers, Maneaters, Mournfang Cavalry, Yhetees
- tier 3: Golgfag's Maneaters, Ironblaster, Maneaters (Great Weapons), Maneaters (Ironfists), Mournfang Cavalry (Great Weapons), Mournfang Cavalry (Ironfists), Stonehorn, Stonehorn (Harpoon Launcher), Thundertusk
- tier 4: Crushers (Great Weapons), Crushers (Ironfists), Maneaters (Ogre Pistols)

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gnoblars | melee infantry | 160 | 8960 | 15 | 0% | 45 | 35 | 18 | 26 | 6 | 17 + 4 | - | - | - | Expendable, Hide (forest) |
| Pigback Riders | melee infantry | 100 | 7200 | 15 | 35% | 45 | 35 | 25 | 26 | 26 | 19 + 4 | +9 large | - | - | Expendable, Hide (forest), Uncanny Coordination |
| Gorgers | melee infantry | 12 | 7848 | 15 | 0% | 100 | 54 | 44 | 28 | 42 | 30 + 70 | +20 infantry | - | - | Causes Fear, Gorger, Siege Attacker, Stalk, Unbreakable, Vanguard Deployment, Frenzy |
| Gnoblar Flingers | missile infantry | 120 | 6720 | 15 | 0% | 40 | 35 | 14 | 12 | 5 | 17 + 4 | - | - | 120 m, 8 + 1, 10 per 10 s | Expendable, Hide (forest) |
| Gnoblar Trappers | missile infantry | 160 | 8960 | 15 | 0% | 45 | 35 | 18 | 26 | 6 | 17 + 4 | - | - | 70 m, 10 + 2, 15 per 10 s | Expendable, Stalk, Vanguard Deployment, Gnoblar Traps |
| Gnoblar Scraplauncher | chariot | 1 | 4612 | 80 | 0% | 60 | 66 | 26 | 16 | 48 | 45 + 115 | +20 infantry | - | 420 m, 110 + 50, explosion 70 + 20, 441 per 10 s | Causes Fear, Siege Attacker |
| Ironblaster | chariot | 1 | 6112 | 90 | 0% | 60 | 66 | 26 | 20 | 48 | 45 + 115 | +20 infantry | - | 380 m, 75 + 300, 1172 per 10 s | Causes Fear, Siege Attacker |
| Blood Vultures | war beast | 48 | 5760 | 10 | 0% | 50 | 100 flying | 34 | 28 | 24 | 30 + 12 | - | - | - | Can Fly, Vanguard Deployment, Wallbreaker, Carrion Frenzy |
| Sabretusk Pack | war beast | 32 | 5792 | 30 | 0% | 48 | 95 | 38 | 28 | 36 | 45 + 25 | - | - | - | Causes Fear, Hide (forest), Feral Rage I, Feral Rage II |
| Ogre Bulls | monstrous infantry | 24 | 7992 | 30 | 0% | 60 | 54 | 28 | 26 | 40 | 59 + 31 | - | - | - | Causes Fear, Hide (forest), Ogre Charge |
| Ogre Bulls (Dual Weapons) | monstrous infantry | 24 | 7992 | 30 | 0% | 60 | 54 | 28 | 26 | 40 | 59 + 31 | +12 infantry | - | - | Causes Fear, Hide (forest), Ogre Charge |
| Ogre Bulls (Ironfists) | monstrous infantry | 24 | 7992 | 40 | 35% | 60 | 54 | 28 | 34 | 40 | 59 + 31 | - | - | - | Causes Fear, Hide (forest), Ogre Charge |
| Leadbelchers | monstrous infantry | 16 | 4928 | 50 | 0% | 60 | 42 | 26 | 26 | 24 | 59 + 31 | - | - | 200 m, 33 + 77, 85 per 10 s | Causes Fear, Hide (forest), Ogre Charge, Siege Attacker |
| Ironguts | monstrous infantry | 16 | 9280 | 100 | 0% | 70 | 54 | 36 | 38 | 46 | 30 + 70 | +5 infantry | - | - | Causes Fear, Hide (forest), Ogre Charge |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mournfang Cavalry | monstrous cavalry | 12 | 7776 | 90 | 0% | 60 | 75 | 36 | 30 | 68 | 36 + 84 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Wallbreaker |
| Maneaters | monstrous infantry | 16 | 9280 | 40 | 0% | 80 | 54 | 40 | 42 | 50 | 33 + 77 | - | - | - | Causes Fear, Hide (forest), Immune to Psychology, Ogre Charge |
| Yhetees | monstrous infantry | 16 | 8288 | 40 | 0% | 70 | 62 | 40 | 34 | 40 | 40 + 80 magical | - | -25% fire | - | Causes Fear, Hide (forest), Siege Attacker, Aura of Frost |
| Mournfang Cavalry (Ironfists) | monstrous cavalry | 12 | 7776 | 100 | 20% | 60 | 75 | 36 | 38 | 68 | 36 + 84 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Wallbreaker |
| Maneaters (Ironfists) | monstrous infantry | 16 | 9280 | 50 | 35% | 80 | 54 | 40 | 50 | 50 | 33 + 77 | - | - | - | Causes Fear, Hide (forest), Immune to Psychology, Ogre Charge |
| Mournfang Cavalry (Great Weapons) | monstrous cavalry | 12 | 7776 | 90 | 0% | 60 | 75 | 36 | 30 | 68 | 36 + 84 | +30 large | - | - | Causes Fear, Hide (forest), Siege Attacker, Wallbreaker |
| Maneaters (Great Weapons) | monstrous infantry | 16 | 9280 | 40 | 0% | 80 | 54 | 40 | 42 | 54 | 33 + 77 | +26 large | - | - | Causes Fear, Hide (forest), Immune to Psychology, Ogre Charge |
| Maneaters (Ogre Pistols) | monstrous infantry | 16 | 9280 | 40 | 0% | 80 | 54 | 40 | 42 | 50 | 33 + 77 | - | - | 140 m, 38 + 68, 96 per 10 s | Causes Fear, Fire Whilst Moving, Hide (forest), Immune to Psychology, Ogre Charge |
| Golgfag's Maneaters | monstrous infantry | 16 | 10400 | 80 | 0% | 80 | 54 | 48 | 36 | 50 | 42 + 84 | +16 infantry | - | - | Causes Fear, Hide (forest), Immune to Psychology, Ogre Charge, Siege Attacker, Vanguard Deployment, Adaptive Tactics |
| Crushers (Ironfists) | monstrous cavalry | 12 | 8880 | 130 | 20% | 70 | 75 | 44 | 38 | 80 | 44 + 100 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Wallbreaker |
| Crushers (Great Weapons) | monstrous cavalry | 12 | 8880 | 120 | 0% | 70 | 75 | 44 | 30 | 80 | 44 + 100 | +30 large | - | - | Causes Fear, Hide (forest), Siege Attacker, Wallbreaker |
| Giant | monster | 1 | 12620 | 50 | 0% | 100 | 39 | 65 | 30 | 40 | 200 + 500 | - | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker |
| Stonehorn | monster | 1 | 9616 | 110 | 0% | 65 | 66 | 44 | 32 | 70 | 140 + 340 | +20 infantry | 25% missile | - | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker |
| Stonehorn (Harpoon Launcher) | monster | 1 | 9616 | 110 | 0% | 65 | 66 | 44 | 32 | 70 | 140 + 340 | +20 infantry | 25% missile | 250 m, 110 + 340, 375 per 10 s | Causes Fear, Causes Terror, Fire Whilst Moving, Siege Attacker, Wallbreaker |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Thundertusk | monster | 2 | 10124 | 100 | 0% | 65 | 60 | 44 | 30 | 50 | 140 + 340 magical | +20 infantry | 25% missile | 200 m, 65 + 250, explosion 10 + 55, 271 per 10 s, magical; 1 x thundertusk crossbow: 250 m, 50 + 140, 158 per 10 s; 1 x thundertusk harpoon: 120 m, 30 + 80, 138 per 10 s, +50 vs large | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker, The Chilling Aura |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Piggyback Knights (Pigback Riders) | melee infantry | 100 | 7200 | 35 | 55% | 55 | 35 | 32 | 34 | 36 | 19 + 4 | +9 large | - | - | Hide (forest), Strider, Piggyback Joust!, Uncanny Coordination |
| Eshin Maneater | melee infantry | 1 | 6516 | 40 | 0% | 80 | 57 | 55 | 50 | 50 | 70 + 330 | +20 infantry | 15% physical, 25% missile | - | Causes Fear, Hide (forest), Immune to Psychology, Ogre Charge, Siege Attacker, Stalk, Strider, Vanguard Deployment, Woodsman, Maneater Smoke Bomb, Marked for Eatin' |
| Boglars of the Mad Marshes (Gnoblars) | missile infantry | 160 | 8960 | 15 | 0% | 55 | 35 | 24 | 34 | 6 | 17 + 4 | - | - | 70 m, 10 + 2, 18 per 10 s | Expendable, Hide (forest), Stalk, Vanguard Deployment, Waterbirth |
| Amblepeak Greybacks (Yhetees) | monstrous infantry | 16 | 8768 | 40 | 0% | 80 | 62 | 50 | 43 | 40 | 40 + 80 magical | - | - | - | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Aura of Frost, Grey Supremacy |
| Powder-Guts (Maneaters, Ogre Pistols) | monstrous infantry | 16 | 9280 | 40 | 0% | 90 | 54 | 50 | 52 | 50 | 33 + 77 | - | - | 160 m, 38 + 68, 118 per 10 s | Causes Fear, Fire Whilst Moving, Hide (forest), Immune to Psychology, Ogre Charge, Adaptive Tactics |
| Sky-Striders (Crushers, Great Weapons) | monstrous cavalry | 12 | 8880 | 120 | 0% | 80 | 75 | 54 | 38 | 80 | 44 + 100 magical | +30 large | 20% missile | - | Causes Fear, Hide (forest), Siege Attacker, Wallbreaker |
| The Snowhorn of Mourn (Stonehorn) | monster | 1 | 9616 | 110 | 0% | 75 | 66 | 54 | 41 | 70 | 140 + 340 | +20 infantry | 25% missile | - | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker, Glacial Defence |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Golgfag Maneater | - | lord | 7808 | 80 | 0% | 85 | 54 | 65 | 50 | 50 | 235 + 315 | +25 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Ogre Charge, Siege Attacker, Vanguard Deployment, Wallbreaker, Dead Eye |
| Greasus Goldtooth | - | lord | 8488 | 55 | 0% | 85 | 40 | 65 | 38 | 30 | 135 + 455 magical | +25 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Ogre Charge, Siege Attacker, Wallbreaker, Everyone Has Their Price |
| Ogre Paymaster | - | lord | 6850 | 40 | 0% | 80 | 54 | 45 | 50 | 45 | 130 + 310 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Ogre Charge, Siege Attacker, Wallbreaker |
| Skrag the Slaughterer | - | lord | 7208 | 40 | 0% | 70 | 48 | 50 | 40 | 50 | 130 + 300 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Contact Effects, Ogre Charge, Siege Attacker, Vanguard Deployment, Wallbreaker |
| Slaughtermaster (Beasts, Death, Great Maw, Heavens) | - | lord | 6508 | 40 | 30% | 60 | 54 | 40 | 48 | 44 | 120 + 280 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Contact Effects, Ogre Charge, Siege Attacker, Wallbreaker |
| Tyrant | - | lord | 7008 | 90 | 0% | 75 | 54 | 63 | 40 | 50 | 135 + 315 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Ogre Charge, Siege Attacker, Wallbreaker |
| Bragg the Gutsman | - | hero | 7472 | 50 | 0% | 80 | 57 | 65 | 42 | 50 | 125 + 375 | +30 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Ogre Charge, Siege Attacker, Wallbreaker |
| Bruiser | - | hero | 6216 | 100 | 20% | 70 | 54 | 55 | 38 | 50 | 130 + 295 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Ogre Charge, Siege Attacker, Wallbreaker, Belly Stance |
| Butcher (Beasts, Death, Great Maw, Heavens) | - | hero | 5508 | 30 | 0% | 60 | 54 | 40 | 40 | 44 | 115 + 265 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Contact Effects, Ogre Charge, Siege Attacker, Wallbreaker |
| Firebelly | - | hero | 5508 | 30 | 0% | 65 | 54 | 48 | 32 | 50 | 130 + 300 magical flaming | - | 15% missile, 40% fire | - | Causes Fear, Encourage, Hide (forest), Ogre Charge, Siege Attacker, Wallbreaker |
| Hunter | - | hero | 5508 | 30 | 0% | 75 | 57 | 48 | 46 | 50 | 110 + 260 | +25 large | 15% missile | 120 m, 70 + 250, 400 per 10 s, +100 vs large | Causes Fear, Encourage, Hide (forest), Ogre Charge, Siege Attacker, Wallbreaker, Loner |
| Hunter | stonehorn | hero | 10070 | 110 | 0% | 75 | 66 | 44 | 32 | 70 | 140 + 340 | +20 infantry | 25% missile | 120 m, 70 + 250, 400 per 10 s, +100 vs large | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Siege Attacker, Wallbreaker, Loner |
