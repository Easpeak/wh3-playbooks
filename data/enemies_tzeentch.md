# Tzeentch as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 25% Exalted Lord of Change (Metal), Exalted Lord of Change (Tzeentch), Kairos Fateweaver, Lord of Change, The Golden Griffin of Theurgy (Lord of Change); 20% Blazing Squealers (Exalted Pink Horrors of Tzeentch), Blue Horrors of Tzeentch, Burning Chariot of Tzeentch, Changebringers, Chaos Furies (Tzeentch), Exalted Flamer of Tzeentch, Exalted Pink Horrors of Tzeentch, Flamers of Tzeentch, Herald of Tzeentch (Metal), Herald of Tzeentch (Metal) on burning chariot, Herald of Tzeentch (Metal) on disc of tzeentch, Herald of Tzeentch (Tzeentch), Herald of Tzeentch (Tzeentch) on burning chariot, Herald of Tzeentch (Tzeentch) on disc of tzeentch, Iridescent Horror (Metal), Iridescent Horror (Metal) on burning chariot, Iridescent Horror (Metal) on disc of tzeentch, Iridescent Horror (Tzeentch), Iridescent Horror (Tzeentch) on burning chariot, Iridescent Horror (Tzeentch) on disc of tzeentch, Pink Horrors of Tzeentch, Screamers of Tzeentch, Shrieking Skyrays (Screamers of Tzeentch), Soul Grinder of Tzeentch, The Blue Scribes, The Changeling, The Chromatic Abominations (Blue Horrors of Tzeentch), The Sourguts (Pink Horrors of Tzeentch)
- missile: 25% Cockatrice; 15% Aekold Helbrass, Aeson the Fallen (Mutalith Vortex Beast), Cultist of Tzeentch, Cultist of Tzeentch on chaos steed, Mutalith Vortex Beast, Vilitch the Curseling
- spell: none
- fire: none
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Blue Horrors of Tzeentch, Chaos Furies (Tzeentch)
- tier 2: Forsaken of Tzeentch, Pink Horrors of Tzeentch, Screamers of Tzeentch, Tzaangors
- tier 3: Centigors of Tzeentch, Cockatrice, Exalted Pink Horrors of Tzeentch, Flamers of Tzeentch, Spawn of Tzeentch
- tier 4: Changebringers, Chaos Knights of Tzeentch, Exalted Flamer of Tzeentch
- tier 5: Burning Chariot of Tzeentch, Doom Knights of Tzeentch, Lord of Change, Mutalith Vortex Beast, Soul Grinder of Tzeentch

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tzaangors | melee infantry | 120 | 9600 | 50 | 55% | 62 | 38 | 26 | 38 | 26 | 21 + 9 magical | - | - | - | Hide (forest), Mark of Tzeentch, Vanguard Deployment, Woodsman, Arcane Charge, Primal Fury |
| Forsaken of Tzeentch | melee infantry | 80 | 8000 | 85 | 0% | 70 | 46 | 32 | 20 | 36 | 44 + 14 magical | - | - | - | Hide (forest), Immune to Psychology, Mark of Tzeentch, Frenzy |
| Blue Horrors of Tzeentch | missile infantry | 160 | 7680 | 5 | 0% | 50 | 38 | 20 | 22 | 10 | 21 + 3 magical flaming | - | 20% physical | 90 m, 13 + 2, 19 per 10 s, magical, flaming | Causes Fear, Daemonic, Hide (forest), Banished!, Daemonic Instability |
| Pink Horrors of Tzeentch | missile infantry | 80 | 6400 | 25 | 0% | 70 | 38 | 22 | 26 | 12 | 20 + 8 magical flaming | - | 20% physical | 130 m, 15 + 5, 25 per 10 s, magical, flaming | Causes Fear, Daemonic, Hide (forest), Banished!, Daemonic Instability |
| Exalted Pink Horrors of Tzeentch | missile infantry | 80 | 7200 | 35 | 0% | 75 | 38 | 30 | 38 | 14 | 22 + 10 magical flaming | - | 20% physical | 130 m, 17 + 8, 31 per 10 s, magical, flaming | Causes Fear, Daemonic, Hide (forest), Arcane Mirth, Banished!, Daemonic Instability |
| Soul Grinder of Tzeentch | missile infantry | 1 | 8188 | 90 | 0% | 70 | 75 | 42 | 35 | 30 | 135 + 315 magical | - | 20% physical | 250 m, 24 + 96, 500 per 10 s, +40 vs large, magical | Causes Fear, Causes Terror, Daemonic, Siege Attacker, Banished!, Daemonic Instability |
| Centigors of Tzeentch | melee cavalry | 60 | 6720 | 35 | 0% | 60 | 84 | 22 | 22 | 42 | 7 + 27 magical | - | - | - | Hide (forest), Mark of Tzeentch, Vanguard Deployment, Woodsman, Arcane Charge, Primal Fury, Rowdy |
| Chaos Knights of Tzeentch | melee cavalry | 60 | 8100 | 120 | 30% | 75 | 70 | 42 | 50 | 44 | 37 + 16 magical | - | - | - | Causes Fear, Hide (forest), Mark of Tzeentch |
| Burning Chariot of Tzeentch | chariot | 1 | 4980 | 20 | 0% | 70 | 85 flying | 35 | 28 | 35 | 125 + 275 magical flaming | +20 infantry | 20% physical | 90 m, 25 + 55, explosion 3 + 7, 1012 per 10 s, magical, flaming | Can Fly, Causes Fear, Daemonic, Fire Whilst Moving, Siege Attacker, Strider, Banished!, Daemonic Instability |
| Chaos Furies (Tzeentch) | monstrous infantry | 60 | 5280 | 25 | 0% | 50 | 110 flying | 36 | 18 | 24 | 32 + 12 magical | - | 20% physical | - | Can Fly, Causes Fear, Daemonic, Vanguard Deployment, Banished!, Daemonic Instability |
| Screamers of Tzeentch | monstrous infantry | 16 | 4880 | 30 | 0% | 60 | 85 flying | 26 | 22 | 26 | 20 + 40 magical | +25 large | 20% physical | - | Can Fly, Causes Fear, Daemonic, Vanguard Deployment, Banished!, Daemonic Instability |
| Flamers of Tzeentch | monstrous infantry | 12 | 3084 | 10 | 0% | 60 | 50 | 28 | 12 | 8 | 12 + 34 magical flaming | - | 20% physical | 90 m, 5 + 13, explosion 3 + 6, 304 per 10 s, magical, flaming | Causes Fear, Daemonic, Banished!, Daemonic Instability |
| Spawn of Tzeentch | monstrous infantry | 16 | 8768 | 10 | 0% | 100 | 42 | 36 | 28 | 35 | 120 + 50 magical | - | - | - | Causes Fear, Hide (forest), Mark of Tzeentch, Siege Attacker, Unbreakable |
| Changebringers | monstrous infantry | 12 | 3216 | 10 | 0% | 60 | 95 flying | 28 | 12 | 25 | 12 + 34 magical flaming | - | 20% physical | 90 m, 5 + 13, explosion 3 + 6, 304 per 10 s, magical, flaming | Can Fly, Causes Fear, Daemonic, Strider, Banished!, Daemonic Instability |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Doom Knights of Tzeentch | monstrous cavalry | 24 | 5880 | 120 | 55% | 80 | 95 flying | 44 | 36 | 52 | 56 + 24 magical | +8 large | - | - | Can Fly, Causes Fear, Mark of Tzeentch, Strider, Vanguard Deployment |
| Cockatrice | monster | 1 | 6120 | 35 | 0% | 60 | 90 flying | 46 | 38 | 40 | 125 + 295 magical | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Petrifying Gaze |
| Exalted Flamer of Tzeentch | monster | 1 | 3180 | 10 | 0% | 70 | 50 | 34 | 20 | 6 | 115 + 250 magical flaming | - | 20% physical | 150 m, 25 + 55, explosion 3 + 7, 1012 per 10 s, magical, flaming | Causes Fear, Daemonic, Banished!, Daemonic Instability |
| Lord of Change | monster | 1 | 7028 | 30 | 0% | 80 | 90 flying | 45 | 45 | 35 | 125 + 295 magical | - | 25% physical | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Siege Attacker, Banished!, Blue Fire of Tzeentch, Daemonic Instability, Pink Fire of Tzeentch |
| Mutalith Vortex Beast | monster | 1 | 8088 | 70 | 0% | 65 | 66 | 45 | 40 | 32 | 140 + 320 magical | +20 infantry | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Aura of Mutation, Gift of Mutation, Tides of Transformation |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Chromatic Abominations (Blue Horrors of Tzeentch) | missile infantry | 160 | 7680 | 5 | 10% | 60 | 38 | 27 | 29 | 10 | 21 + 3 magical flaming | - | 20% physical | 90 m, 13 + 2, 23 per 10 s, magical, flaming | 360 Missile Block, Causes Fear, Daemonic, Hide (forest), Banished!, Barrier Boost, Daemonic Instability |
| The Sourguts (Pink Horrors of Tzeentch) | missile infantry | 80 | 7200 | 25 | 0% | 80 | 38 | 29 | 34 | 12 | 20 + 8 magical flaming | - | 20% physical | 130 m, 15 + 5, 30 per 10 s, magical, flaming | Causes Fear, Daemonic, Hide (forest), Banished!, Daemonic Instability, Sour Discharge |
| Blazing Squealers (Exalted Pink Horrors of Tzeentch) | missile infantry | 80 | 7200 | 35 | 0% | 85 | 38 | 38 | 48 | 14 | 22 + 10 magical flaming | - | 20% physical | 130 m, 17 + 8, 38 per 10 s, magical, flaming | Causes Fear, Daemonic, Hide (forest), Arcane Mirth, Banished!, Conduit of Infinity, Daemonic Instability |
| Shrieking Skyrays (Screamers of Tzeentch) | monstrous infantry | 16 | 4880 | 30 | 0% | 70 | 85 flying | 34 | 29 | 26 | 20 + 40 magical | +25 large | 20% physical | - | Can Fly, Causes Fear, Daemonic, Vanguard Deployment, Banished!, Daemonic Instability, Lamprey's Bite |
| Knights of Immolation (Doom Knights of Tzeentch) | monstrous cavalry | 24 | 5880 | 120 | 55% | 90 | 95 flying | 54 | 45 | 52 | 56 + 24 magical flaming | +8 large | - | - | Can Fly, Causes Fear, Mark of Tzeentch, Strider, Vanguard Deployment, Searing Torrent |
| The Golden Griffin of Theurgy (Lord of Change) | monster | 1 | 7028 | 90 | 0% | 90 | 90 flying | 56 | 56 | 35 | 125 + 295 magical | - | 25% physical | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Siege Attacker, Banished!, Daemonic Instability, Gehenna's Golden Hounds, Searing Doom |
| Aeson the Fallen (Mutalith Vortex Beast) | monster | 1 | 8088 | 70 | 0% | 75 | 66 | 56 | 50 | 32 | 140 + 320 magical | +20 infantry | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Aura of Mutation, Gift of Mutation, Maelstrom of Change, Tides of Transformation |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exalted Lord of Change (Metal, Tzeentch) | - | lord | 7828 | 30 | 0% | 85 | 90 flying | 50 | 50 | 40 | 135 + 315 magical | - | 25% physical | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability |
| Herald of Tzeentch (Metal, Tzeentch) | - | lord | 3808 | 35 | 0% | 70 | 38 | 35 | 35 | 20 | 250 + 125 magical flaming | - | 20% physical | 130 m, 225 + 75, 375 per 10 s, magical, flaming; with Warpflame Bolts: 130 m, 175 + 125, 375 per 10 s, magical, flaming | Causes Fear, Daemonic, Encourage, Fire Whilst Moving, Hide (forest), Banished!, Daemonic Instability |
| Herald of Tzeentch (Metal, Tzeentch) | disc of tzeentch | lord | 4208 | 35 | 0% | 70 | 95 flying | 35 | 35 | 35 | 250 + 125 magical flaming | - | 20% physical | 130 m, 225 + 75, 375 per 10 s, magical, flaming; with Warpflame Bolts: 130 m, 175 + 125, 375 per 10 s, magical, flaming | Can Fly, Causes Fear, Daemonic, Encourage, Fire Whilst Moving, Strider, Banished!, Daemonic Instability |
| Herald of Tzeentch (Metal, Tzeentch) | burning chariot | lord | 5396 | 35 | 0% | 70 | 85 flying | 35 | 28 | 35 | 125 + 275 magical flaming | +20 infantry | 20% physical | 130 m, 225 + 75, 375 per 10 s, magical, flaming; 2 x blue horror fire bolt rider secondary: 90 m, 13 + 2, 19 per 10 s, magical, flaming; with Warpflame Bolts: 130 m, 175 + 125, 375 per 10 s, magical, flaming | Can Fly, Causes Fear, Daemonic, Encourage, Fire Whilst Moving, Strider, Banished!, Daemonic Instability |
| Kairos Fateweaver | - | lord | 8048 | 50 | 0% | 85 | 90 flying | 35 | 20 | 20 | 125 + 295 magical | - | 25% physical | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability |
| The Changeling | - | lord | 4321 | 25 | 0% | 75 | 50 | 30 | 50 | 30 | 250 + 125 magical flaming | - | 20% physical | - | Causes Fear, Daemonic, Encourage, Hide (forest), Siege Attacker, Banished!, Cowled & Cloaked, Daemonic Instability |
| Vilitch the Curseling | - | lord | 5000 | 80 | 0% | 70 | 35 | 55 | 55 | 30 | 330 + 140 magical | - | 15% missile | - | Encourage, Hide (forest), Mark of Tzeentch, Siege Attacker |
| Aekold Helbrass | - | hero | 5808 | 120 | 20% | 80 | 35 | 60 | 40 | 50 | 140 + 330 magical | +15 infantry | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Mark of Tzeentch, Thorn's Aura |
| Cultist of Tzeentch | - | hero | 3688 | 15 | 0% | 55 | 34 | 25 | 30 | 15 | 200 + 85 magical | - | 15% missile | - | Encourage, Hide (forest), Mark of Tzeentch |
| Cultist of Tzeentch | warshrine | hero | 11250 | 60 | 0% | 55 | 38 | 35 | 30 | 25 | 250 + 125 magical | - | - | - | Causes Fear, Encourage, Mark of Tzeentch, Siege Attacker, Favour of the Ruinous Powers, Giver of Arcane Glory |
| Cultist of Tzeentch | chaos steed | hero | 4096 | 45 | 0% | 55 | 78 | 25 | 30 | 30 | 200 + 85 magical | - | 15% missile | - | Encourage, Hide (forest), Mark of Tzeentch |
| Iridescent Horror (Metal, Tzeentch) | - | hero | 3408 | 35 | 0% | 65 | 38 | 30 | 30 | 20 | 210 + 90 magical flaming | - | 20% physical | 130 m, 203 + 67, 338 per 10 s, magical, flaming | Causes Fear, Daemonic, Encourage, Fire Whilst Moving, Hide (forest), Banished!, Daemonic Instability |
| Iridescent Horror (Metal, Tzeentch) | disc of tzeentch | hero | 3808 | 35 | 0% | 65 | 95 flying | 30 | 30 | 35 | 210 + 90 magical flaming | - | 20% physical | 130 m, 203 + 67, 338 per 10 s, magical, flaming | Can Fly, Causes Fear, Daemonic, Encourage, Fire Whilst Moving, Strider, Banished!, Daemonic Instability |
| Iridescent Horror (Metal, Tzeentch) | burning chariot | hero | 4996 | 35 | 0% | 65 | 85 flying | 35 | 28 | 35 | 125 + 275 magical flaming | +20 infantry | 20% physical | 130 m, 203 + 67, 338 per 10 s, magical, flaming; 2 x blue horror fire bolt rider secondary: 90 m, 13 + 2, 19 per 10 s, magical, flaming | Can Fly, Causes Fear, Daemonic, Encourage, Fire Whilst Moving, Strider, Banished!, Daemonic Instability |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Blue Scribes | - | hero | 3520 | 20 | 0% | 70 | 95 flying | 35 | 25 | 22 | 115 + 265 magical | - | 20% physical | 130 m, 225 + 75, 417 per 10 s, magical, flaming | Can Fly, Causes Fear, Daemonic, Encourage, Fire Whilst Moving, Scrolls of Sorcery, Banished!, Daemonic Instability, Spell Syphon |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_norsca.md`: Followers of the Great Eagle (Marauder Chariots)
- `enemies_warriors_of_chaos_1.md` and `enemies_warriors_of_chaos_2.md`: Chaos Chariots of Tzeentch, Chaos Knights of Tzeentch (Lances), Chaos Lord of Tzeentch, Chaos Sorcerer Lord of Tzeentch (Metal), Chaos Sorcerer Lord of Tzeentch (Tzeentch), Chaos Sorcerer of Tzeentch (Metal), Chaos Sorcerer of Tzeentch (Tzeentch), Chaos Warriors of Tzeentch, Chaos Warriors of Tzeentch (Halberds), Chaos Warshrine of Tzeentch, Chosen of Tzeentch, Chosen of Tzeentch (Halberds), Daemon Prince of Tzeentch, Exalted Hero of Tzeentch, Marauder Horsemen of Tzeentch, Marauders of Tzeentch, Marauders of Tzeentch (Spears), Sarthorael the Everwatcher, The Severed Claw (Aspiring Champions), Wyrd Spawn (Chaos Spawn)
