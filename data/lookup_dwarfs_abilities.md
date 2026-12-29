# Dwarfs: abilities of units, items, buildings and army abilities

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-29 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Abilities that come from skills stand in `skills_dwarfs_lookup.md`. `[T]` = only the game tables.

| Ability | Type | Use | What it does |
|---|---|---|---|
| Ancestor Rune | Augment | passive, radius 35 m | self, allies: Expert Charge Defence, fatigue rate -0.1 |
| Ancestral Rune of Grimnir | Vortex | lasts 15 s, recharge 120 s, first use after 45 s, 1 use | damage area: 0 + 8 armour-piercing per hit, radius 8 m, 10 s, also hurts allies. game notes: Good against armour, Strong vs multiple units, Large strike area |
| Ancestral Rune of Grungni | Augment (Area) | lasts 35 s, recharge 120 s, first use after 45 s, 3 uses, radius 35 m | allies: Melee Attack +24, Unbreakable. game notes: Unit is invulnerable to damage (does not apply to summoned units) |
| Ancestral Rune of Valaya | Augment (Area) | lasts 24 s, recharge 120 s, first use after 45 s, 1 use, radius 35 m | allies: heals 1.6% health every 1 s, fatigue rate -0.1 |
| Awe-Inspiring Sight | Augment (Area) | passive | allies: Leadership +4, fatigue rate -0.02 |
| Axe of Dargo | Augment | lasts 29 s, recharge 120 s | self: Bonus vs. Large +32, Armour-Piercing Weapon Damage x1.5 |
| Axes of Kadrin | Augment | lasts 21 s, recharge 120 s | self: Bonus vs. Infantry +16, Armour-Piercing Weapon Damage x1.75, Base Weapon Damage x1.75 |
| Banner of Eternal Flame | Augment | passive, radius 35 m | self, allies: Base Weapon Damage x1.08, flaming attacks |
| Banner of Lost Holds | Augment (Area) | passive, radius 35 m | self, allies: Melee Attack +5, Base Weapon Damage x1.08 |
| Blast | Magic Missile | recharge 60 s, 1 use, reach 100 m | projectile: 150 + 350 armour-piercing. game notes: Good against armour, Causes moderate magical & fire damage, Requires line of sight to the target, Effective at close range, Good penetration |
| Call the Miners | Summon Unit | lasts 1 s, recharge 45 s, first use after 45 s, 2 uses | only on: Not climbing or manning equipment or on a platform. game notes: Summons a unit of Miners (Blasting Charges) |
| Channelling Staff | Augment (Area) | lasts 29 s, recharge 60 s, max 1 ally unit | self: ability recharge -15 s |
| Charmed Shield | Ward Save | lasts 17 s, recharge 60 s | self: Missile Block Chance +25, Damage Resistance +20% |
| Crown of Command | Augment | lasts 30 s, recharge 90 s, reach 100 m, max 1 ally unit | self, allies: Unbreakable |
| Crumbling | Direct Damage | passive | only while: Leadership is broken. self: 28 damage every 1 s to up to 1 models. game notes: Causes damage to self |
| Dark Protection | Augment | lasts 30 s, recharge 90 s | self: Melee Defence +24, Damage Resistance +20% |
| Dig in! | Augment | passive, recharge 25 s | only while: Not climbing or manning equipment or on a platform and Not moving. self: Range x1.4, Missile Resistance +15%, Expert Charge Defence |
| Disengage! | Direct Damage | passive, lasts 155 s | self: 16000 damage every 1 s |
| Disengage! (in effects: "Spirit of Grungni") | Direct Damage | passive, lasts 245 s | self: 16000 damage every 1 s |
| Disintegrating | Direct Damage | passive | only while: Leadership is shattered. self: 133 damage every 0.2 s to up to 5 models. game notes: Causes severe damage to self |
| Dragon Slayer's Axe | Augment | passive | only while: Hit Points less than 50% base. self: Melee Attack +5, Armour-Piercing Weapon Damage x1.1, Base Weapon Damage x1.1 |
| Dragon Slayer's Fang | Augment | passive | only while: Hit Points less than 50% base. self: Melee Defence +10, Damage Resistance +10% |
| Dwarf Rum | Hex (Area) | passive, radius 35 m | enemies: Melee Attack -5 |
| Earthing Rod | Augment | lasts 36 s, recharge 60 s, 1 use | self: Miscast Chance x0 |
| Emergency Repairs | Regeneration | passive, lasts 2 s, 1 use | only while: Hit Points less than 50% base. self: heals 10% health every 1 s. game notes: Replenishes hit points of combatants |
| Endless Whirlwind of Death | Vortex | lasts 6 s, recharge 60 s, first use after 60 s | damage area: 0 + 4 armour-piercing per hit, radius 4 m, 4 s |
| Endless Whirlwind of Death Upgraded | Vortex | lasts 6 s, recharge 60 s, first use after 60 s | damage area: 0 + 6 armour-piercing per hit, radius 4 m, 4 s |
| Entrenchment | Augment | lasts 44 s, recharge 90 s, reach 150 m, max 1 ally unit | only on: Grounded and Not climbing and Not manning equipment. self, allies: Armour-Piercing Missile Damage x1.4, Physical Resistance +20% |
| Featherfoe Torc | Hex (Area) | passive, radius 55 m | only on: Flying unit. enemies: Armour -15, Melee Defence -10 |
| Fiery Ring of Thori | Breath | lasts 7 s, recharge 90 s, 3 uses, reach 100 m | only on: Grounded and Not on or below a platform. damage area: 36 + 0 armour-piercing per hit, radius 6 m, 3 s, also hurts allies. game notes: Causes major magical & fire damage, Strong vs multiple units, Long, thin, expanding, tear-shaped attack |

