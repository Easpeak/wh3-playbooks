# Dwarfs: heroes

Game: Total War: WARHAMMER III, Vanilla, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_skills.py`. Do not edit by hand, run the script again.
Source: game database tables, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Read first: `skills_dwarfs_shared.md`. Unit lists such as [U4] and ability numbers: `skills_dwarfs_lookup.md`.
Budget: 49 points by character rank 50. Skills marked auto cost nothing.

Characters: Garagrim Ironfist, Dramar Hammerfist, Halkenhaf Stonebeard, Hans Valhirsson, King Lunn Ironhammer, Throni Ironbrow, Dragon Slayer, Master Engineer, Runesmith, Thane.

### Garagrim Ironfist

Legendary Hero. 59 points on offer. Key: `wh3_dlc25_skill_node_set_dwf_garagrim_ironfist`

Starts with (0 points):

- **Slayer's Son**: Ability: "Hurricane of Death"; Melee attack: +5 for all Slayer units [U16] (Hero's army)
- Built in: Control: -1 (local enemy province); Control: +1 (local province); When normally killed in action, this Hero will be wounded instead

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Deathblow 1, Resolute [b] 1 (R7), Relentless [b] 3 (R11), Rune of Grimnir 1 (R8) |
|  | Deathblow | Determined Deathblow 1 (auto 5) |
|  | Determined Deathblow | Extremely Daring Deathblow [b] 1 (auto 10) |
| Yellow | - | Slayer Oath 1 (R12) |
|  | Slayer Oath | Army of One, Slayer of Many [a] 1, Dutiful Leader 1, The War-mourner 1, Stubborn Defiance [b] 1 |
|  | 2 points in the group above | Slayer of Legend 1 |
| Yellow | - | standard line **Yellow 10** |
| Yellow | - | Blade Master [b] 1 |
|  | Blade Master [b] | Devastating Charge [b] 3, Hard to Hit [b] 3, Stubborn Defiance [c] 3, Ancestral Grudge [a] 2 |
|  | 4 points in the group above | Foe-Seeker 1 |
|  | Foe-Seeker | Wound-Maker [b] 3, Deadly Blade [b] 3, Scarred Veteran [b] 3, Blade Shield [b] 3 |
|  | 4 points in the group above | Deadly Onslaught 1 |
| Blue | - | standard line **Blue 4** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Extremely Daring Deathblow [b] | 1 | auto 10 | Replaces: "Deathblow"; Passive ability: "Extremely Daring Deathblow" |
| Slayer Oath | 1 | 12 | Construction cost: -25% for Slayer buildings (local province); Speed: +10% for Infantry units [U25] (Hero's army); Recruitment cost: -25% for Slayers, Giant Slayers, Slayer Pirates and Doomseekers units [U16] (Hero's army) |
| Dutiful Leader | 1 | - | Unit experience gain: +15% (Hero's army); Upkeep: -15% for Slayers, Giant Slayers, Slayer Pirates, Goblin Hewer and Doomseekers units [U16] (Hero's army) |
| The War-mourner | 1 | - | Passive ability: "The War-Mourner"; Weapon strength: +15% for Slayers, Giant Slayers, Slayer Pirates, Goblin Hewer and Doomseekers units [U16] (Hero's army) |
| Stubborn Defiance [b] | 1 | - | Melee defence: +5; Hit points: +10% |
| Slayer of Legend | 1 | - | Passive ability: "Slayer of Legend"; Armour-piercing weapon damage: +50 |

### Dramar Hammerfist

Unique Hero (Master Engineer). 57 points on offer. Key: `wh_dlc06_skill_node_set_dwf_master_engineer_ghost`

Starts with (0 points):

- Built in: Ability "Restock!"; Income from all buildings: -5% & Income from all buildings: +5% (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 11** |
| Yellow | - | Break Open the Casks! 1 |
|  | Break Open the Casks! | Requisition 3, Triangulation 3, Overseer 3, Sapper 3 |
|  | Triangulation and 4 points in the group above | Zhufbar 42-Pounders 2 |
| Yellow | - | standard line **Yellow 12** |
| Yellow | - | standard line **Yellow 13** |
| Blue | - | standard line **Blue 5** |

Choices that lock each other:

- pick one of Dead Eye / Grudge-Raker

### Halkenhaf Stonebeard

Unique Hero (Thane). 56 points on offer. Key: `wh_dlc06_skill_node_set_dwf_thane_ghost_2`

Starts with (0 points):

- Built in: Control: -1 (local enemy province); Control: +1 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 5** |
| Yellow | - | standard line **Yellow 6** |
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 7** |
| Blue | - | standard line **Blue 2** |

Choices that lock each other:

- pick one of Keeper of the Gate / Ironbeard / Wanderer

### Hans Valhirsson

Unique Hero (Great Axe Thane). 56 points on offer. Key: `wh2_dlc17_skill_node_set_dwf_thane_ghost_artifact`

Starts with (0 points):

- **Gazul's Favoured**: Attrition: -50% casualties suffered from Vampiric territory attrition (all units in army); Enemy Hero action success chance: -100%; Attribute: Unbreakable; Upkeep: -100%; Hero capacity: +1 for Thanes (faction*)
- Built in: Control: -1 (local enemy province); Control: +1 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Order of Guardians 1, Resolute [b] 1 (R7), Relentless [b] 3 (R11), Rune of Grimnir 1 (R8), Immortality [b] 1 (auto 20), Mentor [b] 3 (R30/40/50) |
| Yellow | - | standard line **Yellow 6** |
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 7** |
| Blue | - | standard line **Blue 2** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Order of Guardians | 1 | - | Melee attack: +10 when fighting against Undead factions; Weapon strength: +10% when fighting against Undead factions; Leadership: +4 when fighting against Undead factions (all units in army) |

### King Lunn Ironhammer

Unique Hero (Thane). 56 points on offer. Key: `wh_dlc06_skill_node_set_dwf_thane_ghost_1`

Starts with (0 points):

- Built in: Control: -1 (local enemy province); Control: +1 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 5** |
| Yellow | - | standard line **Yellow 6** |
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 7** |
| Blue | - | standard line **Blue 2** |

Choices that lock each other:

- pick one of Keeper of the Gate / Ironbeard / Wanderer

### Throni Ironbrow

Unique Hero (Runesmith). 62 points on offer. Key: `wh_dlc06_skill_node_set_dwf_runesmith_ghost`

Starts with (0 points):

- Built in: Rune Magic: "Rune of Speed"
- Built in: Corruption: -2 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 14** |
| Yellow | - | Ancestral Lineage 1 (R12) |
|  | Ancestral Lineage | Stubborn Mastery 1, Learned Intuition 1, Accomplished Runesmithing 1 |
|  | 3 points in the group above | Runemaster 1 |
| Yellow | - | standard line **Yellow 15** |
| Red | - | standard line **Red 2** |
| Blue | - | standard line **Blue 6** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Ancestral Lineage | 1 | 12 | Hit points: +5%; Weapon strength: +15% |

### Dragon Slayer

Hero. 59 points on offer. Key: `wh3_dlc25_skill_node_set_dwf_dragon_slayer`

Starts with (0 points):

- Built in: Control: -1 (local enemy province); Control: +1 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Deathblow 1, Ancestral Grudge [b] 1 (R4), Resolute [b] 1 (R7), Rune of Grimnir 1 (R8), Immortality [b] 1 (auto 20), Mentor [b] 3 (R30/40/50) |
|  | Deathblow | Determined Deathblow 1 (auto 5) |
|  | Determined Deathblow | Extremely Daring Deathblow [a] 1 (auto 10) |
| Yellow | - | Distinguished Slayer 1 (R12) |
|  | Distinguished Slayer | Army of One, Slayer of Many [b] 1, Vanquish Chaos 1, Big Game Slayer 1 |
|  | 2 points in the group above | Dragonsbane 1 |
| Yellow | - | standard line **Yellow 10** |
| Yellow | - | Blade Master [b] 1 |
|  | Blade Master [b] | Devastating Charge [b] 3, Hard to Hit [b] 3, Stubborn Defiance [c] 3, Deadly Blade [b] 3 |
|  | 4 points in the group above | Foe-Seeker 1 |
|  | Foe-Seeker | Wound-Maker [b] 3, Scarred Veteran [b] 3, Relentless [a] 2, Blade Shield [b] 3 |
|  | 4 points in the group above | Deadly Onslaught 1 |
| Blue | - | standard line **Blue 4** |

Choices that lock each other:

- pick one of Follower of Grimnir / Toughened Skin / Experienced Wanderer

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Army of One, Slayer of Many [b] | 1 | - | Passive ability: "Worthy Foe"; Attribute: Causes Fear |
| Vanquish Chaos | 1 | - | Weapon strength: +15% when fighting against Warriors of Chaos, Daemons of Chaos, Chaos Dwarfs and Norsca; Corruption: -2 (local province) |
| Big Game Slayer | 1 | - | Charge bonus: +30; Bonus vs Large: +15 |
| Dragonsbane | 1 | - | Ability: "Colossal Strike"; Weapon strength: +10% |

### Master Engineer

Hero. 57 points on offer. Key: `wh_main_skill_node_set_all_engineer`

Starts with (0 points):

- Built in: Ability "Restock!"; Income from all buildings: -5% & Income from all buildings: +5% (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 11** |
| Yellow | - | Break Open the Casks! 1 |
|  | Break Open the Casks! | Requisition 3, Triangulation 3, Overseer 3, Sapper 3 |
|  | 4 points in the group above | Zhufbar 42-Pounders 2 |
| Yellow | - | standard line **Yellow 12** |
| Yellow | - | standard line **Yellow 13** |
| Blue | - | standard line **Blue 5** |

Choices that lock each other:

- pick one of Dead Eye / Grudge-Raker

### Runesmith

Hero. 62 points on offer. Key: `wh_main_skill_node_set_all_runesmith`

Starts with (0 points):

- Built in: Rune Magic: "Rune of Speed"
- Built in: Corruption: -2 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 14** |
| Yellow | - | Runic Imbuement 1 (R12) |
|  | Runic Imbuement | Stubborn Mastery 1, Learned Intuition 1, Accomplished Runesmithing 1 |
|  | 3 points in the group above | Runemaster 1 |
| Yellow | - | standard line **Yellow 15** |
| Red | - | standard line **Red 2** |
| Blue | - | standard line **Blue 6** |

### Thane

Hero. 62 points on offer. Key: `wh2_main_skill_node_set_dwf_thane`

Starts with (0 points):

- Built in: Control: -1 (local enemy province); Control: +1 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 5** |
| Yellow | - | Fell-Handed Warrior 1 (R12) |
|  | Fell-Handed Warrior | Unfaltering 1, Dawi Authority 1, Inherited Arms 1 |
|  | 2 points in the group above | Revered Thane 1 |
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | Blade Master [b] 1 |
|  | Blade Master [b] | Devastating Charge [b] 3, Full Plate Armour [b] 3, Hard to Hit [b] 3, Deadly Blade [b] 3 |
|  | 4 points in the group above | Foe-Seeker 1 |
|  | Foe-Seeker | Wound-Maker [b] 3, Scarred Veteran [b] 3, Indomitable 3, Blade Shield [b] 3 |
|  | 4 points in the group above | Deadly Onslaught 1 |
| Blue | - | standard line **Blue 2** |

Choices that lock each other:

- pick one of Keeper of the Gate / Ironbeard / Wanderer

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Fell-Handed Warrior | 1 | 12 | Melee attack: +5; Weapon strength: +15% |
| Full Plate Armour [b] | 3 | - | Armour: +3/+8/+15 |
| Indomitable | 3 | - | Leadership: +4/+8/+12 |
