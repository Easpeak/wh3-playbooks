# Lizardmen as an opponent, part 1

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 1 of 2: `enemies_lizardmen_1.md`, `enemies_lizardmen_2.md`.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 20% Blessed Chameleon Stalkers, Chameleon Stalkers, Pahaux Sentinels (Terradon Riders), Tiktaq'to; 15% Gor-Rok
- missile: 40% Blessed Chameleon Skinks, Chameleon Skinks, Lord Kroak, Lord Mazdamundi, Oxyotl, Slann Mage-Priest (Beasts), Slann Mage-Priest (Death), Slann Mage-Priest (Fire), Slann Mage-Priest (Heavens), Slann Mage-Priest (High), Slann Mage-Priest (Life), Slann Mage-Priest (Light), Slann Mage-Priest (Metal), Slann Mage-Priest (Shadows); 25% Coatl, Nakai the Wanderer, Spirit of Tepok (Coatl); 20% Blessed Chameleon Stalkers, Chameleon Stalkers; 15% 73 entries, see the tables
- spell: 70% Blessed Skink Skirmishers; 50% Blessed Carnosaur; 25% Lord Kroak; 15% Coatl, Spirit of Tepok (Coatl)
- fire: -25% Lord Kroak
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Skink Cohort, Skink Cohort (Javelins)
- tier 1: Feral Cold Ones, Red Crested Skinks, Skink Skirmishers
- tier 2: Chameleon Skinks, Chameleon Stalkers, Feral Bastiladon, Razordon Hunting Pack, Salamander Hunting Pack, Saurus Spears, Saurus Warriors, Terradon Riders, Terradon Riders (Fireleech Bolas)
- tier 3: Ancient Salamander, Bastiladon (Ark of Sotek), Bastiladon (Revivification Crystal), Bastiladon (Solar Engine), Cold One Riders, Cold One Spear-Riders, Feral Stegadon, Horned Ones, Kroxigor, Sacred Kroxigor, Saurus Spears (Shields), Saurus Warriors (Shields)
- tier 4: Coatl, Dread Saurian, Feral Carnosaur, Feral Dread Saurian, Feral Troglodon, Ripperdactyl Riders, Stegadon, Temple Guard
- tier 5: Ancient Stegadon, Ancient Stegadon (Engine of the Gods)
- no ordinary building: landmark, ship, mechanic, script or battle only: Blessed Ancient Salamander, Blessed Ancient Stegadon, Blessed Bastiladon (Solar Engine), Blessed Carnosaur, Blessed Chameleon Skinks, Blessed Chameleon Stalkers, Blessed Cold One Spear-Riders, Blessed Horned Ones, Blessed Kroxigor, Blessed Razordon Hunting Pack, Blessed Ripperdactyl Riders, Blessed Sacred Kroxigor, Blessed Salamander Hunting Pack, Blessed Saurus Spears (Shields), Blessed Saurus Warriors (Shields), Blessed Skink Cohort (Javelins), Blessed Skink Skirmishers, Blessed Stegadon, Blessed Temple Guard, Blessed Terradon Riders, Blessed Terradon Riders (Fireleech Bolas)

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blessed Saurus Spears (Shields) | melee infantry | 100 | 11500 | 70 | 35% | 75 | 31 | 24 | 48 | 10 | 31 + 14 | +16 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Woodsman, Predatory Fighter, Primal Instincts |
| Blessed Saurus Warriors (Shields) | melee infantry | 100 | 11500 | 60 | 35% | 75 | 31 | 40 | 36 | 32 | 34 + 30 | - | - | - | Hide (forest), Perfect Vigour, Predatory Fighter, Primal Instincts |
| Blessed Temple Guard | melee infantry | 100 | 12000 | 95 | 55% | 85 | 31 | 34 | 46 | 28 | 14 + 32 | +16 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Guardian, Predatory Fighter, Primal Instincts, Sacred Duty |
| Skink Cohort | melee infantry | 160 | 8000 | 30 | 35% | 55 | 46 | 20 | 24 | 10 | 20 + 5 | - | - | - | Hide (forest), Skink, Primal Instincts, Spawn-Kin |
| Red Crested Skinks | melee infantry | 120 | 8040 | 30 | 0% | 62 | 46 | 26 | 20 | 25 | 6 + 21 | - | - | - | Hide (forest), Immune to Contact Effects, Skink, Frenzy, Primal Instincts, Spawn-Kin |
| Saurus Spears | melee infantry | 100 | 10200 | 60 | 0% | 75 | 31 | 24 | 34 | 10 | 31 + 14 | +16 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Predatory Fighter, Primal Instincts |
| Saurus Warriors | melee infantry | 100 | 10200 | 60 | 0% | 75 | 31 | 32 | 30 | 22 | 34 + 18 | - | - | - | Hide (forest), Predatory Fighter, Primal Instincts |
| Saurus Spears (Shields) | melee infantry | 100 | 10200 | 60 | 35% | 75 | 31 | 24 | 40 | 10 | 31 + 14 | +16 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Predatory Fighter, Primal Instincts |
| Saurus Warriors (Shields) | melee infantry | 100 | 10200 | 60 | 35% | 75 | 31 | 32 | 36 | 22 | 34 + 18 | - | - | - | Hide (forest), Predatory Fighter, Primal Instincts |
| Temple Guard | melee infantry | 100 | 10700 | 85 | 55% | 85 | 31 | 34 | 38 | 14 | 14 + 32 | +16 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Guardian, Predatory Fighter, Primal Instincts, Sacred Duty |
| Blessed Chameleon Skinks | missile infantry | 90 | 5850 | 30 | 0% | 58 | 48 | 20 | 22 | 20 | 20 + 5 | - | 40% missile | 95 m, 9 + 4, 22 per 10 s; with Daemonbane: 95 m, 9 + 4, 22 per 10 s, +6 vs large, magical; with Fireblood Toxin: 95 m, 9 + 4, explosion 3 + 1, 28 per 10 s, flaming; with Slow Death: 95 m, 9 + 4, 22 per 10 s; with Toadskin Essence: 95 m, 9 + 4, 22 per 10 s, +5 vs infantry | Fire Whilst Moving, Skink, Stalk, Strider, Vanguard Deployment, Primal Instincts, Spawn-Kin |
| Blessed Chameleon Stalkers | missile infantry | 32 | 3392 | 40 | 0% | 75 | 48 | 34 | 46 | 35 | 30 + 7 | +15 infantry | 20% physical, 20% missile | 50 m, 20 + 10, explosion 50 + 20, 167 per 10 s, flaming; with Daemonbane: 50 m, 20 + 10, explosion 50 + 20, 167 per 10 s, +10 vs large, magical, flaming; with Fireblood Toxin: 50 m, 20 + 10, explosion 50 + 20, 167 per 10 s, flaming; with Slow Death: 50 m, 20 + 10, explosion 50 + 20, 167 per 10 s, flaming; with Toadskin Essence: 50 m, 20 + 10, explosion 50 + 20, 167 per 10 s, +10 vs infantry, flaming | Fire Whilst Moving, Skink, Stalk, Strider, Unspottable, Vanguard Deployment, Primal Instincts, Spawn-Kin |
| Blessed Razordon Hunting Pack | missile infantry | 32 | 4736 | 110 | 0% | 55 | 70 | 20 | 29 | 20 | 12 + 34 | - | - | 100 m, 8 + 24, 96 per 10 s | Causes Fear, Hide (forest), Snipe, Stalk, Primal Instincts, Wreathed in Thorns |
| Blessed Salamander Hunting Pack | missile infantry | 32 | 4736 | 80 | 0% | 55 | 70 | 25 | 22 | 28 | 12 + 34 flaming | - | - | 140 m, 55 + 17, explosion 25 + 2, 82 per 10 s, +30 vs infantry, flaming | Causes Fear, Hide (forest), Primal Instincts |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blessed Skink Cohort (Javelins) | missile infantry | 160 | 8960 | 30 | 35% | 55 | 46 | 20 | 24 | 10 | 20 + 5 | - | - | 80 m, 0 + 16, 16 per 10 s; with Daemonbane: 80 m, 0 + 16, 16 per 10 s, +8 vs large, magical; with Fireblood Toxin: 80 m, 0 + 16, explosion 3 + 1, 20 per 10 s, flaming; with Slow Death: 80 m, 0 + 16, 16 per 10 s; with Toadskin Essence: 80 m, 0 + 16, 16 per 10 s, +8 vs infantry | Hide (forest), Skink, Primal Instincts, Spawn-Kin |
| Blessed Skink Skirmishers | missile infantry | 120 | 6960 | 30 | 0% | 55 | 48 | 16 | 14 | 8 | 20 + 5 | - | 70% spell | 70 m, 6 + 2, 13 per 10 s; with Daemonbane: 70 m, 6 + 2, 13 per 10 s, +5 vs large, magical; with Fireblood Toxin: 70 m, 6 + 2, explosion 3 + 1, 20 per 10 s, flaming; with Slow Death: 70 m, 6 + 2, 13 per 10 s; with Toadskin Essence: 70 m, 6 + 2, 13 per 10 s, +6 vs infantry | Fire Whilst Moving, Hide (forest), Skink, Vanguard Deployment, Primal Instincts, Spawn-Kin |
| Skink Cohort (Javelins) | missile infantry | 160 | 8000 | 30 | 35% | 55 | 46 | 20 | 24 | 10 | 20 + 5 | - | - | 80 m, 12 + 4, 16 per 10 s; with Daemonbane: 80 m, 12 + 4, 16 per 10 s, +8 vs large, magical; with Fireblood Toxin: 80 m, 12 + 4, explosion 3 + 1, 20 per 10 s, flaming; with Slow Death: 80 m, 12 + 4, 16 per 10 s; with Toadskin Essence: 80 m, 12 + 4, 16 per 10 s, +8 vs infantry | Hide (forest), Skink, Primal Instincts, Spawn-Kin |
| Skink Skirmishers | missile infantry | 120 | 6000 | 30 | 0% | 50 | 48 | 16 | 14 | 8 | 20 + 5 | - | - | 70 m, 6 + 2, 13 per 10 s; with Daemonbane: 70 m, 6 + 2, 13 per 10 s, +5 vs large, magical; with Fireblood Toxin: 70 m, 6 + 2, explosion 3 + 1, 20 per 10 s, flaming; with Slow Death: 70 m, 6 + 2, 13 per 10 s; with Toadskin Essence: 70 m, 6 + 2, 13 per 10 s, +6 vs infantry | Fire Whilst Moving, Hide (forest), Skink, Vanguard Deployment, Primal Instincts, Spawn-Kin |
| Chameleon Stalkers | missile infantry | 90 | 5940 | 40 | 0% | 65 | 48 | 26 | 36 | 25 | 20 + 5 | - | 20% physical, 20% missile | 50 m, 9 + 3, explosion 21 + 7, 67 per 10 s, flaming; with Daemonbane: 50 m, 9 + 3, explosion 21 + 7, 67 per 10 s, +10 vs large, magical, flaming; with Fireblood Toxin: 50 m, 9 + 3, explosion 21 + 7, 67 per 10 s, flaming; with Slow Death: 50 m, 9 + 3, explosion 21 + 7, 67 per 10 s, flaming; with Toadskin Essence: 50 m, 9 + 3, explosion 21 + 7, 67 per 10 s, +10 vs infantry, flaming | Fire Whilst Moving, Skink, Stalk, Strider, Vanguard Deployment, Primal Instincts, Spawn-Kin |
| Chameleon Skinks | missile infantry | 90 | 4860 | 30 | 0% | 58 | 48 | 20 | 22 | 10 | 20 + 5 | - | 40% missile | 80 m, 9 + 3, 20 per 10 s; with Daemonbane: 80 m, 9 + 3, 20 per 10 s, +6 vs large, magical; with Fireblood Toxin: 80 m, 9 + 3, explosion 3 + 1, 27 per 10 s, flaming; with Slow Death: 80 m, 9 + 3, 20 per 10 s; with Toadskin Essence: 80 m, 9 + 3, 20 per 10 s, +5 vs infantry | Fire Whilst Moving, Skink, Stalk, Strider, Vanguard Deployment, Primal Instincts, Spawn-Kin |
| Razordon Hunting Pack | missile infantry | 32 | 4160 | 90 | 0% | 55 | 70 | 20 | 29 | 20 | 12 + 34 | - | - | 100 m, 8 + 24, 96 per 10 s | Causes Fear, Hide (forest), Primal Instincts |
| Salamander Hunting Pack | missile infantry | 32 | 4160 | 80 | 0% | 55 | 70 | 25 | 22 | 28 | 12 + 34 flaming | - | - | 140 m, 80 + 17, explosion 15 + 2, 95 per 10 s, +26 vs large, flaming | Causes Fear, Hide (forest), Primal Instincts |
| Blessed Cold One Spear-Riders | melee cavalry | 48 | 7344 | 100 | 30% | 75 | 80 | 36 | 28 | 40 | 14 + 34 | +14 large | - | - | Causes Fear, Hide (forest), Predatory Fighter, Primal Instincts |
| Blessed Horned Ones | melee cavalry | 48 | 8448 | 100 | 30% | 85 | 78 | 60 | 40 | 43 | 19 + 41 | - | - | - | Causes Fear, Hide (forest), Predatory Fighter, Primal Instincts |
| Feral Cold Ones | melee cavalry | 32 | 5024 | 90 | 0% | 55 | 66 | 25 | 24 | 28 | 12 + 34 | - | - | - | Causes Fear, Hide (forest), Feral Rage I, Feral Rage II, Predatory Fighter, Primal Instincts |
| Cold One Riders | melee cavalry | 48 | 6480 | 90 | 30% | 75 | 66 | 31 | 28 | 32 | 15 + 35 | - | - | - | Causes Fear, Hide (forest), Predatory Fighter, Primal Instincts |
| Cold One Spear-Riders | melee cavalry | 48 | 6480 | 90 | 30% | 75 | 66 | 26 | 28 | 32 | 14 + 34 | +14 large | - | - | Causes Fear, Hide (forest), Predatory Fighter, Primal Instincts |
| Horned Ones | melee cavalry | 48 | 7440 | 100 | 30% | 85 | 78 | 45 | 34 | 43 | 19 + 41 | - | - | - | Causes Fear, Hide (forest), Predatory Fighter, Primal Instincts |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blessed Kroxigor | monstrous infantry | 16 | 9184 | 100 | 0% | 70 | 46 | 32 | 32 | 50 | 30 + 70 | +15 infantry | 15% missile | - | Causes Fear, Causes Terror, Hide (forest), Kroxigor, Siege Attacker, Predatory Fighter, Primal Instincts, Spawn-Kin |
| Blessed Ripperdactyl Riders | monstrous cavalry | 10 | 7160 | 65 | 0% | 65 | 90 flying | 55 | 25 | 52 | 32 + 94 | +15 infantry | 15% missile | - | Can Fly, Causes Fear, Devastating Flanker, Vanguard Deployment, Frenzy, Primal Instincts |
| Blessed Sacred Kroxigor | monstrous infantry | 16 | 10320 | 140 | 55% | 75 | 46 | 40 | 32 | 26 | 36 + 84 magical | - | 15% missile | - | 360 Missile Block, Causes Fear, Hide (forest), Kroxigor, Siege Attacker, Predatory Fighter, Primal Instincts, Spawn-Kin |
| Kroxigor | monstrous infantry | 16 | 8160 | 100 | 0% | 70 | 46 | 32 | 32 | 22 | 30 + 70 | +15 infantry | 15% missile | - | Causes Fear, Hide (forest), Kroxigor, Siege Attacker, Predatory Fighter, Primal Instincts, Spawn-Kin |
| Ripperdactyl Riders | monstrous cavalry | 10 | 6250 | 45 | 0% | 65 | 90 flying | 44 | 25 | 52 | 32 + 94 | +15 infantry | 15% missile | - | Can Fly, Causes Fear, Vanguard Deployment, Frenzy, Primal Instincts |
| Sacred Kroxigor | monstrous infantry | 16 | 8992 | 100 | 0% | 75 | 46 | 40 | 32 | 26 | 36 + 84 magical | - | 15% missile | - | Causes Fear, Hide (forest), Kroxigor, Siege Attacker, Predatory Fighter, Primal Instincts, Spawn-Kin |
| Blessed Ancient Salamander | monster | 1 | 7092 | 95 | 0% | 65 | 75 | 32 | 29 | 30 | 115 + 250 flaming | - | 15% missile | 160 m, 70 + 265, explosion 85 + 34, 378 per 10 s, flaming | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Wallbreaker, Aura of Immolation, Primal Instincts |
| Blessed Ancient Stegadon | monster | 5 | 11371 | 130 | 0% | 75 | 50 | 35 | 32 | 70 | 140 + 340 | +30 large | 15% missile | 115 m, 41 + 14, 550 per 10 s; 3 x javelin rider blessed: 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Fire Whilst Moving, Siege Attacker, Wallbreaker, Primal Instincts |
| Blessed Bastiladon (Solar Engine) | monster | 4 | 8715 | 155 | 0% | 65 | 40 | 22 | 28 | 34 | 90 + 160 | +15 infantry | 15% missile | 240 m, 301 + 129, explosion 154 + 66, 406 per 10 s, magical, flaming; 4 x javelin rider: 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Immune to Flanking, Perfect Vigour, Siege Attacker, Wallbreaker, Primal Instincts, Solar Engine |
| Blessed Carnosaur | monster | 1 | 8468 | 95 | 0% | 60 | 99 | 57 | 40 | 60 | 120 + 360 | +35 large | 15% missile, 50% spell | - | Causes Fear, Causes Terror, Siege Attacker, Frenzy, Predatory Fighter, Primal Instincts |
| Blessed Stegadon | monster | 5 | 10586 | 110 | 0% | 65 | 50 | 30 | 32 | 70 | 120 + 300 | +18 infantry | 15% missile | 400 m, 125 + 350, 396 per 10 s, +50 vs large; 5 x javelin rider: 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Perfect Vigour, Siege Attacker, Wallbreaker, Primal Instincts |
| Blessed Terradon Riders | monster | 10 | 4250 | 15 | 0% | 55 | 110 flying | 26 | 22 | 16 | 52 + 13 | +20 infantry | 15% missile | 90 m, 27 + 13, 67 per 10 s; with Daemonbane: 90 m, 27 + 13, 67 per 10 s, +15 vs large, magical; with Fireblood Toxin: 90 m, 27 + 13, explosion 3 + 1, 73 per 10 s, flaming; with Slow Death: 90 m, 27 + 13, 67 per 10 s; with Toadskin Essence: 90 m, 27 + 13, 67 per 10 s, +15 vs infantry | Can Fly, Causes Fear, Fire Whilst Moving, Vanguard Deployment, Woodsman, Drop Rocks, Primal Instincts |
| Blessed Terradon Riders (Fireleech Bolas) | monster | 10 | 4220 | 15 | 0% | 55 | 110 flying | 26 | 22 | 16 | 52 + 13 | - | 15% missile | 80 m, 11 + 4, explosion 27 + 11, 66 per 10 s, flaming | Can Fly, Causes Fear, Fire Whilst Moving, Vanguard Deployment, Woodsman, Drop Rocks, Primal Instincts |
| Terradon Riders | monster | 10 | 3720 | 15 | 0% | 55 | 90 flying | 26 | 22 | 16 | 52 + 13 | - | 15% missile | 90 m, 27 + 13, 67 per 10 s; with Daemonbane: 90 m, 27 + 13, 67 per 10 s, +15 vs large, magical; with Fireblood Toxin: 90 m, 27 + 13, explosion 3 + 1, 73 per 10 s, flaming; with Slow Death: 90 m, 27 + 13, 67 per 10 s; with Toadskin Essence: 90 m, 27 + 13, 67 per 10 s, +15 vs infantry | Can Fly, Causes Fear, Fire Whilst Moving, Vanguard Deployment, Woodsman, Drop Rocks, Primal Instincts |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Feral Bastiladon | monster | 1 | 7698 | 140 | 0% | 60 | 40 | 22 | 28 | 34 | 90 + 160 | +15 infantry | 15% missile | - | Causes Fear, Causes Terror, Immune to Flanking, Siege Attacker, Wallbreaker, Feral Rage I, Feral Rage II, Primal Instincts |
| Terradon Riders (Fireleech Bolas) | monster | 10 | 3720 | 15 | 0% | 55 | 90 flying | 26 | 22 | 16 | 52 + 13 | - | 15% missile | 80 m, 11 + 4, explosion 27 + 11, 66 per 10 s, flaming | Can Fly, Causes Fear, Fire Whilst Moving, Vanguard Deployment, Woodsman, Drop Rocks, Primal Instincts |
| Bastiladon (Ark of Sotek) | monster | 4 | 7730 | 140 | 0% | 65 | 40 | 22 | 28 | 34 | 90 + 160 | +15 infantry | 15% missile | 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Immune to Flanking, Siege Attacker, Wallbreaker, Ark of Sotek, Primal Instincts |
| Bastiladon (Revivification Crystal) | monster | 4 | 7730 | 140 | 0% | 65 | 40 | 22 | 28 | 34 | 90 + 160 | +15 infantry | 15% missile | 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Immune to Flanking, Siege Attacker, Wallbreaker, Primal Instincts, Revivification Crystal |
| Ancient Salamander | monster | 1 | 6168 | 95 | 0% | 65 | 75 | 32 | 29 | 30 | 115 + 250 flaming | - | 15% missile | 160 m, 70 + 265, explosion 85 + 34, 378 per 10 s, flaming | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Wallbreaker, Primal Instincts |
| Feral Stegadon | monster | 1 | 9040 | 110 | 0% | 60 | 50 | 30 | 32 | 70 | 120 + 300 | +18 infantry | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker, Feral Rage I, Feral Rage II, Primal Instincts |
| Bastiladon (Solar Engine) | monster | 4 | 7730 | 140 | 0% | 65 | 40 | 22 | 28 | 34 | 90 + 160 | +15 infantry | 15% missile | 240 m, 252 + 108, explosion 154 + 66, 362 per 10 s, magical, flaming; 4 x javelin rider: 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Immune to Flanking, Siege Attacker, Wallbreaker, Primal Instincts, Solar Engine |
| Stegadon | monster | 5 | 9244 | 110 | 0% | 65 | 50 | 30 | 32 | 70 | 120 + 300 | +18 infantry | 15% missile | 360 m, 125 + 350, 396 per 10 s, +50 vs large; 5 x javelin rider: 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker, Primal Instincts |
| Feral Carnosaur | monster | 1 | 7944 | 95 | 0% | 60 | 75 | 45 | 40 | 50 | 120 + 360 | +35 large | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Feral Rage I, Feral Rage II, Frenzy, Predatory Fighter, Primal Instincts |
| Feral Troglodon | monster | 1 | 7520 | 95 | 0% | 60 | 75 | 39 | 46 | 50 | 120 + 330 | - | 15% missile | 120 m, 100 + 320, explosion 140 + 80, 800 per 10 s, +150 vs large | Causes Fear, Causes Terror, Siege Attacker, Feral Rage I, Feral Rage II, Predatory Fighter, Primal Instincts |
| Coatl | monster | 1 | 7620 | 70 | 0% | 80 | 80 flying | 40 | 48 | 40 | 120 + 310 magical | - | 25% missile, 15% spell | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Wallbreaker, Lesser Chain Lightning, Master of the Sacred Places, Primal Instincts, Urannon's Thunderbolt |
| Ancient Stegadon | monster | 5 | 9894 | 130 | 0% | 75 | 50 | 26 | 32 | 70 | 140 + 340 | +18 infantry | 15% missile | 115 m, 41 + 14, 550 per 10 s; 3 x javelin rider: 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Fire Whilst Moving, Siege Attacker, Wallbreaker, Primal Instincts |
| Ancient Stegadon (Engine of the Gods) | monster | 5 | 9894 | 130 | 0% | 75 | 50 | 26 | 32 | 70 | 140 + 340 | +18 infantry | 15% missile | 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Fire Whilst Moving, Siege Attacker, Wallbreaker, Arcane Configuration, Burning Alignment, Portent of Warding, Primal Instincts |
| Feral Dread Saurian | monster | 1 | 14992 | 120 | 0% | 65 | 60 | 52 | 32 | 30 | 220 + 530 | - | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker, Feral Rage I, Feral Rage II, Predatory Fighter, Primal Instincts |
