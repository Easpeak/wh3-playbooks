# High Elves: heroes

Game: Total War: WARHAMMER III, Vanilla, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_skills.py`. Do not edit by hand, run the script again.
Source: game database tables, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Read first: `skills_high_elves_shared_1.md` to `skills_high_elves_shared_3.md`. Unit lists such as [U4] and ability numbers: `skills_high_elves_lookup_1.md` to `skills_high_elves_lookup_2.md`.
Budget: 49 points by character rank 50. Skills marked auto cost nothing.

Characters: Caradryan, Handmaiden of the Everqueen, Handmaiden of the Everqueen (Avelorn), Handmaiden of the Everqueen (High Elf Sea Patrol), Loremaster of Hoeth, Loremaster of Hoeth (Knights of Caledor), Loremaster of Hoeth (Order of Loremasters), Mage (Beasts), Mage (Death), Mage (Death) (Yvresse), Mage (Fire), Mage (Fire) (Order of Loremasters), Mage (Heavens), Mage (Heavens) (Eataine), Mage (High), Mage (Life), Mage (Light), Mage (Light) (Avelorn), Mage (Metal), Mage (Metal) (Knights of Caledor), Mage (Shadows), Mage (Shadows) (Nagarythe), Mist Mage, Mist Mage (High Elf Sea Patrol), Mist Mage (Yvresse), Noble, Noble (Eataine), Noble (Nagarythe).

### Caradryan

Legendary Hero. 53 points on offer. Key: `wh3_dlc27_skill_node_set_hef_caradryan`

Starts with (0 points):

- **Servant of the Creator God**: Construction cost: -20% for Worship buildings (factionwide when on map); Upkeep: -25% for Phoenix Guard units [U27] (own army)
- Built in: When normally killed in action, this Hero will be wounded instead; Corruption: -2 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Barded Ithilmar Steed [f] 1 (auto 4), Ithilmar Chariot [b] 1 (auto 8), Ashtari 1 (auto 12), Asuryan's Haste 1 (R4), Ward of Asuryan 1 (R6), Keen Gaze 1 (R10), Fuelled by Flame 1 (R14) |
| Yellow | - | Captain of the Phoenix Guard 1 (R8) |
|  | Captain of the Phoenix Guard | Silent Focus 1, Devoted Guardians 1, Aura of Heat 1, Phoenix Rebirth 1 |
|  | 2 points in the group above | Mark of Asuryan 1 |
| Yellow | - | Weapon Master 1 |
|  | Weapon Master | Valour of Ages 2, Hard to Hit [b] 3, Blade Master [b] 3, Scarred Veteran [b] 3 |
|  | 4 points in the group above | Colossal Strike 1 |
|  | Colossal Strike | Wound-Maker [b] 3, Full Plate Armour [b] 3, Blade Shield [b] 3, Expeditious Endeavour [a] 2 |
|  | 4 points in the group above | Feint & Riposte 1 |
| Blue | - | Training 3 (R1/5/10), Cleanse Corruption 3 (R1/5/10), Assault Garrison 3 (R1/5/10), Wound 3 (R1/5/10), Assault Units 3 (R1/5/10), Specialist 3 |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Ithilmar Chariot [b] | 1 | auto 8 | Mount: Ithilmar Chariot |
| Ashtari | 1 | auto 12 | Mount: Ashtari |
| Asuryan's Haste | 1 | 4 | Melee defence: +5; Speed: +15% |
| Ward of Asuryan | 1 | 6 | Ward save: +10%; Ward save: +5% (accompanying Lord) |
| Keen Gaze | 1 | 10 | Enemy Hero action success chance: -25%; Campaign line of sight: +100% |
| Fuelled by Flame | 1 | 14 | Attribute: Perfect Vigour; Hit points: +10% |
| Captain of the Phoenix Guard | 1 | 8 | Ability: "Captain of the Phoenix Guard"; Upkeep: -10% for Melee infantry units [U38] (own army) |
| Silent Focus | 1 | - | Assault Units action: Additional 15% casualties inflicted; Cleanse Corruption action: Corruption is reduced by an additional 3; Corruption: -3 (local province); Campaign movement range: +10% (accompanying Lord) |
| Devoted Guardians | 1 | - | Recruit rank: +1 for Phoenix Guard units [U27] (all armies factionwide); Ward save: +10% for Phoenix Guard units [U27] (Hero's army) |
| Aura of Heat | 1 | - | Cooldown: -10% to Lore of Fire spells & Winds of Magic cost: -20% for Lore of Fire spells & Fire resistance: 15% (Hero's army) |
| Phoenix Rebirth | 1 | - | Casualty replenishment rate: +10% for Phoenix units [U39] (Hero's army); Phoenix Rebirth: 30% chance for destroyed Phoenix Guard and Phoenix units to be restored after battle [U40] (Hero's army); Wound recovery time: -2 turns |
| Mark of Asuryan | 1 | - | Effect range: +30% for "Mark of Asuryan"; Attribute: Unbreakable; Weapon strength: +10%; Enables magical attacks for Phoenix Guard units [U27] (Hero's army) |
| Scarred Veteran [b] | 3 | - | Hit points: +3%/+8%/+15% |
| Assault Garrison | 3 | 1/5/10 | Assault Garrison action: Additional 5%/15%/30% casualties inflicted |

### Handmaiden of the Everqueen

Hero (Handmaiden). 61 points on offer. Key: `wh2_dlc10_skill_node_set_hef_handmaiden`

Starts with (0 points):

- Built in: Growth: -10 (local enemy province); Growth: +10 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 13** |
| Yellow | - | standard line **Yellow 14** |
| Yellow | - | standard line **Yellow 15** |
| Yellow | - | standard line **Yellow 16** |
| Yellow | - | standard line **Yellow 17** |
| Blue | - | standard line **Blue 5** |

Choices that lock each other:

- pick one of Diplomat of the Everqueen / Protector of the Everqueen / Lieutenant of the Everqueen
- Tactful locks Protector of the Everqueen, Lieutenant of the Everqueen
- Forthcoming locks Protector of the Everqueen, Lieutenant of the Everqueen
- Discreet locks Protector of the Everqueen, Lieutenant of the Everqueen
- Iron Maidens locks Diplomat of the Everqueen, Lieutenant of the Everqueen
- Guardian [a] locks Diplomat of the Everqueen, Lieutenant of the Everqueen
- Entangle locks Diplomat of the Everqueen, Lieutenant of the Everqueen
- Elven Ranger locks Diplomat of the Everqueen, Protector of the Everqueen
- Bow Master [b] locks Diplomat of the Everqueen, Protector of the Everqueen
- Hawkish Precision locks Diplomat of the Everqueen, Protector of the Everqueen

### Handmaiden of the Everqueen (Avelorn)

Hero (Handmaiden). 61 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_avelorn_handmaiden_affinity`

