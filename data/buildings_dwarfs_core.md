# Dwarfs: buildings, military, support and economy

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Tier = tier the main settlement building needs. Cost in gold before discounts. Settlement buildings have no tier, their own level is the tier.
Unit lists such as [U4]: `skills_dwarfs_lookup.md` for [U1] to [U31], `lookup_dwarfs_groups.md` for higher numbers. A star, as in (faction*), marks a scope the game does not print.
`[T]` for the whole file: only the game tables, there is no second source for buildings.
Effects that can never happen for a Dwarf faction in Immortal Empires are left out. Special settlements, as the game lists them: Altdorf, Castle Drakenhof, Couronne, Erengrad, Hell Pit, Hexoatl, Itza, Karak Eight Peaks, Karaz-a-Karak, Khemri, Kislev, Lothern, Massif Orcal, Miragliano, Naggarond, Praag, Sartosa, Skavenblight, The Awakening, The Galleon's Graveyard.

### Arms Forge to Arms Foundry

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Arms Forge | 2 | 2000 | 3 | Units: Irondrakes, Thunderers; Conditions: not for Greybeard's Prospectors, Karak Zorn, Spine of Sotek Dwarfs |
| Arms Foundry | 3 | 3000 | 4 | Units: Irondrakes, Irondrakes (Trollhammer Torpedoes), Thunderers, Thunderers (Grudge-Rakers); Conditions: not for Greybeard's Prospectors, Karak Zorn, Spine of Sotek Dwarfs |

### Ranger Outpost to Ranger Barracks

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ranger Outpost | 1 | 2000 | 3 | Campaign movement range: -10% for enemy armies starting their turn in this region (enemy armies in region); Campaign line of sight: +100% (all armies in this region and adjacent regions); Units: Rangers, Rangers (Great Weapons); Conditions: only Clan Angrund |
| Ranger Barracks | 3 | 3000 | 4 | Campaign movement range: -15% for enemy armies starting their turn in this region (enemy armies in region); Recruit rank: +2 for Ranger units [U29] (local province*); Campaign line of sight: +100% (all armies in this region and adjacent regions); Units: Bugman's Rangers, Rangers, Rangers (Great Weapons); Garrison: 1 Rangers (Great Weapons); Conditions: only Clan Angrund |

### Ranger Outpost to Ranger Barracks

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ranger Outpost | 2 | 2000 | 3 | Campaign movement range: -10% for enemy armies starting their turn in this region (enemy armies in region); Campaign line of sight: +50% (all armies in this region and adjacent regions); Units: Rangers, Rangers (Great Weapons); Conditions: not for Clan Angrund |
| Ranger Barracks | 3 | 3000 | 4 | Campaign movement range: -15% for enemy armies starting their turn in this region (enemy armies in region); Campaign line of sight: +100% (all armies in this region and adjacent regions); Units: Bugman's Rangers, Rangers, Rangers (Great Weapons); Garrison: 1 Rangers (Great Weapons) |

### Sparring Chamber to Mustering Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Sparring Chamber | 1 | 1000 | 1 | Units: Dwarf Warriors, Dwarf Warriors (Great Weapons), Miners (Blasting Charges) |
| Clan Barracks | 2 | 2000 | 2 | Unlocks Hero recruitment: Thane (local province*); Units: Dwarf Warriors, Dwarf Warriors (Great Weapons), Miners (Blasting Charges), Quarrellers, Quarrellers (Great Weapons) |
| Mustering Hall | 3 | 3000 | 3 | Hero capacity: +1 for Thanes (faction*); Unlocks Hero recruitment: Thane & Hero recruit rank: +1 for Thanes (local province*); Units: Dwarf Warriors, Dwarf Warriors (Great Weapons), Longbeards, Longbeards (Great Weapons), Miners (Blasting Charges), Quarrellers, Quarrellers (Great Weapons) |

### Tinker's Den to Guild Masters' Council

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Tinker's Den | 2 | 2000 | 3 | Unlocks Hero recruitment: Master Engineer (local province*); Research rate: +2 (faction*); Units: Gyrocopters; Garrison: 1 Master Engineer |
| Engineer's Workshop | 3 | 4000 | 4 | Hero capacity: +1 for Master Engineers & Research rate: +3 (faction*); Unlocks Hero recruitment: Master Engineer (local province*); Units: Gyrocopters, Gyrocopters (Brimstone Guns); Garrison: 1 Master Engineer |
| Engineers' Guild Hall | 4 | 6000 | 5 | Hero capacity: +2 for Master Engineers & Research rate: +4 (faction*); Unlocks Hero recruitment: Master Engineer & Hero recruit rank: +1 for Master Engineers (local province*); Units: Gyrobombers, Gyrocopters, Gyrocopters (Brimstone Guns); Garrison: 1 Master Engineer |
| Guild Masters' Council | 5 | 10000 | 6 | Hero capacity: +2 for Master Engineers & Research rate: +5 (faction*); Unlocks Hero recruitment: Master Engineer & Hero recruit rank: +2 for Master Engineers (local province*); Units: Gyrobombers, Gyrocopters, Gyrocopters (Brimstone Guns), Thunderbarge; Garrison: 1 Master Engineer; Conditions: not for Greybeard's Prospectors, Karak Zorn, Spine of Sotek Dwarfs |

