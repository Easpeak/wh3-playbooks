# Dwarfs: buildings, settlements, garrisons, ports and resources

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Tier = tier the main settlement building needs. Cost in gold before discounts. Settlement buildings have no tier, their own level is the tier.
Unit lists such as [U4]: `skills_dwarfs_lookup.md` for [U1] to [U31], `lookup_dwarfs_groups.md` for higher numbers. A star, as in (faction*), marks a scope the game does not print.
`[T]` for the whole file: only the game tables, there is no second source for buildings.
Effects that can never happen for a Dwarf faction in Immortal Empires are left out. Special settlements, as the game lists them: Altdorf, Castle Drakenhof, Couronne, Erengrad, Hell Pit, Hexoatl, Itza, Karak Eight Peaks, Karaz-a-Karak, Khemri, Kislev, Lothern, Massif Orcal, Miragliano, Naggarond, Praag, Sartosa, Skavenblight, The Awakening, The Galleon's Graveyard.

### Outpost Garrison

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Outpost Garrison | 2 | 2000 | 2 | Garrison: 2 Dwarf Warriors, 1 Quarrellers, 1 Grudge Throwers |

### Watch Room to Guard Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Watch Room | 2 | 2000 | 4 | Defensive supplies: +50 per turn when under siege; Adds defences to the settlement (battles fought here will be unwalled settlement battles); Enemy Hero action success chance: -10%; Garrison: 2 Dwarf Warriors, 1 Quarrellers, 1 Grudge Throwers |
| Guard Hall | 3 | 4000 | 5 | Defensive supplies: +100 per turn when under siege; Adds defences to the settlement (battles fought here will be unwalled settlement battles); Enemy Hero action success chance: -15%; Garrison: 1 Longbeards, 3 Quarrellers, 2 Dwarf Warriors, 1 Grudge Throwers |

### Ruined Dwarfhold to Great Hold

Every level that has a cost: When outside Wood Elf, Ogre or Norscan homeland: Adds walls to the settlement.

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Dwarfhold | - | 0 | 1 | Corruption: -2 |
| Dwarf Mining Colony | - | 1200 | 3 | Defensive supplies: +1000; Corruption: -2; Grants 1 construction slot in the settlement; Income generated: 80; Growth: +10 (local province*); Units: Miners; Garrison: 4 Dwarf Warriors, 3 Miners, 1 Dwarf Warriors (Great Weapons), 2 Miners (Blasting Charges) |
| Dwarf Outpost | - | 2500 | 4 | Defensive supplies: +1000; Corruption: -2; Grants 2 construction slots in the settlement; Income generated: 120; Growth: +20 (local province*); Units: Miners; Garrison: 3 Miners, 3 Dwarf Warriors, 3 Quarrellers, 2 Dwarf Warriors (Great Weapons); Conditions: 1 growth point |
| Dwarf Keep | - | 5000 | 5 | Defensive supplies: +1000; Corruption: -2; Grants 3 construction slots in the settlement; Income generated: 160; Growth: +30 (local province*); Units: Miners; Garrison: 4 Dwarf Warriors, 2 Longbeards, 2 Quarrellers, 2 Dwarf Warriors (Great Weapons), 1 Quarrellers (Great Weapons); Conditions: 2 growth points |
| Dwarfhold | - | 10000 | 6 | Defensive supplies: +1000; Corruption: -2; Grants 5 construction slots in the settlement; Income generated: 200; Growth: +40 (local province*); Units: Miners; Garrison: 5 Longbeards, 1 Quarrellers (Great Weapons), 2 Quarrellers, 1 Dwarf Warriors, 1 Dwarf Warriors (Great Weapons), 1 Thunderers; Conditions: 4 growth points |
| Great Hold | - | 20000 | 7 | Defensive supplies: +1000; Corruption: -2; Grants 7 construction slots in the settlement; Income generated: 240; Growth: +50 (local province*); Units: Miners; Garrison: 5 Longbeards, 1 Dwarf Warriors (Great Weapons), 1 Dwarf Warriors, 2 Quarrellers, 1 Ironbreakers, 1 Quarrellers (Great Weapons), 1 Thunderers; Conditions: 5 growth points |