Starts with (0 points):

- Built in: Growth: -10 (local enemy province); Growth: +10 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 13** |
| Yellow | - | standard line **Yellow 14** |
| Yellow | - | standard line **Yellow 15** |
| Yellow | - | standard line **Yellow 16** |
| Yellow | - | standard line **Yellow 17** |
| Blue | - | standard line **Blue 5** |

Choices that lock each other:

- pick one of Diplomat of the Everqueen / Protector of the Everqueen / Lieutenant of the Everqueen
- Tactful locks Protector of the Everqueen, Lieutenant of the Everqueen
- Forthcoming locks Protector of the Everqueen, Lieutenant of the Everqueen
- Discreet locks Protector of the Everqueen, Lieutenant of the Everqueen
- Iron Maidens locks Diplomat of the Everqueen, Lieutenant of the Everqueen
- Guardian [a] locks Diplomat of the Everqueen, Lieutenant of the Everqueen
- Entangle locks Diplomat of the Everqueen, Lieutenant of the Everqueen
- Elven Ranger locks Diplomat of the Everqueen, Protector of the Everqueen
- Bow Master [b] locks Diplomat of the Everqueen, Protector of the Everqueen
- Hawkish Precision locks Diplomat of the Everqueen, Protector of the Everqueen

### Handmaiden of the Everqueen (High Elf Sea Patrol)

