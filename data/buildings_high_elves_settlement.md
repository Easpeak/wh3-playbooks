# High Elves: buildings, settlements, garrisons, ports and resources

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Tier = tier the main settlement building needs. Cost in gold before discounts. Settlement buildings have no tier, their own level is the tier.
Unit lists such as [U4]: `skills_high_elves_lookup_1.md` to `skills_high_elves_lookup_2.md` for [U1] to [U47], `lookup_high_elves_groups.md` for higher numbers. A star, as in (faction*), marks a scope the game does not print.
`[T]` for the whole file: only the game tables, there is no second source for buildings.
Effects that can never happen for a High Elf faction in Immortal Empires are left out. Special settlements, as the game lists them: Altdorf, Castle Drakenhof, Couronne, Erengrad, Hell Pit, Hexoatl, Itza, Karak Eight Peaks, Karaz-a-Karak, Khemri, Kislev, Lothern, Massif Orcal, Miragliano, Naggarond, Praag, Sartosa, Skavenblight, The Awakening, The Galleon's Graveyard.

### Stone Walls to Warded Walls

Every level: Army ability: "Channelling Spire" (armies in region).

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Stone Walls | 3 | 2000 | 4 | Cannot be constructed in minor settlements; Not in special settlements: Improved tower projectiles: Bolt Thrower; Moderately increases the health of settlement Walls, Towers and Gatehouses in battle; Garrison: 2 Silver Helms (Shields), 2 Lothern Sea Guard (Shields) |
| Enchanted Walls | 4 | 4000 | 5 | Not in special settlements: Improved tower projectiles: Magic Bolts; Moderately increases the health of settlement Walls, Towers and Gatehouses in battle; Garrison: 2 Silver Helms (Shields), 2 Lothern Sea Guard (Shields), 1 Flamespyre Phoenix |
| Warded Walls | 5 | 6000 | 6 | Not in special settlements: Improved tower projectiles: Greater Magic Bolts; Greatly increases the health of settlement Walls, Towers and Gatehouses in battle; Garrison: 2 Silver Helms (Shields), 3 Lothern Sea Guard (Shields), 1 Flamespyre Phoenix |

### Watchtower to Royal Garrison

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Watchtower | 2 | 2000 | 4 | Cannot be constructed in major settlements; Defensive supplies: +50 per turn when under siege; Adds defences to the settlement (battles fought here will be unwalled settlement battles); Garrison: 1 Archers (Light Armour), 2 Spearmen, 1 Ellyrian Reavers |
| Royal Garrison | 3 | 4000 | 5 | Army ability: "Channelling Spire" (armies in region); Cannot be constructed in major settlements; Defensive supplies: +100 per turn when under siege; Adds defences to the settlement (battles fought here will be unwalled settlement battles); Garrison: 2 White Lions of Chrace, 2 Archers (Light Armour), 1 Ellyrian Reavers, 1 Spearmen |

### Outpost Garrison

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Outpost Garrison | 2 | 2000 | 4 | Garrison: 1 Archers (Light Armour), 2 Spearmen, 1 Ellyrian Reavers |

### Ruined Docks to Seaport

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Docks | - | 0 | 1 | - |
| Docks | 1 | 2000 | 2 | Income generated: 100; Growth: +10 (local province*); Units: Ship's Company; Garrison: 1 Lothern Sea Guard (Shields), 1 Ship's Company, 1 Lothern Sea Guard |
| Harbour | 3 | 4000 | 4 | Unlocks Hero recruitment: Mist Mage & Growth: +20 (local province*); Income generated: 300; Units: Lothern Sea Guard, Ship's Company; Garrison: 2 Ship's Company, 2 Lothern Sea Guard (Shields) |
| Seaport | 5 | 8000 | 6 | Hero capacity: +1 for Mist Mages (faction*); Unlocks Hero recruitment: Mist Mage & Hero recruit rank: +4 for Mist Mages & Growth: +30 (local province*); Income generated: 500; Units: Lothern Sea Guard, Ship's Company; Garrison: 2 Ship's Company, 2 Lothern Sea Guard (Shields), 1 Lothern Skycutters |