### Ruined Dwarfhold to Dwarf Keep

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Dwarfhold | - | 0 | 1 | Corruption: -1 |
| Dwarf Mining Colony | - | 1200 | 3 | Defensive supplies: +1000; Corruption: -1; Grants 1 construction slot in the settlement; Income generated: 80; Growth: +10 (local province*); Units: Miners; Garrison: 2 Dwarf Warriors, 3 Miners, 1 Miners (Blasting Charges) |
| Dwarf Outpost | - | 2500 | 4 | Defensive supplies: +1000; Corruption: -1; Grants 2 construction slots in the settlement; Income generated: 120; Growth: +20 (local province*); Units: Miners; Garrison: 2 Miners, 1 Miners (Blasting Charges), 2 Dwarf Warriors, 2 Quarrellers; Conditions: 1 growth point |
| Dwarf Keep | - | 5000 | 5 | Defensive supplies: +1000; Corruption: -1; Grants 3 construction slots in the settlement; Income generated: 160; Growth: +30 (local province*); Units: Miners; Garrison: 4 Dwarf Warriors, 1 Miners (Blasting Charges), 1 Longbeards, 2 Quarrellers, 1 Miners; Conditions: 2 growth points |

### Gate to Runic Gate

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Gate | 2 | 2000 | 4 | Not in special settlements: Moderately increases the health of settlement Walls, Towers and Gatehouses in battle; Improved tower projectiles: Bullets; Enemy Hero action success chance: -10%; Attrition: -5% when under siege & Leadership: +2 when under siege (armies in region); Garrison: 1 Dwarf Warriors, 2 Quarrellers, 1 Grudge Throwers, 1 Dwarf Warriors (Great Weapons) |
| Reinforced Gate | 3 | 4000 | 5 | Not in special settlements: Moderately increases the health of settlement Walls, Towers and Gatehouses in battle; Improved tower projectiles: Cannon Balls; Enemy Hero action success chance: -15%; Attrition: -10% when under siege & Leadership: +4 when under siege (armies in region); Garrison: 2 Quarrellers, 2 Longbeards, 1 Quarrellers (Great Weapons), 1 Grudge Throwers |
| Runic Gate | 4 | 6000 | 6 | Not in special settlements: Greatly increases the health of settlement Walls, Towers and Gatehouses in battle; Improved tower projectiles: Fused Beer Kegs; Enemy Hero action success chance: -20%; Attrition: -15% when under siege & Leadership: +6 when under siege (armies in region); Garrison: 1 Ironbreakers, 1 Longbeards, 1 Grudge Throwers, 3 Quarrellers (Great Weapons) |

### Ruined Docks to Dwarf Shipyard

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Docks | - | 0 | 1 | - |
| Dwarf Wharf | 1 | 2000 | 2 | Income generated: 100; Growth: +10 (local province*) |
| Dwarf Docks | 3 | 4000 | 4 | Income generated: 300; Growth: +20 (local province*) |
| Dwarf Shipyard | 5 | 8000 | 6 | Income generated: 500; Growth: +30 (local province*) |

### Clay Pit to Glaziers' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Clay Pit | 1 | 1000 | 1 | Income generated: 100; Pottery resource production: 16 kilnful |
| Pottery Maker | 2 | 2000 | 2 | Income generated: 150; Pottery resource production: 24 kilnful |
| Kilns | 3 | 3000 | 3 | Income generated: 200; Pottery resource production: 36 kilnful |
| Glaziers' Guild Hall | 4 | 4000 | 4 | Income generated: 300; Pottery resource production: 54 kilnful |

### Orchards to Distillers' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Orchards | 1 | 1000 | 1 | Control: +3 (local province*); Wine resource production: 16 barrels |
| Vineyard | 2 | 2000 | 2 | Control: +4 (local province*); Wine resource production: 24 barrels |
| Distillery | 3 | 3000 | 3 | Control: +5 (local province*); Wine resource production: 36 barrels |
| Distillers' Guild Hall | 4 | 4000 | 4 | Control: +6 (local province*); Wine resource production: 54 barrels |