Hero (Handmaiden). 61 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_aislinn_handmaiden_affinity`

Starts with (0 points):

- Built in: Growth: -10 (local enemy province); Growth: +10 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 13** |
| Yellow | - | standard line **Yellow 14** |
| Yellow | - | standard line **Yellow 15** |
| Yellow | - | standard line **Yellow 16** |
| Yellow | - | standard line **Yellow 17** |
| Blue | - | standard line **Blue 5** |

Choices that lock each other:

- pick one of Diplomat of the Everqueen / Protector of the Everqueen / Lieutenant of the Everqueen
- Tactful locks Protector of the Everqueen, Lieutenant of the Everqueen
- Forthcoming locks Protector of the Everqueen, Lieutenant of the Everqueen
- Discreet locks Protector of the Everqueen, Lieutenant of the Everqueen
- Iron Maidens locks Diplomat of the Everqueen, Lieutenant of the Everqueen
- Guardian [a] locks Diplomat of the Everqueen, Lieutenant of the Everqueen
- Entangle locks Diplomat of the Everqueen, Lieutenant of the Everqueen
- Elven Ranger locks Diplomat of the Everqueen, Protector of the Everqueen
- Bow Master [b] locks Diplomat of the Everqueen, Protector of the Everqueen
- Hawkish Precision locks Diplomat of the Everqueen, Protector of the Everqueen

### Loremaster of Hoeth

Hero. 76 points on offer. Key: `wh2_main_skill_node_set_hef_loremaster_of_hoeth`

Starts with (0 points):

- Built in: Spell: "Shem's Burning Gaze"
- Built in: Control: -1 (local enemy province); Control: +1 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 18** |
| Yellow | - | standard line **Yellow 19** |
| Yellow | - | standard line **Yellow 20** |
| Yellow | - | standard line **Yellow 21** |
| Blue | - | standard line **Blue 6** |

Choices that lock each other:

- pick one of Deflective Pattern / Chronicler's Wisdom / Sundry Skillset

### Loremaster of Hoeth (Knights of Caledor)

Hero. 76 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_imrik_loremaster_affinity`

Starts with (0 points):

- Built in: Spell: "Shem's Burning Gaze"
- Built in: Control: -1 (local enemy province); Control: +1 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 18** |
| Yellow | - | standard line **Yellow 19** |
| Yellow | - | standard line **Yellow 20** |
| Yellow | - | standard line **Yellow 21** |
| Blue | - | standard line **Blue 6** |

Choices that lock each other:

- pick one of Deflective Pattern / Chronicler's Wisdom / Sundry Skillset

### Loremaster of Hoeth (Order of Loremasters)

