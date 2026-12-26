# High Elves: lords, part 3 of 3

Game: Total War: WARHAMMER III, Vanilla, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_skills.py`. Do not edit by hand, run the script again.
Source: game database tables, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Read first: `skills_high_elves_shared_1.md` to `skills_high_elves_shared_3.md`. Unit lists such as [U4] and ability numbers: `skills_high_elves_lookup_1.md` to `skills_high_elves_lookup_2.md`.
Budget: 49 points by character rank 50. Skills marked auto cost nothing.

Characters: Alarielle the Radiant, Alith Anar, Eltharion the Grim, Imrik, Sea Lord Aislinn, Teclis, Tyrion, Alastar the White Lion, Archmage (Beasts), Archmage (Death), Archmage (Fire), Archmage (Fire) (Knights of Caledor), Archmage (Heavens), Archmage (Heavens) (Order of Loremasters), Archmage (High), Archmage (Life), Archmage (Life) (Avelorn), Archmage (Light), Archmage (Metal), Archmage (Shadows), Prince, Prince (Eataine), Prince (Yvresse), Princess, Princess (Nagarythe), Sea Helm (High Elf Sea Patrol), Sea Helm (High Elf Sea Patrol), Sea Helm (High Elf Sea Patrol), Sea Helm (High Elf Sea Patrol), Sea Helm (High Elf Sea Patrol), Sea Helm (High Elf Sea Patrol), Sea Helm (sea_helm).
This part: Archmage (Life) to Sea Helm (sea_helm).

### Archmage (Life)

Lord. 87 points on offer. Key: `wh2_dlc15_skill_node_set_hef_archmage_life`

Starts with (0 points):

- **Conduit haver**: Passive ability: "Arcane Conduit"
- Built in: Spell: "Awakening of the Wood"; Spell: "Earth Blood"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 5** |
| Yellow | - | standard line **Yellow 4** |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 31** |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

Choices that lock each other:

- pick one of Dedicated to Asuryan / Dedicated to Hoeth / Dedicated to Vaul / Dedicated to Kurnous / Dedicated to Isha / Dedicated to Addaioth / Dedicated to Mathlann / Dedicated to Hukon

### Archmage (Life) (Avelorn)

Lord. 87 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_avelorn_archmage_life_affinity`

Starts with (0 points):

- **Conduit haver**: Passive ability: "Arcane Conduit"
- Built in: Spell: "Awakening of the Wood"; Spell: "Earth Blood"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 5** |
| Yellow | - | standard line **Yellow 4** |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 31** |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

Choices that lock each other:

- pick one of Dedicated to Asuryan / Dedicated to Hoeth / Dedicated to Vaul / Dedicated to Kurnous / Dedicated to Isha / Dedicated to Addaioth / Dedicated to Mathlann / Dedicated to Hukon

### Archmage (Light)

Lord. 87 points on offer. Key: `wh2_dlc15_skill_node_set_hef_archmage_light`

Starts with (0 points):

- **Conduit haver**: Passive ability: "Arcane Conduit"
- Built in: Spell: "Pha's Protection"; Spell: "Shem's Burning Gaze"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 5** |
| Yellow | - | standard line **Yellow 4** |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | Shem's Burning Gaze 2 |
|  | Shem's Burning Gaze | Exorcism 1, Pha's Protection [a] 2, Light of Battle [a] 2, Net of Amyntok [a] 2 |
|  | 4 points in the group above | Potential Energy 1 |
|  | Potential Energy | Banishment [a] 2, Birona's Timewarp [a] 2, Earthing 1, Magical Reserves 1 |
|  | 4 points in the group above | Greater Arcane Conduit 1 |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

Choices that lock each other:

- pick one of Dedicated to Asuryan / Dedicated to Hoeth / Dedicated to Vaul / Dedicated to Kurnous / Dedicated to Isha / Dedicated to Addaioth / Dedicated to Mathlann / Dedicated to Hukon

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Light of Battle [a] | 2 | - | Overcast spell: "Light of Battle Upgraded"; Cooldown: -30%/-50% to "Light of Battle"; Spell: "Light of Battle" (level 1 only); Miscast base chance: none/-15% for "Light of Battle Upgraded"; Winds of Magic cost: none/-1 for "Light of Battle"; Winds of Magic cost: none/-2 for "Light of Battle Upgraded" |
| Birona's Timewarp [a] | 2 | - | Overcast spell: "Birona's Timewarp Upgraded"; Cooldown: -30%/-50% to "Birona's Timewarp"; Spell: "Birona's Timewarp" (level 1 only); Miscast base chance: none/-15% for "Birona's Timewarp Upgraded"; Winds of Magic cost: none/-2 for "Birona's Timewarp"; Winds of Magic cost: none/-3 for "Birona's Timewarp Upgraded" |

### Archmage (Metal)

Lord. 87 points on offer. Key: `wh2_dlc15_skill_node_set_hef_archmage_metal`

Starts with (0 points):

- **Conduit haver**: Passive ability: "Arcane Conduit"
- Built in: Spell: "Plague of Rust"; Spell: "Searing Doom"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 5** |
| Yellow | - | standard line **Yellow 4** |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | Searing Doom 2 |
|  | Searing Doom | Plague of Rust [a] 2, Metalshifting 1, Glittering Robe [a] 2, Gehenna's Golden Hounds [a] 2 |
|  | 4 points in the group above | Potential Energy 1 |
|  | Potential Energy | Transmutation of Lead [a] 2, Final Transmutation [a] 2, Earthing 1, Magical Reserves 1 |
|  | 4 points in the group above | Greater Arcane Conduit 1 |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

Choices that lock each other:

- pick one of Dedicated to Asuryan / Dedicated to Hoeth / Dedicated to Vaul / Dedicated to Kurnous / Dedicated to Isha / Dedicated to Addaioth / Dedicated to Mathlann / Dedicated to Hukon

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Plague of Rust [a] | 2 | - | Overcast spell: "Plague of Rust Upgraded"; Cooldown: -30%/-50% to "Plague of Rust"; Miscast base chance: none/-15% for "Plague of Rust Upgraded"; Winds of Magic cost: none/-1 for "Plague of Rust"; Winds of Magic cost: none/-1 for "Plague of Rust Upgraded" |
| Glittering Robe [a] | 2 | - | Overcast spell: "Glittering Robe Upgraded"; Cooldown: -30%/-50% to "Glittering Robe"; Spell: "Glittering Robe" (level 1 only); Miscast base chance: none/-15% for "Glittering Robe Upgraded"; Winds of Magic cost: none/-1 for "Glittering Robe"; Winds of Magic cost: none/-2 for "Glittering Robe Upgraded" |
| Gehenna's Golden Hounds [a] | 2 | - | Overcast spell: "Gehenna's Golden Hounds Upgraded"; Cooldown: -30%/-50% to "Gehenna's Golden Hounds"; Spell: "Gehenna's Golden Hounds" (level 1 only); Miscast base chance: none/-15% for "Gehenna's Golden Hounds Upgraded"; Winds of Magic cost: none/-2 for "Gehenna's Golden Hounds"; Winds of Magic cost: none/-3 for "Gehenna's Golden Hounds Upgraded" |
| Transmutation of Lead [a] | 2 | - | Overcast spell: "Transmutation of Lead Upgraded"; Cooldown: -30%/-50% to "Transmutation of Lead"; Spell: "Transmutation of Lead" (level 1 only); Miscast base chance: none/-15% for "Transmutation of Lead Upgraded"; Winds of Magic cost: none/-2 for "Transmutation of Lead"; Winds of Magic cost: none/-3 for "Transmutation of Lead Upgraded" |
| Final Transmutation [a] | 2 | - | Overcast spell: "Final Transmutation Upgraded"; Cooldown: -30%/-50% to "Final Transmutation"; Spell: "Final Transmutation" (level 1 only); Miscast base chance: none/-15% for "Final Transmutation Upgraded"; Winds of Magic cost: none/-2 for "Final Transmutation"; Winds of Magic cost: none/-4 for "Final Transmutation Upgraded" |

