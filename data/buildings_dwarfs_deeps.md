# Dwarfs: the Deeps

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Tier = tier the main settlement building needs. Cost in gold before discounts. Settlement buildings have no tier, their own level is the tier.
Unit lists such as [U4]: `skills_dwarfs_lookup.md` for [U1] to [U31], `lookup_dwarfs_groups.md` for higher numbers. A star, as in (faction*), marks a scope the game does not print.
`[T]` for the whole file: only the game tables, there is no second source for buildings.
Effects that can never happen for a Dwarf faction in Immortal Empires are left out. Special settlements, as the game lists them: Altdorf, Castle Drakenhof, Couronne, Erengrad, Hell Pit, Hexoatl, Itza, Karak Eight Peaks, Karaz-a-Karak, Khemri, Kislev, Lothern, Massif Orcal, Miragliano, Naggarond, Praag, Sartosa, Skavenblight, The Awakening, The Galleon's Graveyard.

### Great Gate to Ornate Great Gate

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Great Gate | 1 | 9000 | 1 | The Deeps will be destroyed if this building is destroyed or demolished; Provides access to the Deeps within this settlement when built; When built in Karak Eight Peaks: This Deeps location will be unique; When built in Skavenblight: This Deeps location will be unique; When built in Zharr-Naggrund: This Deeps location will be unique; Conditions: costs 1 High King Decrees, 2 growth points |
| Ornate Great Gate | 3 | 0 | 12 | Construction cost: -5% for Great Gate buildings (factionwide); The Deeps will be destroyed if this building is destroyed or demolished; Provides access to the Deeps within this settlement when built; Control: +1 (local province*); Garrison: 1 Hammerers; Conditions: costs 100 Oathgold |

### Blocked Tunnels

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Blocked Tunnels | - | 100 | 1 | Cannot be removed manually; When technology "Construction Guilds" researched: This blocker will be demolished; When present in Mountain Climate: This blocker will be demolished upon sufficiently upgrading the Entrance Hall building; Conditions: hidden in the building browser |

### Dwarf Beer Stash

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Dwarf Beer Stash | - | 100 | 1 | Campaign movement range: -50% for own armies starting their turn in this region (armies in region); Control: +5 (local province*); Dwarf beer resource production: 72 kegs; Conditions: hidden in the building browser |

### Old Doomsphere

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Old Doomsphere | - | 100 | 1 | Skaven corruption: +5; Chance of detonation when demolishing: 100%; When own Master Engineer is present: Chance of detonation when demolishing: -99%; Conditions: hidden in the building browser |

### Gold Vein

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Gold Vein | - | 100 | 1 | Oathgold generated upon demolition: 500; Conditions: hidden in the building browser |

### Abandoned Laboratory

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Abandoned Laboratory | - | 100 | 1 | Skaven corruption: +10; Research rate: +10 (faction*); Conditions: hidden in the building browser |

### Broken War Machines

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Broken War Machines | - | 100 | 1 | Missile strength: +10% for Bolt Throwers, Grudge Thrower, Cannon, Goblin Hewer and Organ Gun units [U9] (all armies); Chaos Undivided corruption: +10; Upkeep: -1% (factionwide); Conditions: hidden in the building browser |

### Skaven Burrow

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Skaven Burrow | - | 100 | 1 | Diplomatic relations: -5 with Skaven (faction*); Skaven corruption: +10; Unit experience gain per turn: +100 (armies in province); Recruit rank: +1 for all units (local province); Conditions: hidden in the building browser |

### Warpstone Cache

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Warpstone Cache | - | 100 | 1 | Cannot be removed manually; Skaven corruption: +30; When own Master Engineer is present: Building will be demolished upon ending turn; Conditions: hidden in the building browser |

### Seal the Hold!

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Seal the Hold! | 1 | 2000 | 2 | Defensive supplies: +500 (local region); When owner has 5 or fewer settlements: Defensive supplies: +500 (local region); Immune to siege attrition & Ammunition: +50% during siege defence battles (armies in region); Enemy Hero action success chance: -100% (local characters); When owner has 5 or fewer settlements: Ammunition: +50% during siege defence battles & Leadership: +10 when under siege (armies in region); Growth: -100 (local province); Diplomatic relations: -5 with all factions & Diplomatic relations: -10 with Dwarfs (faction*); Garrison: 2 Ironbreakers; Conditions: costs 100 Oathgold |