Hero. 76 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_order_of_loremasters_loremaster_affinity`

Starts with (0 points):

- Built in: Spell: "Shem's Burning Gaze"
- Built in: Control: -1 (local enemy province); Control: +1 (local province)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 18** |
| Yellow | - | standard line **Yellow 19** |
| Yellow | - | standard line **Yellow 20** |
| Yellow | - | standard line **Yellow 21** |
| Blue | - | standard line **Blue 6** |

Choices that lock each other:

- pick one of Deflective Pattern / Chronicler's Wisdom / Sundry Skillset

### Mage (Beasts)

Hero. 48 points on offer. Key: `wh2_dlc15_skill_node_set_hef_mage_beasts`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Wyssan's Wildform"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | Wyssan's Wildform [a] 2 |
|  | Wyssan's Wildform [a] | Flock of Doom [c] 3, Wild Heart 1, Pann's Impenetrable Pelt [b] 3, The Amber Spear [b] 3 |
|  | 4 points in the group above | Evasion 1 |
|  | Evasion | The Curse of Anraheir [b] 3, Transformation of Kadon [b] 2, Earthing 1, Magical Reserves 1 |
|  | 4 points in the group above | Arcane Conduit 1 |
| Blue | - | standard line **Blue 2** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Flock of Doom [c] | 3 | - | Spell: "Flock of Doom" (level 1 only); Overcast spell: "Flock of Doom Upgraded" (level 2); Cooldown: none/-30%/-50% to "Flock of Doom"; Miscast base chance: none/none/-15% for "Flock of Doom Upgraded"; Winds of Magic cost: none/none/-1 for "Flock of Doom"; Winds of Magic cost: none/none/-2 for "Flock of Doom Upgraded" |
| Pann's Impenetrable Pelt [b] | 3 | - | Spell: "Pann's Impenetrable Pelt" (level 1 only); Overcast spell: "Pann's Impenetrable Pelt Upgraded" (level 2); Cooldown: none/-30%/-50% to "Pann's Impenetrable Pelt"; Miscast base chance: none/none/-15% for "Pann's Impenetrable Pelt Upgraded"; Winds of Magic cost: none/none/-1 for "Pann's Impenetrable Pelt"; Winds of Magic cost: none/none/-2 for "Pann's Impenetrable Pelt Upgraded" |
| The Amber Spear [b] | 3 | - | Spell: "The Amber Spear" (level 1 only); Overcast spell: "The Amber Spear Upgraded" (level 2); Cooldown: none/-30%/-50% to "The Amber Spear"; Miscast base chance: none/none/-15% for "The Amber Spear Upgraded"; Winds of Magic cost: none/none/-2 for "The Amber Spear"; Winds of Magic cost: none/none/-2 for "The Amber Spear Upgraded" |
| The Curse of Anraheir [b] | 3 | - | Spell: "The Curse of Anraheir" (level 1 only); Overcast spell: "The Curse of Anraheir Upgraded" (level 2); Cooldown: none/-30%/-50% to "The Curse of Anraheir"; Miscast base chance: none/none/-15% for "The Curse of Anraheir Upgraded"; Winds of Magic cost: none/none/-2 for "The Curse of Anraheir"; Winds of Magic cost: none/none/-2 for "The Curse of Anraheir Upgraded" |
| Transformation of Kadon [b] | 2 | - | Spell: "Transformation of Kadon"; Winds of Magic cost: none/-6 for "Transformation of Kadon" |

### Mage (Death)

Hero. 48 points on offer. Key: `wh2_dlc15_skill_node_set_hef_mage_death`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Spirit Leech"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 35** |
| Blue | - | standard line **Blue 2** |

### Mage (Death) (Yvresse)

Hero. 48 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_yvresse_mage_death_affinity`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Spirit Leech"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 35** |
| Blue | - | standard line **Blue 2** |

### Mage (Fire)

Hero. 48 points on offer. Key: `wh2_dlc15_skill_node_set_hef_mage_fire`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Fireball"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 36** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 37** |
| Blue | - | standard line **Blue 2** |

### Mage (Fire) (Order of Loremasters)

Hero. 48 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_order_of_loremasters_mage_fire_affinity`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Fireball"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 36** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 37** |
| Blue | - | standard line **Blue 2** |

### Mage (Heavens)

Hero. 48 points on offer. Key: `wh2_dlc10_skill_node_set_hef_mage_heavens`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Harmonic Convergence"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 38** |
| Blue | - | standard line **Blue 2** |

### Mage (Heavens) (Eataine)

Hero. 48 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_eataine_mage_heavens_affinity`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Harmonic Convergence"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 38** |
| Blue | - | standard line **Blue 2** |

### Mage (High)

