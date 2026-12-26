# Dwarfs: unit lists and abilities

Game: Total War: WARHAMMER III, Vanilla, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_skills.py`. Do not edit by hand, run the script again.
Source: game database tables, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Goes with `skills_dwarfs_shared.md`.

## Unit groups

Exactly which units a skill counts for. Some factions have their own copy of a unit: "only Malakai's version" means the normal unit gets nothing.

| Id | Unit rank | Units | Regiments of Renown |
|---|---|---|---|
| U1 | any rank | Miners, Miners (Blasting Charges) | Ekrund Miners (Miners, Blasting Charges) |
| U2 | any rank | Bolt Throwers, Bugman's Rangers, Miners, Miners (Blasting Charges), Rangers, Rangers (Great Weapons) | Ekrund Miners (Miners, Blasting Charges), Ulthar's Raiders (Rangers, Great Weapons) |
| U3 | any rank | Bolt Throwers, Bugman's Rangers, Rangers, Rangers (Great Weapons) | Ulthar's Raiders (Rangers, Great Weapons) |
| U4 | any rank | Dwarf Warriors, Dwarf Warriors (Great Weapons), Longbeards, Longbeards (Great Weapons), Longbeards (Great Weapons, Grudge Settlers), Miners, Miners (Blasting Charges) | Ekrund Miners (Miners, Blasting Charges), The Grumbling Guard (Longbeards, Great Weapons), Warriors of Dragonfire Pass (Dwarf Warriors) |
| U5 | any rank | Bugman's Rangers, Quarrellers, Quarrellers (Great Weapons), Quarrellers (Great Weapons, Grudge Settlers), Rangers, Rangers (Great Weapons), Thunderers, Thunderers (Grudge-Rakers) | The Grimdelvers (Thunderers), Ulthar's Raiders (Rangers, Great Weapons) |
| U6 | any rank | Gyrobombers, Gyrocopters, Gyrocopters (Brimstone Guns), Gyrocopters (Trollhammers, Grudge Settlers), Thunderbarge | Skyhammer Squadron (Gyrobombers) |
| U7 | any rank | Cannons (only Malakai's version), Flame Cannons, Flame Cannons (Grudge Settlers), Irondrakes, Irondrakes (Grudge Settlers), Irondrakes (Trollhammer Torpedoes) | The Skolder Guard (Irondrakes) |
| U8 | any rank | Doomseekers, Giant Slayers, Hammerers, Hammerers (Grudge Settlers), Ironbreakers, Slayer Pirates, Slayers, Slayers (Grudge Settlers) | Dragonback Slayers (Slayers), Long Drong's Slayer Pirates, Norgrimlings Ironbreakers (Ironbreakers), Peak Gate Guard (Hammerers), The Brotherhood of Grimnir (Doomseekers) |
| U9 | any rank | Bolt Throwers, Cannons, Goblin Hewers, Grudge Throwers, Grudge Throwers (Grudge Settlers), Organ Guns | Gob-Lobbers (Grudge Throwers) |
| U10 | from rank 7 | same units as U4 | same |
| U11 | from rank 7 | Bugman's Rangers, Gyrobombers, Gyrocopters, Gyrocopters (Brimstone Guns), Gyrocopters (Trollhammers, Grudge Settlers), Irondrakes, Irondrakes (Grudge Settlers), Irondrakes (Trollhammer Torpedoes), Quarrellers, Quarrellers (Great Weapons), Quarrellers (Great Weapons, Grudge Settlers), Rangers, Rangers (Great Weapons), Thunderbarge, Thunderers, Thunderers (Grudge-Rakers) | Skyhammer Squadron (Gyrobombers), The Grimdelvers (Thunderers), The Skolder Guard (Irondrakes), Ulthar's Raiders (Rangers, Great Weapons) |
| U12 | from rank 7 | same units as U8 | same |
| U13 | from rank 7 | Bolt Throwers, Cannons, Flame Cannons, Flame Cannons (Grudge Settlers), Goblin Hewers, Grudge Throwers, Grudge Throwers (Grudge Settlers), Organ Guns | Gob-Lobbers (Grudge Throwers) |
| U14 | any rank | Bolt Throwers, Cannons, Flame Cannons, Flame Cannons (Grudge Settlers), Goblin Hewers, Grudge Throwers, Grudge Throwers (Grudge Settlers), Gyrobombers, Gyrocopters, Gyrocopters (Brimstone Guns), Gyrocopters (Trollhammers, Grudge Settlers), Irondrakes, Irondrakes (Grudge Settlers), Irondrakes (Trollhammer Torpedoes), Organ Guns, Thunderbarge | Gob-Lobbers (Grudge Throwers), Skyhammer Squadron (Gyrobombers), The Skolder Guard (Irondrakes), The Spirit of Grungni |
| U15 | any rank | Goblin Hewers, Slayer Pirates | Long Drong's Slayer Pirates |
| U16 | any rank | Doomseekers, Giant Slayers, Goblin Hewers, Slayer Pirates, Slayers, Slayers (Grudge Settlers) | Dragonback Slayers (Slayers), Long Drong's Slayer Pirates, The Brotherhood of Grimnir (Doomseekers) |
| U17 | any rank | Bolt Throwers, Cannons, Flame Cannons, Flame Cannons (Grudge Settlers), Goblin Hewers, Grudge Throwers, Grudge Throwers (Grudge Settlers), Gyrobombers, Gyrocopters, Gyrocopters (Brimstone Guns), Gyrocopters (Trollhammers, Grudge Settlers), Organ Guns, Thunderbarge | Gob-Lobbers (Grudge Throwers), Skyhammer Squadron (Gyrobombers) |
| U18 | any rank | Quarrellers, Quarrellers (Great Weapons), Quarrellers (Great Weapons, Grudge Settlers) | - |
| U19 | any rank | Hammerers, Hammerers (Grudge Settlers), Longbeards, Longbeards (Great Weapons), Longbeards (Great Weapons, Grudge Settlers) | Peak Gate Guard (Hammerers), The Grumbling Guard (Longbeards, Great Weapons) |
| U20 | any rank | Giant Slayers, Slayer Pirates, Slayers, Slayers (Grudge Settlers) | Dragonback Slayers (Slayers), Long Drong's Slayer Pirates |
| U21 | any rank | Doomseekers, Giant Slayers, Goblin Hewers, Slayer Pirates, Slayers, Slayers (Grudge Settlers) | Dragonback Slayers (Slayers), Long Drong's Slayer Pirates, The Brotherhood of Grimnir (Doomseekers) |
| U22 | any rank | Longbeards, Longbeards (Great Weapons), Longbeards (Great Weapons, Grudge Settlers) | The Grumbling Guard (Longbeards, Great Weapons) |
| U23 | any rank | Doomseekers | The Brotherhood of Grimnir (Doomseekers) |
| U24 | any rank | Doomseekers, Dwarf Warriors, Dwarf Warriors (Great Weapons), Giant Slayers, Hammerers, Hammerers (Grudge Settlers), Ironbreakers, Longbeards, Longbeards (Great Weapons), Longbeards (Great Weapons, Grudge Settlers), Miners, Miners (Blasting Charges), Slayer Pirates, Slayers, Slayers (Grudge Settlers) | Dragonback Slayers (Slayers), Ekrund Miners (Miners, Blasting Charges), Long Drong's Slayer Pirates, Norgrimlings Ironbreakers (Ironbreakers), Peak Gate Guard (Hammerers), The Brotherhood of Grimnir (Doomseekers), The Grumbling Guard (Longbeards, Great Weapons), Warriors of Dragonfire Pass (Dwarf Warriors) |
| U25 | any rank | Bugman's Rangers, Doomseekers, Dwarf Warriors, Dwarf Warriors (Great Weapons), Giant Slayers, Hammerers, Hammerers (Grudge Settlers), Ironbreakers, Irondrakes, Irondrakes (Grudge Settlers), Irondrakes (Trollhammer Torpedoes), Longbeards, Longbeards (Great Weapons), Longbeards (Great Weapons, Grudge Settlers), Miners, Miners (Blasting Charges), Quarrellers, Quarrellers (Great Weapons), Quarrellers (Great Weapons, Grudge Settlers), Rangers, Rangers (Great Weapons), Slayer Pirates, Slayers, Slayers (Grudge Settlers), Thunderers, Thunderers (Grudge-Rakers) | Dragonback Slayers (Slayers), Ekrund Miners (Miners, Blasting Charges), Long Drong's Slayer Pirates, Norgrimlings Ironbreakers (Ironbreakers), Peak Gate Guard (Hammerers), The Brotherhood of Grimnir (Doomseekers), The Grimdelvers (Thunderers), The Grumbling Guard (Longbeards, Great Weapons), The Skolder Guard (Irondrakes), Ulthar's Raiders (Rangers, Great Weapons), Warriors of Dragonfire Pass (Dwarf Warriors) |
| U26 | any rank | Bolt Throwers, Bugman's Rangers, Cannons, Flame Cannons, Flame Cannons (Grudge Settlers), Goblin Hewers, Grudge Throwers, Grudge Throwers (Grudge Settlers), Gyrobombers, Gyrocopters, Gyrocopters (Brimstone Guns), Gyrocopters (Trollhammers, Grudge Settlers), Irondrakes, Irondrakes (Grudge Settlers), Irondrakes (Trollhammer Torpedoes), Organ Guns, Quarrellers, Quarrellers (Great Weapons), Quarrellers (Great Weapons, Grudge Settlers), Rangers, Rangers (Great Weapons), Slayer Pirates, Thunderbarge, Thunderers, Thunderers (Grudge-Rakers) | Gob-Lobbers (Grudge Throwers), Long Drong's Slayer Pirates, Skyhammer Squadron (Gyrobombers), The Grimdelvers (Thunderers), The Skolder Guard (Irondrakes), The Spirit of Grungni, Ulthar's Raiders (Rangers, Great Weapons) |
| U27 | any rank | Hammerers, Hammerers (Grudge Settlers) | Peak Gate Guard (Hammerers) |
| U28 | any rank | Ironbreakers, Irondrakes, Irondrakes (Grudge Settlers), Irondrakes (Trollhammer Torpedoes), Miners, Miners (Blasting Charges) | Ekrund Miners (Miners, Blasting Charges), Norgrimlings Ironbreakers (Ironbreakers), The Skolder Guard (Irondrakes) |
| U29 | any rank | Bugman's Rangers, Rangers, Rangers (Great Weapons) | Ulthar's Raiders (Rangers, Great Weapons) |
| U30 | any rank | Irondrakes, Irondrakes (Grudge Settlers), Irondrakes (Trollhammer Torpedoes), Quarrellers, Quarrellers (Great Weapons), Quarrellers (Great Weapons, Grudge Settlers) | The Skolder Guard (Irondrakes) |
| U31 | any rank | Bolt Throwers, Grudge Throwers, Grudge Throwers (Grudge Settlers), Quarrellers, Quarrellers (Great Weapons), Quarrellers (Great Weapons, Grudge Settlers) | Gob-Lobbers (Grudge Throwers) |

## Abilities

`x1.25` multiplies, `+16` adds. Times are in seconds, ranges in metres. The numbers are the ability before any upgrade.

| Ability | Type | Use | What it does |
|---|---|---|---|
| Artillery Master | Augment (Area) | passive, radius 55 m | only on: Unit is Artillery or a War Machine. allies: Accuracy +30, Reload Skill +10 |
| Aura of Endurance | Augment (Area) | passive, radius 35 m | self, allies: Melee Defence +5, Missile Resistance +5% |
| Ballistics Calibration | Augment (Area) | lasts 22 s, recharge 90 s, reach 55 m, radius 55 m | self, allies: Reload Skill +20 |
| Cinderblast Cluster Bomb | Magic Missile | recharge 120 s, 3 uses, reach 75 m | projectile: 10 + 25 armour-piercing. explosion: 50 + 125 armour-piercing, radius 3 m. game notes: Causes fire damage, Strong vs multiple combatants, Powerful explosion |
| Cinderblast Shell | Magic Missile | recharge 90 s, 3 uses, reach 200 m | projectile: 320 + 210 armour-piercing, +133 vs large. explosion: 72 + 0 armour-piercing, radius 7 m. game notes: Causes fire damage, Strong vs multiple combatants, Powerful explosion |
| Colossal Strike | Augment | lasts 32 s, recharge 90 s | self: Bonus vs. Large +16, Armour-Piercing Weapon Damage x1.25, Base Weapon Damage x1.25, Immune to Psychology |
| Deadly Onslaught | Augment | lasts 31 s, recharge 90 s | self: Charge Bonus x1.6, Armour-Piercing Weapon Damage x1.25, Base Weapon Damage x1.25 |
| Deathblow | Augment | passive | only while: Hit Points less than 20%. self: Armour-Piercing Weapon Damage x1.2, Base Weapon Damage x1.2 |
| Deranged Munitions | Augment | lasts 30 s, recharge 90 s, reach 100 m, max 1 ally unit | only on: Missile attack possible. self, allies: Armour-Piercing Missile Damage x1.5, Base Missile Damage x1.5, magical attacks |
| Deranged Munitions Upgraded | Augment (Area) | lasts 30 s, recharge 90 s, radius 35 m | only on: Missile attack possible. self, allies: Armour-Piercing Missile Damage x1.5, Base Missile Damage x1.5, magical attacks |
| Determined Deathblow | Augment | passive | only while: Hit Points less than 20%. self: Melee Attack +10, Armour-Piercing Weapon Damage x1.3, Base Weapon Damage x1.3 |
| Extremely Daring Deathblow | Augment | passive | only while: Hit Points less than 25%. self: Melee Attack +10, Armour-Piercing Weapon Damage x1.5, Base Weapon Damage x1.5, Physical Resistance +15% |
| Flash Bomb | Hex (Area) | lasts 16 s, recharge 90 s, reach 75 m, radius 35 m | enemies: Charge Speed x0.4, Speed x0.4, Melee Defence -24 |
| Foe-Seeker | Augment | lasts 25 s, recharge 60 s | self: Charge Speed x1.25, Speed x1.25, fatigue rate -0.01 |
| Forgefire | Hex (Area) | passive, radius 35 m | enemies: Armour -15 |
| Frenzy | Augment | passive | only while: Leadership is higher than 50% of base. self: Charge Bonus x1.1, Melee Attack +10, Armour-Piercing Weapon Damage x1.1, Base Weapon Damage x1.1, Immune to Psychology |
| Glittering Scales | Hex (Area) | passive, radius 35 m | enemies: Melee Attack -5 |
| Glorious Death | Augment (Area) | lasts 40 s, recharge 120 s, radius 55 m | only on: Target unit is a Slayer. self, allies: Cannot Die |
| Greater Locus of Power | Explosion | passive, recharge 6 s, reach 100 m | only on: Casting. damage area: 400 + 400 armour-piercing per hit, radius 3 m, 1 s, also hurts allies. game notes: Enemy casters within range suffer major miscast explosion when casting, Causes magical damage |
| Guardian | Ward Save (Area) | passive, radius 35 m | only on: Unit is a Lord or Hero. allies: Physical Resistance +15% |
| Heroic Killing Blow | Augment | lasts 25 s, recharge 90 s | self: Armour-Piercing Weapon Damage x1.5, Base Weapon Damage x1.5 |
| High King | Augment (Area) | passive, radius 50 m | only while: In melee. allies: Melee Attack +8, Armour-Piercing Weapon Damage x1.15, Base Weapon Damage x1.15 |
| Hurricane of Death | Vortex | lasts 6 s, recharge 120 s, first use after 120 s | damage area: 0 + 80 armour-piercing per hit, radius 5 m, 6 s. game notes: Good against armour, Huge, stationary area of effect, Strong vs multiple units |
| Journey's End | Augment | passive | only while: Hit Points greater than 75%. self: Cannot Die. game notes: Entities cannot die while ability is active |
| Journey's End Upgraded | Augment | passive | only while: Hit Points greater than 50%. self: Cannot Die. game notes: Entities cannot die while ability is active |
| Master Rune of Breaking | Augment | lasts 55 s, recharge 180 s, shared recharge 90 s, reach 100 m, max 1 ally unit, miscast 50% | self, allies: Armour-Piercing Weapon Damage x1.25, Base Weapon Damage x1.25, on hit Sundered Armour (Armour -30, 10 s). game notes: Extended effect duration |
| Master Rune of Grungni | Ward Save (Area) | passive, radius 35 m | self, allies: Missile Resistance +20% |
| Master Rune of Negation [T] | Ward Save | lasts 40 s, recharge 180 s, shared recharge 90 s, reach 100 m, max 1 ally unit, miscast 50% | self, allies: Damage Resistance +40%. game notes: Extended effect duration |
| Master Rune of Oath & Steel [T] | Augment (Area) | lasts 44 s, recharge 180 s, shared recharge 90 s, reach 100 m, radius 35 m, miscast 50% | self, allies: Armour +60. game notes: Greater effect on armour |
| Master Rune of Slowness | Hex | lasts 45 s, recharge 180 s, shared recharge 90 s, reach 100 m, max 1 enemy unit, miscast 50% | enemies: Charge Speed x0.4, Speed x0.4, Charge Bonus x0.6. game notes: Greater effect on speed, Extended effect duration |
| Master Rune of Speed | Augment (Area) | lasts 40 s, recharge 180 s, shared recharge 90 s, reach 100 m, radius 35 m, miscast 50% | self, allies: Speed x1.45, Melee Attack +24. game notes: Extended effect duration |
| Master Rune of Spite | Direct Damage (Area) | passive, radius 35 m | only while: In melee. enemies: 4 damage every 1 s to up to 4 models. game notes: Causes damage to combatants |
| Master Rune of Stromni Redbeard | Augment (Area) | passive, radius 35 m | self, allies: Melee Attack +5, Leadership +4 |
| Master Rune of Wrath & Ruin | Explosion | lasts 10 s, recharge 180 s, shared recharge 90 s, reach 100 m, miscast 50% | only on: Grounded and Not on or below a platform. damage area: 10 + 20 armour-piercing per hit, radius 15 m, 1 s, also hurts allies. game notes: Good against armour, Causes minor magical & fire damage, Strong vs a single unit, Greater armour-piercing explosion damage, Large explosion area |
| Master of the Ancient Lore | Augment | passive, lasts 5 s, recharge 20 s | self: ability recharge -5 s |
| Mighty Oath Stone | Augment (Area) | lasts 25 s, recharge 90 s, radius 55 m | self, allies: Melee Defence +24, Expert Charge Defence |
| Rally! | Augment (Area) | lasts 14 s, recharge 60 s, radius 35 m | self, allies: Leadership +16 |
| Restock! | Augment | lasts 10 s, recharge 60 s, 4 uses, reach 100 m, max 1 ally unit | allies: ammunition +30%. game notes: Replenishes ammunition |
| Rune of Breaking | Augment | lasts 33 s, recharge 120 s, shared recharge 60 s, reach 100 m, max 1 ally unit | self, allies: Armour-Piercing Weapon Damage x1.25, Base Weapon Damage x1.25, on hit Sundered Armour (Armour -30, 10 s) |
| Rune of Hearth & Home | Augment (Area) | passive, radius 55 m | self, allies: Immune to Psychology, fatigue rate -0.01 |
| Rune of Negation | Ward Save | lasts 24 s, recharge 120 s, shared recharge 60 s, reach 100 m, max 1 ally unit | self, allies: Damage Resistance +40% |
| Rune of Oath & Steel | Augment (Area) | lasts 44 s, recharge 120 s, shared recharge 60 s, reach 100 m, radius 35 m | self, allies: Armour +30 |
| Rune of Slowness | Hex | lasts 30 s, recharge 120 s, shared recharge 60 s, reach 100 m, max 1 enemy unit | enemies: Charge Speed x0.55, Speed x0.55, Charge Bonus x0.6 |
| Rune of Speed | Augment (Area) | lasts 30 s, recharge 120 s, shared recharge 60 s, reach 100 m, radius 35 m | self, allies: Speed x1.45, Melee Attack +24 |
| Rune of Wrath & Ruin | Explosion | lasts 10 s, recharge 120 s, shared recharge 60 s, reach 100 m | only on: Grounded and Not on or below a platform. damage area: 15 + 10 armour-piercing per hit, radius 15 m, 1 s, also hurts allies. game notes: Causes minor magical & fire damage, Strong vs a single unit, Large explosion area |
| Shattering Aura | Hex (Area) | passive, radius 35 m | only on: Leadership is wavering or lower. enemies: Leadership -12 |
| Slayer of Legend | Augment | passive | self: Melee Attack +10, Armour-Piercing Weapon Damage x1.2, Base Weapon Damage x1.2. game notes: Effect intensity increases with each kill made by the unit. (Maximum intensity at 300 kills) |
| Stand Your Ground! | Augment (Area) | lasts 18 s, recharge 90 s, radius 35 m | self, allies: Melee Defence +24, Leadership +16 |
| The War-Mourner | Augment (Area) | passive, radius 55 m | self, allies: Armour-Piercing Weapon Damage x1.1, Base Weapon Damage x1.1, magical attacks |
| Worthy Foe | Augment | passive, reach 15 m | only while: Terror causing unit in range. self: Melee Attack +12, Armour-Piercing Weapon Damage x1.2, Base Weapon Damage x1.2 |
| Zhufbar 42-Pounders | Wind | lasts 4 s, recharge 90 s, first use after 15 s, 1 use | only on: Not on or below a platform. damage area: 0 + 24 armour-piercing per hit, radius 9 m, 1 s, also hurts allies. game notes: Good against armour, Small, forward-moving area of effect |
