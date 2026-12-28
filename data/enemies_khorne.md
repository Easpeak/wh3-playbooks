# Khorne as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 25% Bloodthirster, Exalted Bloodthirster, Khorne's Bloody Fist (Bloodthirster), Skarbrand the Exiled; 20% Blood Shrine of Khorne, Bloodcrushers of Khorne, Bloodletters of Khorne, Bloodreaper, Bloodreaper on blood throne, Bloodreaper on juggernaut, Chaos Furies (Khorne), Exalted Bloodletters of Khorne, Flesh Hounds of Khorne, Hellforged Host (Exalted Bloodletters of Khorne), Herald of Khorne, Herald of Khorne on blood throne, Herald of Khorne on juggernaut, Heralds of Khorne's Fury (Bloodcrushers of Khorne), Hounds of the Blood Hunt (Flesh Hounds of Khorne), Karanak, Skullcannon, Skulltaker, Skulltaker on blood throne, Skulltaker on juggernaut, Soul Grinder of Khorne
- missile: 25% Arbaal the Undefeated on flesh hound, Karanak, Scyla Anfingrimm, Slaughterbrute; 15% Arbaal the Undefeated, Bloodspeaker, Bloodspeaker on chaos steed, Bloodspeaker on warshrine, Chaos Warhounds of Khorne, Cultist of Khorne, Cultist of Khorne on chaos steed, Skarr Bloodwrath, Valkia the Bloody
- spell: 50% Arbaal the Undefeated on flesh hound, Flesh Hounds of Khorne, Hounds of the Blood Hunt (Flesh Hounds of Khorne), Karanak; 35% 50 entries, see the tables
- fire: none
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Bloodletters of Khorne, Chaos Warriors of Khorne
- tier 1: Chaos Warhounds of Khorne, Khorngors
- tier 2: Bloodbeasts of Khorne, Chaos Furies (Khorne), Chaos Warriors of Khorne (Halberds), Flesh Hounds of Khorne, Spawn of Khorne
- tier 3: Blood Shrine of Khorne, Chaos Warriors of Khorne (Dual Weapons), Exalted Bloodletters of Khorne, Gorebeast Chariots of Khorne, Minotaurs of Khorne, Minotaurs of Khorne (Great Weapons), Skullreapers, Slaughterbrute
- tier 4: Skullcannon, Soul Grinder of Khorne, Wrathmongers
- tier 5: Bloodcrushers of Khorne, Bloodthirster, Skullcrushers of Khorne

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Khorngors | melee infantry | 120 | 9600 | 60 | 0% | 62 | 38 | 18 | 26 | 16 | 8 + 20 | +18 large | 35% spell | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Mark of Khorne, Vanguard Deployment, Woodsman, Frenzy, Fury of the Skull Throne, Primal Fury |
| Bloodletters of Khorne | melee infantry | 100 | 8000 | 35 | 0% | 75 | 38 | 34 | 26 | 30 | 11 + 23 magical | +9 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Hide (forest), Banished!, Daemonic Instability |
| Chaos Warriors of Khorne | melee infantry | 100 | 9000 | 110 | 55% | 75 | 28 | 36 | 39 | 20 | 26 + 10 | - | 35% spell | - | Hide (forest), Mark of Khorne, Frenzy |
| Chaos Warriors of Khorne (Halberds) | melee infantry | 100 | 9000 | 110 | 0% | 75 | 28 | 30 | 37 | 10 | 10 + 24 | +19 large | 35% spell | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Mark of Khorne, Frenzy |
| Chaos Warriors of Khorne (Dual Weapons) | melee infantry | 100 | 9000 | 110 | 0% | 75 | 28 | 36 | 33 | 32 | 39 + 13 | +5 infantry | 35% spell | - | Hide (forest), Mark of Khorne, Frenzy |
| Skullreapers | melee infantry | 60 | 9480 | 60 | 0% | 80 | 35 | 54 | 42 | 40 | 44 + 20 magical | +10 infantry | 35% spell | - | Hide (forest), Mark of Khorne, Frenzy |
| Exalted Bloodletters of Khorne | melee infantry | 100 | 9200 | 40 | 0% | 80 | 38 | 42 | 34 | 36 | 13 + 31 magical flaming | +13 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Hide (forest), Banished!, Daemonic Instability, Hellblade |
| Wrathmongers | melee infantry | 32 | 10080 | 70 | 0% | 85 | 40 | 60 | 46 | 44 | 26 + 54 | - | 35% spell | - | Hide (forest), Immune to Flanking, Mark of Khorne, Frenzy |
| Blood Shrine of Khorne | chariot | 1 | 4696 | 110 | 0% | 60 | 68 | 34 | 18 | 45 | 100 + 225 magical flaming | +25 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability, Gorefeast, Totem of Endless Bloodletting |
| Skullcannon | chariot | 1 | 4700 | 110 | 0% | 60 | 68 | 30 | 18 | 45 | 100 + 225 magical flaming | +25 infantry | 20% physical, 35% spell | 380 m, 88 + 352, explosion 6 + 14, 418 per 10 s, magical, flaming | Causes Fear, Daemonic, Fire Whilst Moving, Siege Attacker, Banished!, Daemonic Instability, Gorefeast, Skullfeast |
| Gorebeast Chariots of Khorne | chariot | 8 | 6560 | 130 | 0% | 70 | 66 | 35 | 27 | 80 | 26 + 44 | +30 infantry | 35% spell | - | Causes Fear, Mark of Khorne, Frenzy |
| Chaos Warhounds of Khorne | war beast | 80 | 6080 | 25 | 0% | 38 | 95 | 26 | 12 | 20 | 19 + 3 | - | 15% missile, 35% spell | - | Hide (forest), Mark of Khorne, Strider, Vanguard Deployment, Frenzy |
| Flesh Hounds of Khorne | war beast | 32 | 6176 | 30 | 0% | 60 | 95 | 36 | 26 | 46 | 38 + 20 magical | - | 20% physical, 50% spell | - | Causes Fear, Daemonic, Hide (forest), Vanguard Deployment, Banished!, Daemonic Instability |
| Chaos Furies (Khorne) | monstrous infantry | 60 | 5280 | 25 | 0% | 50 | 110 flying | 36 | 18 | 24 | 32 + 12 magical | - | 20% physical, 35% spell | - | Can Fly, Causes Fear, Daemonic, Vanguard Deployment, Banished!, Daemonic Instability, Frenzy |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spawn of Khorne | monstrous infantry | 16 | 8768 | 30 | 0% | 100 | 42 | 36 | 23 | 35 | 120 + 50 flaming | - | 35% spell | - | Causes Fear, Hide (forest), Mark of Khorne, Siege Attacker, Unbreakable, Frenzy |
| Bloodbeasts of Khorne | monstrous infantry | 16 | 8256 | 40 | 0% | 75 | 65 | 38 | 28 | 50 | 65 + 75 | - | 35% spell | - | Causes Fear, Hide (forest), Mark of Khorne, Siege Attacker, Frenzy |
| Minotaurs of Khorne | monstrous infantry | 16 | 8704 | 70 | 0% | 70 | 56 | 34 | 27 | 34 | 33 + 77 | +18 infantry | 35% spell | - | Causes Fear, Hide (forest), Mark of Khorne, Siege Attacker, Woodsman, Bloodgreed, Frenzy |
| Minotaurs of Khorne (Great Weapons) | monstrous infantry | 16 | 8704 | 70 | 0% | 70 | 56 | 34 | 27 | 40 | 33 + 77 | +25 large | 35% spell | - | Causes Fear, Hide (forest), Mark of Khorne, Siege Attacker, Woodsman, Bloodgreed, Frenzy |
| Bloodcrushers of Khorne | monstrous cavalry | 32 | 7904 | 100 | 0% | 75 | 74 | 40 | 34 | 55 | 18 + 42 magical | +18 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Hide (forest), Banished!, Daemonic Instability, Hellblade |
| Skullcrushers of Khorne | monstrous cavalry | 32 | 8352 | 130 | 30% | 75 | 74 | 44 | 42 | 70 | 19 + 45 | +10 large | 35% spell | - | Causes Fear, Hide (forest), Mark of Khorne, Frenzy |
| Slaughterbrute | monstrous infantry | 1 | 9888 | 70 | 0% | 60 | 66 | 65 | 45 | 60 | 240 + 360 | - | 25% missile, 35% spell | - | Causes Fear, Causes Terror, Rampage, Siege Attacker, Frenzy, Runes of Binding |
| Soul Grinder of Khorne | monster | 1 | 8188 | 90 | 0% | 70 | 75 | 55 | 35 | 50 | 165 + 385 magical flaming | - | 20% physical, 35% spell | 120 m, 30 + 90, 720 per 10 s | Causes Fear, Causes Terror, Daemonic, Fire Whilst Moving, Siege Attacker, Banished!, Daemonic Instability |
| Bloodthirster | monster | 1 | 8132 | 70 | 0% | 80 | 95 flying | 60 | 44 | 55 | 140 + 400 magical flaming | +35 large | 25% physical, 35% spell | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Siege Attacker, Banished!, Daemonic Instability |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hellforged Host (Exalted Bloodletters of Khorne) | melee infantry | 100 | 9200 | 60 | 0% | 90 | 38 | 52 | 43 | 36 | 13 + 31 magical flaming | +13 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Hide (forest), Banished!, Daemonic Instability, Hungering Blades |
| Bloodwake Berserkers (Wrathmongers) | melee infantry | 32 | 10080 | 70 | 0% | 95 | 40 | 73 | 57 | 44 | 26 + 54 magical flaming | - | 35% spell | - | Causes Fear, Hide (forest), Immune to Flanking, Mark of Khorne, Bloodstorm, Frenzy |
| Hellforged Bellowers (Skullcannon) | chariot | 1 | 4700 | 110 | 0% | 70 | 68 | 50 | 32 | 60 | 100 + 225 magical flaming | +25 infantry | 35% spell | 160 m, 20 + 90, explosion 6 + 14, 361 per 10 s, magical, flaming | Causes Fear, Daemonic, Fire Whilst Moving, Siege Attacker, Banished!, Daemonic Instability, Gorefeast, Hellraiser, Skullfeast |
| Hounds of the Blood Hunt (Flesh Hounds of Khorne) | war beast | 32 | 6176 | 30 | 0% | 70 | 95 | 45 | 34 | 46 | 38 + 20 magical | - | 20% physical, 50% spell | - | Causes Fear, Daemonic, Hide (forest), Immune to Contact Effects, Vanguard Deployment, Banished!, Daemonic Instability, Gorefeast |
| Heralds of Khorne's Fury (Bloodcrushers of Khorne) | monstrous cavalry | 32 | 7904 | 100 | 0% | 85 | 74 | 50 | 43 | 55 | 18 + 42 magical flaming | +18 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Hide (forest), Banished!, Daemonic Instability, Hellblade, Mantle of Immolation |
| Knights of the Brazen Throne (Skullcrushers of Khorne) | monstrous cavalry | 32 | 8352 | 130 | 0% | 85 | 74 | 54 | 52 | 70 | 19 + 45 flaming | +10 infantry | 35% spell | - | Causes Fear, Causes Terror, Hide (forest), Mark of Khorne, Frenzy, Murderous Charge |
| Khorne's Bloody Fist (Bloodthirster) | monster | 1 | 8132 | 70 | 0% | 90 | 95 flying | 73 | 54 | 55 | 140 + 400 magical flaming | +35 large | 25% physical, 35% spell | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Siege Attacker, Banished!, Daemonic Instability, Goreshell |
| The Bloodbrute Behemoth (Ghorgon) | monster | 1 | 10888 | 70 | 0% | 90 | 64 | 69 | 38 | 46 | 100 + 420 | +30 large | 35% spell | - | Causes Fear, Causes Terror, Mark of Khorne, Siege Attacker, Woodsman, Bloodgreed, Frenzy, Strength from Flesh |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arbaal the Undefeated | - | lord | 5470 | 120 | 0% | 80 | 33 | 65 | 55 | 45 | 135 + 385 magical | - | 15% missile, 35% spell | - | Encourage, Hide (forest), Mark of Khorne, Siege Attacker, Frenzy |
| Arbaal the Undefeated | flesh hound | lord | 6056 | 120 | 0% | 80 | 95 | 65 | 45 | 55 | 155 + 405 magical | - | 25% missile, 50% spell | - | Causes Fear, Encourage, Hide (forest), Mark of Khorne, Siege Attacker, Vanguard Deployment, Frenzy |
| Bloodspeaker | - | lord | 4188 | 60 | 0% | 70 | 35 | 48 | 44 | 30 | 330 + 110 | - | 15% missile, 35% spell | - | Encourage, Hide (forest), Mark of Khorne, Blood Sacrifice, Frenzy, Murderous Exhortations, Wild Abandon |
| Bloodspeaker | chaos steed | lord | 4724 | 80 | 0% | 70 | 78 | 48 | 44 | 50 | 330 + 110 | - | 15% missile, 35% spell | - | Encourage, Hide (forest), Mark of Khorne, Blood Sacrifice, Frenzy, Murderous Exhortations, Wild Abandon |
| Bloodspeaker | warshrine | lord | 11550 | 70 | 0% | 70 | 38 | 35 | 25 | 25 | 250 + 125 flaming | - | 15% missile, 35% spell | - | Causes Fear, Encourage, Mark of Khorne, Siege Attacker, Blood Sacrifice, Favour of the Ruinous Powers, Frenzy, Giver of Furious Glory, Murderous Exhortations, Wild Abandon |
| Exalted Bloodthirster | - | lord | 8988 | 90 | 0% | 85 | 95 flying | 70 | 46 | 55 | 155 + 425 magical flaming | - | 25% physical, 35% spell | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability |
| Herald of Khorne | - | lord | 4448 | 40 | 0% | 70 | 48 | 65 | 40 | 50 | 120 + 280 magical flaming | +20 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Encourage, Hide (forest), Banished!, Daemonic Instability, Hellblade |
| Herald of Khorne | juggernaut | lord | 5056 | 100 | 0% | 70 | 74 | 65 | 40 | 70 | 135 + 315 magical flaming | +20 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Encourage, Hide (forest), Siege Attacker, Banished!, Daemonic Instability, Hellblade |
| Herald of Khorne | blood throne | lord | 5556 | 110 | 0% | 70 | 68 | 40 | 20 | 55 | 120 + 265 magical flaming | +25 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability, Gorefeast, Hellblade, Totem of Endless Bloodletting |
| Skarbrand the Exiled | - | lord | 9448 | 90 | 0% | 85 | 80 | 75 | 50 | 65 | 185 + 435 magical flaming | - | 25% physical, 35% spell | - | Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability, Frenzy |
| Skulltaker | - | lord | 5848 | 60 | 0% | 80 | 48 | 70 | 55 | 50 | 220 + 310 magical flaming | +20 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Encourage, Hide (forest), Siege Attacker, Unyielding Assault, Banished!, Bloody Onslaught, Daemonic Instability, Hellblade |
| Skulltaker | blood throne | lord | 6956 | 130 | 0% | 80 | 68 | 45 | 25 | 50 | 220 + 290 magical flaming | +25 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Encourage, Siege Attacker, Unyielding Assault, Banished!, Bloody Onslaught, Daemonic Instability, Gorefeast, Hellblade, Totem of Endless Bloodletting |
| Skulltaker | juggernaut | lord | 6456 | 120 | 0% | 80 | 74 | 73 | 57 | 70 | 245 + 335 magical flaming | +20 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Encourage, Hide (forest), Siege Attacker, Unyielding Assault, Banished!, Bloody Onslaught, Daemonic Instability, Hellblade |
| Valkia the Bloody | - | lord | 5600 | 100 | 35% | 80 | 95 flying | 54 | 55 | 50 | 100 + 300 magical flaming | +20 large | 15% missile, 35% spell | - | Can Fly, Causes Fear, Encourage, Mark of Khorne, Siege Attacker, Frenzy |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bloodreaper | - | hero | 4048 | 40 | 0% | 65 | 46 | 60 | 35 | 45 | 115 + 260 magical flaming | +20 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Encourage, Hide (forest), Banished!, Daemonic Instability, Hellblade |
| Bloodreaper | juggernaut | hero | 4656 | 100 | 0% | 65 | 74 | 60 | 35 | 65 | 125 + 300 magical flaming | +20 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Encourage, Hide (forest), Siege Attacker, Banished!, Daemonic Instability, Hellblade |
| Bloodreaper | blood throne | hero | 5156 | 110 | 0% | 65 | 68 | 35 | 20 | 50 | 110 + 245 magical flaming | +25 infantry | 20% physical, 35% spell | - | Causes Fear, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability, Gorefeast, Hellblade, Totem of Endless Bloodletting |
| Cultist of Khorne | - | hero | 4068 | 75 | 55% | 65 | 44 | 55 | 40 | 45 | 275 + 145 | - | 15% missile, 35% spell | - | Encourage, Hide (forest), Mark of Khorne, Frenzy |
| Cultist of Khorne | warshrine | hero | 11250 | 70 | 0% | 65 | 38 | 35 | 25 | 25 | 250 + 125 flaming | - | 35% spell | - | Causes Fear, Encourage, Mark of Khorne, Siege Attacker, Favour of the Ruinous Powers, Frenzy, Giver of Furious Glory |
| Cultist of Khorne | chaos steed | hero | 4476 | 95 | 35% | 65 | 78 | 55 | 40 | 60 | 275 + 145 | - | 15% missile, 35% spell | - | Encourage, Hide (forest), Mark of Khorne, Frenzy |
| Karanak | - | hero | 4850 | 50 | 0% | 80 | 95 | 55 | 45 | 50 | 380 + 200 magical | - | 20% physical, 25% missile, 50% spell | - | Causes Fear, Daemonic, Encourage, Hide (forest), Vanguard Deployment, Banished!, Daemonic Instability, Frenzy, Prey of the Blood God |
| Scyla Anfingrimm | - | hero | 7270 | 50 | 0% | 80 | 65 | 52 | 30 | 60 | 265 + 285 | - | 25% missile, 35% spell | - | Causes Fear, Encourage, Mark of Khorne, Siege Attacker, Unbreakable, Crimson Juggernaut, Frenzy, Kill for Khorne! |
| Skarr Bloodwrath | - | hero | 5600 | 80 | 0% | 80 | 46 | 60 | 48 | 50 | 115 + 345 magical | +20 infantry | 15% missile, 35% spell | - | Encourage, Immune to Psychology, Mark of Khorne, Siege Attacker, Bloodborn, Frenzy, Skaramor's Butchers, The Blood Tally |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_norsca.md`: Brutes of the Hound (Marauder Berserkers)
- `enemies_warriors_of_chaos_1.md` and `enemies_warriors_of_chaos_2.md`: Chaos Chariots of Khorne, Chaos Knights of Khorne, Chaos Knights of Khorne (Lances), Chaos Lord of Khorne, Chaos Warshrine of Khorne, Chosen of Khorne, Chosen of Khorne (Dual Weapons), Daemon Prince of Khorne, Exalted Hero of Khorne, Forsaken of Khorne, Marauder Horsemen of Khorne (Throwing Axes), Marauders of Khorne, Marauders of Khorne (Dual Weapons), The Slaughtergard (Chosen of Khorne, Halberds)
