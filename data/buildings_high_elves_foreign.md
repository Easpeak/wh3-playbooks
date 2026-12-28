# High Elves: outposts and buildings in other settlements

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Tier = tier the main settlement building needs. Cost in gold before discounts. Settlement buildings have no tier, their own level is the tier.
Unit lists such as [U4]: `skills_high_elves_lookup_1.md` to `skills_high_elves_lookup_2.md` for [U1] to [U47], `lookup_high_elves_groups.md` for higher numbers. A star, as in (faction*), marks a scope the game does not print.
`[T]` for the whole file: only the game tables, there is no second source for buildings.
Effects that can never happen for a High Elf faction in Immortal Empires are left out. Special settlements, as the game lists them: Altdorf, Castle Drakenhof, Couronne, Erengrad, Hell Pit, Hexoatl, Itza, Karak Eight Peaks, Karaz-a-Karak, Khemri, Kislev, Lothern, Massif Orcal, Miragliano, Naggarond, Praag, Sartosa, Skavenblight, The Awakening, The Galleon's Graveyard.

### City Tunnels to Blockaded Tunnels

Every level: Hidden armies will be visible (armies in region).

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| City Tunnels | 2 | 2000 | 2 | Chance of a plague spreading: -50%; Plague duration: -1 turns; Plague immunity duration: 1 turns; Corruption: -3; Control: +3 (local province*) |
| Tunnel Watchmen | 3 | 3000 | 4 | Chance of a plague spreading: -50%; Plague duration: -1 turns; Plague immunity duration: 2 turns; Corruption: -4; Control: +3 (local province*) |
| Blockaded Tunnels | 4 | 4000 | 5 | Chance of a plague spreading: -50%; Plague duration: -1 turns; Plague immunity duration: 3 turns; Corruption in adjacent provinces: -2 & Corruption: -5 & Control: +3 (local province*) |

### Rat Catchers to Sewer Patrols

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| Rat Catchers | 1 | 200 | 1 | Prevents the Vermintide Under-Empire from spreading to this region (while this building is present); Income from all buildings: -5% (local province); Control: -2 (local province*) |
| Well-Placed Explosives | 2 | 500 | 1 | Any Under-Cities present within this province will be destroyed; Prevents the Vermintide Under-Empire from spreading to any region in this province for 20 turns; This settlement will be razed and then cannot be occupied again for 20 turns |
| Raid the Under-City | 2 | 500 | 1 | Any Under-Cities present within this province will be destroyed; Prevents the Vermintide Under-Empire from spreading to any region in this province for 13 turns; Building will be removed upon completion; A Vermintide army will assault this settlement |
| Sewer Patrols | 2 | 500 | 2 | Prevents the Vermintide Under-Empire from spreading to any region in this province (while this building is present); Income from all buildings: -10% (local province); Control: -5 (local province*) |

### High Elf Outpost to High Elf Colony

| Building | Tier | Cost | Turns | Effects |
|---|---|---|---|---|
| High Elf Outpost | 1 | 2000 | 3 | Influence: +2 per turn (faction*); Provides allied recruitment of a selection of units from the faction's local recruitment; Enables the recruitment of Allied units; Allied recruitment is expensive outside of friendly territory; Casualty replenishment rate: +2% (own and enemy armies in region); Garrison: 3 Lothern Sea Guard (Shields) |
| High Elf District | 2 | 4000 | 4 | Influence: +4 per turn (faction*); Provides allied recruitment of a selection of units from the faction's global recruitment; Enables the recruitment of Allied units; Allied recruitment is expensive outside of friendly territory; Casualty replenishment rate: +3% (armies in region); Garrison: 2 Lothern Sea Guard (Shields), 1 Eagle Claw Bolt Throwers |
| High Elf Colony | 3 | 6000 | 5 | Influence: +5 per turn (faction*); Provides allied recruitment of a selection of units from the faction's global recruitment; Enables the recruitment of Allied units; Allied recruitment cost outside friendly territory: -50%; Casualty replenishment rate: +4% (armies in region); Garrison: 1 Eagle Claw Bolt Throwers, 1 Phoenix Guard, 1 Lothern Sea Guard (Shields) |
