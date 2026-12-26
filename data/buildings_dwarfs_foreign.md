# Dwarfs: outposts and buildings in other settlements

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Tier = tier the main settlement building needs. Cost in gold before discounts. Settlement buildings have no tier, their own level is the tier.
Unit lists such as [U4]: `skills_dwarfs_lookup.md` for [U1] to [U31], `lookup_dwarfs_groups.md` for higher numbers. A star, as in (faction*), marks a scope the game does not print.
`[T]` for the whole file: only the game tables, there is no second source for buildings.
Effects that can never happen for a Dwarf faction in Immortal Empires are left out. Special settlements, as the game lists them: Altdorf, Castle Drakenhof, Couronne, Erengrad, Hell Pit, Hexoatl, Itza, Karak Eight Peaks, Karaz-a-Karak, Khemri, Kislev, Lothern, Massif Orcal, Miragliano, Naggarond, Praag, Sartosa, Skavenblight, The Awakening, The Galleon's Graveyard.

### Underway Lookouts to Lookout Camps

Every level: Hidden armies will be visible (armies in region).

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Underway Lookouts | 2 | 2500 | 2 | Chance of a plague spreading: -50%; Plague duration: -1 turns; Plague immunity duration: 1 turns; Corruption: -3; Control: +3 (local province*) |
| Lookout Posts | 3 | 3000 | 4 | Chance of a plague spreading: -50%; Plague duration: -1 turns; Plague immunity duration: 2 turns; Corruption: -4; Control: +3 (local province*) |
| Lookout Camps | 4 | 4000 | 5 | Chance of a plague spreading: -50%; Plague duration: -1 turns; Plague immunity duration: 3 turns; Corruption in adjacent provinces: -2 & Corruption: -5 & Control: +3 (local province*) |

### Dwarf Outpost to Dwarf Colony

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Dwarf Outpost | 1 | 2000 | 3 | Provides allied recruitment of a selection of units from the faction's local recruitment; Enables the recruitment of Allied units; Allied recruitment is expensive outside of friendly territory; Casualty replenishment rate: +2% (own and enemy armies in region); Garrison: 2 Miners (Blasting Charges), 1 Quarrellers |
| Dwarf District | 2 | 4000 | 4 | Provides allied recruitment of a selection of units from the faction's global recruitment; Enables the recruitment of Allied units; Allied recruitment is expensive outside of friendly territory; Casualty replenishment rate: +3% (armies in region); Garrison: 1 Miners (Blasting Charges), 1 Quarrellers, 1 Dwarf Warriors (Great Weapons) |
| Dwarf Colony | 3 | 6000 | 5 | Provides allied recruitment of a selection of units from the faction's global recruitment; Enables the recruitment of Allied units; Allied recruitment cost outside friendly territory: -50%; Casualty replenishment rate: +4% (armies in region); Garrison: 1 Dwarf Warriors (Great Weapons), 1 Flame Cannons, 1 Quarrellers |

### Rat Catchers to Sewer Patrols

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Rat Catchers | 1 | 200 | 1 | Prevents the Vermintide Under-Empire from spreading to this region (while this building is present); Income from all buildings: -5% (local province); Control: -2 (local province*) |
| Well-Placed Explosives | 2 | 500 | 1 | Any Under-Cities present within this province will be destroyed; Prevents the Vermintide Under-Empire from spreading to any region in this province for 20 turns; This settlement will be razed and then cannot be occupied again for 20 turns |
| Raid the Under-City | 2 | 500 | 1 | Any Under-Cities present within this province will be destroyed; Prevents the Vermintide Under-Empire from spreading to any region in this province for 13 turns; Building will be removed upon completion; A Vermintide army will assault this settlement |
| Sewer Patrols | 2 | 500 | 2 | Prevents the Vermintide Under-Empire from spreading to any region in this province (while this building is present); Income from all buildings: -10% (local province); Control: -5 (local province*) |