| Ability | Type | Use | What it does |
|---|---|---|---|
| Fire Bombs | Bombardment | lasts 1 s, recharge 3 s, 3 uses, reach 10 m | game notes: Leaves a pool of fire on strike zone, Strong vs multiple combatants, Weak vs a single combatant, Powerful explosion |
| Fireball | Magic Missile | recharge 60 s, 4 uses, reach 300 m | projectile: 350 + 150 armour-piercing. explosion: 144 + 0 armour-piercing, radius 5 m. game notes: Causes moderate magical & fire damage, Requires line of sight to the target, Strong vs multiple combatants, Effective at long range, Powerful explosion |
| Forbidden Rod | Augment of the Winds | lasts 23 s, recharge 90 s, 3 uses | self: 33 damage every 1 s to up to 1 models, Winds of Magic recharge +1.6. game notes: Causes damage to self |
| Gatekeeper's Belt | Ward Save | passive, max 1 ally unit | only while: Hit Points less than 25%. self: Damage Resistance +40% |
| Gatekeeper's Helm | Ward Save (Area) | passive, radius 35 m | self, allies: Spell Resistance +20%, Missile Resistance +10% |
| Gleaming Pennant | Augment | passive | self: Leadership +4 |
| Grombrindal Has No Fear | Augment (Area) | lasts 24 s, recharge 120 s, 1 use, radius 55 m | self, allies: Melee Defence +24, Unbreakable |
| Gyrobomber Bomb | Bombardment | lasts 0.1 s, recharge 0.1 s, 11 uses, reach 10 m | game notes: Strong vs multiple combatants, Weak vs a single combatant, Small strike area, Powerful explosion |
| Gyrocopter Bomb | Bombardment | lasts 0.1 s, recharge 0.1 s, 2 uses, reach 10 m | game notes: Strong vs multiple combatants, Weak vs a single combatant, Small strike area, Powerful explosion |
| Gyrocopter Bomb (Trollhammer) | Bombardment | lasts 0.1 s, recharge 0.1 s, 2 uses, reach 10 m | game notes: Good against large combatants, Strong vs multiple combatants, Small strike area, Powerful explosion |
| Hammer of Angrund | Augment | passive | only while: Leadership is higher than 50% of base. self: Charge Bonus x1.15, Melee Attack +8, Armour-Piercing Weapon Damage x1.18, Base Weapon Damage x1.18 |
| Helm of Discord | Hex (Area) | lasts 25 s, recharge 90 s, radius 35 m | enemies: Melee Attack -24, Melee Defence -24 |
| Heroic Fortitude | Regeneration | passive, 1 use, miscast 50% | only while: Hit Points less than 10%. self: heals 12% health every 1 s, for 2 s. game notes: Chance of unit gaining hit points |
| Horn of the Ancestors | Summon Unit | lasts 1 s, recharge 120 s, 1 use, reach 50 m | only on: Not climbing or manning equipment or on a platform. game notes: Summons an Ancestral spirit, Summoned units degrade over time |
| Ironbeard's Bracers | Ward Save | passive, max 1 ally unit | only while: Losing melee combat. self: Speed x1.1, Physical Resistance +20% |
| Ironbeard's Ring | Ward Save Hex (Area) | passive, reach 100 m, radius 35 m | enemies: Weakness to Fire Damage -20 |
| Ironwarden's Hammer | Augment | passive | only while: Leadership is higher than 50% of base. self: Perfect Vigour |
| Ironwarden's Shield | Ward Save | passive, max 1 ally unit | only while: Hit Points less than 50% base. self: Damage Resistance +10% |
| Klad Brakak | Bombardment | lasts 4 s, recharge 30 s, reach 30 m | game notes: Good against armour, Causes major magical damage, Good against artillery pieces, Strong vs multiple combatants, Small strike area |
| Launch Gyrocopters (in effects: "Gyrocopter Launch") | Summon Unit | lasts 10 s, recharge 120 s, first use after 45 s, 1 use | only on: Not climbing or manning equipment or on a platform. game notes: Summons a unit of Gyrocopters, Summoned units degrade over time |
| Liquid Fortification | Regeneration | passive | only while: Leadership is higher than wavering. self: heals 0.1% health every 1 s. game notes: Replenishes hit points of combatants |
| Makaisson's Persuader | Regeneration | lasts 17 s, recharge 120 s, 3 uses, reach 100 m | only on: Unit is Artillery or a War Machine. allies: heals 1% health every 1 s, ammunition +30% |
| Marked by Ulthar | Hex | lasts 28 s, recharge 120 s, reach 150 m, max 1 enemy unit | enemies: Armour -30, Missile Block Chance -25, Missile Resistance -20% |
| Master Rune of Flight | Magic Missile | recharge 120 s, reach 100 m | projectile: 150 + 350 armour-piercing. game notes: Good against armour, Causes moderate magical & fire damage, Effective at close range, Good penetration |
| Master Rune of Groth One-Eye | Augment (Area) | passive, radius 35 m | self, allies: Leadership +8 |
| Master Rune of Immolation | Explosion | recharge 30 s | game notes: Bombards the area around the caster, Ignores armour, Most effective when surrounded |
| Muster of Malevolents | Direct Damage | lasts 15 s, recharge 90 s, 3 uses, reach 75 m, max 1 enemy unit | enemies: 144 damage every 2 s to up to 1 models, fatigue rate +1. game notes: Strong vs characters, Causes damage to combatants, Strong vs a single combatant, Weak vs multiple combatants |
| Oath of Vengeance | Hex | lasts 44 s, recharge 60 s, reach 200 m, max 1 enemy unit | enemies: Melee Defence -24 |
| Old Guard's Tankard | Regeneration | passive | only while: Out of melee. self: heals 0.1% health every 1 s. game notes: Replenishes hit points of combatants |
| Opal Amulet | Ward Save | lasts 22 s, recharge 60 s | self: Damage Resistance +20% |

