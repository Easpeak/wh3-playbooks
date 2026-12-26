# Dwarfs: landmarks and special settlements, part 1

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Tier = tier the main settlement building needs. Cost in gold before discounts. Settlement buildings have no tier, their own level is the tier.
Unit lists such as [U4]: `skills_dwarfs_lookup.md` for [U1] to [U31], `lookup_dwarfs_groups.md` for higher numbers. A star, as in (faction*), marks a scope the game does not print.
`[T]` for the whole file. The settlement after a name comes from the name of its building slot in the tables, not from a list of regions.
Part 1 of 2: `buildings_dwarfs_landmarks_1.md`, `buildings_dwarfs_landmarks_2.md`.

### Catacombs of Quintex to Sanctum of Quintex: Ancient City of Quintex

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Catacombs of Quintex | 1 | 2000 | 3 | Income generated: 100; Income from all buildings: +2% (local province); Growth: +20 (all provinces) |
| Vaults of Quintex | 3 | 6000 | 6 | Income generated: 200; Income from all buildings: +5% (local province); Growth: +30 (all provinces); Research rate: +5 (faction*) |
| Sanctum of Quintex | 5 | 10000 | 12 | Income generated: 400; Income from all buildings: +10% (local province); Growth: +40 (all provinces); Control: +3 (local province*); Research rate: +10 (faction*) |

### Ruined Karak Drazh to Karak Drazh (Great Hold): Black Crag

Every level that has a cost: When outside Wood Elf, Ogre or Norscan homeland: Adds walls to the settlement.

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Karak Drazh | - | 0 | 1 | Corruption: -2 |
| Karak Drazh (Mining Settlement) | - | 1200 | 2 | Defensive supplies: +1000; Corruption: -2; Grants 2 construction slots in the settlement; Income generated: 100; Growth: +10 (local province*); Units: Miners; Garrison: 4 Dwarf Warriors, 3 Miners, 1 Dwarf Warriors (Great Weapons), 2 Miners (Blasting Charges) |
| Karak Drazh (Outpost) | - | 2500 | 3 | Defensive supplies: +1000; Corruption: -2; Moderately increases the health of settlement Walls, Towers and Gatehouses in battle; Grants 4 construction slots in the settlement; Income generated: 150; Improved tower projectiles: Bullets; Growth: +20 (local province*); Units: Miners; Garrison: 3 Miners, 3 Dwarf Warriors, 3 Quarrellers, 2 Dwarf Warriors (Great Weapons); Conditions: 1 growth point |
| Karak Drazh (Dwarf Keep) | - | 5000 | 4 | Defensive supplies: +1000; Corruption: -2; Moderately increases the health of settlement Walls, Towers and Gatehouses in battle; Grants 6 construction slots in the settlement; Income generated: 200; Improved tower projectiles: Cannon Balls; Growth: +30 (local province*); Units: Miners; Garrison: 4 Dwarf Warriors, 2 Longbeards, 2 Quarrellers, 2 Dwarf Warriors (Great Weapons), 1 Quarrellers (Great Weapons); Conditions: 2 growth points |
| Karak Drazh (Dwarfhold) | - | 10000 | 5 | Defensive supplies: +1000; Corruption: -2; Greatly increases the health of settlement Walls, Towers and Gatehouses in battle; Grants 8 construction slots in the settlement; Income generated: 250; Improved tower projectiles: Fused Beer Kegs; Growth: +40 & Local recruitment capacity: +1 (local province*); Units: Miners; Garrison: 5 Longbeards, 1 Quarrellers (Great Weapons), 2 Quarrellers, 1 Dwarf Warriors, 1 Dwarf Warriors (Great Weapons), 1 Thunderers; Conditions: 4 growth points |
| Karak Drazh (Great Hold) | - | 20000 | 6 | Defensive supplies: +1000; Corruption: -2; Greatly increases the health of settlement Walls, Towers and Gatehouses in battle; Grants 9 construction slots in the settlement; Income generated: 300; Improved tower projectiles: Fused Beer Kegs; Growth: +50 & Local recruitment capacity: +1 (local province*); Units: Miners; Garrison: 5 Longbeards, 1 Dwarf Warriors (Great Weapons), 1 Dwarf Warriors, 2 Quarrellers, 1 Ironbreakers, 1 Quarrellers (Great Weapons), 1 Thunderers; Conditions: 5 growth points |

