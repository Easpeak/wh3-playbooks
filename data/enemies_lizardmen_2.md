# Lizardmen as an opponent, part 2

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 2 of 2: `enemies_lizardmen_1.md`, `enemies_lizardmen_2.md`.


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Dread Saurian | monster | 12 | 15088 | 120 | 0% | 75 | 60 | 52 | 32 | 30 | 220 + 530 | - | 15% missile | 90 m, 18 + 8, 43 per 10 s; 2 x mon stegadon blowpipe: 115 m, 41 + 14, 550 per 10 s | Causes Fear, Causes Terror, Fire Whilst Moving, Wallbreaker, Predatory Fighter, Primal Instincts |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cohort of Sotek (Red Crested Skinks) | melee infantry | 120 | 8040 | 30 | 0% | 100 | 46 | 34 | 27 | 25 | 6 + 21 | - | - | - | Hide (forest), Immune to Contact Effects, Skink, Unbreakable, Frenzy, Primal Instincts, Refuse to Die, Spawn-Kin |
| Legion of Chaqua (Saurus Spears) | melee infantry | 100 | 10200 | 75 | 35% | 85 | 31 | 31 | 50 | 10 | 31 + 14 | +16 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Predatory Fighter, Primal Instincts, Shield of Chaqua |
| Star Chamber Guardians (Temple Guard) | melee infantry | 100 | 10700 | 85 | 55% | 95 | 31 | 42 | 48 | 14 | 14 + 32 magical | +16 large | - | - | Charge Reflection, Expert Charge Defence, Hide (forest), Eternal Duty, Guardian, Predatory Fighter, Primal Instincts |
| Amaxon Barbs (Razordon Hunting Pack) | missile infantry | 32 | 4160 | 90 | 0% | 65 | 70 | 27 | 37 | 20 | 12 + 34 | - | 15% missile | 100 m, 8 + 24, 117 per 10 s | Causes Fear, Hide (forest), Primal Instincts |
| The Umbral Tide (Salamander Hunting Pack) | missile infantry | 32 | 4160 | 80 | 0% | 65 | 70 | 32 | 29 | 28 | 12 + 34 flaming | - | - | 140 m, 80 + 17, explosion 15 + 2, 116 per 10 s, +26 vs large, flaming | Causes Fear, Perfect Vigour, Stalk, Primal Instincts |
| Pok-Hopak Cohort (Cold One Spear-Riders) | melee cavalry | 48 | 6480 | 90 | 30% | 85 | 66 | 34 | 36 | 32 | 14 + 34 | +14 large | - | - | Causes Fear, Devastating Flanker, Hide (forest), Immune to Psychology, Vanguard Deployment, Predatory Fighter, Primal Instincts |
| Colossadon Hunters (Ripperdactyl Riders) | monstrous cavalry | 10 | 6250 | 45 | 0% | 75 | 90 flying | 54 | 32 | 52 | 32 + 94 | +15 large | 15% missile | - | Can Fly, Causes Fear, Vanguard Deployment, Frenzy, Primal Instincts, Toad Rage |
| Cohort of Huatl (Sacred Kroxigor) | monstrous infantry | 16 | 8992 | 100 | 0% | 85 | 46 | 50 | 41 | 26 | 36 + 84 magical | - | 15% missile | - | Causes Fear, Hide (forest), Kroxigor, Perfect Vigour, Predatory Fighter, Primal Instincts, Spawn-Kin |
| Pahaux Sentinels (Terradon Riders) | monster | 10 | 3720 | 15 | 0% | 65 | 90 flying | 34 | 29 | 16 | 52 + 13 | - | 20% physical, 15% missile | 90 m, 27 + 13, 81 per 10 s; with Daemonbane: 90 m, 27 + 13, 81 per 10 s, +15 vs large, magical; with Fireblood Toxin: 90 m, 27 + 13, explosion 3 + 1, 89 per 10 s, flaming; with Slow Death: 90 m, 27 + 13, 81 per 10 s; with Toadskin Essence: 90 m, 27 + 13, 81 per 10 s, +15 vs infantry | Can Fly, Causes Fear, Fire Whilst Moving, Vanguard Deployment, Woodsman, Drop Rocks of Sundering, Primal Instincts |
| The Pale Death (Feral Troglodon) | monster | 1 | 7520 | 95 | 0% | 70 | 75 | 49 | 57 | 50 | 120 + 330 | - | 15% missile | 120 m, 100 + 320, explosion 140 + 80, 976 per 10 s, +150 vs large | Causes Fear, Causes Terror, Feral Rage I, Feral Rage II, Predatory Fighter, Primal Instincts, Primeval Roar |
| Geltblöm's Terror (Feral Carnosaur) | monster | 1 | 7944 | 95 | 0% | 70 | 75 | 56 | 50 | 50 | 120 + 360 | +35 large | 15% missile | - | Causes Fear, Causes Terror, Hide (forest), Strider, Vanguard Deployment, Frenzy, Predatory Fighter, Primal Instincts |
| Spirit of Tepok (Coatl) | monster | 1 | 7620 | 70 | 0% | 90 | 80 flying | 50 | 59 | 40 | 120 + 310 magical | - | 25% missile, 15% spell | - | Can Fly, Causes Fear, Causes Terror, Wallbreaker, Birona's Timewarp, Earth Blood, Master of the Sacred Places, Primal Instincts |
| The Thunderous One (Ancient Stegadon) | monster | 5 | 9894 | 130 | 0% | 85 | 50 | 34 | 41 | 70 | 140 + 340 | +18 infantry | 15% missile | 115 m, 41 + 14, 671 per 10 s; 3 x javelin rider: 90 m, 18 + 8, 53 per 10 s | Causes Fear, Causes Terror, Fire Whilst Moving, Wallbreaker, Judgement of the Uxmac, Primal Instincts |
| The Shredder of Lustria (Dread Saurian) | monster | 12 | 15088 | 120 | 0% | 85 | 60 | 64 | 41 | 30 | 220 + 530 | - | 15% missile | 90 m, 18 + 8, 53 per 10 s; 2 x mon stegadon blowpipe: 115 m, 41 + 14, 671 per 10 s | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Wallbreaker, Dread Aversion, Predatory Fighter, Primal Instincts |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gor-Rok | - | lord | 5136 | 100 | 55% | 80 | 34 | 45 | 60 | 30 | 160 + 290 | - | 15% physical, 15% missile | - | Charge Reflection, Encourage, Expert Charge Defence, Hide (forest), Immune to Psychology, Cold-Blooded, Predatory Fighter, Primal Instincts, Rok of Itza |
| Kroq-Gar | - | lord | 5136 | 95 | 0% | 80 | 34 | 57 | 44 | 50 | 130 + 310 | +30 large | 15% missile | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Cold-Blooded, Predatory Fighter, Primal Instincts |
| Kroq-Gar | grymloq | lord | 8676 | 95 | 0% | 80 | 75 | 55 | 40 | 67 | 130 + 400 | +35 large | 15% missile | - | Causes Fear, Causes Terror, Encourage, Wallbreaker, Cold-Blooded, Frenzy, Predatory Fighter, Primal Instincts |
| Kroq-Gar | cold one | lord | 5556 | 110 | 0% | 80 | 68 | 57 | 44 | 70 | 130 + 310 | +30 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Cold-Blooded, Predatory Fighter, Primal Instincts |
| Kroq-Gar | horned one | lord | 5824 | 120 | 0% | 80 | 78 | 57 | 44 | 85 | 130 + 310 | +30 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Cold-Blooded, Predatory Fighter, Primal Instincts |
| Kroxigor Ancient | - | lord | 6368 | 120 | 0% | 70 | 46 | 50 | 32 | 24 | 140 + 320 | +25 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Cold-Blooded, Monstrous Strength, Predatory Fighter, Primal Instincts, Spawn-Kin |
| Lord Mazdamundi | - | lord | 7552 | 45 | 0% | 85 | 34 | 26 | 32 | 14 | 270 + 90 magical | - | 40% missile | - | Encourage, Hide (forest), Immune to Psychology, Strider, Cold-Blooded |
| Lord Mazdamundi | ancient stegadon | lord | 10100 | 130 | 0% | 85 | 50 | 26 | 32 | 70 | 140 + 340 | +18 infantry | 15% missile | 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Wallbreaker, Cold-Blooded, Primal Instincts |
| Nakai the Wanderer | - | lord | 7368 | 120 | 0% | 80 | 50 | 60 | 40 | 32 | 140 + 380 | - | 25% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Vanguard Deployment, Wallbreaker, Woodsman, Cold-Blooded, Predatory Fighter, Primal Instincts, Primal Roar, Spawn-Kin |
| Oxyotl | - | lord | 3688 | 30 | 0% | 75 | 54 | 50 | 45 | 30 | 300 + 100 | - | 40% missile | 120 m, 24 + 72, 480 per 10 s, magical; with Daemonbane: 120 m, 24 + 72, 480 per 10 s, +20 vs large, magical; with Fireblood Toxin: 120 m, 24 + 72, explosion 21 + 7, 620 per 10 s, flaming; with Slow Death: 120 m, 24 + 72, 480 per 10 s; with Toadskin Essence: 120 m, 24 + 72, 480 per 10 s, +30 vs infantry | Encourage, Fire Whilst Moving, Stalk, Strider, Vanguard Deployment, Focus Instincts, Master Predator, Primal Instincts |
| Red Crested Skink Chief | - | lord | 3772 | 50 | 0% | 65 | 46 | 55 | 45 | 40 | 120 + 220 | +30 large | 15% missile | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Immune to Contact Effects, Focus Instincts, Frenzy, Primal Instincts |
| Red Crested Skink Chief | horned one | lord | 4380 | 80 | 0% | 65 | 78 | 55 | 45 | 65 | 115 + 265 | +30 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Contact Effects, Focus Instincts, Frenzy, Primal Instincts |
| Red Crested Skink Chief | ripperdactyl | lord | 4380 | 50 | 0% | 65 | 90 flying | 55 | 45 | 55 | 120 + 280 | +20 infantry | 15% missile | - | Can Fly, Causes Fear, Encourage, Immune to Contact Effects, Focus Instincts, Frenzy, Primal Instincts |
| Red Crested Skink Chief | ancient stegadon | lord | 9896 | 130 | 0% | 75 | 50 | 26 | 32 | 70 | 140 + 340 | +18 infantry | 15% missile | 115 m, 41 + 14, 550 per 10 s; 2 x javelin rider: 90 m, 18 + 8, 43 per 10 s; 2 x mon stegadon blowpipe: 115 m, 41 + 14, 550 per 10 s | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Immune to Contact Effects, Wallbreaker, Focus Instincts, Frenzy, Primal Instincts |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Saurus Oldblood | - | lord | 4640 | 95 | 35% | 75 | 34 | 49 | 52 | 35 | 140 + 290 | - | 15% missile | - | Encourage, Hide (forest), Cold-Blooded, Predatory Fighter, Primal Instincts |
| Saurus Oldblood | cold one | lord | 5228 | 110 | 35% | 75 | 68 | 49 | 52 | 55 | 130 + 320 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Cold-Blooded, Predatory Fighter, Primal Instincts |
| Saurus Oldblood | carnosaur | lord | 8560 | 95 | 0% | 75 | 75 | 45 | 44 | 50 | 125 + 370 | +35 large | 15% missile | - | Causes Fear, Causes Terror, Encourage, Cold-Blooded, Frenzy, Predatory Fighter, Primal Instincts |
| Slann Mage-Priest (Beasts, Death, Fire, Heavens, High, Life, Light, Metal, Shadows) | - | lord | 6552 | 45 | 0% | 85 | 34 | 24 | 32 | 14 | 240 + 80 magical | - | 40% missile | - | Encourage, Hide (forest), Strider, Cold-Blooded |
| Tehenhauin | - | lord | 4348 | 75 | 0% | 85 | 46 | 55 | 45 | 40 | 120 + 280 | - | 15% missile | - | Encourage, Hide (forest), Immune to Contact Effects, Focus Instincts, Frenzy, Primal Instincts |
| Tehenhauin | horned one | lord | 4956 | 100 | 0% | 85 | 78 | 55 | 45 | 70 | 125 + 295 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Immune to Contact Effects, Focus Instincts, Frenzy, Primal Instincts |
| Tehenhauin | ripperdactyl | lord | 4956 | 75 | 0% | 85 | 90 flying | 55 | 45 | 55 | 130 + 310 | +20 infantry | 15% missile | - | Can Fly, Causes Fear, Encourage, Immune to Contact Effects, Focus Instincts, Frenzy, Primal Instincts |
| Tehenhauin | stegadon engine gods | lord | 10116 | 130 | 0% | 85 | 50 | 26 | 32 | 70 | 140 + 340 | +18 infantry | 15% missile | 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Immune to Contact Effects, Wallbreaker, Arcane Configuration, Burning Alignment, Focus Instincts, Frenzy, Portent of Warding, Primal Instincts |
| Tiktaq'to | - | lord | 4408 | 30 | 0% | 70 | 90 flying | 55 | 50 | 75 | 105 + 245 | - | 20% physical, 15% missile | - | Can Fly, Causes Fear, Encourage, Vanguard Deployment, Woodsman, Drop Sphere of Tepok, Focus Instincts, Primal Instincts |
| Lord Kroak | - | hero | 6802 | 45 | 0% | 100 | 34 | 26 | 12 | 4 | 330 + 120 magical | - | 40% missile, 25% spell, -25% fire | - | Causes Fear, Encourage, Hide (forest), Strider, Unbreakable, Cold-Blooded |
| Saurus Scar-Veteran | - | hero | 4168 | 85 | 35% | 75 | 34 | 38 | 47 | 32 | 130 + 250 | +30 large | 15% missile | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Cold-Blooded, Predatory Fighter, Primal Instincts |
| Saurus Scar-Veteran | cold one | hero | 4636 | 100 | 30% | 75 | 68 | 43 | 42 | 52 | 120 + 280 | +30 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Cold-Blooded, Predatory Fighter, Primal Instincts |
| Saurus Scar-Veteran | carnosaur | hero | 7952 | 95 | 0% | 75 | 75 | 45 | 40 | 50 | 120 + 360 | +35 large | 15% missile | - | Causes Fear, Causes Terror, Encourage, Cold-Blooded, Frenzy, Predatory Fighter, Primal Instincts |
| Skink Chief | - | hero | 3572 | 30 | 0% | 60 | 46 | 33 | 36 | 16 | 230 + 80 | - | 15% missile | 100 m, 115 + 35, 375 per 10 s; with Daemonbane: 100 m, 115 + 35, 375 per 10 s, +35 vs large, magical; with Fireblood Toxin: 100 m, 115 + 35, explosion 21 + 7, 445 per 10 s, flaming; with Slow Death: 100 m, 115 + 35, 375 per 10 s; with Toadskin Essence: 100 m, 115 + 35, 375 per 10 s, +40 vs infantry | Encourage, Fire Whilst Moving, Hide (forest), Focus Instincts, Primal Instincts |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Skink Chief | terradon | hero | 4008 | 30 | 0% | 60 | 90 flying | 33 | 36 | 26 | 230 + 80 | - | 15% missile | 100 m, 115 + 35, 375 per 10 s; with Daemonbane: 100 m, 115 + 35, 375 per 10 s, +35 vs large, magical; with Fireblood Toxin: 100 m, 115 + 35, explosion 21 + 7, 445 per 10 s, flaming; with Slow Death: 100 m, 115 + 35, 375 per 10 s; with Toadskin Essence: 100 m, 115 + 35, 375 per 10 s, +40 vs infantry | Can Fly, Causes Fear, Encourage, Fire Whilst Moving, Woodsman, Drop Rocks, Focus Instincts, Primal Instincts |
| Skink Chief | stegadon | hero | 9244 | 110 | 0% | 65 | 50 | 30 | 32 | 70 | 120 + 300 | +18 infantry | 15% missile | 360 m, 125 + 350, 396 per 10 s, +50 vs large; 4 x javelin rider: 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Encourage, Wallbreaker, Focus Instincts, Primal Instincts |
| Skink Chief | ancient stegadon | hero | 9896 | 130 | 0% | 75 | 50 | 26 | 32 | 70 | 140 + 340 | +18 infantry | 15% missile | 115 m, 41 + 14, 550 per 10 s; 2 x javelin rider: 90 m, 18 + 8, 43 per 10 s; 2 x mon stegadon blowpipe: 115 m, 41 + 14, 550 per 10 s | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Wallbreaker, Focus Instincts, Primal Instincts |
| Skink Oracle | - | hero | 7528 | 95 | 0% | 65 | 75 | 39 | 46 | 50 | 120 + 330 | - | 15% missile | 120 m, 100 + 320, explosion 140 + 80, 800 per 10 s, +150 vs large | Causes Fear, Causes Terror, Encourage, Focus Instincts, Predatory Fighter, Primal Instincts |
| Skink Priest (Beasts, Heavens) | - | hero | 3256 | 30 | 0% | 55 | 46 | 22 | 26 | 10 | 210 + 70 | - | 15% missile | - | Encourage, Hide (forest), Focus Instincts, Primal Instincts |
| Skink Priest (Beasts, Heavens) | stegadon engine gods | hero | 9896 | 130 | 0% | 70 | 50 | 26 | 32 | 70 | 140 + 340 | +18 infantry | 15% missile | 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Wallbreaker, Arcane Configuration, Burning Alignment, Focus Instincts, Portent of Warding, Primal Instincts |
| Skink Priest (Beasts, Heavens) | terradon | hero | 3692 | 30 | 0% | 55 | 90 flying | 22 | 26 | 20 | 220 + 80 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Woodsman, Drop Rocks, Focus Instincts, Primal Instincts |
| Skink Priest (Beasts, Heavens) | stegadon | hero | 9244 | 110 | 0% | 60 | 50 | 30 | 32 | 70 | 120 + 300 | +18 infantry | 15% missile | 360 m, 125 + 350, 396 per 10 s, +50 vs large; 4 x javelin rider: 90 m, 18 + 8, 43 per 10 s | Causes Fear, Causes Terror, Encourage, Wallbreaker, Focus Instincts, Primal Instincts |
| Skink Priest (Beasts, Heavens) | ancient stegadon | hero | 9896 | 130 | 0% | 70 | 50 | 26 | 32 | 70 | 140 + 340 | +18 infantry | 15% missile | 115 m, 41 + 14, 550 per 10 s; 2 x javelin rider: 90 m, 18 + 8, 43 per 10 s; 2 x mon stegadon blowpipe: 115 m, 41 + 14, 550 per 10 s | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Wallbreaker, Focus Instincts, Primal Instincts |