### Exotic Animal Tamer to Animal Trainers' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Exotic Animal Tamer | 1 | 1000 | 1 | Income generated: 100; Exotic Animals resource production: 16 cages |
| Exotic Animal Pen | 2 | 2000 | 2 | Income generated: 150; Exotic Animals resource production: 24 cages |
| Exotic Animal Market | 3 | 3000 | 3 | Income generated: 200; Exotic Animals resource production: 36 cages |
| Animal Trainers' Guild Hall | 4 | 4000 | 4 | Income generated: 300; Exotic Animals resource production: 54 cages |

### Herb Gatherer's Camp to Alchemists' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Herb Gatherer's Camp | 1 | 1000 | 1 | Income generated: 100; Medicinal Plants resource production: 16 bundles |
| Exotic Hothouse | 2 | 2000 | 2 | Income generated: 150; Medicinal Plants resource production: 24 bundles |
| Alchemist's Workshop | 3 | 3000 | 3 | Income generated: 200; Medicinal Plants resource production: 36 bundles |
| Alchemists' Guild Hall | 4 | 4000 | 4 | Income generated: 300; Medicinal Plants resource production: 54 bundles |

### Obsidian Quarry to Obsidian Sculptors' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Obsidian Quarry | 1 | 1000 | 1 | Income generated: 100; Carved Obsidian resource production: 20 chests |
| Obsidian Trinket Maker | 2 | 2000 | 2 | Income generated: 150; Carved Obsidian resource production: 30 chests |
| Obsidian Sculptor | 3 | 3000 | 3 | Income generated: 200; Carved Obsidian resource production: 45 chests |
| Obsidian Sculptors' Guild Hall | 4 | 4000 | 4 | Income generated: 300; Carved Obsidian resource production: 68 chests |

### Spice Market to Caravan Masters' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Spice Market | 1 | 1000 | 1 | Income generated: 100; Spices resource production: 16 sacks |
| Spice Trading Post | 2 | 2000 | 2 | Income generated: 150; Spices resource production: 24 sacks |
| Eastern Bazaar | 3 | 3000 | 3 | Income generated: 200; Spices resource production: 36 sacks |
| Caravan Masters' Guild Hall | 4 | 4000 | 4 | Income generated: 300; Spices resource production: 54 sacks |

### Animal Store to Tusk Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Animal Store | 1 | 1000 | 1 | Ivory resource production: 16 tusks; Income generated: 100 |
| Tusk Market | 2 | 2000 | 2 | Ivory resource production: 24 tusks; Income generated: 150 |
| Tusk Compound | 3 | 3000 | 3 | Ivory resource production: 36 tusks; Income generated: 200 |
| Tusk Guild Hall | 4 | 4000 | 4 | Ivory resource production: 54 tusks; Income generated: 300 |

### Brine Mining Pit to Saltworkers' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Brine Mining Pit | 1 | 1000 | 1 | Recruitment cost: -20% for Dwarf blackpowder, fire-based, Thunderbarge and Gyrocopters units [U32] (local province); Income generated: 100; Salt resource production: 20 barrels |
| Brine Mine | 2 | 2000 | 2 | Recruitment cost: -25% & Recruit rank: +1 for Dwarf blackpowder, fire-based, Thunderbarge and Gyrocopters units [U32] (local province); Income generated: 150; Salt resource production: 30 barrels |
| Saltworks | 3 | 3000 | 3 | Recruitment cost: -30% & Recruit rank: +2 for Dwarf blackpowder, fire-based, Thunderbarge and Gyrocopters units [U32] (local province); Upkeep: -3% for Dwarf blackpowder, fire-based, Thunderbarge and Gyrocopters units [U32] (all armies); Income generated: 200; Salt resource production: 45 barrels |
| Saltworkers' Guild Hall | 4 | 4000 | 4 | Recruitment cost: -30% & Recruit rank: +3 for Dwarf blackpowder, fire-based, Thunderbarge and Gyrocopters units [U32] (local province); Upkeep: -3% for Dwarf blackpowder, fire-based, Thunderbarge and Gyrocopters units [U32] (all armies); Income generated: 300; Salt resource production: 68 barrels |