### Vault of Nagash: Black Pyramid of Nagash

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Vault of Nagash | 3 | 6000 | 20 | Vampiric corruption: +20 (local region); Winds of Magic power reserve capacity: +15 & Spell resistance: 10% (all armies); Hero recruit rank: +3 (all provinces); Lord recruit rank: +3 (factionwide) |

### Shrine of Manann: Bordeleaux

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Shrine of Manann | 3 | 6000 | 4 | Corruption in adjacent provinces: -3 (local province*); Corruption: -4; Units: Foot Squires; Garrison: 2 Foot Squires |

### Ruined Bordeleaux Docks to Manann's Dry Docks: Bordeleaux

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Bordeleaux Docks | - | 0 | 0 | - |
| Bordeleaux Port | 1 | 1500 | 2 | Income generated: 200; Tradable resources produced: +5% (factionwide); Income from trade tariffs: +10% (faction*); Growth: +10 (local province*) |
| Bordeleaux Harbour | 3 | 3000 | 4 | Income generated: 400; Tradable resources produced: +10% (factionwide); Income from trade tariffs: +20% (faction*); Growth: +20 (local province*) |
| Manann's Dry Docks | 5 | 6000 | 6 | Income generated: 800; Tradable resources produced: +20% (factionwide); Income from trade tariffs: +30% (faction*); Growth: +30 (local province*) |

### Morceaux Valley Orchards to Bordeleaux Wine Market: Bordeleaux

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Morceaux Valley Orchards | 1 | 2000 | 2 | Growth: +20 & Control: +3 (local province*); Wine resource production: 42 barrels |
| Morceaux Valley Vineyards | 2 | 4000 | 3 | Growth: +30 & Control: +4 (local province*); Wine resource production: 64 barrels |
| Morceaux Valley Vintners | 3 | 6000 | 4 | Growth: +40 & Control: +5 (local province*); Wine resource production: 96 barrels |
| Bordeleaux Wine Market | 4 | 8000 | 5 | Growth: +50 & Control: +8 (local province*); Wine resource production: 144 barrels |

### The Chamber of Visions: Chamber of Visions

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| The Chamber of Visions | 3 | 6000 | 6 | Hero action success chance: +3% (all characters); Magic item drop chance from battle: +5% & Lord recruit rank: +1 (factionwide); Ambush defence chance: +5% (all armies) |

### Lairs of Clar Karond: Clar Karond

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Lairs of Clar Karond | 3 | 6000 | 3 | Hero recruit rank: +2 & Lord recruit rank: +2 (factionwide); Exotic Animals resource production: 100 cages |

### Ruined Copher Harbour to Copher Harbour: Copher

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Copher Harbour | - | 0 | 1 | - |
| Copher Docks | 1 | 2000 | 2 | Income generated: 200; Casualty replenishment rate: +5% (armies in province); Growth: +10 (local province*); Units: Animated Hulks, Black Ark Corsairs (Handbows), Bloated Corpse |
| Copher Harbour | 3 | 6000 | 3 | Income generated: 400; Casualty replenishment rate: +10% (armies in province); Growth: +20 (local province*); Units: Animated Hulks, Black Ark Corsairs (Handbows), Bloated Corpse |

### Graves of the Dragons: Darkhold

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Graves of the Dragons | 1 | 2000 | 4 | Oathgold: 10 per turn; Golden Idols resource production: 6 chests; Income generated: 500; Gemstones resource production: 6 sacks; Diplomatic relations: -10 with High Elves (faction*) |

### Repurposed Holds: Drackla Spire

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Repurposed Holds | 3 | 5000 | 3 | Oathgold: 40 per turn; Income generated: 400; Control: +2 (factionwide); Recruit rank: +2 for Gyrocopters and Gyrobombers units [U36] (factionwide); Recruit rank: +2 for Irondrakes units [U37] (factionwide); Research rate: +15 (faction*) |