### To the Last Dawi!

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| To the Last Dawi! | 1 | 2000 | 1 | This settlement will be razed instead of captured should an enemy army occupy it; When owner has 5 or fewer settlements: Attribute: Immune to Psychology & Casualty replenishment rate: +20% (armies in region); Income from post-battle loot: +50% & Leadership: +10 when under siege (armies in region); When Control is 50 or more: Leadership: +10 when under siege & Melee defence: +5 when defending (armies in region); Garrison: 2 Slayers, 2 Giant Slayers; Conditions: costs 200 Oathgold |

### Ruined Counting Room to Ornate Counting Room

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Counting Room | 1 | 3000 | 3 | Income gained based on the surface settlement's income: 10%; Growth: +5 & Control: -2 (local province*) |
| Counting Room | 2 | 5000 | 4 | Income gained based on the surface settlement's income: 20%; When settlement income is 2000 or more: Income gained based on the surface settlement's income: 10%; Growth: +5 & Control: -1 (local province*) |
| Repurposed Counting Room | 2 | 5000 | 4 | Income from all buildings: +5% (factionwide); When Control is 50 or more: Upkeep: -1% (factionwide); Growth: +20 (local province*); When Control is 50 or more: Growth: +10 (local province*); Research rate: +5 (faction*); When Control is 50 or more: Research rate: +5 (faction*) |
| Ornate Counting Room | 3 | 0 | 3 | Income gained based on the surface settlement's income: 30%; When settlement income is 2000 or more: Income gained based on the surface settlement's income: 10%; When settlement income is 5000 or more: Income gained based on the surface settlement's income: 10%; Growth: +5 (local province*); Conditions: costs 200 Oathgold |

### Ruined Drinking Halls to Drinking Halls

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Drinking Halls | 1 | 3000 | 3 | Income generated: 50; Dwarf beer resource production: -4 kegs; When technology "Construction Guilds" researched: Income generated: 50; Dwarf beer resource production: -2 kegs; When technology "Toolmakers' Guild" researched: Income generated: 50; Dwarf beer resource production: -2 kegs; When technology "Warrior's Guild" researched: Income generated: 50; Dwarf beer resource production: -2 kegs; Control: +3 (local province*); When technology "Construction Guilds" researched: Control: +1 (local province*); When technology "Toolmakers' Guild" researched: Control: +1 (local province*); When technology "Warrior's Guild" researched: Control: +1 (local province*) |
| Drinking Halls | 3 | 5000 | 5 | When any adjacent region is owned by a Dwarf faction (excluding your own): Allegiance points gained: +10% for alliances with Dwarfs & Hero capacity: +1 for Thanes & Hero capacity: +1 for Master Engineers & Hero capacity: +1 for Runesmiths (faction*); Income generated: 300; Dwarf beer resource production: -10 kegs; Control: +7 (local province*); When any adjacent region is owned by a Dwarf faction (excluding your own): Dwarf beer resource production: 5 kegs |

### Ruined Clan Goldsmiths to Ornate Clan Goldsmiths

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Clan Goldsmiths | 1 | 3000 | 3 | - |
| Clan Goldsmiths | 2 | 1000 | 3 | Conditions: costs 200 Oathgold |
| Repurposed Clan Goldsmiths | 2 | 1000 | 3 | Oathgold: 10 per turn; When settlement income is 1000 or more: Oathgold: 10 per turn; When settlement income is 2000 or more: Oathgold: 20 per turn; When settlement income is 5000 or more: Oathgold: 20 per turn; Conditions: costs 200 Oathgold |
| Ornate Clan Goldsmiths | 3 | 1000 | 3 | Conditions: costs 200 Oathgold |

### Underdeep Trade Routes

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Underdeep Trade Routes | 2 | 3000 | 3 | Diplomatic relations: -5 with Skaven, Greenskins and Chaos Dwarfs (faction*); Tradable resources produced: +10% (factionwide); When any adjacent region is owned by a Dwarf faction (excluding your own): Tradable resources produced: +10% (factionwide); Income from trade tariffs: +20%; When any adjacent region is owned by a Dwarf faction (excluding your own): Income from trade tariffs: +30%; Growth: +10 (local province*); When any adjacent region is owned by a Dwarf faction (excluding your own): Research rate: +10 & Diplomatic relations: +10 with Dwarfs (faction*) |

