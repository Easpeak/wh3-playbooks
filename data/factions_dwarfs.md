# Dwarfs: factions, start position and victory conditions

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Unit lists such as [U4]: `skills_dwarfs_lookup.md` for [U1] to [U31], `lookup_dwarfs_groups.md` for higher numbers.
Victory conditions are read from the campaign script `victory_objectives_config.lua`. `[T]` for the whole file: one source.

## Every Dwarf faction

Magic item drop chance from battle: -12% (all armies*); Income from post-battle loot: -60% (faction*); Battering rams: +1 per siege item constructed & Siege towers: +2 per siege item constructed (all armies)

## Malakai Makaisson: Masters of Innovation

| Start, turn 1 | Value |
|---|---|
| Settlements | Kraka Drak (Gianthome Mountains, Mountain climate, province capital) |
| Treasury | 5000 |
| At war with | Maggoth Kin |
| Treaties and contacts | The Ice Court (non-aggression pact), Ursun Revivalists (non-aggression pact) |
| Script change for the player | the army of Maggoth Kin gets Nurglings, Plaguebearers of Nurgle, Plaguebearers of Nurgle |

The starting army is not in the tables. It needs a screenshot from turn 1.

**Lord effect "Slayer Engineer Extraordinaire"** (faction, from the first turn): Recruit rank: +3 & Upkeep: -15% for Artillery and Flying War Machine units [U17] (all armies); Has access to Malakai's Adventures, enabling powerful War Machine and Artillery modifications and unique Legendary Battles & Starts campaign with control of Gotrek & Felix (faction*)

### Short victory

1. Complete 4 Legendary Battles in Malakai's Adventures.
2. Upgrade the Airship Frame to a Reinforced Airship Frame
3. Finish an Age of Reckoning in Gorm tier 2 times.
4. Construct landmark: The Silver Hall in Kraka Drak
5. Complete a Legendary Grudge

Reward: Travelling Reckoner: Oathgold from buildings: +30% (faction*); Workshop Assistant: Construction cost: -50% for Engineering and Guild Workshops building chains & Construction time: -1 for Engineering and Guild Workshops building chains (factionwide)

### Long victory

1. Achieve the Short Victory conditions.
2. Complete 3 Legendary Grudges.
3. Complete all Legendary Battles in Malakai's Adventures.
4. Spend 2000 Oathgold in the Forge

Reward: Conscription: Global recruitment duration: -1 turn for all units (all armies); Global recruitment capacity: +2 (faction*); A Reckoning Without End: +2 Grudge Settler unit capacity per army (faction*); 5000 Oathgold

### Climates

| Suitability | Climates |
|---|---|
| Suitable | Frozen, Mountain, Savannah, Wasteland |
| Unsuitable | Desert, Temperate |
| Uninhabitable | Chaotic, Island, Jungle, Magical forest, Ocean |

## Thorgrim Grudgebearer: Karaz-a-Karak

| Start, turn 1 | Value |
|---|---|
| Settlements | Karaz-a-Karak (The Silver Road, Mountain climate, province capital) |
| Treasury | 5000 |
| At war with | Bloody Spearz |
| Treaties and contacts | Barak Varr (military access, trade agreement, non-aggression pact), Reikland (non-aggression pact) |

The starting army is not in the tables. It needs a screenshot from turn 1.

**Lord effect "Age of Retribution"** (faction, from the first turn): All commandments have more powerful effects (all provinces*); High King Decrees: +1 & Can gain extra High King Decrees through some of Thorgrim's unique skills & Diplomatic relations: +20 with Dwarfs (faction*); Venerate the Ancestors commandment: additional -5 corruption reduction & Empower the Guilds commandment: additional 10 growth & High King's Tribute commandment: additional 5% income & Masters of Steel and Stone commandment: additional -15% to recruitment cost (all provinces); Recruit rank: +3 for Hammerers units [U27]; Upkeep: -15% for Longbeards and Hammerers units [U19] (all armies*)

### Short victory

1. Destroy Crooked Moon, Ironclaw Orcs (confederating them counts)
2. Finish an Age of Reckoning in Gorm tier 2 times.
3. Confederate 1 other Dwarf Legendary Lords.
4. Complete a Legendary Grudge
5. Construct landmark: Throne Hall of the High King in Karaz-a-Karak

Reward: Travelling Reckoner: Oathgold from buildings: +30% (faction*); New Age of Reckoning: Age of Reckoning cycle starts at progress: 40% (faction*)

### Long victory

1. Achieve the Short Victory conditions.
2. Complete 3 Legendary Grudges.
3. Construct Ornate Great Gate in Karak Eight Peaks or Skavenblight or Zharr-Naggrund
4. Spend 2000 Oathgold in the Forge
5. Win the quest battle The Great Book of Grudges
6. Confederate 2 other Dwarf Legendary Lords.

Reward: Conscription: Global recruitment duration: -1 turn for all units (all armies); Global recruitment capacity: +2 (faction*); A Reckoning Without End: +2 Grudge Settler unit capacity per army (faction*); 5000 Oathgold