### Ruined Fortress Gate to Occupied Gate (Impregnable Fortress): Eagle Gate, Griffon Gate, Phoenix Gate, Unicorn Gate

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Fortress Gate | - | 0 | 1 | - |
| Occupied Gate (Small Fortress) | - | 1000 | 2 | Defensive supplies: +1000; Corruption: -2; Adds walls to the settlement; Growth: +40 (local province*); Garrison: 4 Dwarf Warriors, 3 Miners, 1 Dwarf Warriors (Great Weapons), 2 Miners (Blasting Charges) |
| Occupied Gate (Fortress) | - | 2000 | 3 | Defensive supplies: +1200; Corruption: -2; Adds walls to the settlement; Growth: +50 (local province*); Garrison: 3 Miners, 3 Dwarf Warriors, 3 Quarrellers, 2 Dwarf Warriors (Great Weapons); Conditions: 1 growth point |
| Occupied Gate (Grand Fortress) | - | 4000 | 4 | Defensive supplies: +1800; Corruption: -2; Adds walls to the settlement; Growth: +60 (local province*); Garrison: 4 Dwarf Warriors, 2 Longbeards, 2 Quarrellers, 2 Dwarf Warriors (Great Weapons), 1 Quarrellers (Great Weapons); Conditions: 2 growth points |
| Occupied Gate (Imposing Fortress) | - | 8000 | 5 | Defensive supplies: +2200; Corruption: -2; Adds walls to the settlement; Growth: +70 (local province*); Garrison: 5 Longbeards, 1 Quarrellers (Great Weapons), 2 Quarrellers, 1 Dwarf Warriors, 1 Dwarf Warriors (Great Weapons), 1 Thunderers; Conditions: 4 growth points |
| Occupied Gate (Impregnable Fortress) | - | 16000 | 6 | Defensive supplies: +2500; Corruption: -2; Adds walls to the settlement; Growth: +80 (local province*); Garrison: 5 Longbeards, 1 Dwarf Warriors (Great Weapons), 1 Dwarf Warriors, 2 Quarrellers, 1 Ironbreakers, 1 Quarrellers (Great Weapons), 1 Thunderers; Conditions: 5 growth points |

### Ruined Erengrad Harbour to Erengrad Port: Erengrad

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Erengrad Harbour | - | 0 | 0 | - |
| Erengrad Docks | 1 | 2000 | 2 | Income generated: 200; Tradable resources produced: +5% (factionwide); Income from trade tariffs: +10% (faction*); Growth: +10 (local province*); Units: Animated Hulks, Bloated Corpse |
| Erengrad Harbour | 3 | 6000 | 4 | Income generated: 400; Tradable resources produced: +10% (factionwide); Income from trade tariffs: +20% (faction*); Growth: +20 (local province*); Units: Animated Hulks, Bloated Corpse |
| Erengrad Port | 5 | 10000 | 6 | Income generated: 800; Tradable resources produced: +20% (factionwide); Income from trade tariffs: +30% (faction*); Growth: +30 (local province*); Units: Animated Hulks, Bloated Corpse |

### Ruined Dawn's Harbour to Dawn's Harbour: Fortress of Dawn

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Dawn's Harbour | - | 0 | 1 | - |
| Dawn's Harbour | 1 | 2000 | 2 | Income generated: 200; Growth: +20 (local province*) |
| Dawn's Harbour | 3 | 6000 | 4 | Income generated: 300; Growth: +30 (local province*) |
| Dawn's Harbour | 5 | 10000 | 8 | Immune to Storm and Reef attrition (factionwide); Income generated: 500; Growth: +40 (local province*) |

### Ruined Great Dragon Fleet Docks to Great Dragon Fleet Port: Fu-Chow

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Great Dragon Fleet Docks | - | 0 | 0 | - |
| Great Dragon Fleet Docks | 1 | 2000 | 2 | Income generated: 200; Tradable resources produced: +5% (factionwide); Income from trade tariffs: +10% (faction*); Growth: +20 (local province*); Units: Animated Hulks, Bloated Corpse |
| Great Dragon Fleet Harbour | 3 | 6000 | 4 | Income generated: 400; Tradable resources produced: +10% (factionwide); Income from trade tariffs: +20% (faction*); Growth: +40 (local province*); Units: Animated Hulks, Bloated Corpse |
| Great Dragon Fleet Port | 5 | 10000 | 6 | Income generated: 800; Tradable resources produced: +20% (factionwide); Income from trade tariffs: +30% (faction*); Growth: +40 (local province*); Units: Animated Hulks, Bloated Corpse |

### Oathgold Mine: Galbaraz

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Oathgold Mine | 3 | 6000 | 5 | Oathgold: 20 per turn; Income generated: 800; Upkeep: -5% for Miners and Hammerers units [U38] (all armies); Hero capacity: +1 for Runesmiths (faction*); Unlocks Hero recruitment: Runesmith & Control: +5 (local province*); Hero recruit rank: +1 for Runesmiths (factionwide); Recruit rank: +4 for Miners units [U1] (local province*); Garrison: 2 Miners (Blasting Charges), 1 Ironbreakers |