### Barley Field to Stone Bread Bakery

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Barley Field | 1 | 1000 | 1 | Casualty replenishment rate: +3% (armies in province); Growth: +20 (local province*) |
| Granary | 2 | 2000 | 2 | Casualty replenishment rate: +5% (armies in province); Growth: +30 (local province*) |
| Stone Bread Bakery | 3 | 3000 | 3 | Casualty replenishment rate: +8% (armies in province); Growth: +40 (local province*) |

### Trinket Maker to Toolmakers' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Trinket Maker | 1 | 1000 | 1 | Prevents construction of Trading Depot building; Income generated: 200; Construction cost: -5% for all buildings (local province) |
| Dwarf Tinkerer's Shop | 2 | 2000 | 2 | Construction cost: -8% for all buildings (local province); Income generated: 300 |
| Toolmaker's Workshop | 3 | 3000 | 3 | Construction cost: -10% for all buildings (local province); Income generated: 400 |
| Toolmakers' Foundry | 4 | 4500 | 4 | Construction cost: -12% for all buildings (local province); Income generated: 500 |
| Toolmakers' Guild Hall | 5 | 6000 | 5 | Construction cost: -15% for all buildings (local province); Income generated: 600 |

### Hall of Oaths to Bakers' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Hall of Oaths | 4 | 5000 | 4 | - |
| Bakers' Guild Hall | 4 | 2500 | 4 | Casualty replenishment rate: +5% (armies in province); Growth: +38 (local province*) |

### Slayer Shrine to Monument of Grimnir

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Slayer Shrine | 3 | 3000 | 4 | Unlocks Hero recruitment: Dragon Slayer (local province*); Units: Slayer Pirates, Slayers |
| Monument of Grimnir | 4 | 4500 | 5 | Hero capacity: +1 for Dragon Slayers (faction*); Unlocks Hero recruitment: Dragon Slayer (local province*); Units: Doomseekers, Giant Slayers, Slayer Pirates, Slayers |

### Armoury to Runelords' Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Armoury | 2 | 2000 | 3 | Unlocks Hero recruitment: Runesmith & Local recruitment capacity: +1 (local province*) |
| Gromril Forge | 3 | 4000 | 4 | Hero capacity: +1 for Runesmiths (faction*); Unlocks Hero recruitment: Runesmith & Hero recruit rank: +1 for Runesmiths & Local recruitment capacity: +1 (local province*); Units: Hammerers |
| Runeforge | 4 | 6000 | 5 | Hero capacity: +2 for Runesmiths (faction*); Unlocks Hero recruitment: Runesmith & Hero recruit rank: +2 for Runesmiths & Local recruitment capacity: +2 (local province*); Units: Hammerers, Ironbreakers |
| Runelords' Hall | 5 | 10000 | 6 | Hero capacity: +2 for Runesmiths & Global recruitment capacity: +1 (faction*); Unlocks Hero recruitment: Runesmith & Hero recruit rank: +2 for Runesmiths & Local recruitment capacity: +2 (local province*); Units: Hammerers, Ironbreakers |

### Refectory to Feast Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Refectory | 2 | 2000 | 1 | Corruption: -2; Dwarf beer resource production: 6 kegs; Control: +3 (local province*) |
| Drinking Hall | 3 | 3000 | 2 | Corruption in adjacent provinces: -1 & Control: +6 (local province*); Corruption: -3; Dwarf beer resource production: 8 kegs |
| Feast Hall | 4 | 4500 | 3 | Corruption in adjacent provinces: -2 & Control: +10 (local province*); Corruption: -5; Dwarf beer resource production: 12 kegs |

### Trading Depot to Traders' Guild Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Trading Depot | 1 | 1000 | 1 | Oathgold: 10 per turn; Prevents construction of Trinket Maker building; Income generated: 180 |
| Trading Warehouse | 2 | 2000 | 2 | Oathgold: 20 per turn; Income generated: 270 |
| Guild Marketplace | 3 | 3000 | 3 | Oathgold: 30 per turn; Income generated: 360 |
| Guild Market District | 4 | 4500 | 4 | Oathgold: 40 per turn; Income generated: 450 |
| Traders' Guild Hall | 5 | 6000 | 5 | Oathgold: 50 per turn; Income generated: 540 |

### Siege Workshop to Hangar

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Siege Workshop | 2 | 2000 | 3 | Recruit rank: +1 for all units (local province*); Units: Bolt Throwers, Grudge Throwers |
| Gunsmith's Forge | 3 | 4000 | 4 | Recruit rank: +2 for all units (local province*); Units: Bolt Throwers, Cannons, Goblin Hewers, Grudge Throwers |
| Foundry | 4 | 6000 | 5 | Recruit rank: +2 for all units (local province*); Lord recruit rank: +1 (factionwide); Units: Bolt Throwers, Cannons, Flame Cannons, Goblin Hewers, Grudge Throwers, Organ Guns |
| Hangar | 4 | 10000 | 6 | Units: Bolt Throwers, Cannons, Grudge Throwers, Organ Guns; Conditions: hidden in the building browser |