### Hall of Remembering to Hall of Remembering (Ornate)

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Hall of Remembering | 1 | 2000 | 5 | Increases the number of Settled Grudges required for each Age of Reckoning by 3% (faction*); Recruitment cost: -5% & Upkeep: -2% for Grudge Settler units [U46] (all armies); +1 Grudge Settler unit capacity per army (factionwide); Conditions: costs 200 Oathgold |
| Hall of Remembering (Decorated) | 2 | 3000 | 3 | Increases the number of Settled Grudges required for each Age of Reckoning by 5% (faction*); Recruitment cost: -10% & Upkeep: -3% for Grudge Settler units [U46] (all armies); +2 Grudge Settler unit capacity per army (factionwide); Conditions: costs 1000 Oathgold |
| Hall of Remembering (Sealed) | 2 | 10000 | 1 | The Age of Reckoning will be permanently paused while this building is present (faction*); Upkeep: +10% for Grudge Settler units [U46] (all armies); Conditions: costs 5 High King Decrees |
| Hall of Remembering (Ornate) | 3 | 4000 | 4 | Increases the number of Settled Grudges required for each Age of Reckoning by 10% (faction*); Recruitment cost: -20% & Upkeep: -5% for Grudge Settler units [U46] (all armies); +3 Grudge Settler unit capacity per army (factionwide); Conditions: costs 1000 Oathgold |

### Unstable Magma Caverns to Magma Caverns

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Unstable Magma Caverns | 3 | 500 | 1 | Skaven corruption: +10; When own Master Engineer is not present: Skaven corruption: +5; When own Master Engineer is not present: Income from all buildings: -50% (local province); When own Master Engineer is not present: Growth: -10 & Control: -4 (local province*); Control: -4 (local province*); Conditions: costs 2 High King Decrees |
| Magma Caverns | 4 | 5000 | 4 | Character experience gain: +10% (all characters); Skaven corruption: +5; Unit experience gain per turn: +10 & Magic item drop chance from battle: +10% & Improves the rarity of items gained from battle (factionwide); Recruit rank: +2 for all units (local province); Control: -4 (local province*) |

### Ruined Entrance Halls to Grand Entrance Halls

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Entrance Halls | 1 | 0 | 1 | When built in Karak Eight Peaks: Character experience gain: +5% (all characters); The Deeps will be destroyed if this building is destroyed or demolished; Extra building slots are available within this Deeps location; When built in Karak Eight Peaks: Diplomatic relations: -10 with Skaven and Greenskins & Diplomatic relations: +10 with Dwarfs (faction*); Control: +1 (factionwide); Garrison: 1 Thane |
| Entrance Halls | 2 | 3000 | 3 | When built in Karak Eight Peaks: Character experience gain: +10% (all characters); The Deeps will be destroyed if this building is destroyed or demolished; Extra building slots are available within this Deeps location; When built in Karak Eight Peaks: Diplomatic relations: -10 with Skaven and Greenskins & Diplomatic relations: +10 with Dwarfs (faction*); High King Decrees: +1 (faction*); Control: +1 (factionwide); Garrison: 1 Thane |
| Grand Entrance Halls | 3 | 6000 | 5 | When built in Karak Eight Peaks: Character experience gain: +10% (all characters); The Deeps will be destroyed if this building is destroyed or demolished; Extra building slots are available within this Deeps location; When built in Karak Eight Peaks: A dilemma will occur allowing you to move your Capital to Karak Eight Peaks & Diplomatic relations: -10 with Skaven and Greenskins & Diplomatic relations: +10 with Dwarfs (faction*); High King Decrees: +2 (faction*); Control: +1 (factionwide); Garrison: 1 Thane |

### Ruined Entrance Halls to Grand Entrance Halls

Every level: The Deeps will be destroyed if this building is destroyed or demolished.

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Entrance Halls | 1 | 100 | 1 | Garrison: 1 Thane |
| Entrance Halls | 2 | 3000 | 3 | When built in Mountain Climate: Removes 2 Blocked Tunnels within the Deeps; High King Decrees: +1 (faction*); Garrison: 1 Thane |
| Grand Entrance Halls | 3 | 6000 | 5 | When built in Mountain Climate: Removes all Blocked Tunnels within the Deeps; High King Decrees: +2 (faction*); Garrison: 1 Thane |

