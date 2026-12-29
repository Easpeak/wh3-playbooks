# Slaanesh as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 25% Azazel, Exalted Keeper of Secrets (Shadows), Exalted Keeper of Secrets (Slaanesh), Keeper of Secrets, N'Kari, The Marquis of Masochism (Keeper of Secrets); 20% 49 entries, see the tables; 5% Cultist of Slaanesh on warshrine, Devoted Marauders of Slaanesh, Devoted Marauders of Slaanesh (Hellscourges), Devoted Marauders of Slaanesh (Spears), Hellstriders of Slaanesh, Hellstriders of Slaanesh (Hellscourges), Slaangors, Spawn of Slaanesh, Styrkaar of the Sortsvinaer, The Princes of Perfection (Devoted Marauders of Slaanesh, Spears)
- missile: 45% Preyton, Scourge of Arden (Preyton); 25% Devotees of Slaanesh, Devotees of Slaanesh (Crossbows); 15% Cultist of Slaanesh on warshrine, Druchii Anointed, Druchii Anointed on cold one, Styrkaar of the Sortsvinaer
- spell: none
- fire: none
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Daemonettes of Slaanesh, Devoted Marauders of Slaanesh
- tier 1: Chaos Furies (Slaanesh), Devoted Marauders of Slaanesh (Spears), Hellstriders of Slaanesh
- tier 2: Devoted Marauders of Slaanesh (Hellscourges), Hellstriders of Slaanesh (Hellscourges), Slaangors
- tier 3: Devotees of Slaanesh, Devotees of Slaanesh (Crossbows), Exalted Daemonettes of Slaanesh, Fiends of Slaanesh, Seeker Chariots, Seekers of Slaanesh, Spawn of Slaanesh
- tier 4: Champions Of Slaanesh, Exalted Seeker Chariot, Heartseekers of Slaanesh, Hellflayers, Preyton
- tier 5: Keeper of Secrets, Pleasureseekers, Soul Grinder of Slaanesh

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Devoted Marauders of Slaanesh | melee infantry | 120 | 9360 | 15 | 35% | 60 | 40 | 34 | 28 | 18 | 21 + 7 | - | 5% physical | - | Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Devoted Marauders of Slaanesh (Spears) | melee infantry | 120 | 9360 | 15 | 35% | 60 | 40 | 28 | 32 | 6 | 20 + 5 | +15 large | 5% physical | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Devoted Marauders of Slaanesh (Hellscourges) | melee infantry | 120 | 9360 | 15 | 35% | 60 | 40 | 30 | 38 | 18 | 26 + 4 | - | 5% physical | - | Charge Reflection, Expert Charge Defence, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Slaangors | melee infantry | 120 | 9000 | 30 | 0% | 62 | 50 | 34 | 26 | 26 | 28 + 8 | +8 infantry | 5% physical | - | Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Vanguard Deployment, Woodsman, Pleasure Through Pain, Primal Fury |
| Daemonettes of Slaanesh | melee infantry | 100 | 6800 | 10 | 0% | 75 | 54 | 40 | 36 | 30 | 12 + 24 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Hide (forest), Strider, Banished!, Daemonic Instability |
| Devotees of Slaanesh | melee infantry | 80 | 7040 | 30 | 0% | 75 | 44 | 42 | 46 | 30 | 25 + 15 | +10 infantry | 20% physical, 25% missile | - | Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Murderous Euphoria, Murderous Mastery |
| Exalted Daemonettes of Slaanesh | melee infantry | 100 | 7700 | 15 | 0% | 80 | 54 | 48 | 44 | 35 | 15 + 35 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Hide (forest), Strider, Banished!, Daemonic Instability, Soulscent |
| Devotees of Slaanesh (Crossbows) | missile infantry | 80 | 7040 | 30 | 0% | 75 | 44 | 38 | 44 | 30 | 25 + 15 | +10 infantry | 20% physical, 25% missile | 130 m, 15 + 9, 30 per 10 s | Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Murderous Mastery |
| Hellstriders of Slaanesh | melee cavalry | 60 | 5700 | 15 | 35% | 60 | 100 | 24 | 26 | 40 | 20 + 8 | +10 large | 5% physical | - | Causes Fear, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Vanguard Deployment, Soul Hunters |
| Hellstriders of Slaanesh (Hellscourges) | melee cavalry | 60 | 5700 | 15 | 35% | 60 | 100 | 28 | 34 | 40 | 33 + 7 | - | 5% physical | - | Causes Fear, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Vanguard Deployment, Soul Hunters |
| Seekers of Slaanesh | melee cavalry | 60 | 5700 | 5 | 0% | 60 | 100 | 38 | 34 | 40 | 14 + 26 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Hide (forest), Strider, Vanguard Deployment, Banished!, Daemonic Instability |
| Heartseekers of Slaanesh | melee cavalry | 60 | 6180 | 15 | 0% | 70 | 100 | 44 | 38 | 50 | 14 + 38 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Hide (forest), Strider, Vanguard Deployment, Banished!, Daemonic Instability, Soulscent |
| Pleasureseekers | melee cavalry | 32 | 7296 | 30 | 20% | 70 | 100 | 46 | 51 | 60 | 16 + 44 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Hide (forest), Strider, Vanguard Deployment, Banished!, Daemonic Instability, Feasting on Fear |
| Seeker Chariots | chariot | 8 | 5056 | 50 | 0% | 60 | 100 | 28 | 26 | 80 | 14 + 34 magical | +22 infantry | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Hide (forest), Strider, Banished!, Daemonic Instability |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hellflayers | chariot | 4 | 5944 | 50 | 0% | 70 | 100 | 34 | 26 | 90 | 20 + 50 magical | +30 infantry | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Hide (forest), Strider, Banished!, Daemonic Instability, Soulscent |
| Exalted Seeker Chariot | chariot | 2 | 5724 | 50 | 0% | 70 | 100 | 34 | 32 | 95 | 150 + 300 magical | +30 infantry | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Perfect Vigour, Strider, Banished!, Daemonic Instability, Feasting on Fear |
| Chaos Furies (Slaanesh) | monstrous infantry | 60 | 5280 | 25 | 0% | 50 | 110 flying | 36 | 18 | 20 | 8 + 24 magical | - | 20% physical | - | Can Fly, Causes Fear, Daemonic, Devastating Flanker, Strider, Vanguard Deployment, Banished!, Daemonic Instability |
| Spawn of Slaanesh | monstrous infantry | 16 | 8768 | 10 | 0% | 100 | 47 | 36 | 28 | 35 | 120 + 50 | - | 5% physical | - | Causes Fear, Devastating Flanker, Hide (forest), Mark of Slaanesh, Siege Attacker, Strider, Unbreakable |
| Fiends of Slaanesh | monstrous infantry | 16 | 8128 | 30 | 0% | 70 | 95 | 36 | 36 | 38 | 25 + 55 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Hide (forest), Siege Attacker, Strider, Banished!, Daemonic Instability |
| Champions Of Slaanesh | monstrous infantry | 16 | 7840 | 60 | 30% | 75 | 65 | 52 | 55 | 40 | 42 + 58 magical | +25 infantry | 20% physical | - | Causes Fear, Devastating Flanker, Hide (forest), Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider |
| Preyton | monster | 1 | 7289 | 60 | 0% | 70 | 90 flying | 50 | 28 | 40 | 120 + 365 | +20 large | 20% physical, 45% missile | - | Can Fly, Causes Fear, Causes Terror, Devastating Flanker, Siege Attacker, All-Consuming Hatred, Endless Malice, Frenzy |
| Soul Grinder of Slaanesh | monster | 1 | 8188 | 90 | 0% | 70 | 75 | 55 | 35 | 40 | 155 + 365 magical | +35 large | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Siege Attacker, Strider, Banished!, Daemonic Instability |
| Keeper of Secrets | monster | 1 | 7720 | 15 | 30% | 80 | 80 | 60 | 54 | 60 | 125 + 400 magical | - | 25% physical | - | Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Siege Attacker, Strider, Acquiescence, Banished!, Daemonic Instability, Feasting on Fear, Lash of Slaanesh |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Princes of Perfection (Devoted Marauders of Slaanesh, Spears) | melee infantry | 120 | 9360 | 15 | 55% | 70 | 40 | 36 | 41 | 6 | 20 + 5 | +15 large | 5% physical | - | Charge Reflection, Expert Charge Defence, Hide (forest), Immune to Psychology, Mark of Slaanesh, Perfect Vigour, Strider |
| Bringers of Beguilement (Exalted Daemonettes of Slaanesh) | melee infantry | 100 | 7700 | 15 | 0% | 90 | 54 | 59 | 54 | 35 | 15 + 35 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Hide (forest), Perfect Vigour, Strider, Banished!, Daemonic Instability, Soulscent |
| Eternal Entourage (Heartseekers of Slaanesh) | melee cavalry | 60 | 6180 | 15 | 0% | 80 | 100 | 54 | 48 | 50 | 14 + 38 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Hide (forest), Perfect Vigour, Strider, Vanguard Deployment, Banished!, Daemonic Instability, Obsessive Adoration, Soulscent |
| Heralds of Excess (Seeker Chariots) | chariot | 8 | 5056 | 50 | 0% | 70 | 100 | 36 | 34 | 80 | 14 + 34 magical | +22 infantry | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Hide (forest), Strider, Banished!, Daemonic Instability, Feasting on Fear |
| Pleasure Guard (Champions of Slaanesh) | monstrous infantry | 16 | 7840 | 60 | 40% | 85 | 65 | 64 | 67 | 50 | 52 + 68 magical | +25 infantry | 20% physical | - | Causes Fear, Devastating Flanker, Hide (forest), Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Unbreakable, Unyielding Assault |
| Scourge of Arden (Preyton) | monster | 1 | 7289 | 60 | 0% | 80 | 90 flying | 61 | 36 | 40 | 145 + 385 | +25 large | 20% physical, 45% missile | - | Can Fly, Causes Fear, Causes Terror, Devastating Flanker, Hide (forest), Siege Attacker, Strider, Vanguard Deployment, All-Consuming Hatred, Endless Malice, Frenzy |
| The Marquis of Masochism (Keeper of Secrets) | monster | 1 | 7720 | 15 | 30% | 90 | 80 | 73 | 66 | 60 | 125 + 400 magical | - | 25% physical | - | Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Siege Attacker, Strider, Unyielding Assault, Banished!, Daemonic Instability, Feasting on Fear, Phantasmagoria, The Enfeebling Foe |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Azazel | - | lord | 6400 | 5 | 0% | 80 | 100 flying | 70 | 55 | 45 | 125 + 375 magical | - | 25% physical | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Encourage, Mark of Slaanesh, Siege Attacker, Strider, Banished!, Daemonic Instability |
| Dechala, the Denied One | - | lord | 6808 | 15 | 40% | 85 | 75 | 69 | 60 | 45 | 220 + 330 magical | +30 infantry | 20% physical | - | Causes Fear, Causes Terror, Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Dance of Destruction, The Praise of Slaanesh |
| Exalted Keeper of Secrets (Shadows, Slaanesh) | - | lord | 7828 | 15 | 30% | 85 | 80 | 50 | 60 | 70 | 135 + 420 magical | +25 large | 25% physical | - | Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Encourage, Siege Attacker, Strider, Banished!, Daemonic Instability, Soul Siphon |
| Herald of Slaanesh (Shadows, Slaanesh) | - | lord | 3968 | 15 | 0% | 70 | 62 | 60 | 55 | 40 | 100 + 300 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Encourage, Hide (forest), Strider, Banished!, Daemonic Instability, Soul Siphon |
| Herald of Slaanesh (Shadows, Slaanesh) | daemonic steed | lord | 5040 | 15 | 0% | 70 | 100 | 60 | 55 | 70 | 115 + 335 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Encourage, Hide (forest), Strider, Banished!, Daemonic Instability, Soul Siphon |
| Herald of Slaanesh (Shadows, Slaanesh) | steed of slaanesh | lord | 4476 | 15 | 0% | 70 | 100 | 60 | 55 | 60 | 100 + 300 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Encourage, Hide (forest), Strider, Banished!, Daemonic Instability, Soul Siphon |
| Herald of Slaanesh (Shadows, Slaanesh) | seeker chariot | lord | 5008 | 50 | 0% | 70 | 100 | 34 | 28 | 85 | 100 + 300 magical | +25 infantry | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Encourage, Strider, Banished!, Daemonic Instability, Soul Siphon |
| Herald of Slaanesh (Shadows, Slaanesh) | exalted seeker chariot | lord | 6524 | 50 | 0% | 70 | 100 | 40 | 34 | 105 | 150 + 350 magical | +30 infantry | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Encourage, Perfect Vigour, Strider, Banished!, Daemonic Instability, Soul Siphon |
| N'Kari | - | lord | 8048 | 15 | 0% | 85 | 100 | 70 | 60 | 75 | 140 + 420 magical | - | 25% physical | - | Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Encourage, Siege Attacker, Strider, Banished!, Daemonic Instability, Harvester of Souls, Soul Siphon |
| The Masque of Slaanesh | - | lord | 4930 | 25 | 0% | 80 | 70 | 65 | 55 | 50 | 220 + 260 magical | +25 infantry | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Encourage, Hide (forest), Siege Attacker, Strider, Banished!, Daemonic Instability, The Dance of Dreaming |
| Alluress (Shadows, Slaanesh) | - | hero | 3568 | 15 | 0% | 65 | 62 | 55 | 50 | 35 | 95 + 280 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Encourage, Hide (forest), Strider, Banished!, Daemonic Instability |
| Alluress (Shadows, Slaanesh) | daemonic steed | hero | 4640 | 15 | 0% | 65 | 100 | 55 | 55 | 65 | 110 + 315 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Encourage, Hide (forest), Strider, Banished!, Daemonic Instability |
| Alluress (Shadows, Slaanesh) | steed of slaanesh | hero | 4076 | 15 | 0% | 65 | 100 | 55 | 50 | 55 | 95 + 280 magical | - | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Encourage, Hide (forest), Strider, Banished!, Daemonic Instability |
| Alluress (Shadows, Slaanesh) | seeker chariot | hero | 4608 | 50 | 0% | 65 | 100 | 30 | 28 | 80 | 95 + 280 magical | +25 infantry | 20% physical | - | Causes Fear, Daemonic, Devastating Flanker, Encourage, Strider, Banished!, Daemonic Instability |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Alluress (Shadows, Slaanesh) | exalted seeker chariot | hero | 6124 | 50 | 0% | 65 | 100 | 36 | 32 | 100 | 150 + 325 magical | +30 infantry | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Encourage, Perfect Vigour, Strider, Banished!, Daemonic Instability |
| Cultist of Slaanesh | - | hero | 3688 | 25 | 0% | 65 | 44 | 40 | 55 | 30 | 280 + 120 | +25 infantry | 20% physical | - | Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Cultist of Slaanesh | warshrine | hero | 11250 | 60 | 0% | 65 | 43 | 35 | 30 | 25 | 250 + 125 | - | 5% physical, 15% missile | - | Causes Fear, Encourage, Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Favour of the Ruinous Powers, Giver of Torturous Glory |
| Cultist of Slaanesh | chaos steed | hero | 4096 | 55 | 0% | 65 | 83 | 40 | 55 | 45 | 280 + 120 | +25 infantry | 20% physical | - | Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Druchii Anointed | - | hero | 3834 | 80 | 0% | 75 | 45 | 60 | 42 | 20 | 160 + 260 | +30 infantry | 20% physical, 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Murderous Mastery |
| Druchii Anointed | cold one | hero | 4276 | 110 | 0% | 75 | 68 | 60 | 42 | 40 | 160 + 260 | +30 infantry | 20% physical, 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Murderous Mastery |
| Druchii Anointed | daemonic steed | hero | 4900 | 80 | 0% | 75 | 100 | 60 | 55 | 50 | 160 + 260 | +30 infantry | 20% physical | - | Causes Fear, Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Murderous Mastery |
| Styrkaar of the Sortsvinaer | - | hero | 4688 | 80 | 55% | 80 | 42 | 45 | 60 | 20 | 360 + 140 | - | 5% physical, 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Glorious Slaughter |
| Styrkaar of the Sortsvinaer | daemonic steed | hero | 5760 | 80 | 55% | 80 | 100 | 45 | 60 | 60 | 140 + 360 | - | 20% physical | - | Causes Fear, Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Glorious Slaughter |
| Styrkaar of the Sortsvinaer | steed of slaanesh | hero | 4876 | 80 | 55% | 80 | 75 | 45 | 55 | 50 | 360 + 140 | - | 20% physical | - | Causes Fear, Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Glorious Slaughter |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_norsca.md`: Riders of the Mighty Serpent (Marauder Horsemen)
- `enemies_warriors_of_chaos_1.md` and `enemies_warriors_of_chaos_2.md`: Chaos Chariots of Slaanesh, Chaos Knights of Slaanesh, Chaos Knights of Slaanesh (Lances), Chaos Lord of Slaanesh, Chaos Sorcerer Lord of Slaanesh (Shadows), Chaos Sorcerer Lord of Slaanesh (Slaanesh), Chaos Sorcerer of Slaanesh (Shadows), Chaos Sorcerer of Slaanesh (Slaanesh), Chaos Warriors of Slaanesh, Chaos Warriors of Slaanesh (Hellscourges), Chaos Warshrine of Slaanesh, Chosen of Slaanesh, Chosen of Slaanesh (Hellscourges), Daemon Prince of Slaanesh, Exalted Hero of Slaanesh, Forsaken of Slaanesh, Marauder Horsemen of Slaanesh, Mirror Guard (Chaos Warriors), Prince Sigvald the Magnificent, The Sibilant Slaughtercade (Chaos Chariots)