### Climates

| Suitability | Climates |
|---|---|
| Suitable | Mountain, Savannah, Wasteland |
| Unsuitable | Desert, Frozen, Temperate |
| Uninhabitable | Chaotic, Island, Jungle, Magical forest, Ocean |

## Belegar Ironhammer: Clan Angrund

| Start, turn 1 | Value |
|---|---|
| Settlements | Zarakzil (The Vaults, Mountain climate) |
| Treasury | 6000 |
| At war with | Broken Nose, Crooked Moon Mutinous Gits |
| Treaties and contacts | Border Princes (non-aggression pact), Karak Hirn (military access, trade agreement, non-aggression pact) |

The starting army is not in the tables. It needs a screenshot from turn 1.

**Lord effect "Angrund Ancestry"** (faction, from the first turn): High King Decrees: +1 (faction*); Attribute: Vanguard Deployment during Underway battles & Unique building chain available at Karak Eight Peaks & Starts with four Clan Angrund ancestor Heroes & Upkeep: +50% until Karak Eight Peaks is recaptured & Leadership: +10 when laying siege or encircling (all armies*)

### Short victory

1. Control 1 of: Karak Eight Peaks
2. Complete a Legendary Grudge
3. Destroy Crooked Moon Mutinous Gits, Crooked Moon (confederating them counts)
4. Reach rank 60 accumulatively across Belegar and his Ancestor Heroes.
5. Finish an Age of Reckoning in Gorm tier 2 times.

Reward: Travelling Reckoner: Oathgold from buildings: +30% (faction*); Rightful Home: Growth: +30 (all provinces); Construction time: -1 for all buildings in Karak Eight Peaks (faction*); Upkeep: -10% (all armies)

### Long victory

1. Achieve the Short Victory conditions.
2. Complete 3 Legendary Grudges.
3. Spend 2000 Oathgold in the Forge
4. Construct landmark: Ancestor Tombs in Karak Eight Peaks
5. Construct Ornate Great Gate in Karak Eight Peaks or Skavenblight or Zharr-Naggrund

Reward: Conscription: Global recruitment duration: -1 turn for all units (all armies); Global recruitment capacity: +2 (faction*); A Reckoning Without End: +2 Grudge Settler unit capacity per army (faction*); 5000 Oathgold

### Climates

| Suitability | Climates |
|---|---|
| Suitable | Mountain, Savannah, Wasteland |
| Unsuitable | Desert, Frozen, Temperate |
| Uninhabitable | Chaotic, Island, Jungle, Magical forest, Ocean |

### Characters at the start

| Name | Type | Rank given by the script | Skills already taken |
|---|---|---|---|
| Belegar Ironhammer | Lord | 1 | - |
| King Lunn Ironhammer | Thane | 5 | Blade Master, Devastating Charge, Hard to Hit, Deadly Blade |
| Throni Ironbrow | Runesmith | 5 | Rune of Speed, Damping |
| Halkenhaf Stonebeard | Thane | 5 | Blade Master, Devastating Charge, Hard to Hit, Deadly Blade |
| Dramar Hammerfist | Engineer | 5 | Break Open the Casks!, Increase Mobility, Wound, Boost Income |

### Karak Eight Peaks

- Until Clan Angrund takes it for the first time ("Karak Eight Peaks"): Upkeep: +50% until Karak Eight Peaks is recaptured (all armies*); You do not control Karak Eight Peaks (faction*)
- While Clan Angrund holds it ("Karak Eight Peaks"): You are in control of Karak Eight Peaks (faction*)
- After it is lost again ("Karak Eight Peaks"): Control: -5 (all provinces); You do not control Karak Eight Peaks (faction*)
- Peace between Clan Angrund and Crooked Moon (Skarsnik) is switched off by the script. The Crooked Moon Mutinous Gits accept no diplomacy at all.

## What a climate does

A climate can stand in two rows, because it differs by lord. The table of the lord decides.

| Suitability | Climates | Effects |
|---|---|---|
| Suitable | Frozen, Mountain, Savannah, Wasteland | no effect |
| Unsuitable | Desert, Frozen, Temperate | Construction time: +50% for settlement buildings; Construction cost: +30% for all buildings; Income from all buildings: -15%; Control: -1 (local province*); Casualty replenishment rate: -8% (armies in region) |
| Uninhabitable | Chaotic, Island, Jungle, Ocean | Construction time: +100% for all buildings; Local Recruitment duration: +1 turn; Construction cost: +50% for all buildings; Income from all buildings: -50%; Growth: -7 & Control: -3 (local province*); Casualty replenishment rate: -15% (armies in region) |
| Uninhabitable | Magical forest | Construction time: +100% for all buildings; Construction time: +50% for settlement buildings; Local Recruitment duration: +1 turn; Construction cost: +50% for all buildings; Income from all buildings: -50%; Growth: -7 & Control: -3 (local province*); Casualty replenishment rate: -15% (armies in region) |