### Elven Ruins to Tor

Every level that has a cost: When outside Wood Elf, Ogre or Norscan homeland: Adds walls to the settlement.

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Elven Ruins | - | 0 | 1 | Corruption: -2 |
| Hamlet | - | 1200 | 3 | Defensive supplies: +1000; Corruption: -2; Grants 1 construction slot in the settlement; Income generated: 100; Growth: +8 (local province*); Units: Archers, Spearmen; Garrison: 4 Spearmen, 3 Archers, 1 Archers (Light Armour) |
| Haven | - | 2500 | 4 | Defensive supplies: +1000; Corruption: -2; Grants 2 construction slots in the settlement; Income generated: 150; Growth: +15 (local province*); Units: Archers, Spearmen; Garrison: 5 Spearmen, 4 Archers, 1 Archers (Light Armour); Conditions: 1 growth point |
| Tower | - | 5000 | 5 | Defensive supplies: +1000; Corruption: -2; Grants 3 construction slots in the settlement; Income generated: 200; Growth: +22 (local province*); Units: Archers, Spearmen; Garrison: 5 Archers (Light Armour), 5 Spearmen, 1 Silver Helms; Conditions: 2 growth points |
| Citadel | - | 10000 | 6 | Defensive supplies: +1000; Corruption: -2; Grants 5 construction slots in the settlement; Income generated: 250; Growth: +30 (local province*); Units: Archers, Spearmen; Garrison: 5 Archers (Light Armour), 4 Spearmen, 1 Swordmasters of Hoeth, 1 Silver Helms; Conditions: 4 growth points |
| Tor | - | 20000 | 7 | Defensive supplies: +1000; Corruption: -2; Grants 7 construction slots in the settlement; Income generated: 300; Growth: +38 (local province*); Units: Archers, Spearmen; Garrison: 4 Spearmen, 5 Archers (Light Armour), 1 Silver Helms, 1 Phoenix Guard, 1 Swordmasters of Hoeth; Conditions: 5 growth points |

### Elven Ruins to Tower

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Elven Ruins | - | 0 | 1 | Corruption: -1 |
| Hamlet | - | 1000 | 3 | Defensive supplies: +1000; Corruption: -1; Grants 1 construction slot in the settlement; Income generated: 100; Growth: +8 (local province*); Units: Archers, Spearmen; Garrison: 3 Spearmen, 2 Archers |
| Haven | - | 2500 | 4 | Defensive supplies: +1000; Corruption: -1; Grants 2 construction slots in the settlement; Income generated: 150; Growth: +15 (local province*); Units: Archers, Spearmen; Garrison: 3 Spearmen, 3 Archers; Conditions: 1 growth point |
| Tower | - | 5000 | 5 | Defensive supplies: +1000; Corruption: -1; Grants 3 construction slots in the settlement; Income generated: 200; Growth: +22 (local province*); Units: Archers, Spearmen; Garrison: 3 Archers, 2 Spearmen, 2 Lothern Sea Guard (Shields); Conditions: 2 growth points |

### Exotic Animal Tamer to Exotic Animal Bazaar

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Exotic Animal Tamer | 1 | 1000 | 1 | Recruitment cost: -20% for Great Eagle, Phoenix and Dragon units [U10] (local province); Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Exotic Animals resource production: 21 cages |
| Exotic Pet Store | 2 | 2000 | 2 | Recruitment cost: -25% for Great Eagle, Phoenix and Dragon units [U10] (local province); Recruit rank: +1 for Great Eagle, Phoenix, War Lions and Dragon units [U48] (local province); Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Exotic Animals resource production: 32 cages |
| Exotic Animal Bazaar | 3 | 3000 | 3 | Recruitment cost: -30% for Great Eagle, Phoenix and Dragon units [U10] (local province); Recruit rank: +2 for Great Eagle, Phoenix, War Lions and Dragon units [U48] (local province); Upkeep: -3% for Great Eagle, Phoenix and Dragon units [U10] (all armies); Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Exotic Animals resource production: 48 cages |

