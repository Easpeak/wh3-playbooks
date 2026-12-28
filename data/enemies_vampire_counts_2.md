# Vampire Counts as an opponent, part 2

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 2 of 2: `enemies_vampire_counts_1.md`, `enemies_vampire_counts_2.md`.


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lahmian Vampire Lord | zombie dragon | lord | 8244 | 90 | 0% | 80 | 90 flying | 50 | 50 | 40 | 135 + 405 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Pestilential Breath, Swarm of Flies |
| Lahmian Vampire Lord | coven throne | lord | 7228 | 40 | 0% | 80 | 48 | 38 | 38 | 35 | 80 + 200 magical | +20 infantry | 20% physical | - | Causes Fear, Encourage, Hide (forest), Strider, Undead, Battle of Wills, Blood Omens, Crumbling, Disintegrating, Scrying Pool |
| Mannfred von Carstein | - | lord | 4208 | 90 | 0% | 80 | 40 | 70 | 50 | 25 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Mannfred von Carstein | barded nightmare | lord | 4860 | 110 | 0% | 80 | 78 | 70 | 50 | 50 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Mannfred von Carstein | hellsteed | lord | 4860 | 90 | 0% | 80 | 105 flying | 70 | 50 | 50 | 310 + 170 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating |
| Mannfred von Carstein | zombie dragon | lord | 8244 | 90 | 0% | 80 | 90 flying | 52 | 50 | 40 | 135 + 405 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Pestilential Breath, Swarm of Flies |
| Vampire Lord | zombie dragon | lord | 8244 | 90 | 0% | 80 | 90 flying | 52 | 50 | 40 | 135 + 405 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Pestilential Breath, Swarm of Flies |
| Master Necromancer (Undeath, Vampires) | - | lord | 3688 | 15 | 0% | 66 | 34 | 30 | 38 | 15 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Master Necromancer (Undeath, Vampires) | nightmare | lord | 4168 | 45 | 0% | 66 | 78 | 30 | 38 | 35 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Master Necromancer (Undeath, Vampires) | corpse cart | lord | 5708 | 45 | 0% | 66 | 23 | 33 | 33 | 12 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Regeneration, Vigour Mortis |
| Master Necromancer (Undeath, Vampires) | corpse cart with balefire | lord | 5708 | 45 | 0% | 66 | 23 | 33 | 33 | 12 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Balefire, Crumbling, Disintegrating, Regeneration, Vigour Mortis |
| Master Necromancer (Undeath, Vampires) | corpse cart with lodestone | lord | 5708 | 45 | 0% | 66 | 23 | 33 | 33 | 12 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Regeneration, Unholy Lodestone, Vigour Mortis |
| Master Necromancer (Undeath, Vampires) | hellsteed | lord | 4168 | 15 | 0% | 66 | 105 flying | 30 | 38 | 35 | 210 + 90 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Undead, Crumbling, Disintegrating |
| Necrarch Vampire Lord | - | lord | 4568 | 20 | 0% | 80 | 38 | 40 | 50 | 20 | 280 + 150 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Necrarch Vampire Lord | barded nightmare | lord | 5180 | 90 | 0% | 80 | 78 | 40 | 50 | 45 | 280 + 150 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Necrarch Vampire Lord | hellsteed | lord | 5180 | 70 | 0% | 80 | 105 flying | 40 | 50 | 45 | 280 + 150 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Undead, Crumbling, Disintegrating |
| Necrarch Vampire Lord | zombie dragon | lord | 7744 | 90 | 0% | 80 | 90 flying | 42 | 50 | 40 | 135 + 405 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Pestilential Breath, Swarm of Flies |
| Neferata | - | lord | 4768 | 70 | 0% | 80 | 50 | 70 | 60 | 35 | 290 + 190 | - | 20% physical | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Neferata | barded nightmare | lord | 5280 | 90 | 0% | 80 | 78 | 70 | 60 | 50 | 290 + 190 | - | 20% physical | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Neferata | coven throne | lord | 7228 | 40 | 0% | 80 | 48 | 38 | 38 | 35 | 80 + 200 magical | +20 infantry | 20% physical | - | Causes Fear, Encourage, Siege Attacker, Strider, Undead, Battle of Wills, Blood Omens, Crumbling, Disintegrating, Scrying Pool |
| Neferata | hellsteed | lord | 5280 | 70 | 0% | 80 | 105 flying | 70 | 60 | 50 | 290 + 190 | - | 20% physical | - | Can Fly, Causes Fear, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating |
| Neferata | zombie dragon | lord | 8244 | 90 | 0% | 80 | 90 flying | 52 | 54 | 40 | 135 + 405 | - | 20% physical, 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Pestilential Breath, Swarm of Flies |
| Strigoi Ghoul King | - | lord | 5376 | 15 | 0% | 60 | 50 | 75 | 50 | 35 | 120 + 290 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Regeneration |
| Strigoi Ghoul King | terrorgheist | lord | 8297 | 80 | 0% | 60 | 90 flying | 52 | 47 | 45 | 145 + 385 | +35 large | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Death Shriek, Disintegrating, Regeneration |
| Strigoi Vampire Lord | - | lord | 5776 | 15 | 0% | 70 | 50 | 75 | 50 | 35 | 120 + 290 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Regeneration |
| Strigoi Vampire Lord | terrorgheist | lord | 8297 | 80 | 0% | 70 | 90 flying | 52 | 47 | 45 | 145 + 385 | +35 large | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Death Shriek, Disintegrating, Regeneration |
| The Red Duke | - | lord | 4208 | 90 | 35% | 80 | 38 | 70 | 48 | 35 | 330 + 180 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Frenzy |
| The Red Duke | hellsteed | lord | 4860 | 90 | 35% | 80 | 105 flying | 70 | 48 | 60 | 330 + 180 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Undead, Crumbling, Disintegrating, Frenzy |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Red Duke | barded nightmare | lord | 4860 | 110 | 35% | 80 | 78 | 70 | 48 | 60 | 330 + 180 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Frenzy |
| The Red Duke | zombie dragon | lord | 8244 | 90 | 0% | 80 | 90 flying | 52 | 48 | 40 | 135 + 405 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Frenzy, Pestilential Breath, Swarm of Flies |
| Vampire Lord | - | lord | 4068 | 90 | 35% | 80 | 38 | 70 | 50 | 25 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Vampire Lord | hellsteed | lord | 4680 | 90 | 35% | 80 | 105 flying | 70 | 50 | 50 | 310 + 170 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Undead, Crumbling, Disintegrating |
| Vampire Lord | barded nightmare | lord | 4680 | 110 | 35% | 80 | 78 | 70 | 50 | 50 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Vlad von Carstein | - | lord | 5496 | 90 | 0% | 85 | 40 | 70 | 50 | 35 | 130 + 300 | - | 15% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Siege Attacker, Undead, Aura of Dark Grandeur, Crumbling, Disintegrating, Master of Beguilement |
| Von Carstein Vampire Lord | - | lord | 4068 | 90 | 35% | 80 | 38 | 70 | 45 | 25 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Von Carstein Vampire Lord | barded nightmare | lord | 4680 | 110 | 35% | 80 | 78 | 70 | 45 | 50 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Von Carstein Vampire Lord | hellsteed | lord | 4680 | 90 | 35% | 80 | 105 flying | 70 | 45 | 50 | 310 + 170 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Undead, Crumbling, Disintegrating |
| Von Carstein Vampire Lord | zombie dragon | lord | 8244 | 90 | 0% | 80 | 90 flying | 52 | 48 | 40 | 135 + 405 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Pestilential Breath, Swarm of Flies |
| Banshee | - | hero | 4626 | 0 | 0% | 55 | 60 | 50 | 45 | 35 | 0 + 320 magical | - | 55% physical | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Strider, Undead, Crumbling, Disintegrating |
| Dieter Helsnicht | - | hero | 3808 | 15 | 0% | 75 | 34 | 40 | 45 | 25 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Dieter Helsnicht | manticore | hero | 5516 | 80 | 0% | 75 | 85 flying | 45 | 36 | 50 | 280 + 210 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating |
| Krell | - | hero | 5000 | 100 | 0% | 70 | 33 | 55 | 42 | 45 | 170 + 300 magical | +20 large | 15% missile, 20% spell | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lahmian Vampire | - | hero | 3572 | 20 | 0% | 65 | 46 | 50 | 60 | 30 | 300 + 130 | - | 20% physical | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Lahmian Vampire | barded nightmare | hero | 3916 | 40 | 0% | 65 | 78 | 50 | 60 | 60 | 300 + 130 | - | 20% physical | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Lahmian Vampire | hellsteed | hero | 3916 | 20 | 0% | 65 | 105 flying | 50 | 60 | 60 | 300 + 130 | - | 20% physical | - | Can Fly, Causes Fear, Encourage, Undead, Crumbling, Disintegrating |
| Necromancer (Undeath, Vampires) | - | hero | 3420 | 15 | 0% | 55 | 34 | 25 | 30 | 15 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Necromancer (Undeath) | wh3 dlc29 vmp cha necromancer undeath | hero | 3916 | 15 | 0% | 55 | 78 | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Necromancer (Undeath, Vampires) | corpse cart | hero | 5708 | 45 | 0% | 55 | 23 | 33 | 33 | 12 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Regeneration, Vigour Mortis |
| Necromancer (Undeath, Vampires) | corpse cart with balefire | hero | 5708 | 45 | 0% | 55 | 23 | 33 | 33 | 12 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Balefire, Crumbling, Disintegrating, Regeneration, Vigour Mortis |
| Necromancer (Undeath, Vampires) | corpse cart with lodestone | hero | 5708 | 45 | 0% | 55 | 23 | 33 | 33 | 12 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Regeneration, Unholy Lodestone, Vigour Mortis |
| Necromancer (Vampires) | nightmare | hero | 3916 | 15 | 0% | 55 | 78 | 25 | 30 | 35 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Vampire (Death, Shadows) | - | hero | 3572 | 90 | 0% | 65 | 40 | 60 | 40 | 30 | 300 + 130 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Vampire (Death, Shadows) | barded nightmare | hero | 3916 | 110 | 0% | 65 | 78 | 60 | 40 | 60 | 300 + 130 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Vampire (Death, Shadows) | hellsteed | hero | 3916 | 90 | 0% | 65 | 105 flying | 60 | 40 | 60 | 300 + 130 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Undead, Crumbling, Disintegrating |
| Walach Harkon | - | hero | 5068 | 90 | 0% | 80 | 38 | 65 | 45 | 35 | 150 + 320 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Frenzy |
| Walach Harkon | barded nightmare | hero | 5676 | 110 | 0% | 80 | 78 | 65 | 45 | 60 | 150 + 320 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Frenzy |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wight King | - | hero | 4896 | 90 | 55% | 70 | 33 | 44 | 48 | 15 | 260 + 150 magical | +14 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Wight King | barded skeletal steed | hero | 5268 | 110 | 35% | 70 | 72 | 44 | 48 | 35 | 260 + 150 magical | +14 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |

## Units shared with other races

Their numbers are in the file of the other race.

- `units_dwarfs.md`: Ulrika Magdova
- `enemies_vampire_coast.md`: Mourngul Haunter, Mournguls, Night Terrors (Mournguls)