### Archmage (Shadows)

Lord. 87 points on offer. Key: `wh2_dlc15_skill_node_set_hef_archmage_shadows`

Starts with (0 points):

- **Conduit haver**: Passive ability: "Arcane Conduit"
- Built in: Spell: "The Enfeebling Foe"; Spell: "Melkoth's Mystifying Miasma"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 5** |
| Yellow | - | standard line **Yellow 4** |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | Melkoth's Mystifying Miasma [a] 2 |
|  | Melkoth's Mystifying Miasma [a] | Smoke & Mirrors 1, The Enfeebling Foe [a] 2, The Withering [a] 2, The Penumbral Pendulum [a] 2 |
|  | 4 points in the group above | Potential Energy 1 |
|  | Potential Energy | Pit of Shades [a] 2, Okkam's Mindrazor [a] 2, Earthing 1, Magical Reserves 1 |
|  | 4 points in the group above | Greater Arcane Conduit 1 |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

Choices that lock each other:

- pick one of Dedicated to Asuryan / Dedicated to Hoeth / Dedicated to Vaul / Dedicated to Kurnous / Dedicated to Isha / Dedicated to Addaioth / Dedicated to Mathlann / Dedicated to Hukon

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| The Enfeebling Foe [a] | 2 | - | Overcast spell: "The Enfeebling Foe Upgraded"; Cooldown: -30%/-50% to "The Enfeebling Foe"; Miscast base chance: none/-15% for "The Enfeebling Foe Upgraded"; Winds of Magic cost: none/-1 for "The Enfeebling Foe"; Winds of Magic cost: none/-2 for "The Enfeebling Foe Upgraded" |
| The Withering [a] | 2 | - | Overcast spell: "The Withering Upgraded"; Cooldown: -30%/-50% to "The Withering"; Spell: "The Withering" (level 1 only); Miscast base chance: none/-15% for "The Withering Upgraded"; Winds of Magic cost: none/-1 for "The Withering"; Winds of Magic cost: none/-2 for "The Withering Upgraded" |
| The Penumbral Pendulum [a] | 2 | - | Overcast spell: "The Penumbral Pendulum Upgraded"; Cooldown: -30%/-50% to "The Penumbral Pendulum"; Spell: "The Penumbral Pendulum" (level 1 only); Miscast base chance: none/-15% for "The Penumbral Pendulum Upgraded"; Winds of Magic cost: none/-2 for "The Penumbral Pendulum"; Winds of Magic cost: none/-3 for "The Penumbral Pendulum Upgraded" |
| Pit of Shades [a] | 2 | - | Overcast spell: "Pit of Shades Upgraded"; Cooldown: -30%/-50% to "Pit of Shades"; Spell: "Pit of Shades" (level 1 only); Miscast base chance: none/-15% for "Pit of Shades Upgraded"; Winds of Magic cost: none/-3 for "Pit of Shades"; Winds of Magic cost: none/-3 for "Pit of Shades Upgraded" |
| Okkam's Mindrazor [a] | 2 | - | Overcast spell: "Okkam's Mindrazor Upgraded"; Cooldown: -30%/-50% to "Okkam's Mindrazor"; Spell: "Okkam's Mindrazor" (level 1 only); Miscast base chance: none/-15% for "Okkam's Mindrazor Upgraded"; Winds of Magic cost: none/-2 for "Okkam's Mindrazor"; Winds of Magic cost: none/-3 for "Okkam's Mindrazor Upgraded" |

### Prince

Lord. 90 points on offer. Key: `wh2_main_skill_node_set_hef_prince`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 10** |
| Yellow | - | standard line **Yellow 11** |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 12** |
| Red | - | standard line **Red 2** |
| Blue | - | standard line **Blue 3** |

Choices that lock each other:

- pick one of Dedicated to Asuryan / Dedicated to Hoeth / Dedicated to Vaul / Dedicated to Kurnous / Dedicated to Isha / Dedicated to Addaioth / Dedicated to Mathlann / Dedicated to Hukon