Hero. 49 points on offer. Key: `wh2_main_skill_node_set_hef_mage_high`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Apotheosis"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | Apotheosis [b] 2 |
|  | Apotheosis [b] | Shield of Saphery [a] 1, Hand of Glory [b] 3, Soul Quench [c] 3, Tempest [c] 3 |
|  | 4 points in the group above | Evasion 1 |
|  | Evasion | Arcane Unforging [b] 3, Fiery Convocation [b] 3, Earthing 1, Magical Reserves 1 |
|  | 4 points in the group above | Arcane Conduit 1 |
| Blue | - | standard line **Blue 2** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Hand of Glory [b] | 3 | - | Spell: "Hand of Glory" (level 1 only); Cooldown: none/-30%/-50% to "Hand of Glory"; Overcast spell: "Hand of Glory Upgraded" (level 2); Miscast base chance: none/none/-15% for "Hand of Glory Upgraded"; Winds of Magic cost: none/none/-1 for "Hand of Glory"; Winds of Magic cost: none/none/-2 for "Hand of Glory Upgraded" |
| Soul Quench [c] | 3 | - | Spell: "Soul Quench" (level 1 only); Cooldown: none/-30%/-50% to "Soul Quench"; Overcast spell: "Soul Quench Upgraded" (level 2); Miscast base chance: none/none/-15% for "Soul Quench Upgraded"; Winds of Magic cost: none/none/-2 for "Soul Quench"; Winds of Magic cost: none/none/-2 for "Soul Quench Upgraded" |
| Tempest [c] | 3 | - | Spell: "Tempest" (level 1 only); Cooldown: none/-30%/-50% to "Tempest"; Overcast spell: "Tempest Upgraded" (level 2); Miscast base chance: none/none/-15% for "Tempest Upgraded"; Winds of Magic cost: none/none/-2 for "Tempest"; Winds of Magic cost: none/none/-2 for "Tempest Upgraded" |
| Arcane Unforging [b] | 3 | - | Spell: "Arcane Unforging" (level 1 only); Cooldown: none/-30%/-50% to "Arcane Unforging"; Overcast spell: "Arcane Unforging Upgraded" (level 2); Miscast base chance: none/none/-15% for "Arcane Unforging Upgraded"; Winds of Magic cost: none/none/-2 for "Arcane Unforging"; Winds of Magic cost: none/none/-3 for "Arcane Unforging Upgraded" |
| Fiery Convocation [b] | 3 | - | Spell: "Fiery Convocation" (level 1 only); Cooldown: none/-30%/-50% to "Fiery Convocation"; Overcast spell: "Fiery Convocation Upgraded" (level 2); Miscast base chance: none/none/-15% for "Fiery Convocation Upgraded"; Winds of Magic cost: none/none/-3 for "Fiery Convocation"; Winds of Magic cost: none/none/-4 for "Fiery Convocation Upgraded" |

### Mage (Life)

Hero. 49 points on offer. Key: `wh2_main_skill_node_set_hef_mage_life`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Awakening of the Wood"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | Awakening of the Wood 2 |
|  | Awakening of the Wood | Life Bloom 1, Earth Blood [b] 3, Flesh to Stone [b] 3, Shield of Thorns [b] 3 |
|  | 4 points in the group above | Evasion 1 |
|  | Evasion | Regrowth [b] 3, The Dwellers Below [b] 3, Earthing 1, Magical Reserves 1 |
|  | 4 points in the group above | Arcane Conduit 1 |
| Blue | - | standard line **Blue 2** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Flesh to Stone [b] | 3 | - | Spell: "Flesh to Stone" (level 1 only); Overcast spell: "Flesh to Stone Upgraded" (level 2); Cooldown: none/-30%/-50% to "Flesh to Stone"; Miscast base chance: none/none/-15% for "Flesh to Stone Upgraded"; Winds of Magic cost: none/none/-1 for "Flesh to Stone"; Winds of Magic cost: none/none/-1 for "Flesh to Stone Upgraded" |
| Shield of Thorns [b] | 3 | - | Spell: "Shield of Thorns" (level 1 only); Overcast spell: "Shield of Thorns Upgraded" (level 2); Cooldown: none/-30%/-50% to "Shield of Thorns"; Miscast base chance: none/none/-15% for "Shield of Thorns Upgraded"; Winds of Magic cost: none/none/-2 for "Shield of Thorns"; Winds of Magic cost: none/none/-2 for "Shield of Thorns Upgraded" |
| Regrowth [b] | 3 | - | Spell: "Regrowth" (level 1 only); Overcast spell: "Regrowth Upgraded" (level 2); Cooldown: none/-30%/-50% to "Regrowth"; Miscast base chance: none/none/-15% for "Regrowth Upgraded"; Winds of Magic cost: none/none/-2 for "Regrowth"; Winds of Magic cost: none/none/-3 for "Regrowth Upgraded" |
| The Dwellers Below [b] | 3 | - | Spell: "The Dwellers Below" (level 1 only); Overcast spell: "The Dwellers Below Upgraded" (level 2); Cooldown: none/-30%/-50% to "The Dwellers Below"; Miscast base chance: none/none/-15% for "The Dwellers Below Upgraded"; Winds of Magic cost: none/none/-3 for "Dwellers Below"; Winds of Magic cost: none/none/-3 for "Dwellers Below Upgraded" |

### Mage (Light)

Hero. 49 points on offer. Key: `wh2_main_skill_node_set_hef_mage_light`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Shem's Burning Gaze"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 39** |
| Blue | - | standard line **Blue 2** |

