# The Empire as an opponent, part 2

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 2 of 2: `enemies_empire_1.md`, `enemies_empire_2.md`.


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hounds of Ulricsberg (Hunting Hounds) | war beast | 80 | 6000 | 15 | 0% | 52 | 95 | 36 | 27 | 22 | 16 + 4 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Strider, Vanguard Deployment, Battle Howl |
| The Royal Altdorf Gryphites (Demigryph Knights) | monstrous cavalry | 32 | 7456 | 125 | 0% | 90 | 75 | 43 | 45 | 60 | 18 + 38 | +25 large | - | - | Causes Fear, Causes Terror, Glorious Charge, Hide (forest) |
| Hammer of the Witches (Great Cannons) | warmachine | 44 | 4356 | 20 | 0% | 60 | 30 | 14 | 9 | 5 | 21 + 3 | - | 25% physical | 450 m, 145 + 435, 322 per 10 s, magical; with Grapeshot: 450 m, 145 + 435, 322 per 10 s, magical; with Grapeshot: 200 m, 35 + 110, 402 per 10 s, magical | Cannot Run, Siege Attacker |
| The Sunmaker (Helstorm Rocket Battery) | warmachine | 44 | 4356 | 20 | 0% | 60 | 30 | 14 | 9 | 5 | 21 + 3 | - | - | 480 m, 30 + 70, explosion 22 + 51, 760 per 10 s, flaming | Cannot Run, Siege Attacker |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arch Lector | - | lord | 4068 | 95 | 0% | 75 | 31 | 35 | 55 | 26 | 266 + 114 magical | +10 infantry | 15% missile | - | Encourage, Hide (forest), Divine Power |
| Arch Lector | barded warhorse | lord | 4680 | 120 | 0% | 75 | 78 | 35 | 55 | 46 | 266 + 114 magical | +10 infantry | 15% missile | - | Encourage, Hide (forest), Divine Power |
| Balthasar Gelt | - | lord | 3688 | 20 | 0% | 65 | 34 | 34 | 38 | 30 | 210 + 90 | - | 25% missile, 25% spell | - | Encourage, Hide (forest), Siege Attacker |
| Balthasar Gelt | imperial pegasus | lord | 4464 | 50 | 0% | 65 | 105 flying | 34 | 38 | 70 | 210 + 90 | - | 25% missile, 25% spell | - | Can Fly, Encourage, Siege Attacker |
| Balthasar Gelt | barded warhorse | lord | 3796 | 50 | 0% | 65 | 78 | 34 | 38 | 55 | 210 + 90 | - | 25% missile, 25% spell | - | Encourage, Hide (forest), Siege Attacker |
| Boris Todbringer | - | lord | 4287 | 95 | 55% | 80 | 34 | 62 | 53 | 55 | 290 + 140 | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Crush the Weak, Eye for an Eye |
| Boris Todbringer | barded warhorse | lord | 4900 | 115 | 35% | 80 | 78 | 62 | 53 | 80 | 290 + 140 | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Crush the Weak, Eye for an Eye |
| Boris Todbringer | imperial pegasus | lord | 5200 | 100 | 35% | 80 | 105 flying | 62 | 53 | 80 | 290 + 140 | - | 15% missile | - | Can Fly, Encourage, Siege Attacker, Crush the Weak, Eye for an Eye |
| Boris Todbringer | imperial griffon | lord | 6835 | 100 | 35% | 80 | 90 flying | 45 | 46 | 80 | 160 + 290 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Bloodroar, Crush the Weak, Eye for an Eye |
| Elspeth von Draken | - | lord | 3688 | 20 | 0% | 75 | 35 | 38 | 44 | 20 | 100 + 220 magical | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Siege Attacker |
| Elspeth von Draken | carmine dragon | lord | 8230 | 70 | 0% | 75 | 95 flying | 50 | 44 | 55 | 150 + 350 magical | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Coruscating Blast |
| Elspeth von Draken | barded warhorse | lord | 3796 | 50 | 0% | 75 | 78 | 38 | 44 | 50 | 100 + 220 magical | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Siege Attacker |
| Emperor Karl Franz | - | lord | 4288 | 100 | 0% | 80 | 34 | 65 | 45 | 65 | 140 + 330 magical | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Siege Attacker |
| Emperor Karl Franz | deathclaw | lord | 6836 | 100 | 0% | 80 | 90 flying | 56 | 38 | 90 | 145 + 345 magical | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Bloodroar |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Emperor Karl Franz | imperial pegasus | lord | 5216 | 100 | 0% | 80 | 105 flying | 65 | 45 | 90 | 140 + 330 magical | - | 15% missile | - | Can Fly, Encourage, Immune to Psychology, Siege Attacker |
| Emperor Karl Franz | barded warhorse | lord | 4900 | 120 | 0% | 80 | 78 | 65 | 45 | 90 | 140 + 330 magical | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Siege Attacker |
| General of the Empire | - | lord | 4068 | 85 | 55% | 70 | 34 | 55 | 45 | 40 | 290 + 140 | - | 15% missile | - | Encourage, Hide (forest) |
| General of the Empire | barded warhorse | lord | 4680 | 105 | 55% | 70 | 78 | 55 | 45 | 65 | 290 + 140 | - | 15% missile | - | Encourage, Hide (forest) |
| General of the Empire | imperial pegasus | lord | 4980 | 85 | 55% | 70 | 105 flying | 55 | 45 | 80 | 290 + 140 | - | 15% missile | - | Can Fly, Encourage |
| General of the Empire | imperial griffon | lord | 6384 | 90 | 0% | 70 | 90 flying | 47 | 30 | 70 | 160 + 290 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Bloodroar |
| Huntsman General | - | lord | 3908 | 45 | 0% | 70 | 36 | 43 | 40 | 30 | 270 + 90 | - | 15% missile | 180 m, 240 + 160, 500 per 10 s, +100 vs large | Encourage, Fire Whilst Moving, Stalk, Vanguard Deployment, Oil Flask |
| Markus Wulfhart | - | lord | 4268 | 50 | 0% | 75 | 36 | 58 | 45 | 30 | 270 + 90 | - | 15% missile | 180 m, 100 + 230, 412 per 10 s, +120 vs large | Encourage, Fire Whilst Moving, Immune to Psychology, Siege Attacker, Stalk, Vanguard Deployment, Fleet-Footed |
| Master Engineer | - | lord | 3854 | 50 | 0% | 75 | 34 | 34 | 32 | 15 | 220 + 100 | - | 15% missile | 115 m, 40 + 40, explosion 200 + 60, 340 per 10 s, cannot aim at flying units | Encourage, Fire Whilst Moving, Hide (forest) |
| Master Engineer | mechanical steed | lord | 4862 | 90 | 0% | 75 | 72 | 38 | 36 | 70 | 220 + 100 | - | 15% missile | 115 m, 40 + 40, explosion 200 + 60, 340 per 10 s, cannot aim at flying units | Encourage, Fire Whilst Moving, Hide (forest) |
| Master Engineer | steam tank | lord | 9102 | 160 | 70% | 100 | 40 | 36 | 20 | 80 | 70 + 180 | +15 infantry | 15% missile | 380 m, 95 + 370, 465 per 10 s; 1 x grenade launcher master engineer steam tank: 115 m, 40 + 40, explosion 200 + 60, 340 per 10 s, cannot aim at flying units; 1 x steam tank steam gun: 70 m, 20 + 5, explosion 44 + 12, 135 per 10 s | Causes Fear, Causes Terror, Directional Shield, Encourage, Fire Whilst Moving, Siege Attacker, Unbreakable |
| Master Engineer | barded warhorse | lord | 4300 | 70 | 0% | 75 | 78 | 34 | 32 | 50 | 220 + 100 | - | 15% missile | 115 m, 40 + 40, explosion 200 + 60, 340 per 10 s, cannot aim at flying units | Encourage, Fire Whilst Moving, Hide (forest) |
| Seneschal of the White Wolf | - | lord | 4288 | 95 | 0% | 72 | 34 | 50 | 44 | 50 | 140 + 330 | - | 15% missile | - | Encourage, Hide (forest), Commanding Presence, Crush the Weak |
| Seneschal of the White Wolf | deathclaw | lord | 4906 | 115 | 0% | 72 | 78 | 50 | 44 | 75 | 140 + 330 | - | 15% missile | - | Encourage, Hide (forest), Commanding Presence, Crush the Weak |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Volkmar the Grim | - | lord | 4672 | 50 | 0% | 80 | 34 | 55 | 45 | 30 | 230 + 150 magical flaming | - | 15% missile, 25% spell | - | Encourage, Hide (forest), Siege Attacker, Divine Power |
| Volkmar the Grim | war altar of sigmar | lord | 6648 | 100 | 0% | 80 | 50 | 30 | 25 | 50 | 240 + 160 magical flaming | +25 infantry | 15% missile, 40% spell | - | Causes Fear, Causes Terror, Encourage, Siege Attacker, Unbreakable, Banishment, Divine Power |
| Volkmar the Grim | barded warhorse | lord | 5316 | 80 | 0% | 80 | 78 | 55 | 45 | 50 | 230 + 150 magical flaming | - | 15% missile, 25% spell | - | Encourage, Hide (forest), Siege Attacker, Divine Power |
| Amber Wizard | - | hero | 3420 | 20 | 0% | 55 | 35 | 30 | 25 | 15 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest), Woodsman |
| Amber Wizard | barded warhorse | hero | 3848 | 50 | 0% | 55 | 78 | 30 | 25 | 35 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest), Woodsman |
| Amber Wizard | imperial griffon | hero | 5736 | 50 | 0% | 55 | 90 flying | 40 | 30 | 60 | 160 + 290 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Bloodroar |
| Amber Wizard | imperial pegasus | hero | 4016 | 50 | 0% | 55 | 105 flying | 30 | 25 | 30 | 210 + 90 | - | 15% missile | - | Can Fly, Encourage |
| Amethyst Wizard | - | hero | 3420 | 20 | 0% | 55 | 35 | 25 | 30 | 15 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Celestial Wizard | - | hero | 3420 | 20 | 0% | 55 | 35 | 25 | 30 | 15 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Gold Wizard | - | hero | 3420 | 20 | 0% | 55 | 35 | 25 | 30 | 15 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Grey Wizard | - | hero | 3420 | 20 | 0% | 55 | 35 | 25 | 30 | 15 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Jade Wizard | - | hero | 3420 | 20 | 0% | 55 | 35 | 25 | 30 | 15 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Light Wizard | - | hero | 3420 | 20 | 0% | 55 | 35 | 25 | 30 | 15 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Amethyst Wizard | imperial pegasus | hero | 4016 | 50 | 0% | 55 | 105 flying | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Can Fly, Encourage |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Celestial Wizard | imperial pegasus | hero | 4016 | 50 | 0% | 55 | 105 flying | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Can Fly, Encourage |
| Grey Wizard | imperial pegasus | hero | 4016 | 50 | 0% | 55 | 105 flying | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Can Fly, Encourage |
| Jade Wizard | imperial pegasus | hero | 4016 | 50 | 0% | 55 | 105 flying | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Can Fly, Encourage |
| Light Wizard | imperial pegasus | hero | 4016 | 50 | 0% | 55 | 105 flying | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Can Fly, Encourage |
| Amethyst Wizard | barded warhorse | hero | 3848 | 50 | 0% | 55 | 78 | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Celestial Wizard | barded warhorse | hero | 3848 | 50 | 0% | 55 | 78 | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Gold Wizard | barded warhorse | hero | 3848 | 50 | 0% | 55 | 78 | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Grey Wizard | barded warhorse | hero | 3848 | 50 | 0% | 55 | 78 | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Jade Wizard | barded warhorse | hero | 3848 | 50 | 0% | 55 | 78 | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Light Wizard | barded warhorse | hero | 3848 | 50 | 0% | 55 | 78 | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Encourage, Hide (forest) |
| Bright Wizard | - | hero | 3420 | 20 | 0% | 55 | 35 | 25 | 30 | 15 | 210 + 90 flaming | - | 15% missile | - | Encourage, Hide (forest) |
| Bright Wizard | imperial pegasus | hero | 4016 | 50 | 0% | 55 | 105 flying | 25 | 30 | 35 | 210 + 90 flaming | - | 15% missile | - | Can Fly, Encourage |
| Bright Wizard | barded warhorse | hero | 3848 | 50 | 0% | 55 | 78 | 25 | 30 | 35 | 210 + 90 flaming | - | 15% missile | - | Encourage, Hide (forest) |
| Emil Valgeir | - | hero | 4268 | 90 | 0% | 85 | 31 | 48 | 46 | 38 | 140 + 240 magical | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Crush the Weak |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Emil Valgeir | barded warhorse | hero | 4876 | 110 | 0% | 85 | 78 | 48 | 46 | 58 | 140 + 240 magical | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Crush the Weak |
| Empire Captain | - | hero | 3688 | 85 | 35% | 65 | 34 | 50 | 40 | 40 | 250 + 125 | - | 15% missile | - | Encourage, Hide (forest) |
| Empire Captain | barded warhorse | hero | 4176 | 105 | 35% | 65 | 78 | 50 | 40 | 70 | 250 + 125 | - | 15% missile | - | Encourage, Hide (forest) |
| Empire Captain | imperial pegasus | hero | 4464 | 85 | 35% | 65 | 105 flying | 50 | 40 | 85 | 250 + 125 | - | 15% missile | - | Can Fly, Encourage |
| Engineer | - | hero | 3548 | 50 | 0% | 70 | 34 | 34 | 32 | 15 | 220 + 100 | - | 15% missile | 135 m, 18 + 72, 491 per 10 s | Encourage, Hide (forest) |
| Engineer | mechanical steed | hero | 4556 | 90 | 0% | 70 | 72 | 38 | 36 | 70 | 220 + 100 | - | 15% missile | 135 m, 18 + 72, 491 per 10 s | Encourage, Fire Whilst Moving, Hide (forest) |
| Engineer | barded warhorse | hero | 3986 | 70 | 0% | 70 | 78 | 34 | 32 | 50 | 220 + 100 | - | 15% missile | 135 m, 18 + 72, 491 per 10 s | Encourage, Fire Whilst Moving, Hide (forest) |
| Gold Wizard | imperial pegasus | hero | 4016 | 50 | 0% | 55 | 105 flying | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Can Fly, Encourage, Hide (forest) |
| Hertwig van Hal | - | hero | 3988 | 45 | 0% | 70 | 34 | 40 | 38 | 30 | 230 + 100 magical | - | 15% missile, 25% spell | 90 m, 33 + 117, 375 per 10 s, magical | Encourage, Fire Whilst Moving, Hide (forest), Immune to Psychology |
| Jorek Grimm | - | hero | 4188 | 120 | 0% | 75 | 32 | 40 | 35 | 14 | 60 + 220 | - | 15% missile, 35% spell | 180 m, 60 + 180, 300 per 10 s; with Grudge Raker: 90 m, 5 + 70, 341 per 10 s; with Sharpshooter: 230 m, 60 + 180, 300 per 10 s, +150 vs infantry | Encourage, Hide (forest), Entrenchment |
| Kalara | - | hero | 3988 | 50 | 0% | 70 | 42 | 58 | 48 | 28 | 235 + 90 | - | 15% missile | 190 m, 196 + 84, 350 per 10 s, magical | Encourage, Fire Whilst Moving, Snipe, Stalk, Vanguard Deployment, Hawkish Precision |
| Priest of Ulric | - | hero | 4068 | 85 | 0% | 70 | 31 | 41 | 38 | 40 | 140 + 220 magical | - | 15% missile | - | Encourage, Hide (forest), Crush the Weak, Divine Power |
| Priest of Ulric | barded warhorse | hero | 4556 | 105 | 0% | 70 | 78 | 41 | 38 | 60 | 140 + 220 magical | - | 15% missile | - | Encourage, Hide (forest), Crush the Weak, Divine Power |
| Rodrik L'Anguille | - | hero | 4088 | 95 | 35% | 70 | 34 | 50 | 45 | 45 | 255 + 135 | +20 large | 15% missile | - | Encourage, Hide (forest), Guardian |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Theodore Bruckner | - | hero | 4660 | 100 | 0% | 80 | 35 | 60 | 50 | 40 | 300 + 160 | - | 15% missile | - | Encourage, Hide (forest) |
| Theodore Bruckner | hippogryph | hero | 5680 | 110 | 0% | 80 | 75 | 55 | 40 | 60 | 160 + 300 | - | 15% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest) |
| Warrior Priest | - | hero | 3688 | 85 | 0% | 70 | 34 | 45 | 35 | 30 | 240 + 120 magical | - | 15% missile | - | Encourage, Hide (forest), Divine Power |
| Warrior Priest | barded warhorse | hero | 4176 | 105 | 0% | 70 | 78 | 45 | 35 | 50 | 240 + 120 magical | - | 15% missile | - | Encourage, Hide (forest), Divine Power |
| Witch Hunter | - | hero | 3688 | 45 | 0% | 65 | 34 | 36 | 34 | 30 | 230 + 100 magical | - | 15% missile, 25% spell | 90 m, 33 + 117, 375 per 10 s, magical | Encourage, Fire Whilst Moving, Hide (forest), Immune to Psychology |

## Units shared with other races

Their numbers are in the file of the other race.

- `units_dwarfs.md`: Ulrika Magdova
- `enemies_cathay.md`: Felix, Gotrek
