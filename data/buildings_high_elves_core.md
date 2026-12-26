# High Elves: buildings, military, support and economy

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Tier = tier the main settlement building needs. Cost in gold before discounts. Settlement buildings have no tier, their own level is the tier.
Unit lists such as [U4]: `skills_high_elves_lookup_1.md` to `skills_high_elves_lookup_2.md` for [U1] to [U47], `lookup_high_elves_groups.md` for higher numbers. A star, as in (faction*), marks a scope the game does not print.
`[T]` for the whole file: only the game tables, there is no second source for buildings.
Effects that can never happen for a High Elf faction in Immortal Empires are left out. Special settlements, as the game lists them: Altdorf, Castle Drakenhof, Couronne, Erengrad, Hell Pit, Hexoatl, Itza, Karak Eight Peaks, Karaz-a-Karak, Khemri, Kislev, Lothern, Massif Orcal, Miragliano, Naggarond, Praag, Sartosa, Skavenblight, The Awakening, The Galleon's Graveyard.

### Aesanar Camp

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Aesanar Camp | 2 | 2500 | 3 | Campaign movement range: -20% for enemy armies starting their turn in this region (enemy armies in province); Hero action success chance: +25% (local characters); Enemy Hero action success chance: -20% (enemy armies in region); Ambush success chance: +25% (armies in province); Ambush defence chance: +20% (armies in region); Units: Shadow Warriors, Shadow-walkers; Conditions: only Nagarythe |

### Handmaidens' Gallery

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Handmaidens' Gallery | 3 | 3000 | 3 | Hero capacity: +1 for Handmaidens (faction*); Unlocks Hero recruitment: Handmaiden (local province*); Corruption: -4; Units: Sisters of Avelorn; Conditions: only Avelorn |

### Mistwalkers' Sanctum to Mistwalkers' Citadel

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Mistwalkers' Sanctum | 3 | 5000 | 3 | Recruitment cost: -20% for all Mistwalker units [U20] (local province*); Unit capacity: +2 Spire Guard of Tor Yvresse Athel Tamarha Faithbearers (faction*); Corruption: -2; Units: Athel Tamarha Faithbearers, Spire Guard of Tor Yvresse; Conditions: only Yvresse |
| Mistwalkers' Keep | 4 | 7500 | 4 | Recruitment cost: -40% for all Mistwalker units [U20] (local province*); Unit capacity: +2 Spire Guard of Tor Yvresse Athel Tamarha Faithbearers & Unit capacity: +2 The Skyhawks Sentinels of Astaril (faction*); Corruption: -3; Units: Athel Tamarha Faithbearers, Sentinels of Astaril, Spire Guard of Tor Yvresse, The Skyhawks; Conditions: only Yvresse |
| Mistwalkers' Citadel | 5 | 9000 | 5 | Recruitment cost: -80% for all Mistwalker units [U20] (local province*); Unit capacity: +1 Knights of Tor Gaval & Unit capacity: +3 Spire Guard of Tor Yvresse Athel Tamarha Faithbearers & Unit capacity: +3 The Skyhawks Sentinels of Astaril (faction*); Corruption: -4; Units: Athel Tamarha Faithbearers, Knights of Tor Gaval, Sentinels of Astaril, Spire Guard of Tor Yvresse, The Skyhawks; Conditions: only Yvresse |

### Militia Camp to War Hall

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Militia Camp | 1 | 1000 | 1 | Units: Archers (Light Armour), Rangers, Ship's Company |
| Rally Field | 2 | 2000 | 2 | Units: Archers (Light Armour), Lothern Sea Guard, Rangers, Ship's Company |
| War Hall | 3 | 3000 | 3 | Units: Archers (Light Armour), Lothern Sea Guard, Lothern Sea Guard (Shields), Rangers, Shadow Warriors, Ship's Company, Silverin Guard |

### Elven Gardens to Elven Court

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Elven Gardens | 2 | 2000 | 2 | Unlocks Hero recruitment: Noble (local province*); Income from Entertainment buildings: +10% (local province); Influence: +3 per turn (faction*) |
| Elven Court | 4 | 4000 | 4 | Hero capacity: +1 for Nobles & Influence: +6 per turn (faction*); Unlocks Hero recruitment: Noble & Hero recruit rank: +3 for Nobles (local province*); Income from Entertainment buildings: +30% (local province) |

### Dragon's Lair to Dragon Keep

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Dragon's Lair | 4 | 6000 | 5 | Lord recruit rank: +1 (factionwide); Units: Moon Dragon, Sun Dragon |
| Dragon Keep | 5 | 12000 | 6 | Rite cooldown: -1 turn(s) for Invocation of Vaul (faction*); Lord recruit rank: +2 (factionwide); Units: Dragon Princes, Moon Dragon, Star Dragon, Sun Dragon |

### Elven Embassy

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Elven Embassy | 3 | 2500 | 3 | Influence: +6 per turn & Income from trade tariffs: +5% (faction*); Hero action success chance: +10%; Enemy Hero action success chance: -10%; Income from Ports: +10% (local province) |

### Homestead to Estate

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Homestead | 1 | 1000 | 1 | Casualty replenishment rate: +3% (armies in province); Growth: +18 (local province*) |
| Manor | 2 | 1500 | 2 | Casualty replenishment rate: +4% (armies in province); Growth: +27 (local province*) |
| Estate | 3 | 2000 | 3 | Casualty replenishment rate: +5% (armies in province); Growth: +36 (local province*) |