### Cinnabar Mining Pit to Dyemaker

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Cinnabar Mining Pit | 1 | 1000 | 1 | Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Dyes resource production: 21 ounces |
| Cinnabar Mine | 2 | 2000 | 2 | Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Dyes resource production: 32 ounces |
| Dyemaker | 3 | 3000 | 3 | Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Dyes resource production: 48 ounces |

### Hunting Camp to Tannery

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Hunting Camp | 1 | 1000 | 1 | Recruitment cost: -20% for White Lions of Chrace, War Lions and Lion Chariot units [U30] (local province); Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Furs resource production: 21 bundles |
| Hunting Lodge | 2 | 2000 | 2 | Recruitment cost: -25% for White Lions of Chrace, War Lions and Lion Chariot units [U30] (local province); Recruit rank: +1 for White Lions of Chrace units [U29] (local province); Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Furs resource production: 32 bundles |
| Tannery | 3 | 3000 | 3 | Recruitment cost: -30% for White Lions of Chrace, War Lions and Lion Chariot units [U30] (local province); Recruit rank: +2 for White Lions of Chrace units [U29] (local province); Upkeep: -3% for White Lions of Chrace, War Lions and Lion Chariot units [U30] (all armies); Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Furs resource production: 48 bundles |

### Gem Mineshaft to Gemcutter's Atelier

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Gem Mineshaft | 1 | 1000 | 2 | Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Gemstones resource production: 21 sacks |
| Gem Mine | 2 | 2000 | 3 | Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Gemstones resource production: 32 sacks |
| Gemcutter's Atelier | 3 | 3000 | 4 | Hero recruit rank: +1 for Loremasters of Hoeth and Mages (all provinces); Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Gemstones resource production: 48 sacks |

### Gold Mining Pit to Mint

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Gold Mining Pit | 1 | 1000 | 2 | Income generated: 300 |
| Gold Mine | 2 | 2000 | 3 | Income generated: 450 |
| Mint | 3 | 3000 | 4 | Income generated: 600 |

### Iron Mining Pit to Iron Smelter

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Iron Mining Pit | 1 | 1000 | 2 | Recruitment cost: -20% for Swordmasters of Hoeth, Phoenix Guard, Dragon Princes and Chariot units [U49] (local province); Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Iron resource production: 21 ingots |
| Iron Mine | 2 | 2000 | 3 | Recruitment cost: -25% & Recruit rank: +1 for Swordmasters of Hoeth, Phoenix Guard, Dragon Princes and Chariot units [U49] (local province); Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Iron resource production: 32 ingots |
| Iron Smelter | 3 | 3000 | 4 | Recruitment cost: -30% & Recruit rank: +2 for Swordmasters of Hoeth, Phoenix Guard, Dragon Princes and Chariot units [U49] (local province); Upkeep: -3% for Swordmasters of Hoeth, Phoenix Guard, Dragon Princes and Chariot units [U49] (all armies); Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Iron resource production: 48 ingots |

### Sawyer to Sculptor's Workshop

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Sawyer | 1 | 1000 | 1 | Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Construction cost: -15% for all buildings (local province); Marble resource production: 21 slabs |
| Marble Quarry | 2 | 2000 | 2 | Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Construction cost: -20% for all buildings (local province); Marble resource production: 32 slabs |
| Sculptor's Workshop | 3 | 3000 | 3 | Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Construction cost: -25% for all buildings (local province); Marble resource production: 48 slabs |

### Herb Gatherer's Camp to Alchemy Workshop

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Herb Gatherer's Camp | 1 | 1000 | 1 | Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Medicinal Plants resource production: 21 bundles |
| Exotic Hothouse | 2 | 2000 | 2 | Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Medicinal Plants resource production: 32 bundles |
| Alchemy Workshop | 3 | 3000 | 3 | Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Medicinal Plants resource production: 48 bundles |

### Obsidian Quarry to Obsidian Amulet Carver

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Obsidian Quarry | 1 | 1000 | 1 | Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Carved Obsidian resource production: 21 chests |
| Obsidian Trinket Maker | 2 | 2000 | 2 | Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Carved Obsidian resource production: 32 chests |
| Obsidian Amulet Carver | 3 | 3000 | 3 | Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Carved Obsidian resource production: 48 chests |