### Prince (Eataine)

Lord. 90 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_eataine_prince_affinity`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 10** |
| Yellow | - | standard line **Yellow 11** |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 12** |
| Red | - | standard line **Red 2** |
| Blue | - | standard line **Blue 3** |

Choices that lock each other:

- pick one of Dedicated to Asuryan / Dedicated to Hoeth / Dedicated to Vaul / Dedicated to Kurnous / Dedicated to Isha / Dedicated to Addaioth / Dedicated to Mathlann / Dedicated to Hukon

### Prince (Yvresse)

Lord. 90 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_yvresse_prince_affinity`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 10** |
| Yellow | - | standard line **Yellow 11** |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 12** |
| Red | - | standard line **Red 2** |
| Blue | - | standard line **Blue 3** |

Choices that lock each other:

- pick one of Dedicated to Asuryan / Dedicated to Hoeth / Dedicated to Vaul / Dedicated to Kurnous / Dedicated to Isha / Dedicated to Addaioth / Dedicated to Mathlann / Dedicated to Hukon

### Princess

Lord. 90 points on offer. Key: `wh2_main_skill_node_set_hef_princess`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 32** |
| Yellow | - | standard line **Yellow 33** |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 34** |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 3** |

Choices that lock each other:

- pick one of Dedicated to Asuryan / Dedicated to Hoeth / Dedicated to Vaul / Dedicated to Kurnous / Dedicated to Isha / Dedicated to Addaioth / Dedicated to Mathlann / Dedicated to Hukon

### Princess (Nagarythe)

Lord. 90 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_nagarythe_princess_affinity`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 32** |
| Yellow | - | standard line **Yellow 33** |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 34** |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 3** |

Choices that lock each other:

- pick one of Dedicated to Asuryan / Dedicated to Hoeth / Dedicated to Vaul / Dedicated to Kurnous / Dedicated to Isha / Dedicated to Addaioth / Dedicated to Mathlann / Dedicated to Hukon

### Sea Helm (High Elf Sea Patrol)

Lord. 88 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_aislinn_sea_helm_affinity`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Great Eagle [c] 1 (auto 8), Skycutter Chariot [b] 1 (auto 12), Leviathan Slayer 1 (R9), Ward of Loec 1 (R8), Ward of Hoeth 1 (R8), Army of Renown 3 (auto 10/20/30), Immortality [a] 1 (auto 20), Mentor [a] 3 (R30/40/50) |
| Yellow | - | standard line **Yellow 6** |
| Yellow | - | standard line **Yellow 7** |
| Yellow | - | standard line **Yellow 8** |
| Red | - | standard line **Red 3** |
| Blue | - | standard line **Blue 1** |

Choices that lock each other:

- pick one of War by Wealth / Revered Tactician
- pick one of Dedicated to Mathlann / Dedicated to Isha / Dedicated to Addaioth

### Sea Helm (High Elf Sea Patrol)

Lord (Dragonship Admiral). 88 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_dragonship_admiral_1`

Starts with (0 points):

- **Master Wayfinder**: Enable sea-based attacks on port settlements (Lord's army); Campaign movement range: +15% (this force and all forces in circle of influence)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 9** |
| Yellow | - | standard line **Yellow 6** |
| Yellow | - | standard line **Yellow 7** |
| Yellow | - | standard line **Yellow 8** |
| Red | - | standard line **Red 3** |
| Blue | - | standard line **Blue 4** |

Choices that lock each other:

- pick one of War by Wealth / Revered Tactician
- pick one of Dedicated to Mathlann / Dedicated to Isha / Dedicated to Addaioth

### Sea Helm (High Elf Sea Patrol)

Lord (Dragonship Admiral). 88 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_dragonship_admiral_2`

Starts with (0 points):