| Ability | Type | Use | What it does |
|---|---|---|---|
| Pigeon Plucker Pendant | Hex (Area) | passive, radius 55 m | only on: Flying unit. enemies: Speed x0.9, Melee Attack -5 |
| Potion of Farsight | Augment | lasts 36 s, recharge 60 s, 1 use | self: Range x1.3, Forest Spotting x2, stat_spotting_scrub x2, on hit Sundered Armour (Armour -30, 30 s) |
| Potion of Foolhardiness | Augment | lasts 31 s, recharge 60 s, 1 use | self: Charge Bonus x1.4, Unbreakable |
| Potion of Healing | Regeneration | lasts 33 s, recharge 60 s, 1 use | self: heals 0.8% health every 1 s. game notes: Replenishes hit points of combatants |
| Potion of Speed | Augment | lasts 36 s, recharge 60 s, 1 use | self: Charge Speed x1.25, Acceleration x1.18, Speed x1.25, fatigue rate -0.01 |
| Potion of Strength | Augment | lasts 33 s, recharge 60 s, 1 use | self: Armour-Piercing Weapon Damage x1.5, Base Weapon Damage x1.5 |
| Potion of Toughness | Augment | lasts 21 s, recharge 60 s, 1 use | self: Armour +30, Melee Defence +24, heals 0.8% health every 1 s. game notes: Replenishes hit points of combatants |
| Power Familiar | Augment | lasts 22 s, recharge 90 s, 1 use | self: Spell Mastery x1.2 |
| Power Stone | Augment of the Winds | lasts 31 s, recharge 60 s, 1 use | self: Winds of Magic recharge +0.8 |
| Power of the Dragonback | Augment | passive | only while: In melee. self: Flame Resistance +20%, on hit Flammable! (Speed x0.7, Weakness to Fire Damage -20, 10 s) |
| Predatory Fighter | Hex | passive, lasts 15 s, recharge 30 s, reach 20 m | only while: Recently fought enemies are routing. self: Charge Speed x1.25, Speed x1.25, Melee Attack +5 |
| Primal Instincts | Augment | passive | only while: Hit Points less than 50%. self: Charge Bonus x1.15, Melee Attack +5, Physical Resistance +5% |
| Prospector's Spyglass | Augment (Area) | passive, radius 35 m | self, allies: Accuracy +15 |
| Red Ruin | Augment | lasts 35 s, recharge 90 s | self: Armour-Piercing Weapon Damage x1.75, Base Weapon Damage x1.75, Melee Defence -24 |
| Regeneration | Regeneration | passive | self: Weakness to Fire Damage -20, heals 0.1% health every 1 s. game notes: Replenishes hit points of combatants |
| Revenge Incarnate | Augment | lasts 33 s, recharge 120 s | self: Melee Attack +40, Base Weapon Damage x1.6 |
| Ring of Grimnir | Augment (Area) | passive, radius 35 m | only while: Leadership is higher than 50% of base. self, allies: Melee Attack +5, Leadership +12 |
| Rune Axe of Grombrindal | Augment | lasts 32 s, recharge 120 s | self: Armour-Piercing Weapon Damage x1.5, on hit Discouraged! (Leadership -16, 10 s) |
| Rune Helm of Zhufbar | Augment (Area) | passive, radius 35 m | self, allies: Leadership +12 |
| Rune of Courage | Augment | passive, radius 35 m | self, allies: Immune to Psychology |
| Rune of Dismay | Hex (Area) | passive, radius 35 m | enemies: Charge Speed x0.9, Speed x0.9, Charge Bonus x0.9 |
| Rune of Stoicism | Augment | passive, radius 35 m | self, allies: Unbreakable |
| Rune of Thungni | Augment | lasts 40 s, recharge 120 s, reach 100 m, max 1 ally unit | self, allies: Armour-Piercing Weapon Damage x1.25, Base Weapon Damage x1.25, on hit Sundered Armour (Armour -30, 10 s) |
| Scarecrow Banner | Hex (Area) | passive, radius 55 m | only on: Flying unit. enemies: Leadership -8 |
| Sceptre of Stability | Ward Save | lasts 22 s, recharge 60 s, reach 100 m, max 1 ally unit | self, allies: Spell Resistance +40% |
| Sceptre of Stone | Bombardment | lasts 9 s, recharge 90 s, 2 uses, reach 200 m | game notes: Causes major magical damage, Medium strike area, Strong vs a single unit, Weak vs a single combatant |
| Scroll of Leeching | Hex of the Winds | lasts 44 s, recharge 60 s, 1 use, reach 100 m, max 1 enemy unit | enemies: Winds of Magic recharge -0.4 |
| Scroll of Power | Augment | lasts 57 s, 1 use | self, allies: ability recharge -60 s |
| Scroll of Shielding | Ward Save | lasts 57 s, recharge 60 s, 1 use, reach 100 m, max 1 ally unit | self, allies: Damage Resistance +20% |
| Seed of Rebirth | Regeneration | passive | only while: In melee and Leadership is higher than broken. self: heals 0.1% health every 1 s. game notes: Replenishes hit points of combatants |

