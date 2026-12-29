# The Empire as an opponent, part 1

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 1 of 2: `enemies_empire_1.md`, `enemies_empire_2.md`.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 25% Hammer of the Witches (Great Cannons)
- missile: 25% Balthasar Gelt, Balthasar Gelt on barded warhorse, Balthasar Gelt on imperial pegasus, Elspeth von Draken on carmine dragon; 15% 77 entries, see the tables
- spell: 40% Volkmar the Grim on war altar of sigmar; 35% Jorek Grimm, Obsinite Gyrocopters; 25% Balthasar Gelt, Balthasar Gelt on barded warhorse, Balthasar Gelt on imperial pegasus, Hertwig van Hal, Knights of the Blazing Sun, Volkmar the Grim, Volkmar the Grim on barded warhorse, Witch Hunter
- fire: none
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Archers, Spearmen
- tier 1: Free Company Militia, Pistoliers, Spearmen (Shields), Swordsmen
- tier 2: Crossbowmen, Empire Knights, Flagellants, Halberdiers, Handgunners, Hunting Hounds, Mortars, Outriders, War Wagons, Warriors of Ulric
- tier 3: Great Cannons, Greatswords, Hochland Long Rifles, Huntsmen, Knights Panther, Knights of the Black Rose, Knights of the Blazing Sun, Knights of the White Wolf, Nuln Ironsides, Outriders (Grenade Launchers), Reiksguard, War Wagons (Mortars), Wolf-kin
- tier 4: Demigryph Knights, Demigryph Knights (Halberds), Helblaster Volley Guns, Helstorm Rocket Battery, Land Ship, Teutogen Guard
- tier 5: Celestial Hurricanum, Luminark of Hysh, Steam Tank, Steam Tank (Volley Gun)
- no ordinary building: landmark, ship, mechanic, script or battle only: Amethyst Helstorm Rocket Battery, Amethyst Ironsides, Amethyst Land Ship, Amethyst Outriders, Carroburg Greatswords (Greatswords), Eldred's Guard (Spearmen, Shields), Gunderman's Surefires (Handgunners), Knights of Morr (Empire Knights), Knights of the Everlasting Light (Empire Knights), Nordland Mariners (Halberdiers), Obsinite Gyrocopters, Sootson's Guns (Mortars), Stir River Patrol (Crossbowmen), Swords of Ulric (Swordsmen), The Bordermen (Outriders, Grenade Launchers), The Emperor's Wrath (Steam Tank), The Noble Sons Abroad (Pistoliers), The Stubborn Bulls (Empire Knights, Greatswords)

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spearmen | melee infantry | 120 | 8280 | 30 | 0% | 60 | 30 | 20 | 34 | 4 | 19 + 6 | +15 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest) |
| Spearmen (Shields) | melee infantry | 120 | 8280 | 30 | 35% | 60 | 30 | 20 | 42 | 4 | 19 + 6 | +15 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest) |
| Swordsmen | melee infantry | 120 | 8280 | 30 | 35% | 60 | 30 | 32 | 32 | 14 | 21 + 7 | - | - | - | Hide (forest) |
| Warriors of Ulric | melee infantry | 120 | 7920 | 30 | 0% | 60 | 36 | 34 | 21 | 18 | 23 + 7 | +6 infantry | - | - | Hide (forest), Crush the Weak |
| Halberdiers | melee infantry | 120 | 8760 | 30 | 0% | 70 | 30 | 26 | 42 | 8 | 8 + 20 | +16 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest) |
| Swords of Ulric (Swordsmen) | melee infantry | 120 | 8280 | 30 | 35% | 60 | 30 | 34 | 32 | 18 | 23 + 8 | - | - | - | Causes Fear, Hide (forest), Frenzy |
| Eldred's Guard (Spearmen, Shields) | melee infantry | 120 | 8280 | 70 | 60% | 60 | 30 | 20 | 42 | 4 | 19 + 6 | +15 large | - | - | Charge Reflection, Encourage, Expert Charge Defence, Hide (forest) |
| Flagellants | melee infantry | 120 | 8760 | 0 | 0% | 100 | 36 | 32 | 12 | 28 | 25 + 8 | - | - | - | Hide (forest), Unbreakable, Frenzy, Strength of the Penitent |
| Nordland Mariners (Halberdiers) | melee infantry | 120 | 8760 | 30 | 0% | 70 | 36 | 30 | 46 | 8 | 8 + 20 | +16 large | - | - | Charge Reflection, Expert Charge Defence, Hide (forest), Rowdy |
| Wolf-kin | melee infantry | 120 | 8760 | 30 | 0% | 75 | 36 | 39 | 28 | 28 | 12 + 27 | - | - | - | Hide (forest), Crush the Weak, Frenzy |
| Greatswords | melee infantry | 120 | 9120 | 95 | 0% | 75 | 28 | 32 | 30 | 18 | 10 + 25 | +14 infantry | - | - | Hide (forest) |
| Carroburg Greatswords (Greatswords) | melee infantry | 120 | 9120 | 95 | 0% | 100 | 28 | 32 | 30 | 18 | 10 + 25 | +14 infantry | - | - | Hide (forest), Unbreakable, Bathed in Blood |
| Teutogen Guard | melee infantry | 80 | 9840 | 95 | 0% | 80 | 28 | 43 | 46 | 16 | 15 + 32 | - | - | - | Expert Charge Defence, Hide (forest), Immune to Psychology, Crush the Weak |
| Archers | missile infantry | 90 | 6210 | 20 | 0% | 50 | 33 | 14 | 17 | 4 | 21 + 3 | - | - | 130 m, 17 + 2, 19 per 10 s | Hide (forest) |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Free Company Militia | missile infantry | 120 | 7320 | 25 | 0% | 55 | 36 | 28 | 25 | 14 | 21 + 7 | - | - | 90 m, 12 + 2, 16 per 10 s; with Blessed Bullets: 90 m, 4 + 10, 16 per 10 s, magical | Fire Whilst Moving, Hide (forest), Vanguard Deployment |
| Crossbowmen | missile infantry | 90 | 6210 | 20 | 0% | 50 | 33 | 14 | 17 | 4 | 21 + 3 | - | - | 160 m, 18 + 6, 18 per 10 s | Hide (forest) |
| Handgunners | missile infantry | 90 | 6210 | 20 | 0% | 50 | 33 | 16 | 17 | 4 | 21 + 3 | - | - | 145 m, 5 + 17, 17 per 10 s | Hide (forest) |
| Huntsmen | missile infantry | 90 | 6210 | 25 | 0% | 55 | 36 | 16 | 17 | 4 | 21 + 3 | - | - | 160 m, 16 + 4, 18 per 10 s, +8 vs large; with Double Shot: 160 m, 9 + 3, 22 per 10 s, +8 vs large | Fire Whilst Moving, Stalk, Vanguard Deployment, Woodsman |
| Stir River Patrol (Crossbowmen) | missile infantry | 90 | 6210 | 20 | 0% | 50 | 33 | 14 | 17 | 4 | 21 + 3 | - | - | 160 m, 20 + 6, 20 per 10 s, flaming | Hide (forest), Vanguard Deployment |
| Gunderman's Surefires (Handgunners) | missile infantry | 90 | 6210 | 20 | 0% | 50 | 33 | 28 | 25 | 4 | 21 + 3 | - | - | 160 m, 5 + 17, 17 per 10 s | Hide (forest), Stalk, Vanguard Deployment |
| Nuln Ironsides | missile infantry | 60 | 6240 | 60 | 0% | 65 | 33 | 32 | 26 | 12 | 21 + 7 | - | - | 145 m, 5 + 17, 31 per 10 s | Hide (forest), Blackpowder Discipline |
| Hochland Long Rifles | missile infantry | 32 | 3840 | 20 | 0% | 60 | 33 | 18 | 20 | 4 | 21 + 3 | - | - | 260 m, 7 + 30, 28 per 10 s | Hide (forest), Snipe |
| Amethyst Ironsides | missile infantry | 60 | 6240 | 90 | 0% | 70 | 33 | 32 | 32 | 14 | 21 + 7 | - | - | 145 m, 5 + 17, 31 per 10 s, magical | Causes Fear, Hide (forest), Blackpowder Discipline |
| Empire Knights | melee cavalry | 60 | 6480 | 110 | 30% | 70 | 78 | 26 | 30 | 48 | 21 + 9 | - | - | - | Hide (forest) |
| Amethyst Outriders | melee cavalry | 60 | 6960 | 110 | 0% | 75 | 84 | 26 | 30 | 32 | 21 + 3 | - | - | 100 m, 10 + 2, explosion 34 + 15, 61 per 10 s, magical, cannot aim at flying units; with Spirit Leech: 100 m, 10 + 2, explosion 34 + 18, 64 per 10 s, magical, cannot aim at flying units | Causes Fear, Fire Whilst Moving, Hide (forest), Vanguard Deployment |
| Knights of the Everlasting Light (Empire Knights) | melee cavalry | 60 | 6480 | 110 | 55% | 70 | 78 | 26 | 34 | 48 | 21 + 9 magical | - | - | - | Hide (forest), Blinding Radiance |
| The Stubborn Bulls (Empire Knights, Greatswords) | melee cavalry | 60 | 6480 | 110 | 0% | 80 | 78 | 32 | 32 | 34 | 14 + 38 | - | - | - | Hide (forest), Immune to Psychology |
| Knights of Morr (Empire Knights) | melee cavalry | 60 | 6480 | 120 | 55% | 70 | 78 | 30 | 30 | 48 | 21 + 9 | - | - | - | Causes Fear, Causes Terror, Hide (forest), Stern Resolve |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reiksguard | melee cavalry | 60 | 6960 | 120 | 30% | 75 | 78 | 34 | 31 | 62 | 28 + 12 | - | - | - | Hide (forest) |
| Knights of the Blazing Sun | melee cavalry | 60 | 6960 | 100 | 30% | 70 | 78 | 40 | 26 | 78 | 29 + 13 flaming | - | 25% spell | - | Hide (forest) |
| Knights of the White Wolf | melee cavalry | 60 | 6960 | 100 | 0% | 75 | 78 | 39 | 40 | 35 | 18 + 35 | - | - | - | Hide (forest), Immune to Psychology, Crush the Weak |
| Knights Panther | melee cavalry | 60 | 7200 | 110 | 30% | 75 | 78 | 42 | 44 | 60 | 30 + 10 | +9 large | - | - | Hide (forest), Immune to Psychology |
| Knights of the Black Rose | melee cavalry | 60 | 7560 | 120 | 30% | 75 | 78 | 36 | 50 | 34 | 28 + 12 | +8 infantry | - | - | Hide (forest), Immune to Psychology |
| Pistoliers | missile cavalry | 60 | 4560 | 30 | 0% | 50 | 90 | 20 | 14 | 20 | 21 + 3 | - | - | 80 m, 13 + 2, 33 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment |
| Outriders | missile cavalry | 60 | 5340 | 30 | 0% | 50 | 84 | 18 | 14 | 12 | 21 + 3 | - | - | 115 m, 2 + 6, 37 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment |
| The Noble Sons Abroad (Pistoliers) | missile cavalry | 60 | 4560 | 50 | 0% | 50 | 90 | 26 | 24 | 30 | 21 + 3 | - | - | 80 m, 15 + 4, 42 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Extra Reload |
| Outriders (Grenade Launchers) | missile cavalry | 48 | 4368 | 30 | 0% | 50 | 84 | 18 | 14 | 12 | 21 + 3 | - | - | 100 m, 10 + 2, explosion 34 + 15, 61 per 10 s, cannot aim at flying units | Fire Whilst Moving, Hide (forest), Vanguard Deployment |
| The Bordermen (Outriders, Grenade Launchers) | missile cavalry | 60 | 5460 | 30 | 0% | 50 | 84 | 18 | 14 | 12 | 21 + 3 | - | - | 100 m, 4 + 8, explosion 15 + 34, 61 per 10 s, cannot aim at flying units | Fire Whilst Moving, Hide (forest), Vanguard Deployment |
| War Wagons | chariot | 24 | 4800 | 80 | 0% | 65 | 60 | 18 | 12 | 29 | 20 + 6 | - | - | 130 m, 5 + 25, 300 per 10 s | Fire Whilst Moving, Hide (forest) |
| War Wagons (Mortars) | chariot | 8 | 4672 | 80 | 0% | 65 | 60 | 18 | 12 | 29 | 20 + 6 | - | - | 380 m, 100 + 30, explosion 60 + 16, 108 per 10 s | Hide (forest), Siege Attacker |
| Celestial Hurricanum | chariot | 2 | 6468 | 55 | 0% | 70 | 50 | 30 | 25 | 22 | 140 + 70 magical | - | - | - | Encourage, Lightning Strike, Locus of Azyr, Meteor Strike, Portents of Battle, Raging Tornado |
| Luminark of Hysh | chariot | 2 | 4648 | 60 | 0% | 60 | 50 | 12 | 8 | 18 | 20 + 6 | - | - | 320 m, 495 + 855, explosion 270 + 630, 2045 per 10 s, magical, flaming | Siege Attacker, Aura of Protection, Locus of Hysh |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Land Ship | chariot | 23 | 10210 | 90 | 0% | 100 | 50 | 24 | 18 | 80 | 50 + 160 | +10 infantry | - | 340 m, 75 + 330, 405 per 10 s; 1 x land ship hochland: 260 m, 40 + 80, 92 per 10 s; 16 x land ship repeater: 130 m, 4 + 16, 171 per 10 s | Causes Fear, Fire Whilst Moving, Siege Attacker, Unbreakable, Abandon Ship!, Full Power! |
| Amethyst Land Ship | chariot | 23 | 10210 | 90 | 0% | 100 | 50 | 24 | 18 | 80 | 50 + 160 magical | +10 infantry | - | 340 m, 75 + 330, 405 per 10 s, magical; 1 x land ship cannon culverin: 340 m, 75 + 330, 405 per 10 s; 1 x land ship hochland: 260 m, 40 + 80, 92 per 10 s; 16 x land ship repeater morr: 130 m, 8 + 28, 309 per 10 s, magical | Causes Fear, Causes Terror, Fire Whilst Moving, Siege Attacker, Unbreakable, Abandon Ship!, Full Power! |
| Steam Tank | chariot | 3 | 9102 | 160 | 70% | 100 | 40 | 36 | 20 | 80 | 70 + 180 | +15 infantry | - | 380 m, 95 + 370, 465 per 10 s; 1 x steam tank engineer commander pistol: 90 m, 33 + 117, 375 per 10 s, magical; 1 x steam tank steam gun: 70 m, 20 + 5, explosion 44 + 12, 135 per 10 s | Causes Fear, Causes Terror, Directional Shield, Fire Whilst Moving, Siege Attacker, Unbreakable |
| Steam Tank (Volley Gun) | chariot | 3 | 9102 | 160 | 70% | 100 | 40 | 36 | 20 | 80 | 70 + 180 | +15 infantry | - | 250 m, 45 + 143, 940 per 10 s; 1 x steam tank engineer commander pistol: 90 m, 33 + 117, 375 per 10 s, magical; 1 x steam tank steam gun: 70 m, 20 + 5, explosion 44 + 12, 135 per 10 s | Causes Fear, Causes Terror, Directional Shield, Fire Whilst Moving, Siege Attacker, Unbreakable |
| The Emperor's Wrath (Steam Tank) | chariot | 3 | 9102 | 160 | 70% | 100 | 40 | 36 | 20 | 80 | 70 + 180 | +15 infantry | - | 380 m, 120 + 380, 455 per 10 s; 1 x steam tank steam gun burnt: 70 m, 20 + 5, explosion 44 + 12, 135 per 10 s; 1 x steam tank engineer commander pistol: 90 m, 33 + 117, 375 per 10 s, magical | Causes Fear, Causes Terror, Directional Shield, Fire Whilst Moving, Siege Attacker, Unbreakable, Emergency Vent, Kaboom! |
| Hunting Hounds | war beast | 80 | 6000 | 15 | 0% | 42 | 95 | 28 | 20 | 22 | 16 + 4 | - | 15% missile | - | Hide (forest), Strider, Vanguard Deployment |
| Demigryph Knights | monstrous cavalry | 32 | 7456 | 125 | 30% | 80 | 75 | 40 | 38 | 60 | 20 + 40 | - | - | - | Causes Fear, Hide (forest) |
| Demigryph Knights (Halberds) | monstrous cavalry | 32 | 7456 | 125 | 0% | 80 | 75 | 34 | 36 | 48 | 18 + 38 | +25 large | - | - | Causes Fear, Hide (forest) |
| Obsinite Gyrocopters | warmachine | 12 | 4488 | 120 | 0% | 70 | 100 flying | 30 | 15 | 25 | 38 + 12 | - | 35% spell | 100 m, 10 + 20, explosion 2 + 4, 45 per 10 s | Can Fly, Gyrocopter Bomb |
| Mortars | warmachine | 44 | 4356 | 20 | 0% | 50 | 30 | 10 | 6 | 5 | 21 + 3 | - | - | 380 m, 100 + 30, explosion 60 + 16, 108 per 10 s | Cannot Run, Siege Attacker |
| Great Cannons | warmachine | 44 | 4356 | 20 | 0% | 50 | 30 | 10 | 6 | 5 | 21 + 3 | - | - | 450 m, 88 + 352, 200 per 10 s; with Grapeshot: 450 m, 88 + 352, 200 per 10 s; with Grapeshot: 200 m, 20 + 90, 250 per 10 s | Cannot Run, Siege Attacker |
| Sootson's Guns (Mortars) | warmachine | 44 | 4356 | 20 | 0% | 50 | 30 | 10 | 6 | 5 | 21 + 3 | - | - | 380 m, 105 + 35, explosion 60 + 16, 114 per 10 s, magical, flaming | Cannot Run, Siege Attacker |
| Amethyst Helstorm Rocket Battery | warmachine | 44 | 4356 | 20 | 0% | 50 | 30 | 10 | 6 | 5 | 21 + 3 | - | - | 480 m, 15 + 35, explosion 11 + 25, 152 per 10 s, magical | Cannot Run, Siege Attacker |
| Helblaster Volley Guns | warmachine | 44 | 4356 | 20 | 0% | 50 | 30 | 10 | 6 | 5 | 21 + 3 | - | - | 290 m, 18 + 57, 675 per 10 s | Cannot Run, Siege Attacker |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Helstorm Rocket Battery | warmachine | 44 | 4356 | 20 | 0% | 50 | 30 | 10 | 6 | 5 | 21 + 3 | - | - | 480 m, 30 + 70, explosion 22 + 51, 305 per 10 s | Cannot Run, Siege Attacker |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grundel's Defenders (Spearmen, Shields) | melee infantry | 120 | 8280 | 30 | 35% | 70 | 30 | 27 | 52 | 4 | 19 + 6 | +15 large | - | - | Charge Reflection, Expert Charge Defence, Hide (forest), Immune to Psychology, Rear-Guardian |
| Sigmar's Sons (Swordsmen) | melee infantry | 120 | 8880 | 30 | 35% | 100 | 30 | 41 | 41 | 20 | 23 + 7 | - | - | - | Hide (forest), Unbreakable |
| The Tattersouls (Flagellants) | melee infantry | 160 | 11680 | 0 | 0% | 100 | 36 | 41 | 17 | 28 | 25 + 8 | - | - | - | Hide (forest), Unbreakable, Frenzy, Strength of the Penitent |
| Order of the Axe (Teutogen Guard) | melee infantry | 80 | 9840 | 95 | 0% | 90 | 28 | 53 | 58 | 16 | 15 + 32 | +10 infantry | - | - | Expert Charge Defence, Hide (forest), Immune to Psychology, Crush the Weak |
| Deathjacks (Archers) | missile infantry | 90 | 6210 | 20 | 0% | 60 | 33 | 19 | 23 | 4 | 21 + 3 | - | - | 130 m, 17 + 2, 23 per 10 s | Hide (forest), Snipe, Stalk, Vanguard Deployment |
| Stirland's Revenge (Free Company Militia) | missile infantry | 120 | 7320 | 25 | 0% | 65 | 36 | 36 | 32 | 14 | 21 + 7 | - | - | 90 m, 2 + 14, 22 per 10 s; with Blessed Bullets: 90 m, 2 + 14, 22 per 10 s, magical | Fire Whilst Moving, Immune to Psychology, Stalk, Vanguard Deployment |
| The Silver Bullets (Handgunners) | missile infantry | 90 | 6210 | 20 | 0% | 60 | 33 | 22 | 23 | 4 | 21 + 3 | - | - | 150 m, 4 + 18, 21 per 10 s, magical | Hide (forest), Stalk |
| The White Wolves (Huntsmen) | missile infantry | 90 | 6210 | 25 | 0% | 65 | 36 | 36 | 32 | 14 | 21 + 7 | - | - | 160 m, 16 + 4, 22 per 10 s, +8 vs large; with Double Shot: 160 m, 9 + 3, 27 per 10 s, +8 vs large | Encourage, Fire Whilst Moving, Immune to Psychology, Stalk, Vanguard Deployment, Woodsman |
| The Hergig Jaegerkorps (Hochland Long Rifles) | missile infantry | 32 | 3840 | 60 | 0% | 70 | 33 | 24 | 27 | 4 | 21 + 3 | - | - | 260 m, 7 + 30, 35 per 10 s | Hide (forest), Snipe, Blackpowder Discipline |
| Zintler's Reiksguard (Reiksguard) | melee cavalry | 60 | 6960 | 120 | 30% | 85 | 78 | 43 | 39 | 62 | 28 + 12 | - | - | - | Hide (forest), Immune to Psychology, Vanguard Deployment |
| Fellwolf Brotherhood (Knights of the White Wolf) | melee cavalry | 60 | 6960 | 100 | 0% | 85 | 78 | 49 | 50 | 35 | 18 + 35 | - | - | - | Hide (forest), Immune to Psychology, Unyielding Assault, Berserk, Crush the Weak |
| Templehof Luminark (Luminark of Hysh) | chariot | 2 | 4648 | 60 | 0% | 70 | 50 | 17 | 12 | 18 | 20 + 6 | - | - | 320 m, 495 + 855, explosion 270 + 630, 2494 per 10 s, magical, flaming | Encourage, Siege Attacker, Aura of Protection, Locus of Hysh, Net of Amyntok |
| The Black Lions (War Wagons, Helblasters) | chariot | 8 | 4672 | 80 | 0% | 75 | 60 | 24 | 17 | 29 | 20 + 6 | - | - | 250 m, 18 + 57, 823 per 10 s | Hide (forest), Siege Attacker |
| The Wonder of the Age (Land Ship) | chariot | 22 | 10210 | 90 | 0% | 100 | 50 | 31 | 24 | 80 | 50 + 160 | +10 infantry | - | 340 m, 75 + 330, 494 per 10 s; 14 x land ship grenade launcher: 100 m, 60 + 12, explosion 34 + 15, 148 per 10 s, cannot aim at flying units; 1 x land ship hochland: 260 m, 40 + 80, 113 per 10 s; 1 x land ship mortar: 380 m, 150 + 60, explosion 60 + 16, 184 per 10 s | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Siege Attacker, Unbreakable, Abandon Ship!, Full Power! |