### Mage (Light) (Avelorn)

Hero. 49 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_avelorn_mage_light_affinity`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Shem's Burning Gaze"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 39** |
| Blue | - | standard line **Blue 2** |

### Mage (Metal)

Hero. 49 points on offer. Key: `wh2_dlc15_skill_node_set_hef_mage_metal`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Searing Doom"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 40** |
| Blue | - | standard line **Blue 2** |

### Mage (Metal) (Knights of Caledor)

Hero. 49 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_imrik_mage_metal_affinity`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Searing Doom"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 40** |
| Blue | - | standard line **Blue 2** |

### Mage (Shadows)

Hero. 49 points on offer. Key: `wh2_dlc10_skill_node_set_hef_mage_shadows`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Melkoth's Mystifying Miasma"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 41** |
| Blue | - | standard line **Blue 2** |

### Mage (Shadows) (Nagarythe)

Hero. 49 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_nagarythe_mage_shadows_affinity`

Starts with (0 points):

- Built in: Corruption: -2 (local province)
- Built in: Spell: "Melkoth's Mystifying Miasma"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 41** |
| Blue | - | standard line **Blue 2** |

### Mist Mage

Hero. 52 points on offer. Key: `wh3_dlc27_skill_node_set_hef_mist_mage`

Starts with (0 points):

- Built in: Income from all buildings: -5% & Income from all buildings: +5% (local province)
- Built in: Spell: "Mathlann's Spite"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 22** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 23** |
| Yellow | - | standard line **Yellow 24** |
| Blue | - | standard line **Blue 7** |

### Mist Mage (High Elf Sea Patrol)

Hero. 52 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_aislinn_mist_mage_affinity`

Starts with (0 points):

- Built in: Income from all buildings: -5% & Income from all buildings: +5% (local province)
- Built in: Spell: "Mathlann's Spite"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 22** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 23** |
| Yellow | - | standard line **Yellow 24** |
| Blue | - | standard line **Blue 7** |

### Mist Mage (Yvresse)

Hero. 52 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_yvresse_mist_mage_affinity`

Starts with (0 points):

- Built in: Income from all buildings: -5% & Income from all buildings: +5% (local province)
- Built in: Spell: "Mathlann's Spite"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 22** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 23** |
| Yellow | - | standard line **Yellow 24** |
| Blue | - | standard line **Blue 7** |

### Noble

Hero. 62 points on offer. Key: `wh2_main_skill_node_set_hef_noble`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 25** |
| Yellow | - | standard line **Yellow 26** |
| Yellow | - | standard line **Yellow 27** |
| Yellow | - | standard line **Yellow 28** |
| Blue | - | standard line **Blue 8** |

Choices that lock each other:

- pick one of Guardian [b] / Magical Heirlooms / Spirited Presence
- pick one of Blade Stewardship / Reins Stewardship / Sky Stewardship
- pick one of Knowledge of High Elf Affairs / Knowledge of Man's Affairs / Knowledge of Lizardmen Affairs

### Noble (Eataine)

Hero. 62 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_eataine_noble_affinity`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 25** |
| Yellow | - | standard line **Yellow 26** |
| Yellow | - | standard line **Yellow 27** |
| Yellow | - | standard line **Yellow 28** |
| Blue | - | standard line **Blue 8** |

Choices that lock each other:

- pick one of Guardian [b] / Magical Heirlooms / Spirited Presence
- pick one of Blade Stewardship / Reins Stewardship / Sky Stewardship
- pick one of Knowledge of High Elf Affairs / Knowledge of Man's Affairs / Knowledge of Lizardmen Affairs

### Noble (Nagarythe)

Hero. 62 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc27_skill_node_set_hef_nagarythe_noble_affinity`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 25** |
| Yellow | - | standard line **Yellow 26** |
| Yellow | - | standard line **Yellow 27** |
| Yellow | - | standard line **Yellow 28** |
| Blue | - | standard line **Blue 8** |

Choices that lock each other:

- pick one of Guardian [b] / Magical Heirlooms / Spirited Presence
- pick one of Blade Stewardship / Reins Stewardship / Sky Stewardship
- pick one of Knowledge of High Elf Affairs / Knowledge of Man's Affairs / Knowledge of Lizardmen Affairs