- **Preserver of the Asur**: Enable sea-based attacks on port settlements (Lord's army); Casualty replenishment rate: +10% (this force and all forces in circle of influence)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 9** |
| Yellow | - | standard line **Yellow 6** |
| Yellow | - | standard line **Yellow 7** |
| Yellow | - | standard line **Yellow 8** |
| Red | - | standard line **Red 3** |
| Blue | - | standard line **Blue 4** |

Choices that lock each other:

- pick one of War by Wealth / Revered Tactician
- pick one of Dedicated to Mathlann / Dedicated to Isha / Dedicated to Addaioth

### Sea Helm (High Elf Sea Patrol)

Lord (Dragonship Admiral). 88 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_dragonship_admiral_3`

Starts with (0 points):

- **Vortex Attunement**: Enable sea-based attacks on port settlements (Lord's army); Winds of Magic power reserve capacity: +10 (this force and all forces in circle of influence)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 9** |
| Yellow | - | standard line **Yellow 6** |
| Yellow | - | standard line **Yellow 7** |
| Yellow | - | standard line **Yellow 8** |
| Red | - | standard line **Red 3** |
| Blue | - | standard line **Blue 4** |

Choices that lock each other:

- pick one of War by Wealth / Revered Tactician
- pick one of Dedicated to Mathlann / Dedicated to Isha / Dedicated to Addaioth

### Sea Helm (High Elf Sea Patrol)

Lord (Dragonship Admiral). 88 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_dragonship_admiral_4`

Starts with (0 points):

- **Expert Quartermaster**: Enable sea-based attacks on port settlements (Lord's army); Upkeep: -10% (this force and all forces in circle of influence)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 9** |
| Yellow | - | standard line **Yellow 6** |
| Yellow | - | standard line **Yellow 7** |
| Yellow | - | standard line **Yellow 8** |
| Red | - | standard line **Red 3** |
| Blue | - | standard line **Blue 4** |

Choices that lock each other:

- pick one of War by Wealth / Revered Tactician
- pick one of Dedicated to Mathlann / Dedicated to Isha / Dedicated to Addaioth

### Sea Helm (High Elf Sea Patrol)

Lord (Dragonship Admiral). 89 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_dragonship_admiral_5`

Starts with (0 points):

- **Starwood Star**: Enable sea-based attacks on port settlements (Lord's army); Campaign movement range: +5% & Upkeep: -5% & Ward save: +10% (this force and all forces in circle of influence)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 9** |
| Yellow | - | standard line **Yellow 6** |
| Yellow | - | standard line **Yellow 7** |
| Yellow | - | Trident Techniques 1 |
|  | Trident Techniques | Valour of Ages 2, Hard to Hit [b] 3, Trident Mastery 2, Indomitable [a] 2 |
|  | 4 points in the group above | Foe-Seeker 1 |
|  | Foe-Seeker | Wound-Maker [a] 2, Full Plate Armour [a] 2, Blade Shield [a] 2, Expeditious Endeavour [a] 2 |
|  | 4 points in the group above | Quicksilver Strike 1 |
| Red | - | standard line **Red 3** |
| Blue | - | standard line **Blue 4** |

Choices that lock each other:

- pick one of War by Wealth / Revered Tactician
- pick one of Dedicated to Mathlann / Dedicated to Isha / Dedicated to Addaioth

### Sea Helm (sea_helm)

Lord. 88 points on offer. Key: `wh3_dlc27_skill_node_set_hef_sea_helm`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Great Eagle [c] 1 (auto 8), Skycutter Chariot [b] 1 (auto 12), Leviathan Slayer 1 (R9), Ward of Loec 1 (R8), Ward of Hoeth 1 (R8), Soldiers of Renown 3 (auto 10/20/30), Immortality [a] 1 (auto 20), Mentor [a] 3 (R30/40/50) |
| Yellow | - | standard line **Yellow 6** |
| Yellow | - | standard line **Yellow 7** |
| Yellow | - | standard line **Yellow 8** |
| Red | - | standard line **Red 3** |
| Blue | - | standard line **Blue 1** |

Choices that lock each other:

- pick one of War by Wealth / Revered Tactician
- pick one of Dedicated to Mathlann / Dedicated to Isha / Dedicated to Addaioth