### Grazing Pastures to Cattle Ranch

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Grazing Pastures | 1 | 1000 | 1 | Recruitment cost: -20% for Ellyrian Reavers and Silver Helms units [U6] (local province); Not for High Elf Sea Patrol: Growth: +30 (local province*) |
| Livestock Pens | 2 | 2000 | 2 | Recruitment cost: -25% & Recruit rank: +1 for Ellyrian Reavers and Silver Helms units [U6] (local province); Not for High Elf Sea Patrol: Growth: +40 (local province*) |
| Cattle Ranch | 3 | 3000 | 3 | Recruitment cost: -30% & Recruit rank: +2 for Ellyrian Reavers and Silver Helms units [U6] (local province); Upkeep: -3% for Ellyrian Reavers and Silver Helms units [U6] (all armies); Not for High Elf Sea Patrol: Growth: +50 (local province*) |

### Clay Pit to Kilns

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Clay Pit | 1 | 1000 | 1 | Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Pottery resource production: 21 kilnful |
| Pottery Maker | 2 | 2000 | 2 | Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Pottery resource production: 32 kilnful |
| Kilns | 3 | 3000 | 3 | Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Pottery resource production: 48 kilnful |

### Salt Flats to Salt Distillery

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Salt Flats | 1 | 1000 | 1 | Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Salt resource production: 21 barrels |
| Salt Pans | 2 | 2000 | 2 | Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Salt resource production: 32 barrels |
| Salt Distillery | 3 | 3000 | 3 | Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Salt resource production: 48 barrels |

### Spice Market to Eastern Bazaar

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Spice Market | 1 | 1000 | 1 | Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Spices resource production: 21 sacks |
| Spice Trading Post | 2 | 2000 | 2 | Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Spices resource production: 32 sacks |
| Eastern Bazaar | 3 | 3000 | 3 | Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Spices resource production: 48 sacks |

### Orchards to Vintner

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Orchards | 1 | 1000 | 1 | Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Control: +3 (local province*); Wine resource production: 21 barrels |
| Vineyard | 2 | 2000 | 2 | Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Control: +4 (local province*); Wine resource production: 32 barrels |
| Vintner | 3 | 3000 | 3 | Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Control: +5 (local province*); Wine resource production: 48 barrels |

### Woodman's Hut to Lumberyard

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Woodman's Hut | 1 | 1000 | 1 | Recruitment cost: -20% for Archers, Spearmen, Rangers, Ship's Company, Silverin Guard, Lothern Sea Guard, Shadow Warriors, Shadow-walkers, Sisters of Avelorn and Bolt Thrower units [U50] (local province); Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Timber resource production: 21 logs |
| Timber Mill | 2 | 2000 | 2 | Recruitment cost: -25% & Recruit rank: +1 for Archers, Spearmen, Rangers, Ship's Company, Silverin Guard, Lothern Sea Guard, Shadow Warriors, Shadow-walkers, Sisters of Avelorn and Bolt Thrower units [U50] (local province); Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Timber resource production: 32 logs |
| Lumberyard | 3 | 3000 | 3 | Recruitment cost: -30% & Recruit rank: +2 for Archers, Spearmen, Rangers, Ship's Company, Silverin Guard, Lothern Sea Guard, Shadow Warriors, Shadow-walkers, Sisters of Avelorn and Bolt Thrower units [U50] (local province); Upkeep: -3% for Archers, Spearmen, Rangers, Ship's Company, Silverin Guard, Lothern Sea Guard, Shadow Warriors, Shadow-walkers, Sisters of Avelorn and Bolt Thrower units [U50] (all armies); Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Timber resource production: 48 logs |

### Animal Store to Tusk Compound

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Animal Store | 1 | 1000 | 1 | Only High Elf Sea Patrol: Elven Trade: +10 per turn (faction*); Ivory resource production: 21 tusks |
| Tusk Market | 2 | 2000 | 2 | Only High Elf Sea Patrol: Elven Trade: +20 per turn (faction*); Ivory resource production: 32 tusks |
| Tusk Compound | 3 | 3000 | 3 | Only High Elf Sea Patrol: Elven Trade: +30 per turn (faction*); Ivory resource production: 48 tusks |
