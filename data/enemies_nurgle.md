# Nurgle as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 25% Exalted Great Unclean One (Death), Exalted Great Unclean One (Nurgle), Great Unclean One, Ku'gath Plaguefather, Uncle Furuncle (Great Unclean One); 20% Barons of the Bog (Pox Riders of Nurgle), Beast of Nurgle, Chaos Furies (Nurgle), Epidemius, Exalted Plaguebearers of Nurgle, Festering Stooges (Exalted Plaguebearers of Nurgle), Herald of Nurgle (Death), Herald of Nurgle (Death) on nurgling palanquin, Herald of Nurgle (Death) on rot fly, Herald of Nurgle (Nurgle), Herald of Nurgle (Nurgle) on nurgling palanquin, Herald of Nurgle (Nurgle) on rot fly, Mournhowl, Noxbringer (Soul Grinder of Nurgle), Nurglings, Plague Drones of Nurgle, Plague Drones of Nurgle (Death's Heads), Plague Toads of Nurgle, Plaguebearers of Nurgle, Plagueridden (Death), Plagueridden (Death) on nurgling palanquin, Plagueridden (Death) on rot fly, Plagueridden (Nurgle), Plagueridden (Nurgle) on nurgling palanquin, Plagueridden (Nurgle) on rot fly, Pox Riders of Nurgle, Rot Flies, Skin Wolves, Soul Grinder of Nurgle, The Angels of Decay (Plague Drones, Death's Heads), The Frolickers Bubonic (Nurglings)
- missile: 25% Chaos Frost Dragon, Dragon Ogre Shaggoth, Fimir Warriors, Fimir Warriors (Great Weapons), Ketzak Fimdirach, Khargan the Crazed on chaos dragon, Pestigors, Tamurkhan the Maggot Lord on bubebolos, Toad Dragon; 15% Cultist of Nurgle, Cultist of Nurgle on chaos steed, Epidemius, Ezar Doombolt, Feral Mammoth, Festus the Leechlord, Grukmur Three-Horn, Grukmur Three-Horn on razorgor chariot, Grukmur Three-Horn on tuskgor chariot, Herald of Nurgle (Death), Herald of Nurgle (Death) on nurgling palanquin, Herald of Nurgle (Death) on rot fly, Herald of Nurgle (Nurgle), Herald of Nurgle (Nurgle) on nurgling palanquin, Herald of Nurgle (Nurgle) on rot fly, Kayzk the Befouled, Khargan the Crazed, Khargan the Crazed on chaos chariot, Khargan the Crazed on chaos steed, Plagueridden (Death), Plagueridden (Death) on nurgling palanquin, Plagueridden (Death) on rot fly, Plagueridden (Nurgle), Plagueridden (Nurgle) on nurgling palanquin, Plagueridden (Nurgle) on rot fly, Tamurkhan the Maggot Lord, War Mammoth
- spell: 25% Cygor
- fire: 25% Infernal Guard (Fireglaives); 15% Chaos Dwarf Blunderbusses, Dreadquake Mortar; -25% Chaos Frost Dragon
- ward: none
- Regeneration: Beast of Nurgle, Bile Trolls, Cultist of Nurgle, Cultist of Nurgle on chaos steed, Cultist of Nurgle on warshrine, Kayzk the Befouled, Mournhowl, Rot Knights, Skin Wolves, The Rotting Riders (Rot Knights)
  The ability also makes its owner 20% weaker to fire, on top of the values above.

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- tier 1: Nurglings
- no ordinary building: landmark, ship, mechanic, script or battle only: Aspiring Champions, Beast of Nurgle, Bile Trolls, Centigors (Throwing Axes), Chaos Dwarf Blunderbusses, Chaos Frost Dragon, Chaos Furies (Nurgle), Cygor, Dragon Ogre Shaggoth, Dreadquake Mortar, Exalted Plaguebearers of Nurgle, Feral Mammoth, Fimir Warriors, Fimir Warriors (Great Weapons), Forsaken of Nurgle, Ghorgon, Great Unclean One, Hellcannon, Infernal Guard (Fireglaives), Pestigors, Plague Drones of Nurgle, Plague Drones of Nurgle (Death's Heads), Plague Ogres, Plague Ogres (Great Weapons), Plague Toads of Nurgle, Plaguebearers of Nurgle, Pox Riders of Nurgle, Rot Flies, Rot Knights, Skin Wolves, Soul Grinder of Nurgle, Spawn of Nurgle, Toad Dragon, War Mammoth

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aspiring Champions | melee infantry | 16 | 9856 | 120 | 55% | 80 | 32 | 40 | 45 | 26 | 68 + 28 magical | - | - | - | Encourage, Hide (forest) |
| Skin Wolves | melee infantry | 24 | 7416 | 15 | 0% | 60 | 75 | 32 | 28 | 32 | 40 + 20 | +30 large | 20% physical | - | Causes Fear, Hide (forest), Strider, Frenzy, Regeneration |
| Nurglings | melee infantry | 60 | 9300 | 0 | 0% | 50 | 34 | 26 | 24 | 14 | 24 + 4 magical | - | 20% physical | - | Causes Fear, Daemonic, Hide (forest), Vanguard Deployment, Banished!, Cloud of Flies, Daemonic Instability |
| Pestigors | melee infantry | 120 | 10560 | 25 | 0% | 62 | 38 | 24 | 25 | 28 | 12 + 20 | - | 25% missile | - | Hide (forest), Mark of Nurgle, Vanguard Deployment, Woodsman, Primal Fury, Tears of Nurgle |
| Plaguebearers of Nurgle | melee infantry | 100 | 11600 | 30 | 0% | 75 | 27 | 30 | 32 | 8 | 33 + 15 magical | - | 20% physical | - | Causes Fear, Daemonic, Hide (forest), Banished!, Cloud of Flies, Daemonic Instability |
| Forsaken of Nurgle | melee infantry | 80 | 8720 | 85 | 0% | 70 | 46 | 27 | 25 | 36 | 44 + 14 | - | - | - | Causes Fear, Hide (forest), Immune to Psychology, Mark of Nurgle, Frenzy |
| Exalted Plaguebearers of Nurgle | melee infantry | 100 | 13200 | 35 | 0% | 80 | 27 | 38 | 40 | 8 | 34 + 18 magical | - | 20% physical | 70 m, 9 + 21, 38 per 10 s, magical | Causes Fear, Daemonic, Hide (forest), Banished!, Cloud of Flies, Daemonic Instability |
| Chaos Dwarf Blunderbusses | missile infantry | 80 | 6160 | 85 | 55% | 65 | 28 | 28 | 32 | 6 | 25 + 9 | - | 15% fire | 90 m, 5 + 13, 49 per 10 s | Contempt, Hide (forest) |
| Cygor | missile infantry | 1 | 9800 | 50 | 0% | 75 | 39 | 44 | 25 | 28 | 135 + 335 | - | 25% spell | 400 m, 90 + 360, explosion 60 + 100, 407 per 10 s | Causes Fear, Causes Terror, Siege Attacker, Woodsman, Soul Eater |
| Infernal Guard (Fireglaives) | missile infantry | 80 | 6800 | 100 | 0% | 75 | 26 | 30 | 42 | 8 | 9 + 25 flaming | +5 large | 25% fire | 145 m, 6 + 24, 33 per 10 s, flaming | Charge Defence vs. Large, Contempt, Hide (forest) |
| Soul Grinder of Nurgle | missile infantry | 1 | 8188 | 90 | 0% | 70 | 75 | 42 | 35 | 30 | 135 + 315 magical | - | 20% physical | 360 m, 30 + 70, explosion 30 + 60, 356 per 10 s, magical | Causes Fear, Causes Terror, Daemonic, Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability |
| Centigors (Throwing Axes) | melee cavalry | 60 | 5880 | 35 | 0% | 60 | 84 | 22 | 20 | 30 | 25 + 7 | - | - | 70 m, 6 + 22, 28 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Woodsman, Primal Fury, Rowdy |
| Rot Knights | melee cavalry | 32 | 8320 | 100 | 0% | 75 | 75 | 42 | 48 | 60 | 22 + 38 | +10 large | - | - | Causes Fear, Hide (forest), Mark of Nurgle, Regeneration |
| Plague Toads of Nurgle | war beast | 24 | 6192 | 50 | 0% | 55 | 65 | 30 | 24 | 36 | 24 + 26 magical | +7 infantry | 20% physical | - | Causes Fear, Daemonic, Hide (forest), Banished!, Cloud of Flies, Daemonic Instability |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fimir Warriors | monstrous infantry | 16 | 8224 | 110 | 0% | 70 | 45 | 30 | 42 | 30 | 32 + 68 magical | +15 infantry | 25% missile | - | Causes Fear, Hide (forest), Siege Attacker, From the Mist |
| Fimir Warriors (Great Weapons) | monstrous infantry | 16 | 8224 | 110 | 0% | 70 | 45 | 30 | 32 | 35 | 32 + 68 magical | +25 large | 25% missile | - | Causes Fear, Hide (forest), Siege Attacker, From the Mist |
| Chaos Furies (Nurgle) | monstrous infantry | 60 | 5280 | 25 | 0% | 50 | 110 flying | 36 | 18 | 24 | 32 + 12 magical | - | 20% physical | - | Can Fly, Causes Fear, Daemonic, Vanguard Deployment, Banished!, Cloud of Flies, Daemonic Instability |
| Rot Flies | monstrous infantry | 12 | 6192 | 50 | 0% | 60 | 90 flying | 34 | 24 | 32 | 25 + 60 magical | - | 20% physical | - | Can Fly, Causes Fear, Daemonic, Banished!, Cloud of Flies, Daemonic Instability |
| Spawn of Nurgle | monstrous infantry | 16 | 9632 | 10 | 0% | 100 | 42 | 31 | 33 | 35 | 120 + 50 | - | - | - | Causes Fear, Hide (forest), Mark of Nurgle, Siege Attacker, Unbreakable, Cloud of Flies |
| Bile Trolls | monstrous infantry | 16 | 8672 | 60 | 0% | 50 | 54 | 29 | 45 | 24 | 45 + 70 | - | - | - | Causes Fear, Hide (forest), Mark of Nurgle, Siege Attacker, Corrosive Bile, Regeneration |
| Pox Riders of Nurgle | monstrous cavalry | 24 | 7872 | 50 | 0% | 75 | 65 | 36 | 36 | 36 | 31 + 33 magical | +12 infantry | 20% physical | - | Causes Fear, Daemonic, Hide (forest), Banished!, Cloud of Flies, Daemonic Instability |
| Plague Drones of Nurgle | monstrous cavalry | 12 | 7128 | 50 | 0% | 70 | 90 flying | 36 | 36 | 32 | 30 + 75 magical | - | 20% physical | - | Can Fly, Causes Fear, Daemonic, Banished!, Cloud of Flies, Daemonic Instability |
| Plague Ogres | monstrous infantry | 16 | 10112 | 50 | 0% | 80 | 48 | 35 | 47 | 50 | 40 + 70 | +26 infantry | - | - | Causes Fear, Hide (forest), Immune to Psychology, Mark of Nurgle, Ogre Charge, Siege Attacker |
| Plague Ogres (Great Weapons) | monstrous infantry | 16 | 10112 | 50 | 0% | 80 | 48 | 35 | 47 | 54 | 40 + 70 | +26 large | - | - | Causes Fear, Hide (forest), Immune to Psychology, Mark of Nurgle, Ogre Charge, Siege Attacker |
| Plague Drones of Nurgle (Death's Heads) | monstrous cavalry | 12 | 7128 | 50 | 0% | 70 | 90 flying | 36 | 36 | 32 | 30 + 75 magical | - | 20% physical | 70 m, 30 + 60, 112 per 10 s, magical | Can Fly, Causes Fear, Daemonic, Fire Whilst Moving, Banished!, Cloud of Flies, Daemonic Instability |
| Chaos Frost Dragon | monster | 1 | 7120 | 70 | 0% | 70 | 90 flying | 45 | 41 | 57 | 155 + 340 magical | - | 25% missile, -25% fire | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Frost Breath, The Chilling Aura |
| Dragon Ogre Shaggoth | monster | 1 | 8588 | 70 | 0% | 75 | 76 | 58 | 44 | 52 | 160 + 400 | +30 large | 25% missile | - | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker |
| Feral Mammoth | monster | 1 | 12988 | 50 | 0% | 60 | 56 | 30 | 28 | 68 | 155 + 370 | +34 infantry | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Feral Rage I, Feral Rage II |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ghorgon | monster | 1 | 10888 | 50 | 0% | 80 | 64 | 57 | 34 | 46 | 100 + 420 | +30 large | - | - | Causes Fear, Causes Terror, Siege Attacker, Woodsman, Bloodgreed, Strength from Flesh |
| War Mammoth | monster | 6 | 14144 | 80 | 0% | 65 | 56 | 34 | 30 | 68 | 155 + 370 | +34 infantry | 15% missile | 90 m, 18 + 7, 31 per 10 s, +15 vs large | Causes Fear, Causes Terror, Siege Attacker |
| Beast of Nurgle | monster | 1 | 6388 | 50 | 0% | 60 | 45 | 42 | 34 | 22 | 105 + 215 magical | - | 20% physical | - | Causes Fear, Daemonic, Immune to Flanking, Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability, Regeneration, Slime Trail |
| Great Unclean One | monster | 1 | 12360 | 50 | 0% | 80 | 36 | 55 | 45 | 20 | 160 + 370 magical | - | 25% physical | - | Causes Fear, Causes Terror, Daemonic, Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability, Foetid Stench, Miasma of Pestilence, Nurgling Emergence, Stream of Corruption |
| Toad Dragon | monster | 1 | 13970 | 60 | 0% | 75 | 60 | 51 | 36 | 42 | 200 + 400 | +25 infantry | 25% missile | - | Causes Fear, Causes Terror, Siege Attacker, Strider, Wallbreaker, Unspeakable Foulness |
| Dreadquake Mortar | warmachine | 2 | 5540 | 70 | 0% | 55 | 20 | 20 | 10 | 5 | 130 + 40 | - | 15% fire | 450 m, 72 + 262, explosion 10 + 80, 177 per 10 s | Contempt, Hell-Forged, Siege Attacker |
| Hellcannon | warmachine | 12 | 3957 | 30 | 0% | 70 | 28 | 18 | 14 | 5 | 21 + 7 | - | - | 420 m, 72 + 262, explosion 30 + 90, 378 per 10 s, magical | Cannot Run, Siege Attacker, Unbreakable, Blooood!, Boom! |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Frolickers Bubonic (Nurglings) | melee infantry | 60 | 9300 | 0 | 0% | 60 | 34 | 34 | 31 | 14 | 24 + 4 magical | - | 20% physical | - | Causes Fear, Daemonic, Hide (forest), Vanguard Deployment, Banished!, Blisterback, Daemonic Instability |
| Festering Stooges (Exalted Plaguebearers of Nurgle) | melee infantry | 100 | 13200 | 35 | 0% | 90 | 27 | 48 | 50 | 8 | 34 + 18 magical | - | 20% physical | 70 m, 9 + 21, 46 per 10 s, magical | Causes Fear, Daemonic, Hide (forest), Banished!, Daemonic Instability, Festering Gate, Gloom of Flies |
| Noxbringer (Soul Grinder of Nurgle) | missile infantry | 1 | 8188 | 90 | 0% | 80 | 75 | 52 | 44 | 30 | 135 + 315 magical | - | 20% physical | 360 m, 30 + 70, explosion 30 + 65, 357 per 10 s, magical | Causes Fear, Causes Terror, Daemonic, Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability |
| The Rotting Riders (Rot Knights) | melee cavalry | 32 | 8320 | 100 | 0% | 85 | 75 | 52 | 59 | 70 | 23 + 41 magical | +10 large | - | - | Causes Fear, Causes Terror, Hide (forest), Mark of Nurgle, Regeneration, The Blessings of the Fly Lord |
| Barons of the Bog (Pox Riders of Nurgle) | monstrous cavalry | 24 | 7872 | 80 | 0% | 85 | 65 | 45 | 45 | 36 | 31 + 33 magical | +12 infantry | 20% physical | - | Causes Fear, Daemonic, Hide (forest), Banished!, Cloud of Flies, Daemonic Instability, Miasma of Rot, The Wasting Sickness |
| The Angels of Decay (Plague Drones, Death's Heads) | monstrous cavalry | 12 | 7128 | 50 | 0% | 80 | 90 flying | 45 | 45 | 32 | 30 + 75 magical | - | 20% physical | 70 m, 30 + 60, explosion 3 + 7, 167 per 10 s, magical | Can Fly, Causes Fear, Daemonic, Fire Whilst Moving, Banished!, Cloud of Flies, Daemonic Instability |
| Uncle Furuncle (Great Unclean One) | monster | 1 | 12360 | 50 | 0% | 90 | 36 | 67 | 56 | 20 | 160 + 370 magical | - | 25% physical | - | Causes Fear, Causes Terror, Daemonic, Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability, Defiling Deluge, Foetid Stench, Nurgling Emergence, Spirit Leech, Stream of Corruption |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Epidemius | - | lord | 8000 | 80 | 0% | 80 | 28 | 50 | 50 | 20 | 170 + 310 magical | - | 20% physical, 15% missile | - | Causes Fear, Daemonic, Encourage, Hide (forest), Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability |
| Exalted Great Unclean One (Death, Nurgle) | - | lord | 13620 | 50 | 0% | 85 | 36 | 60 | 50 | 20 | 165 + 385 magical | - | 25% physical | - | Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability, Foetid Stench, Nurgling Emergence |
| Festus the Leechlord | - | lord | 6220 | 30 | 0% | 70 | 33 | 45 | 50 | 20 | 260 + 120 magical | - | 15% missile | - | Encourage, Mark of Nurgle, Siege Attacker, Harbinger of Pestilence, Healing Elixirs |
| Herald of Nurgle (Death, Nurgle) | - | lord | 4708 | 30 | 0% | 70 | 27 | 45 | 52 | 20 | 120 + 280 magical | - | 20% physical, 15% missile | - | Causes Fear, Daemonic, Encourage, Hide (forest), Banished!, Cloud of Flies, Daemonic Instability |
| Herald of Nurgle (Death, Nurgle) | nurgling palanquin | lord | 6716 | 80 | 0% | 70 | 28 | 45 | 52 | 20 | 120 + 280 magical | - | 20% physical, 15% missile | - | Causes Fear, Daemonic, Encourage, Hide (forest), Banished!, Cloud of Flies, Daemonic Instability |
| Herald of Nurgle (Death, Nurgle) | rot fly | lord | 5516 | 50 | 0% | 70 | 90 flying | 45 | 52 | 28 | 135 + 315 magical | - | 20% physical, 15% missile | - | Can Fly, Causes Fear, Daemonic, Encourage, Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability |
| Ku'gath Plaguefather | - | lord | 14840 | 70 | 0% | 85 | 28 | 50 | 55 | 12 | 165 + 385 magical | - | 25% physical | 400 m, 45 + 105, explosion 45 + 60, 255 per 10 s, magical; with Necrotic Missiles: 400 m, 45 + 105, explosion 45 + 60, 510 per 10 s, magical | Causes Fear, Causes Terror, Daemonic, Encourage, Fire Whilst Moving, Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability, Nurgling Infestation, Slime Trail |
| Mournhowl | - | lord | 6040 | 70 | 0% | 70 | 75 | 58 | 44 | 40 | 140 + 280 | +34 infantry | 20% physical | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Strider, Vanguard Deployment, Cloud of Flies, Frenzy, Regeneration |
| Tamurkhan the Maggot Lord | - | lord | 8500 | 60 | 0% | 85 | 55 | 56 | 42 | 50 | 125 + 375 | +30 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle, Ogre Charge, Siege Attacker, Unbreakable, Wallbreaker, Feast of the Maggot Lord, Rotting Host |
| Tamurkhan the Maggot Lord | bubebolos | lord | 13970 | 60 | 0% | 85 | 60 | 62 | 36 | 42 | 200 + 450 | +25 infantry | 25% missile | - | Causes Fear, Causes Terror, Encourage, Mark of Nurgle, Siege Attacker, Strider, Unbreakable, Wallbreaker, Feast of the Maggot Lord, Rotting Host, Unspeakable Foulness |
| Cultist of Nurgle | - | hero | 4668 | 15 | 0% | 65 | 34 | 50 | 35 | 20 | 250 + 125 | - | 15% missile | - | Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies, Regeneration |
| Cultist of Nurgle | warshrine | hero | 12376 | 60 | 0% | 65 | 38 | 30 | 35 | 25 | 250 + 125 | - | - | - | Causes Fear, Encourage, Mark of Nurgle, Siege Attacker, Cloud of Flies, Favour of the Ruinous Powers, Giver of Abundant Glory, Regeneration |
| Cultist of Nurgle | chaos steed | hero | 5076 | 45 | 0% | 65 | 78 | 50 | 35 | 35 | 250 + 125 | - | 15% missile | - | Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies, Regeneration |
| Ezar Doombolt | - | hero | 4508 | 120 | 0% | 75 | 32 | 52 | 44 | 20 | 90 + 250 | +5 large | 15% missile | 120 m, 80 + 120, explosion 46 + 100, 432 per 10 s; with Explosive Bullets: 120 m, 60 + 240, explosion 12 + 5, 396 per 10 s, flaming | Charge Reflection, Encourage, Expert Charge Defence, Hide (forest), Dig in! |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grukmur Three-Horn | - | hero | 4168 | 20 | 0% | 55 | 38 | 30 | 28 | 38 | 215 + 95 magical | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Vanguard Deployment, Woodsman, Primal Fury |
| Grukmur Three-Horn | razorgor chariot | hero | 4664 | 100 | 0% | 55 | 70 | 34 | 30 | 80 | 100 + 210 magical | +25 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Vanguard Deployment, Woodsman, Primal Fury |
| Grukmur Three-Horn | tuskgor chariot | hero | 4472 | 80 | 0% | 55 | 70 | 28 | 24 | 64 | 100 + 180 magical | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Vanguard Deployment, Woodsman, Primal Fury |
| Kayzk the Befouled | - | hero | 6140 | 70 | 0% | 80 | 75 | 60 | 56 | 75 | 110 + 380 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle, Regeneration |
| Ketzak Fimdirach | - | hero | 5040 | 70 | 0% | 70 | 54 | 47 | 44 | 25 | 80 + 320 magical | - | 25% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Siege Attacker, From the Mist |
| Khargan the Crazed | - | hero | 5068 | 100 | 55% | 70 | 33 | 60 | 45 | 30 | 275 + 145 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest) |
| Khargan the Crazed | chaos chariot | hero | 5896 | 110 | 55% | 70 | 78 | 40 | 20 | 75 | 145 + 275 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest) |
| Khargan the Crazed | chaos dragon | hero | 7444 | 70 | 0% | 75 | 95 flying | 54 | 44 | 50 | 140 + 410 | +20 infantry | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Dark Fire of Chaos |
| Khargan the Crazed | chaos steed | hero | 5680 | 120 | 55% | 70 | 78 | 60 | 45 | 30 | 275 + 145 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest) |
| Plagueridden (Death, Nurgle) | - | hero | 4308 | 30 | 0% | 65 | 27 | 40 | 47 | 20 | 110 + 260 magical | - | 20% physical, 15% missile | - | Causes Fear, Daemonic, Encourage, Hide (forest), Banished!, Cloud of Flies, Daemonic Instability |
| Plagueridden (Death, Nurgle) | nurgling palanquin | hero | 6316 | 80 | 0% | 65 | 28 | 40 | 47 | 20 | 110 + 260 magical | - | 20% physical, 15% missile | - | Causes Fear, Daemonic, Encourage, Hide (forest), Banished!, Cloud of Flies, Daemonic Instability |
| Plagueridden (Death, Nurgle) | rot fly | hero | 5116 | 50 | 0% | 65 | 90 flying | 40 | 47 | 28 | 125 + 295 magical | - | 20% physical, 15% missile | - | Can Fly, Causes Fear, Daemonic, Encourage, Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_norsca.md`: Worshippers of the Crow (Marauders, Great Weapons)
- `enemies_warriors_of_chaos_1.md` and `enemies_warriors_of_chaos_2.md`: Bilious Thunderguff (Chaos Giant), Bloab Rotspawned, Chaos Chariots of Nurgle, Chaos Knights of Nurgle, Chaos Knights of Nurgle (Lances), Chaos Lord of Nurgle, Chaos Sorcerer Lord of Nurgle (Death), Chaos Sorcerer Lord of Nurgle (Nurgle), Chaos Sorcerer of Nurgle (Death), Chaos Sorcerer of Nurgle (Nurgle), Chaos Warhounds (Poison), Chaos Warriors of Nurgle, Chaos Warriors of Nurgle (Great Weapons), Chaos Warshrine of Nurgle, Chosen of Nurgle, Chosen of Nurgle (Great Weapons), Daemon Prince of Nurgle, Exalted Hero of Nurgle, Gutrot Spume, Marauder Horsemen of Nurgle (Throwing Axes), Marauders of Nurgle, Marauders of Nurgle (Great Weapons), Morbidex Twiceborn, Orghotts Daemonspew, Putrid Blightkings, Putrid Blightkings (Dual Axes), Putrid Blightkings (Great Weapons), Sons of the Last Plague (Chosen of Nurgle, Great Weapons), The Daemonspew (Forsaken), The Glottkin, The Repugnauts of Brass Keep (Putrid Blightkings, Dual Axes)