| Ability | Type | Use | What it does |
|---|---|---|---|
| Shieldwall | Formation | passive | self: Mass x2, Missile Block Chance +20, Missile Resistance +10%, Cannot Run |
| Shieldwall of Gromril | Formation | passive | self: Mass x2, Missile Block Chance +20, Missile Resistance +10%, Ballistic Plating, Cannot Run |
| Silver Horn of Vengeance | Augment (Area) | lasts 22 s, recharge 60 s, radius 35 m | self, allies: Charge Bonus +12 |
| Skyhammer Bomb | Bombardment | lasts 1 s, recharge 0.1 s, 5 uses, reach 10 m | game notes: Strong vs multiple combatants, Weak vs a single combatant, Large strike area, Powerful explosion |
| Skyhammer Fire Bomb (in effects: "Skyhammer Fire Bombs") | Bombardment | lasts 1 s, recharge 0.1 s, 5 uses, reach 10 m | game notes: Leaves a pool of fire on strike zone, Strong vs multiple combatants, Large strike area, Powerful explosion |
| Spear of Grungni | Magic Missile | recharge 120 s, 1 use, reach 300 m | projectile: 250 + 1500 armour-piercing, +500 vs large. explosion: 15 + 75 armour-piercing, radius 8 m. game notes: Requires line of sight to the target, Causes armour-piercing damage, Good against large combatants |
| Spirit of Grungni | Summon Unit | lasts 1 s, recharge 120 s, first use after 120 s, 1 use | only on: Not climbing or manning equipment or on a platform. game notes: Summons the Spirit of Grungni (Thunderbarge), Summoned units degrade over time |
| Spotter | Augment (Area) | passive, radius 50 m | self: Forest Spotting x2, stat_spotting_scrub x2 |
| Starmetal Plate | Hex (Area) | passive, radius 35 m | only while: Leadership is higher than 50% of base. enemies: Melee Attack -8 |
| Sword of Anti-Heroes | Augment | lasts 40 s, recharge 90 s | self: Armour-Piercing Weapon Damage x1.5, Base Weapon Damage x1.5 |
| The Brass Cleaver | Augment (Area) | passive, radius 35 m | self, allies: Melee Attack +8 |
| The Chilling Aura | Hex | passive, radius 35 m | enemies: Speed x0.7 |
| The Eyes of Grungni | Augment (Area) | passive, radius 55 m | self, allies: Armour-Piercing Missile Damage x1.1, Base Missile Damage x1.1, Range x1.1 |
| The Great Book of Grudges | Augment (Area) | passive, radius 55 m | self, allies: Melee Attack +8 |
| The Hammer of Karak Drazh | Hex | lasts 50 s, recharge 90 s, reach 50 m, max 1 enemy unit | enemies: Melee Attack -40, Base Weapon Damage x0.7 |
| The Hammer of Smednir (in effects: "Hammer of Smednir") | Explosion | lasts 10 s, recharge 120 s, 3 uses, reach 100 m | only on: Grounded and Not climbing or manning equipment or on a platform. self: Charge Speed x0.4, Speed x0.4. damage area: 10 + 20 armour-piercing per hit, radius 15 m, 1 s, also hurts allies. game notes: Large, randomly-moving area of effect, Strong vs multiple combatants, Weak vs a single combatant |
| The Hunger | Regeneration | passive | only while: In melee and Leadership is higher than broken. self: heals 0.1% health every 1 s. game notes: Replenishes hit points of combatants |
| The Old Grumblers | Augment (Area) | passive, lasts 5 s, recharge 25 s, radius 35 m | self, allies: fatigue rate -0.01 |
| The Other Trickster's Shard | Ward Save Hex (Area) | passive, radius 55 m | enemies: Damage Resistance -20%, Flame Resistance -20%, Spell Resistance -20%, Missile Resistance -20%, Physical Resistance -20% |
| Thorek's Rune Armour | Augment (Area) | passive, radius 35 m | self, allies: Armour +15, Flame Resistance +10% |
| Thunderburner | Augment | recharge 30 s | self: Turn Speed x0.3, Speed x2.5, 30 damage every 0.2 s to up to 1 models |
| Thunderburner Upgraded | Augment | recharge 30 s | self: Turn Speed x0.3, Speed x3, 10 damage every 0.2 s to up to 1 models |
| Tormentor Sword | Hex (Area) | lasts 9 s, recharge 90 s, radius 35 m | enemies: Melee Attack -24 |
| Trickster's Shard | Hex (Area) | lasts 16 s, recharge 90 s, reach 500 m, radius 35 m | enemies: Miscast Chance x2 |
| Unbinding | Direct Damage | passive, lasts 85 s | self: 11 damage every 0.2 s to up to 1 models. self: 998 damage every 0.2 s to up to 10 models. game notes: Summoned units degrade over time |
| Unbinding | Direct Damage | passive, lasts 140 s | self: 11 damage every 0.2 s to up to 1 models. self: 998 damage every 0.2 s to up to 10 models. game notes: Summoned units degrade over time |
| Wand of Jet | Augment of the Winds | lasts 57 s, recharge 60 s | self: Winds of Magic recharge +0.8, ability recharge +15 s |
| Wards of Grimnir | Augment | passive | self: Damage Resistance +20%. game notes: Effect intensity increases with each kill made by the unit. (Maximum intensity at 300 kills) |
| Warrior Bane | Hex (Area) | passive, radius 35 m | enemies: Base Weapon Damage x0.88 |
| Warrior Familiar | Augment | lasts 57 s, recharge 90 s, 1 use | self: Melee Attack +24, Melee Defence +24 |

| Ability | Type | Use | What it does |
|---|---|---|---|
| Wayfarer | Augment | passive | self: Acceleration x3, Deceleration x3, Strider |
| Whirlwind of Death | Vortex | lasts 6 s, recharge 90 s, first use after 90 s, 1 use | damage area: 0 + 4 armour-piercing per hit, radius 4 m, 4 s |
| Whirlwind of Death Upgraded | Vortex | lasts 6 s, recharge 90 s, first use after 90 s, 1 use | damage area: 0 + 6 armour-piercing per hit, radius 4 m, 4 s |
| Wounds | Hex | passive | self: Speed x0.9, Armour-Piercing Weapon Damage x0.8, Base Weapon Damage x0.8 |