### Ruined Entrance Halls to Grand Entrance Halls

Every level: The Deeps will be destroyed if this building is destroyed or demolished.

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Entrance Halls | 1 | 100 | 1 | Garrison: 1 Thane |
| Entrance Halls | 2 | 3000 | 3 | When built in Mountain Climate: Removes 1 Blocked Tunnels within the Deeps; High King Decrees: +1 (faction*); Garrison: 1 Thane |
| Grand Entrance Halls | 3 | 6000 | 5 | When built in Mountain Climate: Removes all Blocked Tunnels within the Deeps; High King Decrees: +2 (faction*); Garrison: 1 Thane |

### Ruined Entrance Halls to Grand Entrance Halls

Every level: When built in Skavenblight: Diplomatic relations: -10 with Skaven (faction*); The Deeps will be destroyed if this building is destroyed or demolished; Extra building slots are available within this Deeps location; Control: +1 (factionwide).

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Entrance Halls | 1 | 100 | 1 | When built in Skavenblight: Skaven corruption: -3 & Growth: +5 (all provinces); Garrison: 1 Thane |
| Entrance Halls | 2 | 3000 | 3 | When built in Skavenblight: Skaven corruption: -5 & Growth: +5 (all provinces); High King Decrees: +1 (faction*); Garrison: 1 Thane |
| Grand Entrance Halls | 3 | 6000 | 5 | When built in Skavenblight: Skaven corruption: -5 & Growth: +5 (all provinces); High King Decrees: +2 (faction*); Garrison: 1 Thane |

### Ruined Entrance Halls to Grand Entrance Halls

Every level: When built in Zharr-Naggrund: Diplomatic relations: -10 with Chaos Dwarfs (faction*); The Deeps will be destroyed if this building is destroyed or demolished; Extra building slots are available within this Deeps location; When built in Zharr-Naggrund: Construction cost: -10% for all buildings (factionwide); Control: +1 (factionwide).

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Entrance Halls | 1 | 100 | 1 | When built in Zharr-Naggrund: Chaos Undivided corruption: -3 (all provinces); Garrison: 1 Thane |
| Entrance Halls | 2 | 3000 | 3 | When built in Zharr-Naggrund: Chaos Undivided corruption: -5 (all provinces); High King Decrees: +1 (faction*); Garrison: 1 Thane |
| Grand Entrance Halls | 3 | 6000 | 5 | When built in Zharr-Naggrund: Chaos Undivided corruption: -5 (all provinces); High King Decrees: +2 (faction*); Garrison: 1 Thane |

### Underdeep Mine

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Underdeep Mine | 2 | 3000 | 3 | Oathgold: 20 per turn; Income generated: 50; Gemstones resource production: 10 sacks; Iron resource production: 10 ingots; Marble resource production: 10 slabs; Army ability: "Call the Miners" (armies in region); Diplomatic relations: -5 with Skaven, Greenskins and Chaos Dwarfs (faction*); When the province is not fully controlled: Diplomatic relations: -15 with Skaven, Greenskins and Chaos Dwarfs (faction*); Garrison: 2 Miners |

### Ruined Guild Foundries to Ornate Guild Foundries

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Ruined Guild Foundries | 1 | 3000 | 3 | Oathgold: 10 per turn; Recruitment cost: -10% (armies in province); Control: -1 (local province*); Research rate: +3 (faction*) |
| Guild Foundries | 2 | 5000 | 4 | Oathgold: 10 per turn; Settlement income: -5% in the local region per settlement owned factionwide & Settlement income: +5% in the local region per turn count (local region); Recruitment cost: -20% (armies in province); Research rate: +10 (faction*) |
| Repurposed Guild Foundries | 2 | 5000 | 4 | Oathgold: 20 per turn; Construction cost: -2% for all buildings & Upkeep: -2% (factionwide); Recruitment cost: -30% (armies in province); Research rate: +5 (faction*) |
| Ornate Guild Foundries | 3 | 0 | 3 | Oathgold: 20 per turn; Settlement income: -5% in the local region per settlement owned factionwide; Settlement income: +5% in the local region per turn count; Recruitment cost: -30% (armies in province); Control: +2 (local province*); Research rate: +10 (faction*); Conditions: costs 200 Oathgold |