### Cinnabar Mining Pit to Dyers' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Cinnabar Mining Pit | 1 | 1000 | 1 | Income generated: 100; Dyes resource production: 20 ounces |
| Cinnabar Mine | 2 | 2000 | 2 | Income generated: 150; Dyes resource production: 30 ounces |
| Dye-Makers' Plant | 3 | 3000 | 3 | Income generated: 200; Dyes resource production: 45 ounces |
| Dyers' Guild Hall | 4 | 4000 | 4 | Income generated: 300; Dyes resource production: 68 ounces |

### Woodman's Hut to Carpenters' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Woodman's Hut | 1 | 1000 | 1 | Recruitment cost: -20% for Dwarf Quarreller, Ranger, Bolt Thrower and Grudge Thrower units [U33] (local province); Income generated: 100; Timber resource production: 20 logs |
| Timber Mill | 2 | 2000 | 2 | Recruitment cost: -25% & Recruit rank: +1 for Dwarf Quarreller, Ranger, Bolt Thrower and Grudge Thrower units [U33] (local province); Income generated: 150; Timber resource production: 30 logs |
| Lumberyard | 3 | 3000 | 3 | Recruitment cost: -30% & Recruit rank: +2 for Dwarf Quarreller, Ranger, Bolt Thrower and Grudge Thrower units [U33] (local province); Upkeep: -3% for Dwarf Quarreller, Ranger, Bolt Thrower and Grudge Thrower units [U33] (all armies); Income generated: 200; Timber resource production: 45 logs |
| Carpenters' Guild Hall | 4 | 4000 | 4 | Recruitment cost: -30% & Recruit rank: +3 for Dwarf Quarreller, Ranger, Bolt Thrower and Grudge Thrower units [U33] (local province); Upkeep: -3% for Dwarf Quarreller, Ranger, Bolt Thrower and Grudge Thrower units [U33] (all armies); Income generated: 300; Timber resource production: 68 logs |

### Hunting Lodge to Leatherworkers' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Hunting Lodge | 1 | 1000 | 1 | Casualty replenishment rate: +2% (armies in province); Growth: +15 (local province*); Furs resource production: 20 bundles |
| Hunting Camp | 2 | 2000 | 2 | Casualty replenishment rate: +3% (armies in province); Growth: +22 (local province*); Furs resource production: 30 bundles |
| Tannery | 3 | 3000 | 3 | Casualty replenishment rate: +4% (armies in province); Growth: +30 (local province*); Furs resource production: 45 bundles |
| Leatherworkers' Guild Hall | 4 | 4000 | 4 | Casualty replenishment rate: +5% (armies in province); Growth: +38 (local province*); Furs resource production: 68 bundles |

### Gem Mineshaft to Gemcutters' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Gem Mineshaft | 1 | 1000 | 2 | Recruitment cost: -20% for Dwarf Ironbreaker and Hammerer units [U34] (local province); Income generated: 200; Gemstones resource production: 20 sacks |
| Gem Mine | 2 | 2000 | 3 | Recruitment cost: -25% & Recruit rank: +1 for Dwarf Ironbreaker and Hammerer units [U34] (local province); Income generated: 300; Gemstones resource production: 30 sacks |
| Gemcutter's Workshop | 3 | 3000 | 4 | Recruitment cost: -30% & Recruit rank: +2 for Dwarf Ironbreaker and Hammerer units [U34] (local province); Upkeep: -3% for Dwarf Ironbreaker and Hammerer units [U34] (all armies); Income generated: 400; Gemstones resource production: 45 sacks |
| Gemcutters' Guild Hall | 4 | 4000 | 5 | Recruitment cost: -30% & Recruit rank: +3 for Dwarf Ironbreaker and Hammerer units [U34] (local province); Upkeep: -3% for Dwarf Ironbreaker and Hammerer units [U34] (all armies); Income generated: 600; Gemstones resource production: 68 sacks |

