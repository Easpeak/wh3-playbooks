# Warriors of Chaos as an opponent, part 2

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 2 of 2: `enemies_warriors_of_chaos_1.md`, `enemies_warriors_of_chaos_2.md`.

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Archaon the Everchosen | - | lord | 5808 | 120 | 60% | 85 | 35 | 70 | 60 | 55 | 140 + 330 magical flaming | - | 10% physical, 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Siege Attacker, Frenzy |
| Archaon the Everchosen | dorghar | lord | 6944 | 120 | 35% | 85 | 94 | 70 | 60 | 90 | 140 + 330 magical flaming | - | 10% physical, 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Siege Attacker, Strider, Frenzy |
| Chaos Lord | - | lord | 4640 | 100 | 55% | 75 | 33 | 65 | 55 | 35 | 320 + 170 | - | 15% missile | - | Encourage, Hide (forest) |
| Chaos Lord | manticore | lord | 5476 | 80 | 0% | 75 | 85 flying | 54 | 45 | 60 | 320 + 170 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker |
| Chaos Lord | chaos dragon | lord | 8444 | 70 | 0% | 75 | 95 flying | 54 | 44 | 50 | 140 + 410 flaming | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Dark Fire of Chaos |
| Chaos Lord | chaos steed | lord | 5228 | 120 | 55% | 75 | 78 | 65 | 55 | 50 | 320 + 170 | - | 15% missile | - | Encourage, Hide (forest) |
| Chaos Lord | chaos chariot | lord | 5472 | 110 | 55% | 75 | 78 | 40 | 35 | 80 | 170 + 320 | +20 infantry | 15% missile | - | Encourage, Hide (forest) |
| Chaos Lord of Khorne | - | lord | 4640 | 110 | 0% | 75 | 33 | 65 | 50 | 45 | 380 + 130 flaming | +15 infantry | 15% missile, 35% spell | - | Encourage, Hide (forest), Mark of Khorne, Frenzy, Rage |
| Chaos Lord of Khorne | barded chaos steed | lord | 5228 | 120 | 0% | 75 | 78 | 65 | 50 | 50 | 380 + 130 flaming | +15 infantry | 15% missile, 35% spell | - | Encourage, Hide (forest), Mark of Khorne, Frenzy, Rage |
| Chaos Lord of Khorne | gorebeast chariot | lord | 5702 | 130 | 0% | 75 | 66 | 40 | 30 | 80 | 130 + 380 flaming | +30 infantry | 15% missile, 35% spell | - | Causes Fear, Encourage, Hide (forest), Mark of Khorne, Frenzy, Rage |
| Chaos Lord of Khorne | juggernaut | lord | 5856 | 130 | 0% | 75 | 74 | 68 | 52 | 70 | 150 + 400 flaming | +20 infantry | 15% missile, 35% spell | - | Causes Fear, Encourage, Hide (forest), Mark of Khorne, Siege Attacker, Frenzy, Rage |
| Chaos Lord of Nurgle | - | lord | 5104 | 100 | 55% | 75 | 33 | 60 | 60 | 35 | 320 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |
| Chaos Lord of Nurgle | chaos chariot | lord | 6014 | 110 | 55% | 75 | 78 | 35 | 40 | 75 | 170 + 320 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |
| Chaos Lord of Nurgle | chaos steed | lord | 5750 | 120 | 55% | 75 | 78 | 60 | 60 | 50 | 320 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Lord of Nurgle | rot beast | lord | 6440 | 100 | 55% | 75 | 75 | 63 | 62 | 65 | 150 + 390 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |
| Chaos Lord of Slaanesh | - | lord | 4640 | 100 | 55% | 75 | 38 | 65 | 55 | 35 | 320 + 170 | - | 5% physical, 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Chaos Lord of Slaanesh | chaos chariot | lord | 5472 | 110 | 55% | 75 | 83 | 40 | 35 | 80 | 170 + 320 | +20 infantry | 5% physical, 15% missile | - | Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Chaos Lord of Slaanesh | chaos steed | lord | 5228 | 120 | 55% | 75 | 83 | 65 | 55 | 50 | 320 + 170 | - | 5% physical, 15% missile | - | Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Chaos Lord of Slaanesh | daemonic steed | lord | 5710 | 100 | 55% | 75 | 100 | 65 | 55 | 65 | 170 + 320 | - | 20% physical | - | Causes Fear, Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Chaos Lord of Tzeentch | - | lord | 4640 | 100 | 55% | 75 | 33 | 50 | 60 | 20 | 180 + 310 magical | +30 large | 15% missile | - | Charge Reflection, Encourage, Expert Charge Defence, Hide (forest), Mark of Tzeentch |
| Chaos Lord of Tzeentch | chaos chariot | lord | 5472 | 110 | 55% | 75 | 78 | 40 | 35 | 80 | 170 + 320 magical | +20 infantry | 15% missile | - | Encourage, Hide (forest), Mark of Tzeentch |
| Chaos Lord of Tzeentch | chaos steed | lord | 5228 | 120 | 55% | 75 | 78 | 50 | 60 | 50 | 180 + 310 magical | +30 large | 15% missile | - | Encourage, Hide (forest), Mark of Tzeentch |
| Chaos Lord of Tzeentch | disc of tzeentch | lord | 5220 | 100 | 55% | 75 | 95 flying | 50 | 60 | 40 | 180 + 310 magical | +30 large | 15% missile | - | Can Fly, Encourage, Mark of Tzeentch, Strider |
| Chaos Sorcerer Lord (Death, Fire, Metal, Shadows) | - | lord | 3808 | 80 | 0% | 70 | 33 | 48 | 44 | 20 | 240 + 120 | - | 15% missile | - | Encourage, Hide (forest) |
| Chaos Sorcerer Lord (Death, Fire, Metal, Shadows) | warshrine | lord | 11550 | 60 | 0% | 70 | 38 | 35 | 30 | 25 | 250 + 125 | - | 15% missile | - | Causes Fear, Encourage, Siege Attacker, Favour of the Ruinous Powers, Giver of Glory |
| Chaos Sorcerer Lord (Death, Fire, Metal, Shadows) | chaos dragon | lord | 8316 | 70 | 0% | 70 | 95 flying | 46 | 40 | 45 | 140 + 380 flaming | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Dark Fire of Chaos |
| Chaos Sorcerer Lord (Death, Fire, Metal, Shadows) | chaos steed | lord | 4296 | 100 | 0% | 70 | 78 | 48 | 44 | 40 | 240 + 120 | - | 15% missile | - | Encourage, Hide (forest) |
| Chaos Sorcerer Lord (Death, Fire, Metal, Shadows) | manticore | lord | 5276 | 80 | 0% | 70 | 85 flying | 42 | 36 | 50 | 290 + 155 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Sorcerer Lord of Nurgle (Death, Nurgle) | - | lord | 4188 | 80 | 0% | 70 | 33 | 43 | 49 | 20 | 240 + 120 | - | 15% missile | - | Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |
| Chaos Sorcerer Lord of Nurgle (Death, Nurgle) | chaos steed | lord | 4724 | 100 | 0% | 70 | 78 | 43 | 49 | 40 | 240 + 120 | - | 15% missile | - | Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |
| Chaos Sorcerer Lord of Nurgle (Death, Nurgle) | warshrine | lord | 12706 | 60 | 0% | 70 | 38 | 30 | 35 | 25 | 250 + 125 | - | 15% missile | - | Causes Fear, Encourage, Mark of Nurgle, Siege Attacker, Cloud of Flies, Favour of the Ruinous Powers, Giver of Abundant Glory |
| Chaos Sorcerer Lord of Nurgle (Death, Nurgle) | rot beast | lord | 5502 | 80 | 0% | 70 | 75 | 46 | 52 | 65 | 140 + 260 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |
| Chaos Sorcerer Lord of Slaanesh (Shadows, Slaanesh) | - | lord | 3808 | 80 | 0% | 70 | 38 | 48 | 44 | 20 | 240 + 120 magical | - | 5% physical, 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Mastery of Elemental Winds, Strider, Infernal Puppet, The Black Tongue |
| Chaos Sorcerer Lord of Slaanesh (Shadows, Slaanesh) | chaos steed | lord | 4296 | 100 | 0% | 70 | 83 | 48 | 44 | 45 | 240 + 120 magical | - | 5% physical, 15% missile | - | Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Mastery of Elemental Winds, Strider, Infernal Puppet, The Black Tongue |
| Chaos Sorcerer Lord of Slaanesh (Shadows, Slaanesh) | daemonic steed | lord | 4880 | 80 | 0% | 70 | 100 | 48 | 55 | 50 | 120 + 240 magical | - | 20% physical | - | Causes Fear, Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Mastery of Elemental Winds, Strider, Infernal Puppet, The Black Tongue |
| Chaos Sorcerer Lord of Slaanesh (Shadows, Slaanesh) | warshrine | lord | 11250 | 60 | 0% | 70 | 43 | 35 | 30 | 25 | 250 + 125 | - | 5% physical, 15% missile | - | Causes Fear, Encourage, Immune to Psychology, Mark of Slaanesh, Mastery of Elemental Winds, Siege Attacker, Strider, Favour of the Ruinous Powers, Giver of Torturous Glory, Infernal Puppet, The Black Tongue |
| Chaos Sorcerer Lord of Tzeentch (Metal, Tzeentch) | - | lord | 3808 | 80 | 0% | 70 | 33 | 48 | 44 | 20 | 240 + 120 magical | - | 15% missile | - | Encourage, Hide (forest), Mark of Tzeentch |
| Chaos Sorcerer Lord of Tzeentch (Metal, Tzeentch) | chaos steed | lord | 4296 | 100 | 0% | 70 | 78 | 48 | 44 | 40 | 240 + 120 magical | - | 15% missile | - | Encourage, Hide (forest), Mark of Tzeentch |
| Chaos Sorcerer Lord of Tzeentch (Metal, Tzeentch) | disc of tzeentch | lord | 4288 | 80 | 0% | 70 | 95 flying | 48 | 44 | 35 | 240 + 120 magical | - | 15% missile | - | Can Fly, Encourage, Mark of Tzeentch, Strider |
| Chaos Sorcerer Lord of Tzeentch (Metal, Tzeentch) | warshrine | lord | 11550 | 60 | 0% | 70 | 38 | 35 | 30 | 25 | 250 + 125 magical | - | 15% missile | - | Causes Fear, Encourage, Mark of Tzeentch, Siege Attacker, Favour of the Ruinous Powers, Giver of Arcane Glory |
| Daemon Prince | - | lord | 7600 | 30 | 0% | 80 | 80 flying | 55 | 55 | 50 | 200 + 300 magical | - | 20% physical | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability |
| Daemon Prince of Khorne | - | lord | 7600 | 60 | 0% | 80 | 80 flying | 55 | 50 | 50 | 200 + 320 magical flaming | +15 infantry | 20% physical, 35% spell | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Encourage, Mark of Khorne, Siege Attacker, Banished!, Daemonic Instability, Frenzy |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Daemon Prince of Nurgle | - | lord | 8360 | 30 | 0% | 80 | 80 flying | 50 | 60 | 50 | 150 + 360 magical | - | 20% physical | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Encourage, Mark of Nurgle, Siege Attacker, Banished!, Cloud of Flies, Daemonic Instability |
| Daemon Prince of Slaanesh | - | lord | 7600 | 30 | 0% | 80 | 85 flying | 55 | 55 | 50 | 170 + 330 magical | - | 25% physical | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Encourage, Mark of Slaanesh, Siege Attacker, Strider, Banished!, Daemonic Instability |
| Daemon Prince of Tzeentch | - | lord | 7600 | 30 | 0% | 80 | 80 flying | 55 | 55 | 50 | 200 + 250 magical | - | 20% physical | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Encourage, Mark of Tzeentch, Siege Attacker, Banished!, Daemonic Instability |
| Kholek Suneater | - | lord | 8988 | 95 | 0% | 85 | 78 | 66 | 46 | 52 | 160 + 440 magical | +30 large | 25% missile | - | Causes Fear, Causes Terror, Encourage, Siege Attacker, Wallbreaker |
| Prince Sigvald the Magnificent | - | lord | 5220 | 110 | 55% | 100 | 40 | 70 | 60 | 45 | 340 + 180 | - | 5% physical, 15% missile | - | Encourage, Expert Charge Defence, Hide (forest), Immune to Psychology, Mark of Slaanesh, Perfect Vigour, Siege Attacker, Strider |
| Sarthorael the Everwatcher | - | lord | 8048 | 40 | 0% | 85 | 90 flying | 56 | 56 | 40 | 145 + 325 magical | - | 25% physical | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability |
| The Glottkin | - | lord | 16300 | 60 | 0% | 85 | 40 | 65 | 40 | 30 | 160 + 430 | - | 15% missile | 70 m, 65 + 125, 136 per 10 s | Causes Fear, Causes Terror, Encourage, Mark of Nurgle, Siege Attacker, Wallbreaker, Pestilent Torrent |
| Bloab Rotspawned | - | hero | 4890 | 70 | 0% | 80 | 34 | 41 | 42 | 16 | 140 + 220 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |
| Bloab Rotspawned | bilespurter | hero | 9100 | 60 | 0% | 80 | 58 | 41 | 38 | 36 | 90 + 370 | +15 infantry | 15% missile | - | Causes Fear, Causes Terror, Encourage, Mark of Nurgle, Siege Attacker, Bilespurt, Cloud of Flies, Daemon Flesh |
| Chaos Sorcerer (Death, Fire, Metal, Shadows) | - | hero | 3520 | 80 | 0% | 60 | 33 | 42 | 40 | 20 | 220 + 95 | - | 15% missile | - | Encourage, Hide (forest) |
| Chaos Sorcerer (Death, Fire, Metal, Shadows) | warshrine | hero | 11250 | 60 | 0% | 60 | 38 | 35 | 30 | 25 | 250 + 125 | - | 15% missile | - | Causes Fear, Encourage, Siege Attacker, Favour of the Ruinous Powers, Giver of Glory |
| Chaos Sorcerer (Death, Fire, Metal, Shadows) | chaos steed | hero | 3976 | 100 | 0% | 60 | 78 | 42 | 40 | 40 | 220 + 95 | - | 15% missile | - | Encourage, Hide (forest) |
| Chaos Sorcerer (Death, Fire, Metal, Shadows) | manticore | hero | 5112 | 80 | 0% | 60 | 85 flying | 40 | 34 | 50 | 290 + 155 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker |
| Chaos Sorcerer of Nurgle (Death, Nurgle) | - | hero | 3874 | 80 | 0% | 60 | 33 | 37 | 45 | 20 | 220 + 95 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Sorcerer of Nurgle (Death, Nurgle) | chaos steed | hero | 4372 | 100 | 0% | 60 | 78 | 37 | 45 | 40 | 220 + 95 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle |
| Chaos Sorcerer of Nurgle (Death, Nurgle) | rot beast | hero | 5046 | 80 | 0% | 60 | 75 | 40 | 48 | 65 | 110 + 250 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle |
| Chaos Sorcerer of Nurgle (Death) | warshrine | hero | 12373 | 80 | 0% | 60 | 38 | 30 | 35 | 25 | 250 + 125 | - | 15% missile | - | Causes Fear, Encourage, Immune to Psychology, Mark of Nurgle, Siege Attacker, Favour of the Ruinous Powers, Giver of Abundant Glory |
| Chaos Sorcerer of Nurgle (Nurgle) | warshrine | hero | 12373 | 60 | 0% | 60 | 38 | 30 | 35 | 25 | 250 + 125 | - | 15% missile | - | Causes Fear, Encourage, Immune to Psychology, Mark of Nurgle, Siege Attacker, Favour of the Ruinous Powers, Giver of Abundant Glory |
| Chaos Sorcerer of Slaanesh (Shadows, Slaanesh) | - | hero | 3520 | 80 | 0% | 60 | 38 | 42 | 40 | 20 | 220 + 95 | - | 5% physical, 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Chaos Sorcerer of Slaanesh (Shadows, Slaanesh) | chaos steed | hero | 3976 | 100 | 0% | 60 | 83 | 42 | 40 | 40 | 220 + 95 | - | 5% physical, 15% missile | - | Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Chaos Sorcerer of Slaanesh (Shadows, Slaanesh) | warshrine | hero | 11250 | 60 | 0% | 60 | 43 | 35 | 30 | 25 | 250 + 125 | - | 5% physical, 15% missile | - | Causes Fear, Encourage, Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Favour of the Ruinous Powers, Giver of Torturous Glory |
| Chaos Sorcerer of Slaanesh (Shadows, Slaanesh) | daemonic steed | hero | 4590 | 80 | 0% | 60 | 100 | 42 | 55 | 50 | 95 + 220 | - | 20% physical | - | Causes Fear, Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider |
| Chaos Sorcerer of Tzeentch (Metal, Tzeentch) | - | hero | 3520 | 80 | 0% | 60 | 33 | 42 | 40 | 20 | 220 + 95 magical | - | 15% missile | - | Encourage, Hide (forest), Mark of Tzeentch |
| Chaos Sorcerer of Tzeentch (Metal, Tzeentch) | chaos steed | hero | 3976 | 100 | 0% | 60 | 78 | 42 | 40 | 40 | 220 + 95 magical | - | 15% missile | - | Encourage, Hide (forest), Mark of Tzeentch |
| Chaos Sorcerer of Tzeentch (Metal, Tzeentch) | disc of tzeentch | hero | 3968 | 80 | 0% | 60 | 95 flying | 48 | 44 | 35 | 220 + 95 magical | - | 15% missile | - | Can Fly, Encourage, Mark of Tzeentch, Strider |
| Chaos Sorcerer of Tzeentch (Metal, Tzeentch) | warshrine | hero | 11250 | 60 | 0% | 60 | 38 | 35 | 30 | 25 | 250 + 125 magical | - | 15% missile | - | Causes Fear, Encourage, Mark of Tzeentch, Siege Attacker, Favour of the Ruinous Powers, Giver of Arcane Glory |
| Exalted Hero | - | hero | 4068 | 100 | 55% | 70 | 33 | 60 | 45 | 30 | 275 + 145 | - | 15% missile | - | Encourage, Hide (forest) |
| Exalted Hero | manticore | hero | 5276 | 80 | 0% | 70 | 85 flying | 55 | 34 | 55 | 300 + 160 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exalted Hero | chaos steed | hero | 4680 | 120 | 55% | 70 | 78 | 60 | 45 | 45 | 275 + 145 | - | 15% missile | - | Encourage, Hide (forest) |
| Exalted Hero | chaos chariot | hero | 4896 | 110 | 55% | 70 | 78 | 40 | 20 | 75 | 145 + 275 | +20 infantry | 15% missile | - | Encourage, Hide (forest) |
| Exalted Hero of Khorne | - | hero | 4068 | 110 | 0% | 70 | 33 | 60 | 40 | 45 | 330 + 110 flaming | +15 infantry | 15% missile, 35% spell | - | Encourage, Hide (forest), Mark of Khorne, Frenzy, Rage |
| Exalted Hero of Khorne | chaos steed | hero | 4680 | 130 | 0% | 70 | 78 | 60 | 40 | 60 | 330 + 110 flaming | +15 infantry | 15% missile, 35% spell | - | Encourage, Hide (forest), Mark of Khorne, Frenzy, Rage |
| Exalted Hero of Khorne | gorebeast chariot | hero | 5052 | 130 | 0% | 70 | 66 | 40 | 15 | 80 | 110 + 330 flaming | +30 infantry | 15% missile, 35% spell | - | Causes Fear, Encourage, Hide (forest), Mark of Khorne, Frenzy, Rage |
| Exalted Hero of Khorne | juggernaut | hero | 5276 | 130 | 0% | 70 | 74 | 63 | 42 | 70 | 115 + 355 flaming | +20 infantry | 15% missile, 35% spell | - | Causes Fear, Encourage, Hide (forest), Mark of Khorne, Siege Attacker, Frenzy, Rage |
| Exalted Hero of Nurgle | - | hero | 4474 | 100 | 0% | 70 | 33 | 50 | 50 | 35 | 110 + 340 | - | 15% missile | - | Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |
| Exalted Hero of Nurgle | chaos chariot | hero | 5380 | 110 | 0% | 70 | 78 | 35 | 25 | 75 | 145 + 275 | +20 infantry | 15% missile | - | Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |
| Exalted Hero of Nurgle | chaos steed | hero | 5146 | 120 | 0% | 70 | 78 | 50 | 50 | 50 | 110 + 340 | - | 15% missile | - | Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |
| Exalted Hero of Nurgle | rot beast | hero | 5646 | 100 | 0% | 70 | 75 | 53 | 52 | 65 | 120 + 370 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle, Cloud of Flies |
| Exalted Hero of Slaanesh | - | hero | 4068 | 90 | 55% | 70 | 42 | 55 | 55 | 35 | 300 + 150 | - | 5% physical, 15% missile | - | Charge Reflection, Encourage, Expert Charge Defence, Hide (forest), Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Disarm |
| Exalted Hero of Slaanesh | chaos chariot | hero | 5380 | 110 | 55% | 70 | 83 | 42 | 35 | 80 | 160 + 290 | +20 infantry | 5% physical, 15% missile | - | Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Disarm |
| Exalted Hero of Slaanesh | chaos steed | hero | 4680 | 110 | 55% | 70 | 83 | 55 | 55 | 55 | 300 + 150 | - | 5% physical, 15% missile | - | Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Disarm |
| Exalted Hero of Slaanesh | daemonic steed | hero | 5140 | 90 | 55% | 70 | 100 | 55 | 55 | 65 | 150 + 300 | - | 20% physical | - | Causes Fear, Devastating Flanker, Encourage, Hide (forest), Immune to Psychology, Mark of Slaanesh, Siege Attacker, Strider, Disarm |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exalted Hero of Tzeentch | - | hero | 4068 | 100 | 0% | 70 | 33 | 45 | 50 | 15 | 135 + 285 magical | +25 large | 15% missile | - | Charge Reflection, Encourage, Expert Charge Defence, Hide (forest), Mark of Tzeentch |
| Exalted Hero of Tzeentch | chaos chariot | hero | 5380 | 110 | 0% | 70 | 78 | 40 | 35 | 80 | 145 + 275 magical | +20 infantry | 15% missile | - | Encourage, Hide (forest), Mark of Tzeentch |
| Exalted Hero of Tzeentch | chaos steed | hero | 4680 | 120 | 0% | 70 | 78 | 45 | 50 | 40 | 135 + 285 magical | +25 large | 15% missile | - | Encourage, Hide (forest), Mark of Tzeentch |
| Exalted Hero of Tzeentch | disc of tzeentch | hero | 4672 | 100 | 0% | 70 | 95 flying | 45 | 50 | 35 | 135 + 285 magical | +25 large | 15% missile | - | Can Fly, Encourage, Mark of Tzeentch, Strider |
| Gutrot Spume | - | hero | 5970 | 90 | 0% | 85 | 32 | 50 | 48 | 34 | 140 + 330 | +30 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Mark of Nurgle |
| Gutrot Spume | warshrine | hero | 12790 | 60 | 0% | 85 | 38 | 40 | 48 | 39 | 160 + 250 | +10 large | - | - | Causes Fear, Encourage, Immune to Psychology, Mark of Nurgle, Favour of the Ruinous Powers, Giver of Abundant Glory |
| Harald Hammerstorm | - | hero | 5680 | 120 | 55% | 80 | 33 | 70 | 50 | 40 | 150 + 300 | - | 15% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Unbreakable, Bane of the Dead |
| Morbidex Twiceborn | - | hero | 5610 | 80 | 0% | 80 | 34 | 47 | 56 | 20 | 140 + 280 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle, Regeneration |
| Morbidex Twiceborn | tripletongue | hero | 10110 | 60 | 0% | 80 | 58 | 47 | 52 | 40 | 170 + 350 | +15 infantry | 15% missile | - | Causes Fear, Causes Terror, Encourage, Mark of Nurgle, Siege Attacker, Daemon Flesh, Regeneration, Tripletongue |
| Orghotts Daemonspew | - | hero | 6100 | 110 | 0% | 80 | 34 | 66 | 42 | 36 | 140 + 300 magical | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Mark of Nurgle |
| Orghotts Daemonspew | whippermaw | hero | 10600 | 80 | 0% | 80 | 58 | 66 | 38 | 56 | 170 + 370 magical | +15 large | 15% missile | - | Causes Fear, Causes Terror, Encourage, Mark of Nurgle, Siege Attacker, Daemon Flesh, Whippermaw |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_daemons_of_chaos.md`: Be'lakor, Chaos Furies
- `enemies_khorne.md`: Bloodbeasts of Khorne, Bloodcrushers of Khorne, Bloodletters of Khorne, Bloodthirster, Bloodwake Berserkers (Wrathmongers), Chaos Furies (Khorne), Chaos Warhounds of Khorne, Chaos Warriors of Khorne, Chaos Warriors of Khorne (Dual Weapons), Chaos Warriors of Khorne (Halberds), Flesh Hounds of Khorne, Gorebeast Chariots of Khorne, Hellforged Bellowers (Skullcannon), Hounds of the Blood Hunt (Flesh Hounds of Khorne), Khorne's Bloody Fist (Bloodthirster), Khorngors, Knights of the Brazen Throne (Skullcrushers of Khorne), Scyla Anfingrimm, Skullcannon, Skullcrushers of Khorne, Skullreapers, Slaughterbrute, Spawn of Khorne, Valkia the Bloody, Wrathmongers
- `enemies_norsca.md`: Beorg Bearstruck, Brutes of the Hound (Marauder Berserkers), Chimera, Dread Maw, Followers of the Great Eagle (Marauder Chariots), Marauder Bearmen, Marauder Bearmen (Great Weapons), Riders of the Mighty Serpent (Marauder Horsemen), Worshippers of the Crow (Marauders, Great Weapons)
- `enemies_nurgle.md`: Beast of Nurgle, Bile Trolls, Chaos Furies (Nurgle), Festus the Leechlord, Forsaken of Nurgle, Great Unclean One, Nurglings, Pestigors, Plague Drones of Nurgle, Plague Ogres, Plague Ogres (Great Weapons), Plague Toads of Nurgle, Plaguebearers of Nurgle, Pox Riders of Nurgle, Rot Flies, Rot Knights, Spawn of Nurgle, The Frolickers Bubonic (Nurglings), The Rotting Riders (Rot Knights), Toad Dragon, Uncle Furuncle (Great Unclean One)
- `enemies_slaanesh.md`: Azazel, Champions Of Slaanesh, Chaos Furies (Slaanesh), Daemonettes of Slaanesh, Fiends of Slaanesh, Hellstriders of Slaanesh, Hellstriders of Slaanesh (Hellscourges), Keeper of Secrets, Pleasure Guard (Champions of Slaanesh), Pleasureseekers, Slaangors, Spawn of Slaanesh, Styrkaar of the Sortsvinaer, The Marquis of Masochism (Keeper of Secrets)
- `enemies_tzeentch.md`: Aekold Helbrass, Aeson the Fallen (Mutalith Vortex Beast), Blue Horrors of Tzeentch, Changebringers, Chaos Furies (Tzeentch), Chaos Knights of Tzeentch, Cockatrice, Doom Knights of Tzeentch, Flamers of Tzeentch, Forsaken of Tzeentch, Knights of Immolation (Doom Knights of Tzeentch), Lord of Change, Mutalith Vortex Beast, Pink Horrors of Tzeentch, Screamers of Tzeentch, Shrieking Skyrays (Screamers of Tzeentch), Spawn of Tzeentch, The Chromatic Abominations (Blue Horrors of Tzeentch), The Golden Griffin of Theurgy (Lord of Change), The Sourguts (Pink Horrors of Tzeentch), Tzaangors, Vilitch the Curseling