### Grove to Blessed Grove

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Grove | 2 | 2000 | 2 | Corruption: -1; Units: Great Eagle, War Lions of Chrace |
| Greater Grove | 3 | 3000 | 3 | Unlocks Hero recruitment: Handmaiden (local province*); Corruption: -2; Units: Great Eagle, War Lions of Chrace, White Lions of Chrace |
| Blessed Grove | 4 | 5000 | 4 | Hero capacity: +1 for Handmaidens (faction*); Unlocks Hero recruitment: Handmaiden & Hero recruit rank: +3 for Handmaidens (local province*); Recruit rank: +2 for White Lions of Chrace units [U29] (own armies in the province*); Corruption: -3; Units: Great Eagle, Sisters of Avelorn, War Lions of Chrace, White Lions of Chrace; Conditions: not for Avelorn |

### Elven Craftsman to Elven Fairground

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Elven Craftsman | 1 | 1000 | 1 | Income generated: 100; Elven Trinkets resource production: 6 chests; When Control is 75 or more: Income generated: 50 |
| Elven Artisan | 2 | 1500 | 2 | Income generated: 200; Elven Trinkets resource production: 8 chests; When Control is 75 or more: Income generated: 100 |
| Elven Fairground | 3 | 2000 | 3 | Income generated: 300; Elven Trinkets resource production: 12 chests; When Control is 75 or more: Income generated: 150 |

### Archive to Tower of Mages

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Archive | 3 | 4000 | 4 | Unlocks Hero recruitment: Mage (local province*); Cannot be constructed in minor settlements; Only Order of Loremasters: Scrolls of Knowledge: +2 per turn (faction*); Units: Oceanids |
| Grand Repository | 4 | 6000 | 5 | Hero capacity: +1 for Loremasters of Hoeth & Hero capacity: +1 for Mages & Research rate: +4 (faction*); Unlocks Hero recruitment: Loremaster of Hoeth & Unlocks Hero recruitment: Mage & Hero recruit rank: +2 for Mages (local province*); Only Order of Loremasters: Scrolls of Knowledge: +4 per turn (faction*); Units: Oceanids, Sea Elemental, Swordmasters of Hoeth; Garrison: 1 Mage (High) |
| Tower of Mages | 5 | 12000 | 6 | Hero capacity: +1 for Loremasters of Hoeth & Hero capacity: +1 for Mages & Research rate: +8 (faction*); Unlocks Hero recruitment: Loremaster of Hoeth & Unlocks Hero recruitment: Mage & Hero recruit rank: +4 for Loremasters of Hoeth & Hero recruit rank: +4 for Mages (local province*); Only Order of Loremasters: Scrolls of Knowledge: +8 per turn (faction*); Units: Merwyrm, Oceanids, Sea Elemental, Swordmasters of Hoeth; Garrison: 1 Mage (High) |

### Plaza to Amphitheatre

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Plaza | 1 | 1500 | 1 | Influence: +1 per turn (faction*); Income generated: 60; When Control is 75 or more: Income generated: 30; Control: +2 (local province*) |
| Colonnade | 2 | 2000 | 2 | Influence: +2 per turn (faction*); Income generated: 90; When Control is 75 or more: Income generated: 45; Control: +3 (local province*) |
| Promenade | 3 | 2500 | 3 | Influence: +3 per turn (faction*); When Control is 75 or more: Influence: +1 per turn (faction*); Income generated: 120; When Control is 75 or more: Income generated: 60; Control: +5 (local province*) |
| Theatre | 4 | 4000 | 4 | Influence: +4 per turn (faction*); When Control is 75 or more: Influence: +2 per turn (faction*); Income generated: 180; When Control is 75 or more: Income generated: 90; Control: +8 (local province*) |
| Amphitheatre | 5 | 5000 | 5 | Influence: +5 per turn (faction*); When Control is 75 or more: Influence: +3 per turn (faction*); Income generated: 240; When Control is 75 or more: Income generated: 120; Control: +12 (local province*) |

### Elven Workshop to Ithilmar Smith

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Elven Workshop | 2 | 3000 | 3 | Local recruitment capacity: +1 (local province*); Units: Eagle Claw Bolt Throwers, Ithilmar Chariots |
| Elven Forge | 3 | 4000 | 4 | Local recruitment capacity: +1 (local province*); Units: Eagle Claw Bolt Throwers, Ithilmar Chariots, Lothern Skycutters, Tiranoc Chariots |
| Ithilmar Smith | 4 | 6000 | 5 | Local recruitment capacity: +2 (local province*); Units: Eagle Claw Bolt Throwers, Ithilmar Chariots, Lion Chariots of Chrace, Lothern Skycutters, Lothern Skycutters (Bolt Throwers), Tiranoc Chariots |

### Grazing Meadows to Farrier

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Grazing Meadows | 2 | 2000 | 2 | Units: Ellyrian Reaver Archers, Ellyrian Reavers |
| Farrier | 3 | 3000 | 3 | Units: Ellyrian Reaver Archers, Ellyrian Reavers, Silver Helms, Silver Helms (Shields) |

### Shrine of Asuryan to Sanctuary of Asuryan

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Shrine of Asuryan | 3 | 4000 | 4 | Corruption: -6; Units: Flamespyre Phoenix |
| Temple of Asuryan | 4 | 6000 | 5 | Corruption in adjacent provinces: -1 (local province*); Corruption: -8; Units: Flamespyre Phoenix, Frostheart Phoenix, Phoenix Guard |
| Sanctuary of Asuryan | 5 | 12000 | 6 | Corruption in adjacent provinces: -2 (local province*); Corruption: -10; Units: Arcane Phoenix, Flamespyre Phoenix, Frostheart Phoenix, Phoenix Guard |
