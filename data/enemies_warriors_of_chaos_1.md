# Warriors of Chaos as an opponent, part 1

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 1 of 2: `enemies_warriors_of_chaos_1.md`, `enemies_warriors_of_chaos_2.md`.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 25% Daemon Prince of Slaanesh, Sarthorael the Everwatcher; 20% Chaos Lord of Slaanesh on daemonic steed, Chaos Sorcerer Lord of Slaanesh (Shadows) on daemonic steed, Chaos Sorcerer Lord of Slaanesh (Slaanesh) on daemonic steed, Chaos Sorcerer of Slaanesh (Shadows) on daemonic steed, Chaos Sorcerer of Slaanesh (Slaanesh) on daemonic steed, Daemon Prince, Daemon Prince of Khorne, Daemon Prince of Nurgle, Daemon Prince of Tzeentch, Exalted Hero of Slaanesh on daemonic steed, Wyrd Spawn (Chaos Spawn); 10% Archaon the Everchosen, Archaon the Everchosen on dorghar, Bane of Wittengast (Giant Spined Chaos Beast), The Repugnauts of Brass Keep (Putrid Blightkings, Dual Axes); 5% Chaos Chariots of Slaanesh, Chaos Knights of Slaanesh, Chaos Knights of Slaanesh (Lances), Chaos Lord of Slaanesh, Chaos Lord of Slaanesh on chaos chariot, Chaos Lord of Slaanesh on chaos steed, Chaos Sorcerer Lord of Slaanesh (Shadows), Chaos Sorcerer Lord of Slaanesh (Shadows) on chaos steed, Chaos Sorcerer Lord of Slaanesh (Shadows) on warshrine, Chaos Sorcerer Lord of Slaanesh (Slaanesh), Chaos Sorcerer Lord of Slaanesh (Slaanesh) on chaos steed, Chaos Sorcerer Lord of Slaanesh (Slaanesh) on warshrine, Chaos Sorcerer of Slaanesh (Shadows), Chaos Sorcerer of Slaanesh (Shadows) on chaos steed, Chaos Sorcerer of Slaanesh (Shadows) on warshrine, Chaos Sorcerer of Slaanesh (Slaanesh), Chaos Sorcerer of Slaanesh (Slaanesh) on chaos steed, Chaos Sorcerer of Slaanesh (Slaanesh) on warshrine, Chaos Warriors of Slaanesh, Chaos Warriors of Slaanesh (Hellscourges), Chaos Warshrine of Slaanesh, Chosen of Slaanesh, Chosen of Slaanesh (Hellscourges), Exalted Hero of Slaanesh, Exalted Hero of Slaanesh on chaos chariot, Exalted Hero of Slaanesh on chaos steed, Forsaken of Slaanesh, Marauder Horsemen of Slaanesh, Marauders of Slaanesh, Marauders of Slaanesh (Hellscourges), Mirror Guard (Chaos Warriors), Prince Sigvald the Magnificent, The Sibilant Slaughtercade (Chaos Chariots)
- missile: 25% Basilisk, Chaos Lord on chaos dragon, Chaos Sorcerer Lord (Death) on chaos dragon, Chaos Sorcerer Lord (Fire) on chaos dragon, Chaos Sorcerer Lord (Metal) on chaos dragon, Chaos Sorcerer Lord (Shadows) on chaos dragon, Dragon Ogre Shaggoth, Dragon Ogres, Flayerkin, Kholek Suneater, Summoners of Rage (Dragon Ogres); 15% 135 entries, see the tables
- spell: 35% Chaos Chariots of Khorne, Chaos Knights of Khorne, Chaos Knights of Khorne (Lances), Chaos Lord of Khorne, Chaos Lord of Khorne on barded chaos steed, Chaos Lord of Khorne on gorebeast chariot, Chaos Lord of Khorne on juggernaut, Chaos Warshrine of Khorne, Chosen of Khorne, Chosen of Khorne (Dual Weapons), Daemon Prince of Khorne, Exalted Hero of Khorne, Exalted Hero of Khorne on chaos steed, Exalted Hero of Khorne on gorebeast chariot, Exalted Hero of Khorne on juggernaut, Forsaken of Khorne, Marauder Horsemen of Khorne (Throwing Axes), Marauders of Khorne, Marauders of Khorne (Dual Weapons), The Slaughtergard (Chosen of Khorne, Halberds)
- fire: none
- ward: none
- Regeneration: Bane of Wittengast (Giant Spined Chaos Beast), Chaos Trolls, Chaos Trolls (Armoured), Giant Spined Chaos Beast, Morbidex Twiceborn, Morbidex Twiceborn on tripletongue
  The ability also makes its owner 20% weaker to fire, on top of the values above.

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- no ordinary building: landmark, ship, mechanic, script or battle only: Aspiring Champions, Basilisk, Chaos Chariots, Chaos Chariots of Khorne, Chaos Chariots of Nurgle, Chaos Chariots of Slaanesh, Chaos Chariots of Tzeentch, Chaos Feral Manticore, Chaos Giant, Chaos Knights, Chaos Knights (Lances), Chaos Knights of Khorne, Chaos Knights of Khorne (Lances), Chaos Knights of Nurgle, Chaos Knights of Nurgle (Lances), Chaos Knights of Slaanesh, Chaos Knights of Slaanesh (Lances), Chaos Knights of Tzeentch (Lances), Chaos Siege Giant, Chaos Spawn, Chaos Trolls, Chaos Trolls (Armoured), Chaos Warhounds, Chaos Warhounds (Poison), Chaos Warriors, Chaos Warriors (Great Weapons), Chaos Warriors (Halberds), Chaos Warriors of Nurgle, Chaos Warriors of Nurgle (Great Weapons), Chaos Warriors of Slaanesh, Chaos Warriors of Slaanesh (Hellscourges), Chaos Warriors of Tzeentch, Chaos Warriors of Tzeentch (Halberds), Chaos Warshrine, Chaos Warshrine of Khorne, Chaos Warshrine of Nurgle, Chaos Warshrine of Slaanesh, Chaos Warshrine of Tzeentch, Chosen, Chosen (Great Weapons), Chosen (Halberds), Chosen of Khorne, Chosen of Khorne (Dual Weapons), Chosen of Nurgle, Chosen of Nurgle (Great Weapons), Chosen of Slaanesh, Chosen of Slaanesh (Hellscourges), Chosen of Tzeentch, Chosen of Tzeentch (Halberds), Dragon Ogre Shaggoth, Dragon Ogres, Flayerkin, Forsaken, Forsaken of Khorne, Forsaken of Slaanesh, Giant Spined Chaos Beast, Gorebeast Chariots, Hellcannon, Marauder Horsemasters, Marauder Horsemen, Marauder Horsemen (Throwing Axes), Marauder Horsemen of Khorne (Throwing Axes), Marauder Horsemen of Nurgle (Throwing Axes), Marauder Horsemen of Slaanesh, Marauder Horsemen of Tzeentch, Marauders, Marauders (Great Weapons), Marauders of Khorne, Marauders of Khorne (Dual Weapons), Marauders of Nurgle, Marauders of Nurgle (Great Weapons), Marauders of Slaanesh, Marauders of Slaanesh (Hellscourges), Marauders of Tzeentch, Marauders of Tzeentch (Spears), Putrid Blightkings, Putrid Blightkings (Dual Axes), Putrid Blightkings (Great Weapons)

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Marauders | melee infantry | 120 | 9360 | 15 | 35% | 60 | 35 | 34 | 28 | 18 | 21 + 7 | - | - | - | Hide (forest) |
| Marauders of Khorne | melee infantry | 120 | 9360 | 35 | 35% | 60 | 35 | 34 | 23 | 18 | 21 + 7 | - | 35% spell | - | Hide (forest), Mark of Khorne, Frenzy |
| Marauders of Nurgle | melee infantry | 120 | 10200 | 15 | 35% | 60 | 35 | 29 | 33 | 18 | 21 + 7 | - | - | - | Hide (forest), Mark of Nurgle |
| Marauders of Tzeentch | melee infantry | 120 | 9360 | 15 | 35% | 60 | 35 | 34 | 28 | 18 | 21 + 7 magical | - | - | - | Hide (forest), Mark of Tzeentch |
| Marauders (Great Weapons) | melee infantry | 120 | 9360 | 15 | 0% | 60 | 35 | 34 | 20 | 22 | 7 + 23 | - | - | - | Hide (forest) |
| Marauders of Slaanesh | melee infantry | 120 | 9360 | 15 | 35% | 60 | 40 | 34 | 28 | 18 | 21 + 7 | - | 5% physical | - | Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Marauders of Nurgle (Great Weapons) | melee infantry | 120 | 10200 | 15 | 0% | 60 | 35 | 29 | 25 | 22 | 7 + 23 | - | - | - | Hide (forest), Mark of Nurgle |
| Marauders of Tzeentch (Spears) | melee infantry | 120 | 9360 | 15 | 0% | 60 | 35 | 25 | 37 | 6 | 20 + 5 magical | +15 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Mark of Tzeentch |
| Marauders of Khorne (Dual Weapons) | melee infantry | 120 | 9360 | 35 | 0% | 60 | 35 | 34 | 17 | 30 | 30 + 10 | +5 infantry | 35% spell | - | Hide (forest), Mark of Khorne, Frenzy |
| Marauders of Slaanesh (Hellscourges) | melee infantry | 120 | 9360 | 15 | 35% | 60 | 40 | 30 | 38 | 18 | 26 + 4 | - | 5% physical | - | Charge Reflection, Expert Charge Defence, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Flayerkin | melee infantry | 90 | 8460 | 15 | 0% | 65 | 39 | 35 | 28 | 35 | 28 + 14 | +8 infantry | 25% missile | - | Causes Fear, Hide (forest), Strider, Vanguard Deployment, Mutant Rush, Rage |
| Chaos Warriors | melee infantry | 100 | 9000 | 100 | 55% | 75 | 28 | 36 | 44 | 20 | 26 + 10 | - | - | - | Hide (forest) |
| Forsaken | melee infantry | 80 | 8000 | 85 | 0% | 70 | 46 | 32 | 20 | 36 | 44 + 14 | - | - | - | Hide (forest), Immune to Psychology, Frenzy |
| Chaos Warriors of Nurgle | melee infantry | 100 | 9800 | 100 | 55% | 75 | 28 | 31 | 49 | 20 | 26 + 10 | - | - | - | Hide (forest), Mark of Nurgle |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Warriors of Slaanesh | melee infantry | 100 | 9000 | 100 | 55% | 75 | 33 | 36 | 44 | 20 | 26 + 10 | - | 5% physical | - | Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Forsaken of Khorne | melee infantry | 80 | 8000 | 100 | 0% | 70 | 46 | 32 | 15 | 36 | 44 + 14 flaming | - | 35% spell | - | Hide (forest), Immune to Psychology, Mark of Khorne, Frenzy |
| Chaos Warriors (Great Weapons) | melee infantry | 100 | 9000 | 100 | 0% | 75 | 28 | 38 | 32 | 30 | 10 + 28 | - | - | - | Hide (forest) |
| Chaos Warriors of Tzeentch | melee infantry | 100 | 9000 | 100 | 55% | 75 | 28 | 36 | 44 | 20 | 26 + 10 magical | - | - | - | Hide (forest), Mark of Tzeentch |
| Forsaken of Slaanesh | melee infantry | 80 | 8000 | 85 | 0% | 70 | 51 | 32 | 20 | 36 | 44 + 14 | - | 5% physical | - | Devastating Flanker, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Frenzy |
| Chaos Warriors (Halberds) | melee infantry | 100 | 9000 | 100 | 0% | 75 | 28 | 30 | 42 | 10 | 10 + 24 | +19 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest) |
| Chaos Warriors of Nurgle (Great Weapons) | melee infantry | 100 | 9800 | 100 | 0% | 75 | 28 | 33 | 37 | 30 | 10 + 28 | - | - | - | Hide (forest), Mark of Nurgle |
| Chaos Warriors of Tzeentch (Halberds) | melee infantry | 100 | 9000 | 100 | 0% | 75 | 28 | 30 | 42 | 10 | 10 + 24 magical | +19 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Mark of Tzeentch |
| Chaos Warriors of Slaanesh (Hellscourges) | melee infantry | 100 | 9000 | 100 | 55% | 75 | 33 | 32 | 54 | 20 | 26 + 6 | - | 5% physical | - | Charge Reflection, Expert Charge Defence, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Aspiring Champions | melee infantry | 16 | 9856 | 120 | 55% | 80 | 32 | 40 | 45 | 26 | 68 + 28 magical | - | - | - | Encourage, Hide (forest) |
| Chosen | melee infantry | 80 | 10480 | 120 | 60% | 85 | 28 | 46 | 60 | 26 | 34 + 14 | - | - | - | Hide (forest) |
| Chosen of Khorne | melee infantry | 80 | 10480 | 130 | 60% | 85 | 28 | 46 | 55 | 26 | 34 + 14 flaming | - | 35% spell | - | Hide (forest), Mark of Khorne, Frenzy |
| Chosen (Great Weapons) | melee infantry | 80 | 10480 | 120 | 0% | 85 | 28 | 48 | 46 | 32 | 12 + 38 | - | - | - | Hide (forest) |
| Chosen of Nurgle | melee infantry | 80 | 11440 | 120 | 60% | 85 | 28 | 41 | 65 | 26 | 34 + 14 | - | - | - | Hide (forest), Mark of Nurgle |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chosen of Slaanesh | melee infantry | 80 | 10480 | 120 | 60% | 85 | 33 | 46 | 60 | 26 | 34 + 14 | - | 5% physical | - | Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Chosen of Tzeentch | melee infantry | 80 | 10480 | 120 | 60% | 85 | 28 | 46 | 60 | 26 | 34 + 14 magical | - | - | - | Hide (forest), Mark of Tzeentch |
| Chosen (Halberds) | melee infantry | 80 | 10480 | 120 | 0% | 85 | 28 | 36 | 56 | 16 | 15 + 31 | +26 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest) |
| Chosen of Khorne (Dual Weapons) | melee infantry | 80 | 10480 | 130 | 0% | 85 | 28 | 46 | 49 | 38 | 51 + 18 flaming | +10 infantry | 35% spell | - | Hide (forest), Mark of Khorne, Frenzy |
| Chosen of Nurgle (Great Weapons) | melee infantry | 80 | 11440 | 120 | 0% | 85 | 28 | 43 | 51 | 32 | 12 + 38 | - | - | - | Hide (forest), Mark of Nurgle |
| Chosen of Slaanesh (Hellscourges) | melee infantry | 80 | 10480 | 120 | 60% | 85 | 33 | 42 | 70 | 26 | 34 + 8 | - | 5% physical | - | Charge Reflection, Expert Charge Defence, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Chosen of Tzeentch (Halberds) | melee infantry | 80 | 10480 | 120 | 0% | 85 | 28 | 36 | 56 | 16 | 15 + 31 magical | +26 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Mark of Tzeentch |
| Putrid Blightkings | melee infantry | 32 | 11840 | 120 | 55% | 85 | 31 | 48 | 67 | 26 | 33 + 42 | - | - | - | Causes Fear, Hide (forest), Mark of Nurgle, Chosen of the Plaguefather |
| Putrid Blightkings (Dual Axes) | melee infantry | 32 | 11840 | 120 | 0% | 85 | 31 | 54 | 51 | 40 | 35 + 45 | +15 infantry | - | - | Causes Fear, Hide (forest), Mark of Nurgle, Chosen of the Plaguefather |
| Putrid Blightkings (Great Weapons) | melee infantry | 32 | 11840 | 120 | 0% | 85 | 31 | 50 | 47 | 33 | 30 + 50 | +10 large | - | - | Causes Fear, Hide (forest), Mark of Nurgle, Chosen of the Plaguefather |
| Marauder Horsemen of Slaanesh | melee cavalry | 60 | 5460 | 15 | 0% | 48 | 95 | 22 | 20 | 24 | 19 + 5 | - | 5% physical | 80 m, 15 + 7, 24 per 10 s, magical; with Beastbreaker: 80 m, 15 + 7, 24 per 10 s, +15 vs large, magical | Devastating Flanker, Fire Whilst Moving, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Vanguard Deployment |
| Chaos Knights | melee cavalry | 60 | 8100 | 120 | 30% | 75 | 70 | 42 | 50 | 44 | 37 + 16 | - | - | - | Causes Fear, Hide (forest) |
| Chaos Knights of Khorne | melee cavalry | 60 | 8100 | 130 | 30% | 75 | 70 | 42 | 45 | 44 | 37 + 16 flaming | - | 35% spell | - | Causes Fear, Hide (forest), Mark of Khorne, Frenzy |
| Chaos Knights of Slaanesh | melee cavalry | 60 | 8100 | 120 | 30% | 75 | 75 | 42 | 50 | 44 | 37 + 16 | - | 5% physical | - | Causes Fear, Devastating Flanker, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Knights of Slaanesh (Lances) | melee cavalry | 60 | 8100 | 120 | 30% | 75 | 75 | 42 | 38 | 80 | 36 + 17 | - | 5% physical | - | Causes Fear, Devastating Flanker, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Chaos Knights (Lances) | melee cavalry | 60 | 8100 | 120 | 30% | 75 | 70 | 42 | 38 | 80 | 36 + 17 | - | - | - | Causes Fear, Hide (forest) |
| Chaos Knights of Khorne (Lances) | melee cavalry | 60 | 8100 | 130 | 30% | 75 | 70 | 42 | 33 | 80 | 36 + 17 flaming | - | 35% spell | - | Causes Fear, Hide (forest), Mark of Khorne, Frenzy |
| Chaos Knights of Nurgle | melee cavalry | 60 | 8760 | 120 | 30% | 75 | 70 | 37 | 55 | 44 | 37 + 16 | - | - | - | Causes Fear, Hide (forest), Mark of Nurgle |
| Chaos Knights of Nurgle (Lances) | melee cavalry | 60 | 8760 | 120 | 30% | 75 | 70 | 37 | 43 | 80 | 36 + 17 | - | - | - | Causes Fear, Hide (forest), Mark of Nurgle |
| Chaos Knights of Tzeentch (Lances) | melee cavalry | 60 | 8100 | 120 | 30% | 75 | 70 | 42 | 38 | 80 | 36 + 17 magical | - | - | - | Causes Fear, Hide (forest), Mark of Tzeentch |
| Marauder Horsemen | missile cavalry | 60 | 5460 | 15 | 0% | 48 | 90 | 22 | 20 | 24 | 19 + 5 | - | - | 80 m, 15 + 7, 24 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment |
| Marauder Horsemen (Throwing Axes) | missile cavalry | 60 | 5460 | 15 | 30% | 48 | 90 | 22 | 26 | 24 | 19 + 5 | - | - | 70 m, 6 + 21, 27 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment |
| Marauder Horsemen of Nurgle (Throwing Axes) | missile cavalry | 60 | 5940 | 15 | 30% | 48 | 90 | 17 | 31 | 24 | 19 + 5 | - | - | 70 m, 6 + 21, 27 per 10 s | Fire Whilst Moving, Hide (forest), Mark of Nurgle, Vanguard Deployment |
| Marauder Horsemen of Khorne (Throwing Axes) | missile cavalry | 60 | 5460 | 35 | 0% | 48 | 90 | 22 | 21 | 36 | 30 + 10 | +5 infantry | 35% spell | 70 m, 6 + 21, 27 per 10 s, flaming | Fire Whilst Moving, Hide (forest), Mark of Khorne, Vanguard Deployment, Frenzy |
| Marauder Horsemen of Tzeentch | missile cavalry | 60 | 5460 | 15 | 0% | 48 | 90 | 22 | 20 | 24 | 19 + 5 magical flaming | - | - | 80 m, 15 + 7, 24 per 10 s, magical, flaming | Fire Whilst Moving, Hide (forest), Mark of Tzeentch, Vanguard Deployment |
| Marauder Horsemasters | missile cavalry | 60 | 5880 | 50 | 0% | 54 | 90 | 26 | 26 | 30 | 21 + 7 | - | - | 90 m, 18 + 8, 32 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment |
| Chaos Chariots | chariot | 8 | 5736 | 110 | 0% | 70 | 78 | 22 | 28 | 76 | 29 + 11 | +18 infantry | - | - | Hide (forest) |
| Chaos Chariots of Khorne | chariot | 8 | 5736 | 120 | 0% | 70 | 78 | 22 | 23 | 76 | 29 + 11 | +18 infantry | 35% spell | - | Hide (forest), Mark of Khorne, Frenzy |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Chariots of Nurgle | chariot | 8 | 6292 | 110 | 0% | 70 | 78 | 17 | 33 | 76 | 29 + 11 | +18 infantry | - | - | Hide (forest), Mark of Nurgle |
| Chaos Chariots of Slaanesh | chariot | 8 | 5736 | 110 | 0% | 70 | 83 | 22 | 28 | 76 | 29 + 11 | +18 infantry | 5% physical | - | Devastating Flanker, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Chaos Chariots of Tzeentch | chariot | 8 | 5736 | 110 | 0% | 70 | 78 | 22 | 28 | 76 | 29 + 11 magical | +18 infantry | - | - | Hide (forest), Mark of Tzeentch |
| Gorebeast Chariots | chariot | 8 | 6560 | 130 | 0% | 70 | 66 | 30 | 32 | 80 | 26 + 44 | +30 infantry | - | - | Causes Fear, Hide (forest) |
| Chaos Warhounds | war beast | 80 | 6080 | 15 | 0% | 38 | 95 | 26 | 17 | 20 | 19 + 3 | - | 15% missile | - | Hide (forest), Strider, Vanguard Deployment |
| Chaos Warhounds (Poison) | war beast | 80 | 6080 | 15 | 0% | 38 | 95 | 26 | 17 | 20 | 19 + 3 | - | 15% missile | - | Hide (forest), Strider, Vanguard Deployment |
| Chaos Trolls | monstrous infantry | 16 | 7904 | 40 | 0% | 45 | 54 | 34 | 32 | 24 | 30 + 70 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Regeneration |
| Chaos Spawn | monstrous infantry | 16 | 8768 | 10 | 0% | 100 | 42 | 36 | 28 | 35 | 120 + 50 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Unbreakable |
| Chaos Trolls (Armoured) | monstrous infantry | 16 | 7904 | 110 | 0% | 45 | 54 | 34 | 32 | 24 | 30 + 70 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Regeneration |
| Dragon Ogres | monstrous infantry | 16 | 9856 | 60 | 0% | 72 | 64 | 32 | 40 | 42 | 33 + 77 | +26 large | 25% missile | - | Causes Fear, Hide (forest), Siege Attacker |
| Chaos Feral Manticore | monster | 1 | 5103 | 45 | 0% | 56 | 85 flying | 40 | 34 | 50 | 290 + 155 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Feral Rage I, Feral Rage II |
| Chaos Warshrine | monster | 1 | 11250 | 60 | 0% | 60 | 38 | 35 | 30 | 25 | 250 + 125 | - | - | - | Causes Fear, Encourage, Siege Attacker, Favour of the Ruinous Powers, Giver of Glory |
| Chaos Warshrine of Khorne | monster | 1 | 11250 | 70 | 0% | 60 | 38 | 35 | 25 | 25 | 250 + 125 flaming | - | 35% spell | - | Causes Fear, Encourage, Mark of Khorne, Siege Attacker, Favour of the Ruinous Powers, Frenzy, Giver of Furious Glory |
| Chaos Warshrine of Nurgle | monster | 1 | 12376 | 60 | 0% | 60 | 38 | 30 | 35 | 25 | 250 + 125 | - | - | - | Causes Fear, Encourage, Mark of Nurgle, Siege Attacker, Favour of the Ruinous Powers, Giver of Abundant Glory |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Warshrine of Slaanesh | monster | 1 | 11250 | 60 | 0% | 60 | 43 | 35 | 30 | 25 | 250 + 125 | - | 5% physical | - | Causes Fear, Encourage, Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Favour of the Ruinous Powers, Giver of Torturous Glory |
| Chaos Warshrine of Tzeentch | monster | 1 | 11250 | 60 | 0% | 60 | 38 | 35 | 30 | 25 | 250 + 125 magical | - | - | - | Causes Fear, Encourage, Mark of Tzeentch, Siege Attacker, Favour of the Ruinous Powers, Giver of Arcane Glory |
| Giant Spined Chaos Beast | monster | 1 | 6780 | 60 | 0% | 70 | 75 | 49 | 27 | 56 | 150 + 290 | - | 15% missile | - | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Strider, Frenzy, Regeneration, Spiky |
| Chaos Giant | monster | 1 | 12620 | 50 | 0% | 100 | 39 | 65 | 30 | 40 | 200 + 500 | - | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker |
| Basilisk | monster | 1 | 7800 | 70 | 0% | 65 | 82 | 42 | 44 | 38 | 160 + 320 | - | 25% missile | - | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Strider, Aura of Vitriol, Maleficient Gaze |
| Chaos Siege Giant | monster | 1 | 12620 | 110 | 60% | 100 | 35 | 70 | 34 | 45 | 200 + 500 | - | 15% missile | - | Causes Fear, Causes Terror, Directional Shield, Siege Attacker, Wallbreaker, Disembowelling Sweep, Yell and Brawl |
| Dragon Ogre Shaggoth | monster | 1 | 8588 | 70 | 0% | 75 | 76 | 58 | 44 | 52 | 160 + 400 | +30 large | 25% missile | - | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker |
| Hellcannon | warmachine | 12 | 3957 | 30 | 0% | 70 | 28 | 18 | 14 | 5 | 21 + 7 | - | - | 420 m, 72 + 262, explosion 30 + 90, 378 per 10 s, magical | Cannot Run, Siege Attacker, Unbreakable, Blooood!, Boom! |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mirror Guard (Chaos Warriors) | melee infantry | 100 | 9000 | 100 | 55% | 85 | 33 | 45 | 54 | 20 | 26 + 10 magical | - | 5% physical | - | Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Supreme Vanity |
| The Daemonspew (Forsaken) | melee infantry | 80 | 8720 | 85 | 0% | 80 | 46 | 35 | 32 | 36 | 44 + 14 | - | - | - | Causes Fear, Hide (forest), Immune to Psychology, Mark of Nurgle, Frenzy, Swarm of Flies |
| The Severed Claw (Aspiring Champions) | melee infantry | 16 | 9040 | 120 | 0% | 90 | 32 | 40 | 52 | 16 | 30 + 60 magical | +30 large | - | - | Charge Reflection, Encourage, Expert Charge Defence, Hide (forest), Mark of Tzeentch |
| Sons of the Last Plague (Chosen of Nurgle, Great Weapons) | melee infantry | 80 | 11440 | 120 | 0% | 95 | 28 | 53 | 62 | 32 | 12 + 38 | - | - | - | Hide (forest), Immune to Contact Effects, Mark of Nurgle, Contained Plague, Contained Plague II |
| The Slaughtergard (Chosen of Khorne, Halberds) | melee infantry | 80 | 10480 | 130 | 0% | 95 | 28 | 45 | 63 | 16 | 15 + 31 magical flaming | +26 large | 35% spell | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Mark of Khorne, Unyielding Assault, Frenzy |
| The Repugnauts of Brass Keep (Putrid Blightkings, Dual Axes) | melee infantry | 32 | 11840 | 80 | 0% | 95 | 34 | 66 | 62 | 45 | 35 + 45 | +20 infantry | 10% physical | - | Causes Fear, Hide (forest), Mark of Nurgle, Chosen of the Plaguefather, Scions of the Downfall |
| Swords of Chaos (Chaos Knights) | melee cavalry | 24 | 7872 | 120 | 30% | 85 | 70 | 52 | 61 | 44 | 24 + 56 flaming | - | - | - | Causes Fear, Hide (forest), Immune to Psychology, Apocalyptic Charge, Guardian |
| The Sibilant Slaughtercade (Chaos Chariots) | chariot | 8 | 5736 | 110 | 0% | 80 | 100 | 29 | 36 | 76 | 29 + 11 | +18 infantry | 5% physical | - | Causes Fear, Devastating Flanker, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Vanguard Deployment, Soul Hunters |
| Wyrd Spawn (Chaos Spawn) | monstrous infantry | 16 | 8768 | 10 | 0% | 100 | 42 | 45 | 36 | 35 | 120 + 50 magical | - | 20% physical | - | Causes Fear, Causes Terror, Hide (forest), Mark of Tzeentch, Siege Attacker, Unbreakable |
| Summoners of Rage (Dragon Ogres) | monstrous infantry | 16 | 9856 | 60 | 0% | 82 | 64 | 41 | 50 | 42 | 33 + 77 magical | +26 large | 25% missile | - | Causes Fear, Hide (forest), Siege Attacker, Chain Lightning |
| Bane of Wittengast (Giant Spined Chaos Beast) | monster | 1 | 6780 | 60 | 0% | 80 | 75 | 60 | 35 | 56 | 150 + 290 | - | 10% physical, 15% missile | - | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Strider, Frenzy, Regeneration, Spiky, Warp-Fueled Rampage |
| Bilious Thunderguff (Chaos Giant) | monster | 1 | 13882 | 50 | 0% | 110 | 39 | 73 | 43 | 40 | 200 + 500 | - | 15% missile | - | Causes Fear, Causes Terror, Mark of Nurgle, Siege Attacker, Wallbreaker, Violent Wind |
| Bloodshriek Chimera (Chimera) | monster | 1 | 6390 | 80 | 0% | 70 | 85 flying | 64 | 48 | 45 | 240 + 280 magical flaming | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Immune to Flanking, Siege Attacker, Flaming Breath, Perfect Predator |
| The Soul of Damnation (Hellcannon) | warmachine | 12 | 3957 | 30 | 0% | 80 | 28 | 24 | 19 | 5 | 21 + 7 | - | - | 420 m, 72 + 262, explosion 30 + 90, 461 per 10 s, magical | Cannot Run, Siege Attacker, Unbreakable, Blooood!, Boom!, Soul Devourer |
