# Dark Elves as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 40% Doomfire Warlocks, Slaanesh's Harvesters (Doomfire Warlocks); 20% Crone Hellebron, Crone Hellebron on dark steed, Death Hag, Malekith, Malekith on cold one, Malekith on cold one chariot, Sisters of Slaughter, Sisters of the Singing Doom (Witch Elves), Witch Elves; 15% Malekith on black dragon
- missile: 35% Chill of Sontar (War Hydra), Kharibdyss, War Hydra; 25% Black Dragon, Bloodwrack Shrine, Crone Hellebron on cauldron of blood, Death Hag on cauldron of blood, Dreadlord (Sword & Crossbow) on black dragon, Dreadlord (Sword & Shield) on black dragon, Lokhir Fellheart on black dragon, Malekith on black dragon, Rakarth on black dragon, Supreme Sorceress (Beasts) on black dragon, Supreme Sorceress (Dark) on black dragon, Supreme Sorceress (Death) on black dragon, Supreme Sorceress (Fire) on black dragon, Supreme Sorceress (Shadows) on black dragon; 15% 77 entries, see the tables
- spell: 25% Bloodwrack Shrine, Crone Hellebron on cauldron of blood, Death Hag on cauldron of blood, Morathi, Morathi on dark pegasus
- fire: none
- ward: none
- Regeneration: Chill of Sontar (War Hydra), War Hydra
  The ability also makes its owner 20% weaker to fire, on top of the values above.

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Dreadspears
- tier 1: Bleakswords, Darkshards
- tier 2: Dark Riders, Dark Riders (Repeater Crossbows), Darkshards (Shields), Shades, Witch Elves
- tier 3: Black Ark Corsairs, Black Ark Corsairs (Handbows), Bloodwrack Medusa, Dark Riders (Shields), Doomfire Warlocks, Harpies, Reaper Bolt Throwers, Scourgerunner Chariots, Shades (Dual Weapons), Shades (Greatswords), Sisters of Slaughter
- tier 4: Black Guard of Naggarond, Cold One Chariots, Cold One Knights, Feral Manticore, Har Ganeth Executioners, Kharibdyss, War Hydra
- tier 5: Black Dragon, Bloodwrack Shrine, Cold One Dread Knights
- no ordinary building: landmark, ship, mechanic, script or battle only: Explosive Squig, Feral Mammoth, Giant Wolves

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bleakswords | melee infantry | 120 | 7560 | 40 | 55% | 66 | 33 | 36 | 32 | 16 | 25 + 7 | - | - | - | Hide (forest), Murderous Prowess |
| Dreadspears | melee infantry | 120 | 7560 | 40 | 55% | 66 | 33 | 26 | 42 | 8 | 19 + 6 | +14 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Murderous Prowess |
| Black Ark Corsairs | melee infantry | 100 | 6900 | 80 | 0% | 66 | 40 | 36 | 28 | 20 | 25 + 10 | +8 infantry | - | - | Hide (forest), Murderous Prowess |
| Witch Elves | melee infantry | 100 | 6500 | 5 | 0% | 72 | 44 | 38 | 26 | 24 | 30 + 10 | +8 infantry | 20% physical | - | Hide (forest), Frenzy, Murderous Mastery, Witchbrew |
| Sisters of Slaughter | melee infantry | 100 | 7500 | 5 | 20% | 82 | 44 | 40 | 58 | 20 | 27 + 11 | - | 20% physical | - | Hide (forest), Murderous Mastery, The Trial of Blades |
| Har Ganeth Executioners | melee infantry | 100 | 8400 | 100 | 0% | 82 | 31 | 46 | 34 | 32 | 14 + 32 | +14 infantry | - | - | Hide (forest), Immune to Psychology, Murderous Mastery |
| Black Guard of Naggarond | melee infantry | 100 | 9000 | 100 | 0% | 90 | 31 | 36 | 48 | 18 | 14 + 30 | +24 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Immune to Psychology, Murderous Mastery |
| Darkshards | missile infantry | 90 | 5670 | 30 | 0% | 56 | 33 | 18 | 16 | 6 | 19 + 5 | - | - | 125 m, 3 + 11, 20 per 10 s | Hide (forest), Murderous Prowess |
| Darkshards (Shields) | missile infantry | 90 | 5670 | 30 | 55% | 56 | 33 | 18 | 24 | 6 | 19 + 5 | - | - | 125 m, 3 + 11, 20 per 10 s | Hide (forest), Murderous Prowess |
| Black Ark Corsairs (Handbows) | missile infantry | 100 | 6900 | 80 | 0% | 66 | 40 | 32 | 28 | 16 | 25 + 7 | - | - | 70 m, 9 + 3, 20 per 10 s | Fire Whilst Moving, Hide (forest), Murderous Prowess |
| Shades | missile infantry | 80 | 6720 | 30 | 0% | 68 | 42 | 40 | 32 | 16 | 21 + 9 | - | - | 130 m, 3 + 12, 30 per 10 s | Stalk, Vanguard Deployment, Murderous Prowess |
| Shades (Dual Weapons) | missile infantry | 80 | 6720 | 30 | 0% | 68 | 42 | 44 | 30 | 20 | 25 + 10 | +8 infantry | - | 130 m, 3 + 12, 30 per 10 s | Stalk, Vanguard Deployment, Murderous Prowess |
| Shades (Greatswords) | missile infantry | 80 | 6720 | 30 | 0% | 68 | 42 | 40 | 34 | 20 | 10 + 26 | +14 infantry | - | 130 m, 3 + 12, 30 per 10 s | Stalk, Vanguard Deployment, Murderous Prowess |
| Dark Riders | melee cavalry | 60 | 5520 | 30 | 0% | 55 | 92 | 24 | 24 | 40 | 21 + 7 | - | - | - | Hide (forest), Vanguard Deployment, Murderous Prowess |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dark Riders (Shields) | melee cavalry | 60 | 5520 | 30 | 35% | 55 | 92 | 24 | 30 | 40 | 21 + 7 | - | - | - | Hide (forest), Vanguard Deployment, Murderous Prowess |
| Cold One Knights | melee cavalry | 48 | 6480 | 90 | 35% | 75 | 66 | 28 | 30 | 44 | 12 + 30 | +14 large | - | - | Causes Fear, Hide (forest), Murderous Prowess, Primal Instincts |
| Doomfire Warlocks | melee cavalry | 60 | 5520 | 15 | 0% | 65 | 92 | 32 | 28 | 40 | 32 + 13 magical | - | 40% physical | - | Hide (forest), Vanguard Deployment, Frenzy, Lesser Doombolt, Murderous Prowess, Soulblight |
| Cold One Dread Knights | melee cavalry | 48 | 7200 | 120 | 35% | 80 | 66 | 40 | 44 | 40 | 14 + 34 | - | - | - | Causes Fear, Hide (forest), Murderous Prowess, Primal Instincts |
| Dark Riders (Repeater Crossbows) | missile cavalry | 60 | 5340 | 30 | 0% | 52 | 92 | 18 | 16 | 20 | 19 + 5 | - | - | 115 m, 3 + 11, 20 per 10 s | Hide (forest), Vanguard Deployment, Murderous Prowess |
| Scourgerunner Chariots | chariot | 12 | 4888 | 80 | 0% | 65 | 84 | 24 | 23 | 40 | 25 + 15 | +18 infantry | - | 150 m, 12 + 40, 149 per 10 s, +40 vs large | Fire Whilst Moving, Hide (forest), Murderous Prowess |
| Cold One Chariots | chariot | 12 | 6208 | 110 | 0% | 65 | 66 | 30 | 26 | 65 | 19 + 46 | +22 infantry | - | 125 m, 8 + 24, 183 per 10 s | Causes Fear, Hide (forest), Murderous Prowess, Primal Instincts |
| Explosive Squig | war beast | 1 | 668 | 50 | 0% | 36 | 58 | 26 | 20 | 40 | 9 + 24 | +11 infantry | - | - | Hide (forest), Immune to Psychology, Squig, Squigs Go Boom |
| Giant Wolves | war beast | 48 | 6864 | 15 | 0% | 45 | 95 | 26 | 21 | 38 | 29 + 13 | - | 15% missile | - | Causes Fear, Hide (forest), Strider, Vanguard Deployment |
| Harpies | monstrous infantry | 60 | 5220 | 15 | 0% | 52 | 82 flying | 22 | 38 | 20 | 32 + 12 | - | - | - | Can Fly, Vanguard Deployment |
| Feral Manticore | monster | 1 | 5103 | 45 | 0% | 56 | 85 flying | 40 | 34 | 50 | 290 + 155 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Feral Rage I, Feral Rage II |
| Bloodwrack Medusa | monster | 1 | 6420 | 30 | 0% | 65 | 58 | 45 | 40 | 52 | 130 + 260 | +30 large | - | 125 m, 15 + 30, explosion 15 + 30, 450 per 10 s, magical | Causes Fear, Causes Terror, Siege Attacker, Murderous Prowess |
| Feral Mammoth | monster | 1 | 12988 | 50 | 0% | 60 | 56 | 30 | 28 | 68 | 155 + 370 | +34 infantry | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Feral Rage I, Feral Rage II |
| War Hydra | monster | 1 | 10400 | 60 | 0% | 65 | 46 | 52 | 32 | 45 | 140 + 300 | - | 35% missile | - | Causes Fear, Causes Terror, Siege Attacker, Another Takes its Place, Fiery Breath, Regeneration |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kharibdyss | monster | 1 | 10400 | 60 | 0% | 65 | 46 | 60 | 38 | 45 | 150 + 350 | +30 large | 35% missile | - | Causes Fear, Causes Terror, Siege Attacker, Abyssal Howl |
| Black Dragon | monster | 1 | 8324 | 90 | 0% | 70 | 95 flying | 50 | 46 | 50 | 140 + 380 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Noxious Breath |
| Reaper Bolt Throwers | warmachine | 32 | 3536 | 30 | 0% | 70 | 33 | 10 | 15 | 2 | 19 + 5 | - | - | 350 m, 30 + 120, 136 per 10 s, +50 vs large; Multi-Shot Round: 350 m, 3 + 8, 160 per 10 s, +11 vs infantry | Cannot Run, Hide (forest), Siege Attacker, Murderous Prowess |
| Bloodwrack Shrine | warmachine | 3 | 7116 | 80 | 0% | 80 | 50 | 22 | 26 | 39 | 120 + 80 | +20 infantry | 25% missile, 25% spell | 125 m, 15 + 30, explosion 15 + 30, 450 per 10 s, magical; 2 x veh bloodwrack shrine throwing dagger: 55 m, 24 + 6, 75 per 10 s | Causes Fear, Causes Terror, Fire Whilst Moving, Aura of Agony, Aura of Ardour, Murderous Prowess |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Hellebronai (Dreadspears) | melee infantry | 120 | 7560 | 40 | 55% | 76 | 33 | 34 | 52 | 8 | 19 + 6 | +14 large | - | - | Charge Reflection, Expert Charge Defence, Hide (forest), Murderous Prowess |
| Sisters of the Singing Doom (Witch Elves) | melee infantry | 100 | 6500 | 5 | 0% | 82 | 44 | 48 | 34 | 24 | 30 + 10 | +8 infantry | 20% physical | - | Causes Fear, Causes Terror, Hide (forest), Frenzy, Murderous Mastery, Witchbrew |
| Blades of the Blood Queen (Har Ganeth Executioners) | melee infantry | 100 | 8400 | 100 | 0% | 92 | 31 | 57 | 43 | 32 | 14 + 32 | +14 infantry | - | - | Hide (forest), Immune to Psychology, Frenzy, Guardian, Murderous Mastery |
| The Bolt-fiends (Darkshards, Shields) | missile infantry | 90 | 5670 | 30 | 55% | 66 | 33 | 24 | 31 | 6 | 19 + 5 | - | - | 145 m, 3 + 11, 24 per 10 s | Hide (forest), Murderous Prowess |
| Slaanesh's Harvesters (Doomfire Warlocks) | melee cavalry | 60 | 5520 | 15 | 0% | 75 | 92 | 41 | 36 | 40 | 32 + 13 magical | - | 40% physical | - | Causes Fear, Hide (forest), Vanguard Deployment, Frenzy, Murderous Prowess, Soul Stealer, Word of Pain |
| Knights of the Ebon Claw (Dread Knights) | melee cavalry | 48 | 7200 | 120 | 35% | 90 | 66 | 50 | 54 | 40 | 14 + 34 | - | - | - | Causes Fear, Causes Terror, Hide (forest), Murderous Mastery, Primal Instincts |
| Raven Heralds (Dark Riders) | missile cavalry | 24 | 4272 | 30 | 0% | 62 | 105 flying | 25 | 22 | 20 | 19 + 5 | - | - | 115 m, 6 + 22, 49 per 10 s | Can Fly, Vanguard Deployment, Murderous Prowess |
| Ravagers of Rakarth (Scourgerunner Chariots) | chariot | 12 | 4888 | 80 | 0% | 75 | 84 | 31 | 30 | 40 | 25 + 15 | +18 infantry | - | 150 m, 12 + 40, 181 per 10 s, +40 vs large | Fire Whilst Moving, Hide (forest), Barbed Net, Murderous Prowess |
| The Crows of Khaine (Harpies) | monstrous infantry | 60 | 5220 | 15 | 0% | 62 | 82 flying | 29 | 48 | 20 | 32 + 12 | - | - | - | Can Fly, Causes Fear, Vanguard Deployment, Crowfeast |
| The Siren of Red Ruin (Bloodwrack Medusa) | monster | 1 | 6420 | 30 | 0% | 75 | 58 | 56 | 50 | 52 | 130 + 260 | +30 large | - | 125 m, 15 + 30, explosion 15 + 30, 549 per 10 s, magical | Causes Fear, Causes Terror, Siege Attacker, Murderous Prowess, Wail of Malice |
| Chill of Sontar (War Hydra) | monster | 1 | 10400 | 60 | 0% | 75 | 46 | 64 | 41 | 45 | 140 + 300 | - | 35% missile | - | Causes Fear, Causes Terror, Siege Attacker, Another Takes its Place, Frost Breath, Regeneration |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Crone Hellebron | - | lord | 4288 | 15 | 0% | 80 | 44 | 70 | 50 | 55 | 140 + 330 | +20 infantry | 20% physical | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Frenzy, Gaze of Khaine, Murderous Mastery |
| Crone Hellebron | dark steed | lord | 4696 | 15 | 0% | 80 | 92 | 70 | 50 | 75 | 140 + 330 | +20 infantry | 20% physical | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Frenzy, Gaze of Khaine, Murderous Mastery |
| Crone Hellebron | cauldron of blood | lord | 7032 | 80 | 0% | 80 | 50 | 40 | 28 | 35 | 105 + 245 | +20 infantry | 25% missile, 25% spell | 55 m, 24 + 6, 75 per 10 s | Causes Fear, Causes Terror, Encourage, Siege Attacker, Bloodshield of Khaine, Frenzy, Fury of Khaine, Gaze of Khaine, Murderous Mastery |
| Crone Hellebron | manticore | lord | 5476 | 80 | 0% | 80 | 85 flying | 60 | 38 | 75 | 140 + 330 | +20 infantry | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Frenzy, Gaze of Khaine, Murderous Mastery |
| Dreadlord (Sword & Crossbow) | - | lord | 4068 | 90 | 0% | 80 | 36 | 60 | 45 | 35 | 260 + 140 | - | 15% missile | 125 m, 40 + 140, 300 per 10 s | Encourage, Hide (forest), Murderous Prowess |
| Dreadlord (Sword & Crossbow) | dark steed | lord | 4576 | 90 | 0% | 80 | 92 | 60 | 45 | 55 | 260 + 140 | - | 15% missile | 125 m, 40 + 140, 300 per 10 s | Encourage, Fire Whilst Moving, Hide (forest), Murderous Prowess |
| Dreadlord (Sword & Crossbow) | cold one | lord | 4792 | 115 | 0% | 80 | 68 | 60 | 45 | 55 | 120 + 280 | - | 15% missile | 125 m, 40 + 140, 300 per 10 s | Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), Murderous Prowess |
| Dreadlord (Sword & Crossbow) | black dragon | lord | 8444 | 90 | 0% | 80 | 95 flying | 52 | 46 | 50 | 140 + 380 | - | 25% missile | 125 m, 40 + 140, 300 per 10 s | Can Fly, Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Siege Attacker, Noxious Breath |
| Dreadlord (Sword & Crossbow) | dark pegasus | lord | 4980 | 90 | 0% | 80 | 105 flying | 60 | 45 | 65 | 260 + 140 | - | 15% missile | 125 m, 40 + 140, 300 per 10 s | Can Fly, Encourage, Fire Whilst Moving, Murderous Prowess |
| Dreadlord (Sword & Shield) | - | lord | 4068 | 90 | 55% | 80 | 36 | 65 | 55 | 45 | 260 + 140 | - | 15% missile | - | Encourage, Hide (forest), Murderous Prowess |
| Dreadlord (Sword & Shield) | dark steed | lord | 4576 | 90 | 35% | 80 | 92 | 65 | 55 | 65 | 260 + 140 | - | 15% missile | - | Encourage, Hide (forest), Murderous Prowess |
| Dreadlord (Sword & Shield) | cold one | lord | 4792 | 115 | 35% | 80 | 68 | 65 | 55 | 65 | 120 + 280 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Murderous Prowess |
| Dreadlord (Sword & Shield) | black dragon | lord | 8444 | 90 | 0% | 80 | 95 flying | 52 | 46 | 50 | 140 + 380 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Noxious Breath |
| Dreadlord (Sword & Shield) | dark pegasus | lord | 4980 | 90 | 35% | 80 | 105 flying | 65 | 55 | 75 | 260 + 140 | - | 15% missile | - | Can Fly, Encourage, Murderous Prowess |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| High Beastmaster | - | lord | 3928 | 50 | 0% | 80 | 46 | 50 | 55 | 40 | 310 + 130 | +25 large | 15% missile | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Murderous Prowess, Whiplash! |
| High Beastmaster | scourgerunner chariot | lord | 5256 | 80 | 0% | 80 | 84 | 36 | 25 | 40 | 240 + 120 | +28 infantry | 15% missile | 150 m, 56 + 200, 731 per 10 s, +80 vs large | Encourage, Hide (forest), Murderous Prowess, Whiplash! |
| High Beastmaster | manticore | lord | 5476 | 80 | 0% | 80 | 85 flying | 55 | 45 | 65 | 290 + 155 | +15 large | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Murderous Prowess, Whiplash! |
| Lokhir Fellheart | - | lord | 4288 | 110 | 0% | 80 | 46 | 60 | 60 | 50 | 290 + 160 | +30 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Dreaded Duellist, Merciless Slaver, Murderous Prowess |
| Lokhir Fellheart | black dragon | lord | 8444 | 90 | 0% | 80 | 95 flying | 60 | 46 | 50 | 150 + 410 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Dreaded Duellist, Merciless Slaver, Noxious Breath |
| Malekith | - | lord | 4288 | 90 | 60% | 85 | 36 | 65 | 55 | 45 | 273 + 147 | - | 20% physical, 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Siege Attacker, Murderous Prowess |
| Malekith | cold one | lord | 4980 | 110 | 35% | 85 | 68 | 65 | 55 | 65 | 126 + 294 | - | 20% physical, 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Siege Attacker, Murderous Prowess |
| Malekith | cold one chariot | lord | 5740 | 110 | 0% | 85 | 66 | 38 | 27 | 90 | 130 + 270 | +28 infantry | 20% physical, 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Siege Attacker, Murderous Prowess |
| Malekith | black dragon | lord | 8444 | 90 | 0% | 85 | 95 flying | 60 | 50 | 50 | 150 + 410 | - | 15% physical, 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Noxious Breath |
| Malus Darkblade | - | lord | 4288 | 90 | 0% | 85 | 36 | 60 | 60 | 45 | 120 + 280 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Murderous Prowess, The Blood Price, The Daemon's Curse, Tz'arkan |
| Malus Darkblade | cold one | lord | 4980 | 110 | 0% | 85 | 68 | 60 | 60 | 65 | 135 + 315 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Murderous Prowess, The Blood Price, The Daemon's Curse, Tz'arkan |
| Morathi | - | lord | 3688 | 15 | 0% | 85 | 43 | 55 | 40 | 55 | 100 + 240 | +15 large | 15% missile, 25% spell | - | Encourage, Hide (forest), Siege Attacker, Murderous Prowess |
| Morathi | dark pegasus | lord | 4576 | 40 | 0% | 85 | 105 flying | 55 | 40 | 85 | 100 + 240 | +15 large | 15% missile, 25% spell | - | Can Fly, Encourage, Siege Attacker, Murderous Prowess |
| Rakarth | - | lord | 4288 | 90 | 0% | 80 | 46 | 55 | 50 | 45 | 150 + 250 | +30 large | 15% missile | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Siege Attacker, Murderous Prowess, Whiplash! |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Rakarth | scourgerunner chariot | lord | 5756 | 90 | 0% | 80 | 84 | 36 | 25 | 45 | 240 + 120 | +28 infantry | 15% missile | 150 m, 56 + 200, 731 per 10 s, +80 vs large | Encourage, Hide (forest), Siege Attacker, Murderous Prowess, Whiplash! |
| Rakarth | manticore | lord | 5476 | 80 | 0% | 80 | 85 flying | 55 | 45 | 65 | 165 + 280 | +15 large | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Murderous Prowess, Whiplash! |
| Rakarth | black dragon | lord | 8444 | 90 | 0% | 80 | 95 flying | 55 | 50 | 50 | 150 + 410 | +15 large | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Murderous Prowess, Noxious Breath, Whiplash! |
| Supreme Sorceress (Beasts, Dark, Death, Fire, Shadows) | - | lord | 3820 | 10 | 0% | 75 | 36 | 39 | 30 | 15 | 200 + 85 | - | 15% missile | - | Encourage, Hide (forest), Murderous Prowess |
| Supreme Sorceress (Beasts, Dark, Death, Fire, Shadows) | dark steed | lord | 4228 | 40 | 0% | 75 | 92 | 39 | 30 | 35 | 200 + 85 | - | 15% missile | - | Encourage, Hide (forest), Murderous Prowess |
| Supreme Sorceress (Beasts, Dark, Death, Fire, Shadows) | cold one | lord | 4428 | 60 | 0% | 75 | 68 | 39 | 30 | 35 | 85 + 200 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Murderous Prowess |
| Supreme Sorceress (Beasts, Dark, Death, Fire, Shadows) | dark pegasus | lord | 4428 | 40 | 0% | 75 | 105 flying | 39 | 30 | 50 | 200 + 85 | - | 15% missile | - | Can Fly, Encourage, Murderous Prowess |
| Supreme Sorceress (Beasts, Dark, Death, Fire, Shadows) | manticore | lord | 5276 | 80 | 0% | 75 | 85 flying | 40 | 34 | 50 | 290 + 155 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Murderous Prowess |
| Supreme Sorceress (Beasts, Dark, Death, Fire, Shadows) | black dragon | lord | 8332 | 90 | 0% | 75 | 95 flying | 50 | 46 | 50 | 140 + 380 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Noxious Breath |
| Death Hag | - | hero | 3688 | 10 | 0% | 75 | 44 | 62 | 35 | 35 | 280 + 120 | +20 infantry | 20% physical | - | Encourage, Hide (forest), Frenzy, Murderous Mastery |
| Death Hag | cauldron of blood | hero | 5732 | 80 | 0% | 75 | 50 | 34 | 28 | 35 | 85 + 205 | +20 infantry | 25% missile, 25% spell | 55 m, 24 + 6, 75 per 10 s | Causes Fear, Causes Terror, Encourage, Bloodshield of Khaine, Frenzy, Fury of Khaine, Murderous Mastery |
| Khainite Assassin | - | hero | 3688 | 30 | 0% | 65 | 45 | 70 | 42 | 18 | 230 + 120 | - | 15% missile | 70 m, 140 + 40, 720 per 10 s | Encourage, Fire Whilst Moving, Immune to Psychology, Siege Attacker, Stalk, Strider, Vanguard Deployment, Murderous Mastery |
| Master | - | hero | 3700 | 90 | 55% | 75 | 36 | 36 | 50 | 20 | 145 + 215 | +30 large | 15% missile | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Guardian, Murderous Prowess |
| Master | dark steed | hero | 4296 | 90 | 35% | 75 | 92 | 36 | 50 | 55 | 145 + 215 | +30 large | 15% missile | - | Encourage, Hide (forest), Guardian, Murderous Prowess |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Master | cold one | hero | 4486 | 110 | 35% | 75 | 68 | 36 | 50 | 55 | 80 + 280 | +30 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Guardian, Murderous Prowess |
| Master | dark pegasus | hero | 4614 | 90 | 0% | 75 | 105 flying | 36 | 50 | 60 | 145 + 215 | +30 large | 15% missile | - | Can Fly, Encourage, Guardian, Murderous Prowess |
| Master | cold one chariot | hero | 5130 | 110 | 35% | 75 | 66 | 32 | 28 | 85 | 90 + 210 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Guardian, Murderous Prowess |
| Sorceress (Beasts, Dark, Death, Fire, Shadows) | - | hero | 3420 | 10 | 0% | 60 | 36 | 39 | 30 | 15 | 200 + 85 | - | 15% missile | - | Encourage, Hide (forest), Murderous Prowess |
| Sorceress (Beasts, Dark, Death, Fire, Shadows) | dark steed | hero | 3848 | 40 | 0% | 60 | 92 | 39 | 30 | 35 | 200 + 85 | - | 15% missile | - | Encourage, Hide (forest), Murderous Prowess |
| Sorceress (Beasts, Dark, Death, Fire, Shadows) | cold one | hero | 4016 | 60 | 0% | 60 | 68 | 39 | 30 | 35 | 85 + 200 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Murderous Prowess |
| Sorceress (Beasts, Dark, Death, Fire, Shadows) | dark pegasus | hero | 4176 | 40 | 0% | 60 | 105 flying | 39 | 30 | 50 | 200 + 85 | - | 15% missile | - | Can Fly, Encourage, Murderous Prowess |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_greenskins_1.md` and `enemies_greenskins_2.md`: Feral Wyvern
- `enemies_kislev.md`: Feral Bears, Feral Ice Bears
- `enemies_lizardmen_1.md` and `enemies_lizardmen_2.md`: Feral Carnosaur, Feral Cold Ones, Feral Stegadon
- `enemies_ogre_kingdoms.md`: Sabretusk Pack
- `enemies_wood_elves.md`: Giant Spiders