### Ransacked Tower of Prophecy to Ransacked Convent of Sorcery: Ghrond

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ransacked Tower of Prophecy | 4 | 8000 | 4 | Winds of Magic power reserve capacity: +3 (all armies); Income from all buildings: +3% (factionwide); Research rate: +6 (faction*) |
| Ransacked Convent of Sorcery | 5 | 10000 | 6 | Winds of Magic power reserve capacity: +6 (all armies); Income from all buildings: +6% (factionwide); Research rate: +12 (faction*) |

### Face of Hag Graef to The Dark Crag: Hag Graef

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Face of Hag Graef | 1 | 2000 | 3 | Income generated: 100; Iron resource production: 28 ingots; Marble resource production: 28 slabs |
| Eye of Hag Graef | 2 | 4000 | 4 | Income generated: 200; Iron resource production: 42 ingots; Marble resource production: 42 slabs |
| Mines of Hag Graef | 3 | 6000 | 5 | Income generated: 400; Iron resource production: 64 ingots; Marble resource production: 64 slabs |
| The Dark Crag | 4 | 8000 | 6 | Income generated: 600; Iron resource production: 96 ingots; Marble resource production: 96 slabs |

### Stellar Pyramids of the Southern Skies: Hexoatl

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Stellar Pyramids of the Southern Skies | 5 | 10000 | 6 | Winds of Magic power reserve capacity: +10 (all armies); Research rate: +10 (faction*); Lord recruit rank: +1 (factionwide) |

### Deep Magma Caverns: Iron Rock

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Deep Magma Caverns | 3 | 6000 | 3 | Income generated: 400; Carved Obsidian resource production: 100 chests; Garrison: 2 Miners (Blasting Charges) |

### The Emerald Pools: Itza

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| The Emerald Pools | 4 | 8000 | 5 | Casualty replenishment rate: +5% (all armies); Growth: +10 (all provinces); Medicinal Plants resource production: 100 bundles |

### City of Bronze: Ka-Sabar

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| City of Bronze | 2 | 4000 | 4 | Local Recruitment duration: -1 turn for all units (minimum 1) (local province*); Income generated: 300; Recruitment cost: -10% (armies in region); Units: Tiranoc Chariots; Garrison: 2 Swordmasters of Hoeth, 1 Eagle Claw Bolt Throwers, 2 Archers (Light Armour) |

### Bugman's Brewery: Karag Dromar

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Bugman's Brewery | 3 | 6000 | 5 | Construction cost: -25% for Ranger Barracks and Hostelry buildings & Construction time: -1 for Ranger Barracks and Hostelry buildings (factionwide); Recruit rank: +4 & Recruitment cost: -30% for Ranger units [U29] (local province*); Upkeep: -5% for Ranger units [U29] (all armies); Control: +10 (local province*); Dwarf beer resource production: 100 kegs; Units: Bugman's Rangers, Rangers, Rangers (Great Weapons); Garrison: 2 Bugman's Rangers |

### Karak Azorn Great Hall: Karak Azorn

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Karak Azorn Great Hall | 3 | 6000 | 6 | Income from all buildings: +10% (local province); Control: +10 (local province*); Dwarf beer resource production: 45 kegs |

### Ironbrow's Weapons Shops: Karak Azul

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ironbrow's Weapons Shops | 4 | 8000 | 4 | Oathgold: 20 per turn; Weapon strength: +5% when fighting against Dwarfs (armies in region); Upkeep: -10% for Runesmith Heroes (all armies); Hero capacity: +1 for Runesmiths (faction*); Unlocks Hero recruitment: Runesmith & Hero recruitment cost: -10% for Runesmiths (local province*); Hero recruit rank: +3 for Runesmiths (factionwide); Armour: +10 for Dwarf shield units [U39] (armies in region) |

### Grand Underway Junction: Karak Eight Peaks

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Grand Underway Junction | 3 | 6000 | 4 | Campaign movement range: +20% for own armies starting their turn in this region (own armies in the region*); Income from all buildings: +10% (local province); Income from trade tariffs: +10% (faction*); Casualty replenishment rate: +15% (armies in province); Growth: +5 (all provinces); Recruit rank: +3 for Ironbreakers units [U40] (local province*); Upkeep: -5% for Ironbreakers units [U40] (all armies); Garrison: 2 Ironbreakers |

### Reinforced Citadel to Ancestor Tombs: Karak Eight Peaks