### Gold Mining Pit to Goldsmiths' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Gold Mining Pit | 1 | 1000 | 2 | Oathgold: 15 per turn; Golden Idols resource production: 3 chests; Income generated: 200 |
| Gold Mine | 2 | 2000 | 3 | Oathgold: 25 per turn; Golden Idols resource production: 6 chests; Income generated: 300 |
| Gold Smelter | 3 | 3000 | 4 | Oathgold: 40 per turn; Golden Idols resource production: 8 chests; Income generated: 400; Hero recruit rank: +1 for Thanes (all provinces) |
| Goldsmiths' Guild Hall | 4 | 4000 | 5 | Oathgold: 50 per turn; Golden Idols resource production: 12 chests; Income generated: 600; Hero recruit rank: +1 for Thanes (all provinces); Lord recruit rank: +1 (factionwide) |

### Iron Mining Pit to Iron Miners' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Iron Mining Pit | 1 | 1000 | 2 | Recruitment cost: -20% for Dwarf Warrior, Longbeard, Slayers, Doomseekers and Miner units [U35] (local province); Income generated: 100; Iron resource production: 20 ingots |
| Iron Mines | 2 | 2000 | 3 | Recruitment cost: -25% & Recruit rank: +1 for Dwarf Warrior, Longbeard, Slayers, Doomseekers and Miner units [U35] (local province); Income generated: 150; Iron resource production: 30 ingots |
| Iron Smelter | 3 | 3000 | 4 | Recruitment cost: -30% & Recruit rank: +2 for Dwarf Warrior, Longbeard, Slayers, Doomseekers and Miner units [U35] (local province); Upkeep: -3% for Dwarf Warrior, Longbeard, Slayers, Doomseekers and Miner units [U35] (all armies); Income generated: 200; Iron resource production: 45 ingots |
| Iron Miners' Guild Hall | 4 | 4000 | 5 | Recruitment cost: -30% & Recruit rank: +3 for Dwarf Warrior, Longbeard, Slayers, Doomseekers and Miner units [U35] (local province); Upkeep: -3% for Dwarf Warrior, Longbeard, Slayers, Doomseekers and Miner units [U35] (all armies); Income generated: 300; Iron resource production: 68 ingots |

### Stonecutter's Shop to Masons' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Stonecutter's Shop | 1 | 1000 | 1 | Income generated: 100; Marble resource production: 20 slabs |
| Marble Quarry | 2 | 2000 | 2 | Income generated: 150; Marble resource production: 30 slabs |
| Mason | 3 | 3000 | 3 | Income generated: 200; Marble resource production: 45 slabs |
| Masons' Guild Hall | 4 | 4000 | 4 | Income generated: 300; Marble resource production: 68 slabs |

### Goat Pastures to Herders' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Goat Pastures | 1 | 1000 | 1 | Casualty replenishment rate: +4% (armies in province); Growth: +30 (local province*) |
| Goat Herd | 2 | 2000 | 2 | Casualty replenishment rate: +6% (armies in province); Growth: +40 (local province*) |
| Goat Farm | 3 | 3000 | 3 | Casualty replenishment rate: +8% (armies in province); Growth: +50 (local province*) |
| Herders' Guild Hall | 4 | 4000 | 4 | Casualty replenishment rate: +10% (armies in province); Growth: +60 (local province*) |

### Ale Store to Brewmaster's Kettles

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ale Store | 1 | 1000 | 1 | Income generated: 100; Dwarf beer resource production: 20 kegs; Growth: +15 & Control: +3 (local province*) |
| Dwarf Brewery | 2 | 2000 | 2 | Income generated: 150; Dwarf beer resource production: 30 kegs; Growth: +22 & Control: +4 (local province*) |
| Renowned Brewery | 3 | 3000 | 3 | Income generated: 200; Dwarf beer resource production: 45 kegs; Growth: +30 & Control: +5 (local province*) |
| Brewmaster's Kettles | 4 | 4000 | 4 | Income generated: 300; Dwarf beer resource production: 68 kegs; Growth: +38 & Control: +6 (local province*) |
