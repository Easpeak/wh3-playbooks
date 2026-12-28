# Norsca as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 25% Azrik the Maze Keeper, Burplesmirk Spewpit; 20% Beorg Bearstruck, Maws of Savagery (Skin Wolves, Armoured), Skin Wolf Werekin, Skin Wolves, Skin Wolves (Armoured); 5% Riders of the Mighty Serpent (Marauder Horsemen)
- missile: 50% Beasts of Tashnar (Norscan Warhounds); 40% Azrik the Maze Keeper; 30% The Great Mawherd of Bloodfjord (Feral Mammoths); 25% Chaos Frost Dragon, Dread Maw, Fimir Balefiend (Fire), Fimir Balefiend (Shadows), Fimir Noble, Fimir Warriors, Fimir Warriors (Great Weapons), Kihar the Tormentor, Mist Stalkers (Fimir Warriors), Stone Trolls, The Cold-Voider (Chaos Frost Dragon); 15% 48 entries, see the tables
- spell: 35% Brutes of the Hound (Marauder Berserkers), Killgore Slaymaim; 25% Azrik the Maze Keeper, Curs'd Ettin, Curs'd Ettin (Runecaller), Stone Trolls
- fire: -25% Chaos Frost Dragon, Norscan Ice Trolls, Norscan Ice Wolves, The Cold-Voider (Chaos Frost Dragon)
- ward: none
- Regeneration: Beorg Bearstruck, Bile Trolls, Chaos Trolls, Chaos Trolls (Armoured), Kihar the Tormentor, Maws of Savagery (Skin Wolves, Armoured), Norscan Ice Trolls, Norscan Trolls, River Trolls, Skin Wolf Werekin, Skin Wolves, Skin Wolves (Armoured), Stone Trolls, Throgg
  The ability also makes its owner 20% weaker to fire, on top of the values above.

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Marauder Hunters, Marauders
- tier 1: Marauder Horsemen, Marauder Hunters (Javelins), Marauder Spearmen, Marauders (Great Weapons), Norscan Warhounds, Norscan Warhounds (Poison)
- tier 2: Marauder Bearmen, Marauder Berserkers, Marauder Chariots, Marauder Horsemen (Throwing Axes), Norscan Ice Trolls, Norscan Ice Wolves, Norscan Trolls, Skin Wolves
- tier 3: Curs'd Ettin, Curs'd Ettin (Runecaller), Dread Maw, Feral Manticore, Fimir Warriors, Kurgan Horsemen (Dual Weapons), Kurgan Horsemen (Great Weapons), Marauder Bearmen (Great Weapons), Marauder Champions, Marauder Champions (Great Weapons), Marauder Horsemasters, Marauder Ice Wolf Chariots, Norscan Giant, Skin Wolves (Armoured)
- tier 4: Chaos Frost Dragon, Chimera, Feral Mammoth, Fimir Warriors (Great Weapons), War Mammoth, War Mammoth (Warshrine)
- no ordinary building: landmark, ship, mechanic, script or battle only: Bile Trolls, Chaos Trolls, Chaos Trolls (Armoured), River Trolls, Stone Trolls

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Marauders | melee infantry | 120 | 9360 | 15 | 35% | 60 | 35 | 34 | 28 | 18 | 21 + 7 | - | - | - | Hide (forest), Rage |
| Marauder Spearmen | melee infantry | 120 | 9360 | 15 | 0% | 60 | 35 | 25 | 37 | 6 | 20 + 5 | +15 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Rage |
| Marauders (Great Weapons) | melee infantry | 120 | 9360 | 15 | 0% | 60 | 35 | 34 | 20 | 22 | 7 + 23 | - | - | - | Hide (forest), Rage |
| Marauder Bearmen | melee infantry | 100 | 11200 | 45 | 35% | 65 | 31 | 32 | 35 | 18 | 22 + 8 | - | - | - | Hide (forest), Immune to Psychology, Rage |
| Marauder Bearmen (Great Weapons) | melee infantry | 100 | 11200 | 45 | 0% | 65 | 31 | 32 | 29 | 24 | 8 + 25 | - | - | - | Hide (forest), Immune to Psychology, Rage |
| Marauder Berserkers | melee infantry | 100 | 10200 | 15 | 0% | 80 | 40 | 40 | 24 | 42 | 39 + 13 | +5 infantry | - | - | Hide (forest), Immune to Psychology, Berserk, Frenzy |
| Skin Wolves | melee infantry | 24 | 7416 | 15 | 0% | 60 | 75 | 32 | 28 | 32 | 40 + 20 | +30 large | 20% physical | - | Causes Fear, Hide (forest), Strider, Frenzy, Regeneration |
| Marauder Champions | melee infantry | 100 | 9600 | 80 | 35% | 75 | 35 | 35 | 53 | 20 | 32 + 14 | - | - | - | Hide (forest), Rage |
| Marauder Champions (Great Weapons) | melee infantry | 100 | 9600 | 80 | 0% | 75 | 35 | 35 | 40 | 30 | 15 + 35 | - | - | - | Hide (forest), Rage |
| Skin Wolves (Armoured) | melee infantry | 24 | 7416 | 70 | 0% | 60 | 65 | 32 | 28 | 32 | 40 + 20 | +30 large | 20% physical | - | Causes Fear, Hide (forest), Strider, Frenzy, Regeneration |
| Marauder Hunters (Javelins) | missile infantry | 90 | 6030 | 15 | 0% | 50 | 35 | 26 | 22 | 8 | 21 + 7 | - | - | 90 m, 18 + 7, 31 per 10 s, +15 vs large; with Wyrmpiercer: 90 m, 18 + 8, 32 per 10 s, +25 vs large | Hide (forest), Rage |
| Marauder Hunters | missile infantry | 90 | 6030 | 15 | 0% | 50 | 35 | 36 | 20 | 12 | 21 + 7 | - | - | 80 m, 6 + 22, 35 per 10 s | Hide (forest), Rage |
| Marauder Horsemen | melee cavalry | 60 | 5460 | 15 | 0% | 48 | 90 | 22 | 20 | 24 | 19 + 5 | - | - | 80 m, 15 + 7, 24 per 10 s; with Wyrmpiercer: 80 m, 15 + 7, 24 per 10 s, +15 vs large | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Rage |
| Kurgan Horsemen (Dual Weapons) | melee cavalry | 60 | 5880 | 15 | 0% | 55 | 90 | 29 | 29 | 40 | 26 + 11 | +15 infantry | - | - | Devastating Flanker, Hide (forest), Vanguard Deployment, Frenzy, Rage |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kurgan Horsemen (Great Weapons) | melee cavalry | 60 | 5880 | 15 | 0% | 55 | 90 | 29 | 24 | 44 | 13 + 29 | - | - | - | Devastating Flanker, Hide (forest), Vanguard Deployment, Frenzy, Rage |
| Marauder Horsemen (Throwing Axes) | missile cavalry | 60 | 5460 | 15 | 30% | 48 | 90 | 22 | 26 | 24 | 19 + 5 | - | - | 70 m, 6 + 21, 27 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Rage |
| Marauder Horsemasters | missile cavalry | 60 | 5880 | 50 | 0% | 54 | 90 | 26 | 26 | 30 | 21 + 7 | - | - | 90 m, 18 + 8, 32 per 10 s; with Wyrmpiercer: 90 m, 18 + 8, 32 per 10 s, +25 vs large | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Rage |
| Marauder Ice Wolf Chariots | chariot | 8 | 6112 | 90 | 0% | 70 | 95 | 34 | 32 | 76 | 50 + 25 | +18 infantry | - | 70 m, 24 + 80, 104 per 10 s | Causes Fear, Hide (forest), Rage |
| Norscan Warhounds | war beast | 80 | 6080 | 15 | 0% | 38 | 95 | 26 | 17 | 20 | 19 + 3 | - | 15% missile | - | Hide (forest), Strider, Vanguard Deployment |
| Norscan Warhounds (Poison) | war beast | 80 | 6080 | 15 | 0% | 38 | 95 | 26 | 17 | 20 | 19 + 3 | - | 15% missile | - | Hide (forest), Strider, Vanguard Deployment |
| Norscan Ice Wolves | war beast | 48 | 6864 | 15 | 0% | 45 | 95 | 30 | 21 | 38 | 32 + 16 | - | 15% missile, -25% fire | - | Causes Fear, Hide (forest), Strider |
| Chaos Trolls | monstrous infantry | 16 | 7904 | 40 | 0% | 45 | 54 | 34 | 32 | 24 | 30 + 70 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Regeneration |
| Norscan Trolls | monstrous infantry | 16 | 7904 | 40 | 0% | 45 | 54 | 34 | 32 | 24 | 30 + 70 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Regeneration |
| River Trolls | monstrous infantry | 16 | 7904 | 40 | 0% | 45 | 54 | 34 | 40 | 30 | 35 + 70 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Overwhelming Odour, Regeneration |
| Chaos Trolls (Armoured) | monstrous infantry | 16 | 7904 | 110 | 0% | 45 | 54 | 34 | 32 | 24 | 30 + 70 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Regeneration |
| Norscan Ice Trolls | monstrous infantry | 16 | 7904 | 60 | 0% | 45 | 54 | 38 | 32 | 34 | 40 + 80 | - | -25% fire | - | Causes Fear, Hide (forest), Siege Attacker, Regeneration |
| Bile Trolls | monstrous infantry | 16 | 8672 | 60 | 0% | 50 | 54 | 29 | 45 | 24 | 45 + 70 | - | - | - | Causes Fear, Hide (forest), Mark of Nurgle, Siege Attacker, Corrosive Bile, Regeneration |
| Stone Trolls | monstrous infantry | 16 | 7904 | 70 | 0% | 45 | 54 | 36 | 32 | 34 | 40 + 80 | - | 25% missile, 25% spell | - | Causes Fear, Hide (forest), Siege Attacker, Regeneration |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fimir Warriors | monstrous infantry | 16 | 8224 | 110 | 0% | 70 | 45 | 30 | 42 | 30 | 32 + 68 magical | +15 infantry | 25% missile | - | Causes Fear, Hide (forest), Siege Attacker, From the Mist |
| Fimir Warriors (Great Weapons) | monstrous infantry | 16 | 8224 | 110 | 0% | 70 | 45 | 30 | 32 | 35 | 32 + 68 magical | +25 large | 25% missile | - | Causes Fear, Hide (forest), Siege Attacker, From the Mist |
| Feral Manticore | monster | 1 | 5103 | 45 | 0% | 56 | 85 flying | 40 | 34 | 50 | 290 + 155 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Feral Rage I, Feral Rage II |
| Dread Maw | monster | 1 | 9640 | 80 | 0% | 65 | 50 | 65 | 33 | 0 | 120 + 280 | - | 25% missile | 200 m, 30 + 60, explosion 25 + 35, 150 per 10 s | Causes Fear, Causes Terror, Immune to Flanking, Siege Attacker, Stalk, Underground, Vanguard Deployment, Poisonous Blood, Surface, Survival Instinct |
| Feral Mammoth | monster | 1 | 12988 | 50 | 0% | 60 | 56 | 30 | 28 | 68 | 155 + 370 | +34 infantry | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Feral Rage I, Feral Rage II |
| Chaos Frost Dragon | monster | 1 | 7120 | 70 | 0% | 70 | 90 flying | 45 | 41 | 57 | 155 + 340 magical | - | 25% missile, -25% fire | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Frost Breath, The Chilling Aura |
| Chimera | monster | 1 | 6390 | 80 | 0% | 60 | 85 flying | 52 | 38 | 45 | 240 + 280 magical flaming | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Immune to Flanking, Siege Attacker, Flaming Breath |
| Curs'd Ettin | monster | 1 | 14320 | 35 | 0% | 100 | 39 | 65 | 40 | 45 | 300 + 350 | - | 15% missile, 25% spell | - | Causes Fear, Causes Terror, Siege Attacker, Strider, Vanguard Deployment, Dual Personality, Betrayer, Dual Personality, Savage |
| Norscan Giant | monster | 1 | 12620 | 50 | 0% | 100 | 39 | 65 | 30 | 40 | 200 + 500 | - | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker |
| Curs'd Ettin (Runecaller) | monster | 1 | 11820 | 35 | 0% | 100 | 39 | 60 | 35 | 35 | 300 + 250 magical | - | 15% missile, 25% spell | - | Causes Fear, Causes Terror, Siege Attacker, Strider, Vanguard Deployment, Doom & Darkness, Dual Personality, Betrayer, Dual Personality, Savage, Flock of Doom, The Enfeebling Foe |
| War Mammoth | monster | 6 | 14144 | 80 | 0% | 65 | 56 | 34 | 30 | 68 | 155 + 370 | +34 infantry | 15% missile | 90 m, 18 + 7, 31 per 10 s, +15 vs large; with Wyrmpiercer: 90 m, 18 + 8, 32 per 10 s, +25 vs large | Causes Fear, Causes Terror, Siege Attacker |
| War Mammoth (Warshrine) | monster | 1 | 14144 | 80 | 0% | 65 | 56 | 34 | 30 | 68 | 155 + 370 | +34 infantry | 15% missile | - | Causes Fear, Causes Terror, Encourage, Siege Attacker, Favour of the Ruinous Powers, Giver of Glory |
| Marauder Chariots | generic | 8 | 5688 | 90 | 0% | 70 | 78 | 22 | 28 | 76 | 29 + 11 | +18 infantry | - | - | Hide (forest), Rage |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Icehorn Marauders (Marauders) | melee infantry | 120 | 9360 | 15 | 35% | 70 | 35 | 43 | 36 | 18 | 21 + 7 | - | - | - | Hide (forest), Immune to Psychology, Perfect Vigour, Rage |
| Worshippers of the Crow (Marauders, Great Weapons) | melee infantry | 120 | 10200 | 15 | 0% | 70 | 35 | 38 | 32 | 22 | 7 + 23 | - | - | - | Hide (forest), Immune to Contact Effects, Mark of Nurgle, Rage, Swarm of Flies |
| Brutes of the Hound (Marauder Berserkers) | melee infantry | 100 | 10200 | 35 | 0% | 100 | 40 | 50 | 26 | 42 | 39 + 13 | +5 infantry | 35% spell | - | Causes Fear, Hide (forest), Mark of Khorne, Unbreakable, Berserk, Frenzy |
| Maws of Savagery (Skin Wolves, Armoured) | melee infantry | 24 | 7416 | 70 | 0% | 70 | 65 | 41 | 36 | 32 | 20 + 40 | +30 large | 20% physical | - | Causes Fear, Hide (forest), Strider, Vanguard Deployment, Frenzy, Regeneration |
| Riders of the Mighty Serpent (Marauder Horsemen) | melee cavalry | 60 | 5460 | 15 | 0% | 58 | 95 | 29 | 27 | 24 | 19 + 5 magical | - | 5% physical | 80 m, 15 + 7, 31 per 10 s, +5 vs large, magical; with Beastbreaker: 80 m, 15 + 7, 31 per 10 s, +20 vs large, magical | Devastating Flanker, Fire Whilst Moving, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Vanguard Deployment, Battle Songs, Rage |
| Beasts of Tashnar (Norscan Warhounds) | war beast | 80 | 6080 | 15 | 0% | 48 | 95 | 36 | 23 | 18 | 20 + 2 | +14 large | 50% missile | - | Hide (forest), Strider, Vanguard Deployment, Frenzy |
| Mist Stalkers (Fimir Warriors) | monstrous infantry | 16 | 8224 | 110 | 0% | 80 | 45 | 38 | 52 | 30 | 32 + 68 magical | +15 infantry | 25% missile | - | Causes Fear, Causes Terror, Siege Attacker, Stalk, Vanguard Deployment, From the Mist |
| The Cold-Voider (Chaos Frost Dragon) | monster | 1 | 7120 | 70 | 0% | 80 | 90 flying | 56 | 51 | 57 | 155 + 340 magical | - | 25% missile, -25% fire | - | Can Fly, Causes Fear, Causes Terror, Immune to Contact Effects, Siege Attacker, Frenzy, Frost Breath, The Chilling Aura |
| Bloodshriek Chimera (Chimera) | monster | 1 | 6390 | 80 | 0% | 70 | 85 flying | 64 | 48 | 45 | 240 + 280 magical flaming | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Immune to Flanking, Siege Attacker, Flaming Breath, Perfect Predator |
| The Great Mawherd of Bloodfjord (Feral Mammoths) | monster | 5 | 13460 | 50 | 0% | 50 | 56 | 34 | 20 | 73 | 30 + 100 | +17 infantry | 30% missile | - | Causes Fear, Causes Terror, Siege Attacker, Enrage |
| Soulcrusher (War Mammoth) | monster | 6 | 14144 | 80 | 0% | 75 | 56 | 43 | 38 | 68 | 155 + 370 | +34 infantry | 15% missile | 90 m, 18 + 7, 38 per 10 s, +15 vs large | Causes Fear, Causes Terror, Siege Attacker, Strider, Enrage |
| The Ice-Forged Legion (Hellcannons) | warmachine | 48 | 15828 | 30 | 0% | 70 | 28 | 18 | 14 | 5 | 21 + 7 | - | - | 420 m, 72 + 262, explosion 30 + 90, 461 per 10 s, magical | Cannot Run, Siege Attacker, Unbreakable |
| Followers of the Great Eagle (Marauder Chariots) | generic | 8 | 5584 | 90 | 0% | 80 | 78 | 29 | 36 | 76 | 11 + 29 magical flaming | +18 infantry | - | - | Hide (forest), Mark of Tzeentch, Barrier Boost, Rage |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Azrik the Maze Keeper | - | lord | 8176 | 30 | 0% | 100 | 90 flying | 60 | 40 | 40 | 145 + 325 magical | - | 25% physical, 40% missile, 25% spell | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Unbreakable |
| Burplesmirk Spewpit | - | lord | 13620 | 50 | 0% | 85 | 36 | 60 | 50 | 20 | 165 + 385 magical | - | 25% physical | - | Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability, Foetid Stench |
| Great Shaman-Sorcerer (Death, Fire, Metal) | - | lord | 3660 | 35 | 0% | 70 | 35 | 35 | 35 | 20 | 240 + 105 | - | 15% missile | - | Encourage, Hide (forest), Rage |
| Great Shaman-Sorcerer (Death, Fire, Metal) | chaos chariot | lord | 4456 | 90 | 0% | 70 | 78 | 35 | 29 | 52 | 100 + 200 | +26 infantry | 15% missile | - | Encourage, Hide (forest), Rage |
| Great Shaman-Sorcerer (Death, Fire, Metal) | mammoth | lord | 13604 | 80 | 0% | 70 | 56 | 34 | 30 | 68 | 155 + 370 | +34 infantry | 15% missile | - | Causes Fear, Causes Terror, Encourage, Siege Attacker, Favour of the Ruinous Powers, Giver of Glory |
| Great Shaman-Sorcerer (Death, Fire, Metal) | warhorse | lord | 4048 | 35 | 0% | 70 | 78 | 35 | 35 | 45 | 240 + 105 | - | 15% missile | - | Encourage, Hide (forest), Rage |
| Marauder Chieftain | - | lord | 4268 | 50 | 35% | 70 | 35 | 60 | 40 | 55 | 300 + 150 | - | 15% missile | - | Encourage, Hide (forest), Rage |
| Marauder Chieftain | warhorse | lord | 4676 | 50 | 35% | 70 | 90 | 60 | 40 | 65 | 300 + 150 | - | 15% missile | - | Encourage, Hide (forest), Rage |
| Marauder Chieftain | chaos chariot | lord | 4996 | 90 | 35% | 70 | 78 | 38 | 20 | 90 | 145 + 275 | +20 infantry | 15% missile | - | Encourage, Hide (forest), Rage |
| Marauder Chieftain | mammoth | lord | 14104 | 80 | 0% | 70 | 56 | 34 | 30 | 68 | 155 + 370 | +34 infantry | 15% missile | - | Causes Fear, Causes Terror, Encourage, Siege Attacker, Rage |
| Sayl the Faithless | - | lord | 4030 | 30 | 0% | 75 | 33 | 43 | 36 | 15 | 270 + 110 magical | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Nightmaw, Rage |
| Sayl the Faithless | chaos chariot | lord | 4730 | 90 | 0% | 75 | 78 | 43 | 28 | 50 | 120 + 220 magical | +26 infantry | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Nightmaw, Rage |
| Sayl the Faithless | mammoth | lord | 13774 | 80 | 0% | 75 | 56 | 34 | 30 | 68 | 155 + 370 | +34 infantry | 15% missile | - | Causes Fear, Causes Terror, Encourage, Siege Attacker, Favour of the Ruinous Powers, Giver of Glory, Nightmaw |
| Sayl the Faithless | warhorse | lord | 4398 | 30 | 0% | 75 | 90 | 43 | 36 | 35 | 270 + 110 magical | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Nightmaw, Rage |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Throgg | - | lord | 8008 | 55 | 0% | 70 | 56 | 60 | 50 | 50 | 123 + 372 | +28 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Copious Vomit, Regeneration |
| Wulfrik the Wanderer | - | lord | 4840 | 100 | 55% | 75 | 35 | 70 | 50 | 50 | 320 + 170 | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Rage |
| Wulfrik the Wanderer | warhorse | lord | 5160 | 100 | 35% | 75 | 90 | 70 | 50 | 65 | 320 + 170 | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Rage |
| Wulfrik the Wanderer | chaos chariot | lord | 5824 | 100 | 35% | 75 | 78 | 48 | 30 | 90 | 170 + 320 | +20 infantry | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Rage |
| Wulfrik the Wanderer | mammoth | lord | 14104 | 80 | 0% | 75 | 56 | 38 | 34 | 68 | 155 + 370 | +34 infantry | 15% missile | - | Causes Fear, Causes Terror, Encourage, Siege Attacker, Rage |
| Beorg Bearstruck | - | hero | 6170 | 90 | 0% | 80 | 56 | 40 | 53 | 35 | 220 + 230 | +20 large | 20% physical | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Frenzy, Guardian, Regeneration |
| Fimir Balefiend (Fire, Shadows) | - | hero | 5040 | 65 | 0% | 70 | 54 | 35 | 35 | 25 | 80 + 320 magical | - | 25% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, From the Mist |
| Fimir Noble | - | hero | 5440 | 110 | 0% | 70 | 50 | 52 | 30 | 40 | 100 + 350 magical | +20 large | 25% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, From the Mist, Shrouding Mists |
| Kihar the Tormentor | - | hero | 6900 | 70 | 0% | 60 | 95 flying | 42 | 40 | 60 | 140 + 380 flaming | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Dark Fire of Chaos, Regeneration |
| Killgore Slaymaim | - | hero | 7516 | 130 | 0% | 75 | 74 | 65 | 45 | 70 | 125 + 300 magical flaming | +20 infantry | 15% missile, 35% spell | - | Causes Fear, Encourage, Hide (forest), Mark of Khorne, Siege Attacker, Frenzy, Rage |
| Shaman-Sorcerer (Death, Fire, Metal) | - | hero | 3360 | 30 | 0% | 60 | 35 | 30 | 30 | 15 | 220 + 95 | - | 15% missile | - | Encourage, Hide (forest), Rage |
| Shaman-Sorcerer (Death, Fire, Metal) | warhorse | hero | 3748 | 30 | 0% | 60 | 78 | 30 | 30 | 35 | 220 + 95 | - | 15% missile | - | Encourage, Hide (forest), Rage |
| Shaman-Sorcerer (Death, Fire, Metal) | chaos chariot | hero | 4156 | 90 | 0% | 60 | 78 | 30 | 24 | 52 | 100 + 200 | +26 infantry | 15% missile | - | Encourage, Hide (forest), Rage |
| Skin Wolf Werekin | - | hero | 5040 | 70 | 0% | 70 | 75 | 45 | 32 | 40 | 140 + 280 | +36 large | 20% physical | - | Causes Fear, Encourage, Hide (forest), Strider, Vanguard Deployment, Frenzy, Regeneration |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_khorne.md`: Scyla Anfingrimm
- `enemies_slaanesh.md`: Styrkaar of the Sortsvinaer
- `enemies_warriors_of_chaos_1.md` and `enemies_warriors_of_chaos_2.md`: Flayerkin, Gutrot Spume