Every level: Melee defence: +15 when under siege (armies in region); Control: +10 (local province*).

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Reinforced Citadel | 3 | 6000 | 1 | Garrison: 1 Hammerers; Conditions: only Clan Angrund |
| Recovered Underhalls | 4 | 8000 | 1 | Corruption: -4; Recruit rank: +2 for Infantry units [U25] (local province*); Garrison: 1 Hammerers; Conditions: only Clan Angrund |
| Ancestor Tombs | 5 | 10000 | 10 | Corruption: -4; Control: +2 in adjacent provinces; Ancestor weapons: Enables magical attacks for all units (factionwide); Recruit rank: +4 for Infantry units [U25] (local province*); Garrison: 1 Hammerers; Conditions: only Clan Angrund |

### Ruined Karak Eight Peaks to Karak Eight Peaks (Great Hold): Karak Eight Peaks

Every level that has a cost: Only Clan Angrund: Has Achieved Short Victory: Construction time: -1 for all buildings (minimum of 1 turn) (local region); Control: +1 (factionwide); When outside Wood Elf, Ogre or Norscan homeland: Adds walls to the settlement.

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Karak Eight Peaks | - | 0 | 1 | Corruption: -2 |
| Karak Eight Peaks (Mining Settlement) | - | 800 | 2 | Defensive supplies: +1000; Corruption: -2; Grants 2 construction slots in the settlement; Income generated: 80; Growth: +10 (local province*); Units: Miners; Garrison: 5 Dwarf Warriors, 3 Miners, 1 Dwarf Warriors (Great Weapons), 2 Miners (Blasting Charges), 1 Longbeards, 1 Grudge Throwers, 1 Ironbreakers |
| Karak Eight Peaks (Outpost) | - | 1600 | 3 | Defensive supplies: +1000; Corruption: -2; Moderately increases the health of settlement Walls, Towers and Gatehouses in battle; Grants 4 construction slots in the settlement; Income generated: 120; Improved tower projectiles: Bullets; Growth: +20 (local province*); Units: Miners; Garrison: 1 Longbeards, 1 Grudge Throwers, 4 Dwarf Warriors, 1 Ironbreakers, 3 Miners, 3 Quarrellers, 2 Dwarf Warriors (Great Weapons); Conditions: 1 growth point |
| Karak Eight Peaks (Dwarf Keep) | - | 3200 | 4 | Defensive supplies: +1000; Corruption: -2; Moderately increases the health of settlement Walls, Towers and Gatehouses in battle; Grants 6 construction slots in the settlement; Income generated: 160; Improved tower projectiles: Cannon Balls; Growth: +30 (local province*); Units: Miners; Garrison: 3 Longbeards, 1 Grudge Throwers, 5 Dwarf Warriors, 1 Ironbreakers, 2 Quarrellers, 2 Dwarf Warriors (Great Weapons), 1 Quarrellers (Great Weapons); Conditions: 2 growth points |
| Karak Eight Peaks (Dwarfhold) | - | 4800 | 5 | Defensive supplies: +1000; Corruption: -2; Greatly increases the health of settlement Walls, Towers and Gatehouses in battle; Grants 8 construction slots in the settlement; Income generated: 200; Improved tower projectiles: Fused Beer Kegs; Growth: +40 (local province*); Units: Miners; Garrison: 6 Longbeards, 1 Quarrellers (Great Weapons), 2 Quarrellers, 2 Dwarf Warriors, 1 Dwarf Warriors (Great Weapons), 1 Thunderers, 1 Grudge Throwers, 1 Ironbreakers; Conditions: 4 growth points |
| Karak Eight Peaks (Great Hold) | - | 7200 | 6 | Defensive supplies: +1000; Corruption: -2; Greatly increases the health of settlement Walls, Towers and Gatehouses in battle; Grants 9 construction slots in the settlement; Income generated: 240; Improved tower projectiles: Fused Beer Kegs; Growth: +50 (local province*); Units: Miners; Garrison: 6 Longbeards, 1 Dwarf Warriors (Great Weapons), 2 Dwarf Warriors, 2 Quarrellers, 2 Ironbreakers, 1 Quarrellers (Great Weapons), 1 Thunderers, 1 Grudge Throwers; Conditions: 5 growth points |

### Copper Mountain: Karak Izor

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Copper Mountain | 2 | 4000 | 2 | Income generated: 500; Global recruitment capacity: +1 (faction*); Growth: +30 & Local recruitment capacity: +1 (local province*); Recruit rank: +4 for Miners units [U1] (local province*); Garrison: 2 Ironbreakers |
