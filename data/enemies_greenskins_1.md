# Greenskins as an opponent, part 1

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 1 of 2: `enemies_greenskins_1.md`, `enemies_greenskins_2.md`.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 25% Savage Orc Arrer Boyz, Savage Orc Big 'Uns, Savage Orc Boar Boy Big 'Uns, Savage Orc Boar Boyz, Savage Orc Great Shaman, Savage Orc Great Shaman on war boar, Savage Orc Great Shaman on wyvern, Savage Orcs, Wurrzag, Wurrzag on war boar
- missile: 35% Feral Hydra; 25% Azhag the Slaughterer on skullmuncha, Durkit's Squigs (Night Goblin Squig Hoppers), Feral Wyvern, Orc Warboss on wyvern, Stone Trolls; 15% Azhag the Slaughterer, Black Orc Big Boss, Black Orc Big Boss on war boar, Colossal Squig, Da Acid Burpa (Colossal Squig), Da Big Un (Rogue Idol), Giant, Giant River Troll Hag, Goblin Big Boss, Goblin Big Boss on giant spider, Goblin Big Boss on giant wolf, Goblin Big Boss on wolf chariot, Goblin Great Shaman, Goblin Great Shaman on arachnarok spider, Goblin Great Shaman on giant wolf, Goblin Great Shaman on wolf chariot, Gorbad Ironclaw, Gorbad Ironclaw on war boar, Grimgor Ironhide, Grom the Paunch, Mangler Squigs, Night Goblin Big Boss, Night Goblin Big Boss on great cave squig, Night Goblin Shaman, Night Goblin Warboss, Night Goblin Warboss on great cave squig, Orc Shaman, Orc Shaman on war boar, Orc Warboss, Orc Warboss on war boar, Orc Warboss on war boar chariot, Rogue Idol, Skarsnik, Snagla Grobspit
- spell: 25% Stone Trolls
- fire: 40% Lava Arachnarok Spider, Lava Spider Rider Archers
- ward: none
- Regeneration: Da Swamp Fings (River Trolls), Deff Creepers (Forest Goblin Spider Rider Archers), Feral Hydra, Giant River Troll Hag, Grom the Paunch, River Trolls, Stone Trolls, Trolls
  The ability also makes its owner 20% weaker to fire, on top of the values above.

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Goblins, Snotling Pump Wagons, Squig Herd
- tier 1: Goblin Archers, Goblin Wolf Rider Archers, Goblin Wolf Riders, Goblins (Spears), Orc Boyz, Orc Boyz (Spears), Savage Orcs
- tier 2: Forest Goblin Spider Rider Archers, Forest Goblin Spider Riders, Goblin Bolt Throwa, Goblin Rock Lobbers, Goblin Wolf Chariots, Mangler Squigs, Nasty Skulkers, Night Goblin Archers, Night Goblin Squig Hoppers, Night Goblins, Orc Arrer Boyz, Orc Big 'Uns, Orc Boar Boyz, Savage Orc Arrer Boyz, Savage Orc Boar Boyz, Snotling Pump Wagons (Flappas), Trolls
- tier 3: Black Orcs, Black Orcs (Great Weapons), Giant, Night Goblin Archers (Fanatics), Night Goblins (Fanatics), Orc Boar Boy Big 'Uns, Orc Boar Chariots, River Trolls, Savage Orc Big 'Uns, Savage Orc Boar Boy Big 'Uns, Snotling Pump Wagons (Spiky Rollers), Stone Trolls
- tier 4: Arachnarok Spider, Colossal Squig, Doom Diver Catapults
- tier 5: Arachnarok Spider (Flinger), Rogue Idol
- no ordinary building: landmark, ship, mechanic, script or battle only: Armoured Squig Hoppers, Feral Hydra, Feral Wyvern, Lava Arachnarok Spider, Lava Spider Rider Archers, Soopa-Squig!, Spider Hatchlings

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Goblins | melee infantry | 160 | 8960 | 25 | 35% | 50 | 33 | 24 | 24 | 12 | 20 + 6 | - | - | - | Expendable, Hide (forest) |
| Goblins (Spears) | melee infantry | 160 | 8960 | 25 | 35% | 50 | 33 | 18 | 28 | 8 | 17 + 6 | +9 large | - | - | Charge Defence vs. Large, Charge Reflection, Expendable, Hide (forest) |
| Night Goblins | melee infantry | 160 | 8960 | 15 | 35% | 44 | 35 | 26 | 24 | 14 | 20 + 7 | - | - | - | Expendable, Stalk, Vanguard Deployment |
| Orc Boyz | melee infantry | 120 | 9720 | 30 | 35% | 60 | 31 | 28 | 25 | 20 | 26 + 8 | - | - | - | Hide (forest) |
| Orc Boyz (Spears) | melee infantry | 120 | 9720 | 30 | 35% | 60 | 31 | 20 | 28 | 12 | 23 + 6 | +14 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest) |
| Nasty Skulkers | melee infantry | 160 | 8320 | 15 | 0% | 40 | 37 | 26 | 16 | 20 | 6 + 18 | - | - | - | Stalk, Vanguard Deployment, Opportunist Murderer, Smoke Bomb |
| Night Goblins (Fanatics) | melee infantry | 160 | 8960 | 15 | 35% | 44 | 35 | 26 | 24 | 14 | 20 + 7 | - | - | - | Expendable, Stalk, Vanguard Deployment, Spinning Loons |
| Savage Orcs | melee infantry | 120 | 9720 | 0 | 0% | 60 | 37 | 30 | 20 | 26 | 26 + 9 | - | 25% physical | - | Hide (forest), Frenzy |
| Orc Big 'Uns | melee infantry | 100 | 10800 | 50 | 0% | 68 | 31 | 38 | 28 | 27 | 29 + 13 | +8 large | - | - | Hide (forest) |
| Savage Orc Big 'Uns | melee infantry | 100 | 10800 | 0 | 0% | 68 | 37 | 40 | 25 | 34 | 29 + 13 | +8 large | 25% physical | - | Hide (forest), Frenzy |
| Black Orcs | melee infantry | 80 | 10800 | 110 | 55% | 72 | 29 | 34 | 42 | 30 | 34 + 14 | - | - | - | Hide (forest), Immune to Psychology, Immovable Bulwark |
| Black Orcs (Great Weapons) | melee infantry | 80 | 10800 | 110 | 0% | 72 | 29 | 38 | 32 | 36 | 14 + 36 | - | - | - | Hide (forest), Immune to Psychology, Unstoppable Choppas |
| Goblin Archers | missile infantry | 120 | 6120 | 25 | 0% | 40 | 33 | 10 | 15 | 5 | 21 + 3 | - | - | 115 m, 10 + 1, 14 per 10 s; with Dragon Breath: 115 m, 10 + 1, explosion 3 + 1, 19 per 10 s; with Eagle's Sight: 115 m, 10 + 1, 14 per 10 s, +6 vs infantry; with Harpy Teeth: 115 m, 8 + 1, 22 per 10 s; with Hollow Bone: 115 m, 10 + 1, 14 per 10 s, +6 vs large; with Phoenix Fire: 115 m, 13 + 1, 18 per 10 s, flaming | Expendable, Hide (forest) |
| Night Goblin Archers | missile infantry | 120 | 6480 | 15 | 0% | 40 | 35 | 15 | 20 | 9 | 20 + 7 | - | - | 115 m, 11 + 1, 15 per 10 s; with Dragon Breath: 115 m, 10 + 1, explosion 3 + 1, 19 per 10 s; with Eagle's Sight: 115 m, 10 + 1, 14 per 10 s, +6 vs infantry; with Harpy Teeth: 115 m, 10 + 1, 28 per 10 s; with Hollow Bone: 115 m, 10 + 1, 14 per 10 s, +6 vs large; with Phoenix Fire: 115 m, 13 + 1, 18 per 10 s, flaming | Expendable, Stalk, Vanguard Deployment |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Orc Arrer Boyz | missile infantry | 90 | 6930 | 30 | 0% | 55 | 31 | 23 | 14 | 10 | 26 + 8 | - | - | 140 m, 14 + 6, 18 per 10 s; with Stinkee Arrers: 140 m, 14 + 6, explosion 4 + 2, 24 per 10 s | Hide (forest) |
| Savage Orc Arrer Boyz | missile infantry | 90 | 6930 | 0 | 0% | 55 | 37 | 24 | 10 | 12 | 26 + 9 | - | 25% physical | 140 m, 14 + 6, 18 per 10 s | Hide (forest), Frenzy |
| Night Goblin Archers (Fanatics) | missile infantry | 120 | 6480 | 15 | 0% | 40 | 35 | 15 | 20 | 9 | 20 + 7 | - | - | 115 m, 11 + 1, 15 per 10 s; with Dragon Breath: 115 m, 10 + 1, explosion 3 + 1, 19 per 10 s; with Eagle's Sight: 115 m, 10 + 1, 14 per 10 s, +6 vs infantry; with Harpy Teeth: 115 m, 10 + 1, 28 per 10 s; with Hollow Bone: 115 m, 10 + 1, 14 per 10 s, +6 vs large; with Phoenix Fire: 115 m, 13 + 1, 18 per 10 s, flaming | Expendable, Stalk, Vanguard Deployment, Spinning Loons |
| Goblin Wolf Riders | melee cavalry | 80 | 4720 | 25 | 30% | 44 | 92 | 22 | 22 | 20 | 19 + 5 | - | - | - | Expendable, Hide (forest), Vanguard Deployment |
| Forest Goblin Spider Riders | melee cavalry | 60 | 5640 | 45 | 30% | 50 | 78 | 22 | 32 | 22 | 21 + 6 | - | - | - | Hide (forest), Strider, Vanguard Deployment |
| Armoured Squig Hoppers | melee cavalry | 60 | 5880 | 55 | 0% | 60 | 82 | 28 | 30 | 30 | 10 + 22 | +10 infantry | - | - | Hide (forest), Immune to Psychology, Squig, Vanguard Deployment |
| Night Goblin Squig Hoppers | melee cavalry | 60 | 6060 | 25 | 0% | 60 | 82 | 28 | 20 | 35 | 10 + 22 | +10 infantry | - | - | Hide (forest), Immune to Psychology, Squig, Vanguard Deployment |
| Orc Boar Boyz | melee cavalry | 60 | 6840 | 65 | 30% | 60 | 70 | 22 | 24 | 48 | 10 + 20 | - | - | - | Hide (forest) |
| Savage Orc Boar Boyz | melee cavalry | 60 | 6840 | 35 | 0% | 60 | 70 | 26 | 20 | 56 | 10 + 20 | - | 25% physical | - | Hide (forest), Frenzy |
| Orc Boar Boy Big 'Uns | melee cavalry | 60 | 7920 | 85 | 0% | 68 | 70 | 22 | 26 | 50 | 9 + 23 | +12 large | - | - | Hide (forest) |
| Savage Orc Boar Boy Big 'Uns | melee cavalry | 60 | 7920 | 35 | 0% | 68 | 70 | 28 | 22 | 58 | 12 + 24 | +5 large | 25% physical | - | Hide (forest), Frenzy |
| Goblin Wolf Rider Archers | missile cavalry | 80 | 4560 | 25 | 0% | 38 | 92 | 15 | 14 | 12 | 21 + 3 | - | - | 100 m, 10 + 1, 14 per 10 s; with Dragon Breath: 100 m, 10 + 1, explosion 3 + 1, 19 per 10 s; with Eagle's Sight: 100 m, 10 + 1, 14 per 10 s, +6 vs infantry; with Harpy Teeth: 100 m, 10 + 1, 28 per 10 s; with Hollow Bone: 100 m, 10 + 1, 14 per 10 s, +6 vs large; with Phoenix Fire: 100 m, 13 + 1, 18 per 10 s, flaming | Expendable, Fire Whilst Moving, Hide (forest), Vanguard Deployment |
| Forest Goblin Spider Rider Archers | missile cavalry | 60 | 5100 | 45 | 0% | 44 | 78 | 15 | 22 | 14 | 20 + 6 | - | - | 100 m, 9 + 2, 14 per 10 s; with Dragon Breath: 100 m, 9 + 2, explosion 3 + 1, 19 per 10 s; with Eagle's Sight: 100 m, 9 + 2, 14 per 10 s, +6 vs infantry; with Harpy Teeth: 100 m, 9 + 2, 28 per 10 s; with Hollow Bone: 100 m, 9 + 2, 14 per 10 s, +6 vs large; with Phoenix Fire: 100 m, 12 + 2, 18 per 10 s, flaming | Fire Whilst Moving, Hide (forest), Strider, Vanguard Deployment |
| Lava Spider Rider Archers | missile cavalry | 60 | 5100 | 45 | 0% | 50 | 78 | 15 | 22 | 14 | 13 + 14 flaming | - | 40% fire | 100 m, 5 + 6, 14 per 10 s, flaming | Fire Whilst Moving, Hide (forest), Strider, Vanguard Deployment |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Goblin Wolf Chariots | chariot | 36 | 6816 | 45 | 0% | 45 | 90 | 16 | 20 | 38 | 18 + 6 | +12 infantry | - | 115 m, 26 + 4, 50 per 10 s | Fire Whilst Moving, Hide (forest) |
| Snotling Pump Wagons | chariot | 24 | 5088 | 50 | 0% | 50 | 60 | 20 | 22 | 30 | 10 + 15 | +15 infantry | - | 55 m, 1 + 0, explosion 10 + 5, 27 per 10 s, cannot aim at flying units | Expendable, Hide (forest), Pump Harder Ladz! |
| Snotling Pump Wagons (Flappas) | chariot | 24 | 5088 | 50 | 0% | 55 | 70 | 26 | 24 | 45 | 10 + 15 | +15 infantry | - | 55 m, 1 + 0, explosion 10 + 5, 27 per 10 s, cannot aim at flying units | Expendable, Hide (forest), Strider, Pump Harder Ladz! |
| Orc Boar Chariots | chariot | 8 | 5736 | 80 | 0% | 60 | 70 | 30 | 26 | 72 | 10 + 32 | +18 infantry | - | - | Hide (forest) |
| Snotling Pump Wagons (Spiky Rollers) | chariot | 24 | 6288 | 60 | 0% | 60 | 60 | 30 | 22 | 35 | 12 + 23 | +15 infantry | - | 55 m, 1 + 0, explosion 10 + 5, 27 per 10 s, cannot aim at flying units | Causes Fear, Expendable, Hide (forest), Pump Harder Ladz! |
| Spider Hatchlings | war beast | 60 | 4380 | 45 | 0% | 50 | 76 | 22 | 20 | 19 | 18 + 5 | - | - | - | Expendable, Hide (forest), Strider |
| Squig Herd | war beast | 40 | 5520 | 50 | 0% | 36 | 58 | 26 | 20 | 40 | 9 + 24 | +11 infantry | - | - | Hide (forest), Immune to Psychology, Squig, Feral Rage I, Feral Rage II, Squigs Go Wild |
| Soopa-Squig! | war beast | 1 | 668 | 50 | 0% | 36 | 58 | 26 | 20 | 40 | 9 + 24 | +11 infantry | - | - | Hide (forest), Squig, Unbreakable, Squigs Go Boom |
| Trolls | monstrous infantry | 16 | 7904 | 40 | 0% | 45 | 54 | 34 | 32 | 24 | 30 + 70 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Regeneration |
| River Trolls | monstrous infantry | 16 | 7904 | 40 | 0% | 45 | 54 | 34 | 40 | 30 | 35 + 70 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Overwhelming Odour, Regeneration |
| Stone Trolls | monstrous infantry | 16 | 7904 | 70 | 0% | 45 | 54 | 36 | 32 | 34 | 40 + 80 | - | 25% missile, 25% spell | - | Causes Fear, Hide (forest), Siege Attacker, Regeneration |
| Mangler Squigs | monster | 4 | 6392 | 40 | 0% | 55 | 82 | 40 | 22 | 65 | 40 + 100 | +20 infantry | 15% missile | - | Hide (forest), Immune to Psychology, Squig, Unbreakable, Feral Rage I, Feral Rage II, Force of Total Destruction |
| Feral Wyvern | monster | 1 | 6640 | 60 | 0% | 60 | 110 flying | 44 | 28 | 80 | 150 + 300 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Feral Rage I, Feral Rage II |
| Colossal Squig | monster | 1 | 8654 | 60 | 0% | 65 | 90 | 52 | 28 | 75 | 120 + 340 | +20 infantry | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Squig, Blow Apart, Feral Rage I, Feral Rage II |
