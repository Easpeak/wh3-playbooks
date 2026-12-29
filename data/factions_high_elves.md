# High Elves: factions, start position and victory conditions

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Unit lists such as [U4]: `skills_high_elves_lookup_1.md` to `skills_high_elves_lookup_2.md` for [U1] to [U47], `lookup_high_elves_groups.md` for higher numbers.
Victory conditions are read from the campaign script `victory_objectives_config.lua`. `[T]` for the whole file: one source.

## Every High Elf faction

Battering rams: +1 per siege item constructed & Siege towers: +2 per siege item constructed (all armies); Sea Lanes journey duration: -1 turns & Underworld Sea travel time: -1 (factionwide); Allegiance points gained: +100% & Seductive influence: +250 required for complete seduction & Seductive influence: -5 per turn from race (faction*)

## Tyrion: Eataine

| Start, turn 1 | Value |
|---|---|
| Settlements | Lothern (Eataine, Island climate, province capital) |
| Treasury | 5000 |
| At war with | Cult of Excess |
| Treaties and contacts | Avelorn (non-aggression pact), High Elf Sea Patrol, Saphery |
| Script change for the player | Lothern Sea Guard (Shields) start with rank 3 |

The starting army is not in the tables. It needs a screenshot from turn 1.

**Lord effect "Majesty of Ulthuan"** (faction, from the first turn): Construction time: -100% for Shrine of Khaine building & Construction time: -50% for Shrine of Khaine building (all settlements*); Local Recruitment duration: -1 turn for Infantry and Cavalry units (minimum 1) [U91] (all provinces*); Diplomatic relations: +10 with High Elves & Champion of Ulthuan: Use Influence to carry out decisive campaign map actions and call upon special aid from High Elf alliances & Gains additional Influence from winning battles (doubled on Ulthuan) (faction*)

### Short victory

1. Destroy Cult of Excess, The Dreadfleet (confederating them counts)
2. Perform 10 Champion of Ulthuan actions.
3. Hold the Eataine Patron seat and fully upgrade it
4. Fully upgrade Lothern Port to Gates of Lothern in Lothern

Reward: items Highborn Baladeer (Influence: +15 per turn & Diplomatic relations: +40 with High Elves (faction*); Leadership: +12 (all units in army); Control: +2 (all provinces)), Diamond Guardian Phoenix (Passive ability: "Diamond Guardian Phoenix"; Ward save: +10%; Wound recovery time: -3 turns; Vigour loss reduction: -35%), Helm of Khaine (Attribute: Causes Fear; Attribute: Unbreakable; Physical resistance: 8%; Weapon strength: +15%; Melee attack: +4 (own army))

### Long victory

1. Achieve the Short Victory conditions.
2. Control 15 provinces, including: Eataine, Caledor, Tiranoc, Ellyrion, Nagarythe, Avelorn, Chrace, Cothique, Saphery, Northern Yvresse, Southern Yvresse, Eagle Gate, Griffon Gate, Unicorn Gate, Phoenix Gate
3. Confederate at least one other High Elf faction
4. Construct landmark: Court of the Phoenix King in Lothern
5. Perform 20 Champion of Ulthuan actions.
6. Destroy Cult of Pleasure, Naggarond (confederating them counts)

Reward: Conscription: Global recruitment duration: -1 turn for all units (all armies); Global recruitment capacity: +2 (faction*); Convergence of Blessings: Rite cooldown: -5 turn(s) for all Rites (faction*); 4000 influence

### Climates

| Suitability | Climates |
|---|---|
| Suitable | Frozen, Island, Savannah |
| Unsuitable | Jungle, Magical forest, Mountain, Temperate |
| Uninhabitable | Chaotic, Desert, Ocean, Wasteland |

## What a climate does

A climate can stand in two rows, because it differs by lord. The table of the lord decides.

| Suitability | Climates | Effects |
|---|---|---|
| Suitable | Frozen, Island, Savannah | no effect |
| Unsuitable | Jungle, Magical forest, Mountain, Temperate | Construction time: +50% for settlement buildings; Construction cost: +30% for all buildings; Income from all buildings: -15%; Control: -1 (local province*); Casualty replenishment rate: -8% (armies in region) |
| Uninhabitable | Chaotic, Desert, Ocean, Wasteland | Construction time: +100% for all buildings; Local Recruitment duration: +1 turn; Construction cost: +50% for all buildings; Income from all buildings: -50%; Growth: -7 & Control: -3 (local province*); Casualty replenishment rate: -15% (armies in region) |
