# Gotrek, Felix and Ulrika

Game: Total War: WARHAMMER III, Vanilla, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_skills.py`. Do not edit by hand, run the script again.
Source: game database tables, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Several races can use these characters. This file stands alone.
Budget: 49 points by character rank 50. Skills marked auto cost nothing.

## How to read these files

- **Points** is the most you can put into a skill: 1, 2 or 3.
- **Effect** with slashes is the total at 1, 2 and 3 points, not the gain per point. `none` means that level does not have it.
- **Rank** or `R8` means available from character rank 8. `auto 10` means free at rank 10, no point needed.
- **Needs** follows the game: "4 points in the group above" means 4 points spent in the row directly above it.
- In **Effect**, `;` separates independent effects. `&` joins stats that share the same units and scope.
- `[a]`, `[b]` separate different skills that share one in-game name. The letters are not in the game.
- Round brackets such as (Lord's army) give the scope. A star, as in (own army*), means the game does not print that scope and it comes from the table. No scope means the character only.
- `[T]` means found in the game tables only. `[CHECK]` means the tables and the planner disagree. No mark means both agree.

### Gotrek (Legendary Lord)

Legendary Lord. 60 points on offer. Tree order not on the planner [T]. Key: `wh3_dlc29_skill_node_neu_gotrek_lord`

Starts with (0 points):

- **Surviving Slayer**: Passive ability: "Heroic Fortitude"; Melee Defence: +5 when in an army with Felix (own army*)
- Built in: Income from all buildings: -5% & Income from all buildings: +5% (local province); When normally killed in action, this Hero will be wounded instead

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 4** |
| Blue | - | standard line **Blue 1** |

### Felix

Legendary Hero. 56 points on offer. Key: `wh2_pro08_skill_node_neu_felix`

Starts with (0 points):

- **Rememberer**: Passive ability: "Blood Oath"; Melee Attack: +5 when in an army with Gotrek (own army*)
- Built in: Control: -1 (local enemy province); Control: +1 (local province); When normally killed in action, this Hero will be wounded instead

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Dragon Slayer 1 (R10), Sprightly Manling 1 (R6), Prodigious Swordsman 1 (R15), Mark of Hysh 1 (R8), Sigmar's Ward 1 (R8) |
| Yellow | - | Helping Hand 1 (R12) |
|  | Helping Hand | Lethal Romancer 1, For Kirsten! 1, Sweet Talker 1, Glorified Sentry 1 |
|  | 3 points in the group above | To the Bitter End 1 |
| Yellow | - | Blade Master 1 |
|  | Blade Master | Devastating Charge 3, Full Plate Armour 3, Hard to Hit 3, Deadly Blade 3 |
|  | 4 points in the group above | Foe-Seeker 1 |
|  | Foe-Seeker | Wound-Maker 3, Scarred Veteran 3, Fleet-Footed 3, Blade Shield 3 |
|  | 4 points in the group above | Deadly Onslaught 1 |
| Blue | - | Replenish Troops 3 (R1/5/10), Spread Control 3 (R1/5/10), Assault Units 3 (R1/5/10), Wound 3 (R1/5/10), Assault Garrison 3 (R1/5/10), Specialist 3 |

### Gotrek (Legendary Hero)

Legendary Hero. 60 points on offer. Key: `wh2_pro08_skill_node_neu_gotrek`

Starts with (0 points):

- **Surviving Slayer**: Passive ability: "Heroic Fortitude"; Melee Defence: +5 when in an army with Felix (own army*)
- Built in: Income from all buildings: -5% & Income from all buildings: +5% (local province); When normally killed in action, this Hero will be wounded instead

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 2** |
| Yellow | - | standard line **Yellow 3** |
| Yellow | - | standard line **Yellow 4** |
| Blue | - | standard line **Blue 1** |

### Ulrika Magdova

Legendary Hero. 76 points on offer. Key: `wh3_dlc23_skill_node_set_ksl_ulrika`

Starts with (0 points):

- **Lesser Hunger**: Passive ability: "Lesser Hunger"
- Built in: Control: -1 (local enemy province); Control: +1 (local province); When normally killed in action, this Hero will be wounded instead

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Barded Warhorse 1 (auto 5), Loyalty to the Motherland 1 (R8), Lightning Fast 1, Ulgu Exponent 1 |
| Yellow | - | Blight of the Skaven 1 (R14) |
|  | Blight of the Skaven | Dragonslayer 1, Beastslayer [b] 1, Vampireslayer 1, Bloodborn 1 |
|  | 4 points in the group above | Bloodforged 1 |
| Yellow | - | Confident All-Rounder 1 |
|  | Confident All-Rounder | Merciless Attacker 3 (R1/2/2), Prudent Defender 3 (R1/2/2), Insurance Policy 3 (R1/2/2), Accomplished Cavalrywoman 3 (R1/2/2) |
|  | 4 points in the group above | Foe-Seeker 1 |
|  | Foe-Seeker | No-Qualms Killer 3, Staying Power 3, Uncanny Range 3, All A-Quiver 3 |
|  | 4 points in the group above | Deadly Onslaught 1 |
| Yellow | - | Melkoth's Mystifying Miasma 2 |
|  | Melkoth's Mystifying Miasma | Smoke & Mirrors 1, The Enfeebling Foe 3, The Withering 3, The Penumbral Pendulum 3 |
|  | 4 points in the group above | Evasion 1 |
|  | Evasion | Pit of Shades 3, Okkam's Mindrazor 3, Earthing 1, Magical Reserves 1 |
|  | 4 points in the group above | Arcane Conduit 1 |
| Blue | - | Increase Mobility 3 (R1/5/10), Spread Control 3 (R1/5/10), Damage Walls 3 (R1/5/10), Wound 3 (R1/5/10), Assault Units 3 (R1/5/10), Specialist 3 |

Depends on who owns the character:

- Kislev: starts with Boyar Lineage: Recruit rank: +2 for Empire and Kislev Melee Infantry & Leadership: +4 for Empire and Kislev Melee Infantry units (Hero's army)
- Dwarfs: starts with A Slayer's Friend: Diplomatic relations: +10 with all Kislev factions & Diplomatic relations: +10 with Dwarfs (faction*); Passive ability: "Extremely Daring Deathblow"
- The Empire: starts with Boyar Lineage: Recruit rank: +2 for Empire and Kislev Melee Infantry & Leadership: +4 for Empire and Kislev Melee Infantry units (Hero's army)
- Vampire Counts: starts with A New Sister: Passive ability: "Ancient Vengeance"; Passive ability: "A Respectable Distance"; Passive ability: "Shadowblood Fragrance"
- Vampire Counts: Vampireslayer becomes: Ward save: +10%; Leadership: +6 (Hero's army)
- Vampire Counts: Bloodborn becomes: Battle healing cap: +50%; Attribute: Causes Terror; Attrition: -25% casualties suffered from non-Vampiric territory attrition (Hero's army)

## Standard lines in this file

**Blue 1**, used by Gotrek (Legendary Lord), Gotrek (Legendary Hero)

| Needs | Skills and points |
|---|---|
| - | Training 3 (R1/5/10), Boost Income 3 (R1/5/10), Damage Walls 3 (R1/5/10), Assassinate 3 (R1/5/10), Block Army 3 (R1/5/10), Specialist 3 |

**Yellow 1**, used by Gotrek (Legendary Lord), Gotrek (Legendary Hero)

| Needs | Skills and points |
|---|---|
| - | Deathblow 1, Ancestral Grudge 1 (R10), Getting Stuck In! 1 (R12), Rune of Grimnir 1 (R8) |
| Deathblow | Determined Deathblow 1 (auto 5) |
| Determined Deathblow | Extremely Daring Deathblow 1 (auto 10) |

**Yellow 2**, used by Gotrek (Legendary Lord), Gotrek (Legendary Hero)

| Needs | Skills and points |
|---|---|
| - | Skavenslayer 1 (R5), Daemonslayer 1 (R5), Beastslayer [a] 1 (R5), Orcslayer 1 (R5), Elfslayer 1 (R5), Zombieslayer 1 (R5) |

**Yellow 3**, used by Gotrek (Legendary Lord), Gotrek (Legendary Hero)

| Needs | Skills and points |
|---|---|
| - | Fate of Grimnir 1 (R12) |
| Fate of Grimnir | Treasure Hunter 1, On the Offensive 1, Hardened Adventurer 1 |
| 2 points in the group above | Unwavering 1 |

**Yellow 4**, used by Gotrek (Legendary Lord), Gotrek (Legendary Hero)

| Needs | Skills and points |
|---|---|
| - | Blade Master 1 |
| Blade Master | Devastating Charge 3, Hard to Hit 3, Stubborn Defiance 3, Deadly Blade 3 |
| 4 points in the group above | Foe-Seeker 1 |
| Foe-Seeker | Wound-Maker 3, Scarred Veteran 3, Relentless 3, Blade Shield 3 |
| 4 points in the group above | Colossal Strike 1 |

## Skills

| Skill | Points | Rank | Effect |
|---|---|---|---|
| Increase Mobility | 3 | 1/5/10 | Increase Mobility action: Movement range is increased by an additional 5%/10%/15% |
| Replenish Troops | 3 | 1/5/10 | Replenish Troops action: Replenishment rate is increased by an additional 3%/6%/9% |
| Training | 3 | 1/5/10 | Training action: Unit experience gain is increased by an additional 10%/20%/30% |
| Boost Income | 3 | 1/5/10 | Boost Income action: Income is modified by an additional 2%/4%/6%; Income from all buildings: -2%/-4%/-6% & Income from all buildings: +2%/+4%/+6% (local province) |
| Spread Control | 3 | 1/5/10 | Spread Control action: Control is modified by an additional 1/2/3; Control: -1/-2/-3 (local enemy province); Control: +1/+2/+3 (local province) |
| Assault Units | 3 | 1/5/10 | Assault Units action: Additional 3%/8%/15% casualties inflicted |
| Damage Walls | 3 | 1/5/10 | Damage Walls action: 1/2/3 additional wall breaches |
| Assassinate | 3 | 1/5/10 | Assassinate action: Additional 3%/8%/15% success chance |
| Wound | 3 | 1/5/10 | Wound action: Additional 5%/12%/21% chance of wounding target |
| Assault Garrison | 3 | 1/5/10 | Assault Garrison action: Additional 5%/15%/30% casualties inflicted |
| Block Army | 3 | 1/5/10 | Block Army action: Movement range is modified by an additional -3%/-8%/-15% |
| Specialist | 3 | - | Hero action cost: -10%/-20%/-40%; Hero action success chance: +1%/+3%/+6% |
| Barded Warhorse | 1 | auto 5 | Mount: Barded Warhorse |
| Deathblow | 1 | - | Passive ability: "Deathblow" |
| Dragon Slayer | 1 | 10 | Armour-piercing weapon damage: +50; Fire resistance: 25% |
| Determined Deathblow | 1 | auto 5 | Replaces: "Deathblow"; Passive ability: "Determined Deathblow" |
| Sprightly Manling | 1 | 6 | Passive ability: "Evasion"; Attribute: Vanguard Deployment; Charge bonus: +5 |
| Extremely Daring Deathblow | 1 | auto 10 | Replaces: "Determined Deathblow"; Passive ability: "Extremely Daring Deathblow" |
| Loyalty to the Motherland | 1 | 8 | Passive ability: "By Our Blood" |
| Prodigious Swordsman | 1 | 15 | Melee attack: +8; Melee defence: +5 |
| Lightning Fast | 1 | - | Missile resistance: 15% |
| Ancestral Grudge | 1 | 10 | Weapon strength: +8%; Weapon strength: +15% when fighting against Greenskins |
| Mark of Hysh | 1 | 8 | Spell resistance: 10% |
| Ulgu Exponent | 1 | - | Spell resistance: 15% |
| Getting Stuck In! | 1 | 12 | Attribute: Strider; Melee defence: +5; Speed: +5% |
| Rune of Grimnir | 1 | 8 | Missile resistance: 10% |
| Sigmar's Ward | 1 | 8 | Missile resistance: 10% |
| Blight of the Skaven | 1 | 14 | Ability: "The Dancing Blade"; Ambush defence chance: +25% & Melee defence: +8 when defending (Hero's army); Chance of intercepting an army using Tunnelling, beast-paths or Worldroots: +20% (accompanying Lord) |
| Skavenslayer | 1 | 5 | Ability: "Slippery"; Leadership: +15 during subterranean intercept battles & Ambush defence chance: +15% (Hero's army) |
| Daemonslayer | 1 | 5 | Armour: +10 when fighting against Warriors of Chaos, Norsca, Chaos Dwarfs and Daemons of Chaos & Spell resistance: 15% when fighting against Warriors of Chaos, Norsca, Chaos Dwarfs and Daemons of Chaos (Hero's army); Corruption: -2 (local province) |
| Dragonslayer | 1 | - | Ability: "Skjalandir's Fall"; "Heavy Arrow" ammunition (bonus vs large and AP damage); Fire resistance: 15% (Hero's army) |
| Beastslayer [a] | 1 | 5 | Attribute: Woodsman when fighting against Beastmen (Hero's army); Campaign movement range: +10% (accompanying Lord); Attribute: Vanguard Deployment |
| Beastslayer [b] | 1 | - | Chance of a plague spreading: -25% & Attrition: -25% casualties suffered from Chaos attrition & Spell resistance: 15% (Hero's army); Wound recovery time: -2 turns |
| Orcslayer | 1 | 5 | Melee Defence: +7 when fighting against Greenskins & Enemy battle reinforcement time: +25% & Leadership: +10 when fighting against Greenskins (Hero's army) |
| Vampireslayer | 1 | - | Attribute: Immune to Psychology (Hero's army); Ward save: +10% |
| Bloodborn | 1 | - | Battle healing cap: +50%; Attribute: Causes Terror; Attrition: -25% casualties suffered from Vampiric territory attrition (Hero's army) |
| Elfslayer | 1 | 5 | Missile resistance: 10% when fighting against Elves & Range: +10% when fighting against Elves (Hero's army); Missile block chance: +20% |
| Bloodforged | 1 | - | Replaces: "Lesser Hunger"; Passive ability: "The Hunger"; Casualty replenishment rate: +10% (Hero's army); Enemy leadership: -6 (enemy armies in local region) |
| Zombieslayer | 1 | 5 | Weapon strength: +10% when fighting against Undead factions & Attrition: -15% casualties suffered from Vampiric territory attrition (Hero's army); Physical resistance: 10% |
| Confident All-Rounder | 1 | - | Melee attack: +6; Melee defence: +4 |
| Fate of Grimnir | 1 | 12 | Ability: "Gotrek's Doom"; Bonus vs Large: +10 |
| Helping Hand | 1 | 12 | Ability: "Helping Hand" |
| Lethal Romancer | 1 | - | Enables Charmed! attacks; Growth: +10 (local province) |
| Merciless Attacker | 3 | 1/2/2 | Melee attack: +3/+6/+9 |
| Treasure Hunter | 1 | - | Magic item drop chance from battle: +15% (own army*); Income from post-battle loot: +15% |
| For Kirsten! | 1 | - | Bonus vs Infantry: +10; Weapon strength: +15% |
| On the Offensive | 1 | - | Melee attack: +4 when attacking (Hero's army) |
| Prudent Defender | 3 | 1/2/2 | Melee defence: +3/+6/+9 |
| Insurance Policy | 3 | 1/2/2 | Armour: +5/+10/+15 |
| Sweet Talker | 1 | - | Diplomatic relations: +20 with men and Dwarfs (faction*); Immune to diplomatic penalties from trespassing |
| Accomplished Cavalrywoman | 3 | 1/2/2 | Charge bonus: +15/+30/+45 |
| Hardened Adventurer | 1 | - | Hit points: +10%; Wound recovery time: -1 turns |
| Glorified Sentry | 1 | - | Passive ability: "Guardian"; Enemy Hero action success chance: -15%; Hero self-defence: +15% chance of wounding aggressors |
| Unwavering | 1 | - | Attribute: Perfect Vigour; Attribute: Causes Fear |
| No-Qualms Killer | 3 | - | Weapon strength: +5%/+12%/+20%; Armour-piercing weapon damage: none/none/+20 |
| To the Bitter End | 1 | - | Replaces: "Blood Oath"; Passive ability: "Committed Blood Oath"; Attribute: Unbreakable |
| Staying Power | 3 | - | Hit points: +10%/+20%/+30%; Physical resistance: none/none/5% |
| Uncanny Range | 3 | - | Range: +10%/+20%/+30%; Attribute: Snipe (level 3) |
| All A-Quiver | 3 | - | Ammunition: +10%/+20%/+30%; Armour-piercing missile damage: none/none/+25% |
| Blade Master | 1 | - | Melee attack: +5 |
| Melkoth's Mystifying Miasma | 2 | - | Overcast spell: "Melkoth's Mystifying Miasma Upgraded"; Cooldown: -30%/-50% to "Melkoth's Mystifying Miasma"; Miscast base chance: none/-15% for "Melkoth's Mystifying Miasma Upgraded"; Winds of Magic cost: none/-1 for "Melkoth's Mystifying Miasma"; Winds of Magic cost: none/-2 for "Melkoth's Mystifying Miasma Upgraded" |
| Devastating Charge | 3 | - | Charge bonus: +6/+16/+30 |
| Smoke & Mirrors | 1 | - | Passive ability: "Smoke & Mirrors" |
| Full Plate Armour | 3 | - | Armour: +3/+8/+15 |
| Hard to Hit | 3 | - | Melee defence: +3/+7/+12 |
| The Enfeebling Foe | 3 | - | Spell: "The Enfeebling Foe" (level 1 only); Overcast spell: "The Enfeebling Foe Upgraded" (level 2); Cooldown: none/-30%/-50% to "The Enfeebling Foe"; Miscast base chance: none/none/-15% for "The Enfeebling Foe Upgraded"; Winds of Magic cost: none/none/-1 for "The Enfeebling Foe"; Winds of Magic cost: none/none/-2 for "The Enfeebling Foe Upgraded" |
| Stubborn Defiance | 3 | - | Physical resistance: 5%/7%/10% |
| The Withering | 3 | - | Spell: "The Withering" (level 1 only); Overcast spell: "The Withering Upgraded" (level 2); Cooldown: none/-30%/-50% to "The Withering"; Miscast base chance: none/none/-15% for "The Withering Upgraded"; Winds of Magic cost: none/none/-1 for "The Withering"; Winds of Magic cost: none/none/-2 for "The Withering Upgraded" |
| Deadly Blade | 3 | - | Melee attack: +3/+7/+12 |
| The Penumbral Pendulum | 3 | - | Spell: "The Penumbral Pendulum" (level 1 only); Overcast spell: "The Penumbral Pendulum Upgraded" (level 2); Cooldown: none/-30%/-50% to "The Penumbral Pendulum"; Miscast base chance: none/none/-15% for "The Penumbral Pendulum Upgraded"; Winds of Magic cost: none/none/-2 for "The Penumbral Pendulum"; Winds of Magic cost: none/none/-3 for "The Penumbral Pendulum Upgraded" |
| Evasion | 1 | - | Passive ability: "Evasion" |
| Foe-Seeker | 1 | - | Ability: "Foe-Seeker" |
| Pit of Shades | 3 | - | Spell: "Pit of Shades" (level 1 only); Overcast spell: "Pit of Shades Upgraded" (level 2); Cooldown: none/-30%/-50% to "Pit of Shades"; Miscast base chance: none/none/-15% for "Pit of Shades Upgraded"; Winds of Magic cost: none/none/-3 for "Pit of Shades"; Winds of Magic cost: none/none/-3 for "Pit of Shades Upgraded" |
| Wound-Maker | 3 | - | Weapon strength: +5%/+12%/+20% |
| Okkam's Mindrazor | 3 | - | Spell: "Okkam's Mindrazor" (level 1 only); Overcast spell: "Okkam's Mindrazor Upgraded" (level 2); Cooldown: none/-30%/-50% to "Okkam's Mindrazor"; Miscast base chance: none/none/-15% for "Okkam's Mindrazor Upgraded"; Winds of Magic cost: none/none/-2 for "Okkam's Mindrazor"; Winds of Magic cost: none/none/-3 for "Okkam's Mindrazor Upgraded" |
| Scarred Veteran | 3 | - | Hit points: +3%/+8%/+15% |
| Earthing | 1 | - | Miscast base chance: -15% |
| Fleet-Footed | 3 | - | Speed: +3%/+8%/+15% |
| Relentless | 3 | - | Speed: +3%/+8%/+15% |
| Blade Shield | 3 | - | Melee defence: +3/+7/+12 |
| Magical Reserves | 1 | - | Winds of Magic power reserve capacity: +5 (own army*) |
| Arcane Conduit | 1 | - | Passive ability: "Arcane Conduit" |
| Colossal Strike | 1 | - | Ability: "Colossal Strike" |
| Deadly Onslaught | 1 | - | Ability: "Deadly Onslaught" |

## Abilities

| Ability | Type | Use | What it does |
|---|---|---|---|
| A Respectable Distance | Augment | passive | only while: Out of melee. self: Physical Resistance +20% |
| Ancient Vengeance | Augment | passive | only while: In melee. self: Melee Damage Reflection +20 |
| Arcane Conduit | Augment of the Winds | passive | self: Winds of Magic recharge +0.4 |
| Blood Oath | Regeneration (Area) | passive, radius 35 m, max 2 ally units | only while: In melee. only on: Unit is a Lord or Hero. self, allies: heals 0.2% health every 1 s |
| By Our Blood | Augment | passive, lasts 25 s, 1 use | only while: Leadership is wavering or lower. self: Unbreakable |
| Colossal Strike | Augment | lasts 32 s, recharge 90 s | self: Bonus vs. Large +16, Armour-Piercing Weapon Damage x1.25, Base Weapon Damage x1.25, Immune to Psychology |
| Committed Blood Oath | Regeneration (Area) | passive, radius 50 m, max 2 ally units | only while: In melee. only on: Unit is a Lord or Hero. self, allies: heals 0.25% health every 1 s |
| Deadly Onslaught | Augment | lasts 31 s, recharge 90 s | self: Charge Bonus x1.6, Armour-Piercing Weapon Damage x1.25, Base Weapon Damage x1.25 |
| Deathblow | Augment | passive | only while: Hit Points less than 20%. self: Armour-Piercing Weapon Damage x1.2, Base Weapon Damage x1.2 |
| Determined Deathblow | Augment | passive | only while: Hit Points less than 20%. self: Melee Attack +10, Armour-Piercing Weapon Damage x1.3, Base Weapon Damage x1.3 |
| Evasion | Augment | passive | self: Speed x1.1, Melee Defence +5 |
| Extremely Daring Deathblow | Augment | passive | only while: Hit Points less than 25%. self: Melee Attack +10, Armour-Piercing Weapon Damage x1.5, Base Weapon Damage x1.5, Physical Resistance +15% |
| Foe-Seeker | Augment | lasts 25 s, recharge 60 s | self: Charge Speed x1.25, Speed x1.25, fatigue rate -0.01 |
| Gotrek's Doom | Augment | lasts 22 s, recharge 120 s | self: Melee Defence +40, Damage Resistance +40% |
| Guardian | Ward Save (Area) | passive, radius 35 m | only on: Unit is a Lord or Hero. allies: Physical Resistance +15% |
| Helping Hand | Augment | lasts 22 s, recharge 120 s, reach 50 m | only on: Unit is a Lord or Hero. allies: Melee Attack +40, Damage Resistance +40% |
| Heroic Fortitude | Regeneration | passive, 1 use, miscast 50% | only while: Hit Points less than 10%. self: heals 12% health every 1 s, for 2 s. game notes: Chance of unit gaining hit points |
| Lesser Hunger | Regeneration | passive | only while: In melee and Leadership is higher than broken. self: heals 0.1% health every 1 s. game notes: Replenishes hit points of combatants |
| Melkoth's Mystifying Miasma | Direct Damage | lasts 13 s, recharge 29 s, 6 Winds of Magic, reach 100 m, max 1 enemy unit | enemies: Speed x0.75, 5 damage every 1 s to up to 25 models. game notes: Strong vs units with 25 or more entities, Causes damage to combatants, Strong vs multiple combatants, Weak vs a single combatant |
| Melkoth's Mystifying Miasma Upgraded [T] | Direct Damage | lasts 13 s, recharge 29 s, 9 Winds of Magic, reach 300 m, max 1 enemy unit, miscast 50% | enemies: Speed x0.75, 5 damage every 1 s to up to 25 models. game notes: Strong vs units with 25 or more entities, Causes damage to combatants, Strong vs multiple combatants, Weak vs a single combatant, Extended cast range |
| Okkam's Mindrazor | Augment | lasts 32 s, recharge 46 s, 8 Winds of Magic, reach 200 m, max 1 ally unit | self, allies: Armour-Piercing Weapon Damage x1.5, Base Weapon Damage x1.5, magical attacks |
| Okkam's Mindrazor Upgraded [T] | Augment (Area) | lasts 32 s, recharge 46 s, 14 Winds of Magic, reach 200 m, radius 35 m, miscast 50% | self, allies: Armour-Piercing Weapon Damage x1.5, Base Weapon Damage x1.5, magical attacks. game notes: Added effect area |
| Pit of Shades | Vortex | lasts 13 s, recharge 49 s, 15 Winds of Magic, reach 200 m, max 1 enemy unit | damage area: 0 + 5 armour-piercing per hit, radius 15 m, 13 s, also hurts allies. game notes: Good against armour, Huge, stationary area of effect, Strong vs multiple units |
| Pit of Shades Upgraded [T] | Vortex | lasts 13 s, recharge 49 s, 22 Winds of Magic, reach 200 m, max 1 enemy unit, miscast 50% | damage area: 0 + 8 armour-piercing per hit, radius 15 m, 13 s, also hurts allies. game notes: Good against armour, Huge, stationary area of effect, Strong vs multiple units, Increased armour-piercing damage |
| Shadowblood Fragrance | Augment | passive | only while: Hit Points less than 50%. self: Armour-Piercing Weapon Damage x1.15, flaming attacks, on hit Shadowblood! (Physical Resistance -20%, 30 s) |
| Skjalandir's Fall | Augment | lasts 39 s, recharge 120 s | self: Accuracy +90, on hit Blinded! (Speed x0.5, Melee Attack -24, Melee Defence -24, Missile Block Chance -25, 26 s) |
| Slippery | Augment | lasts 25 s, recharge 60 s | self: Speed x1.25, Melee Defence +24 |
| Smoke & Mirrors | Augment (Area) | passive, lasts 24 s | only while: Casting. self, allies: Charge Speed x1.1, Turn Speed x1.1, Speed x1.1. game notes: Triggers when casting spell |
| The Dancing Blade | Augment | lasts 23 s, recharge 120 s, radius 15 m | enemies: Melee Attack -24. self: Melee Defence +24, Physical Resistance +40% |
| The Enfeebling Foe | Hex | lasts 17 s, recharge 30 s, 6 Winds of Magic, reach 200 m, max 1 enemy unit | enemies: Melee Attack -24, Melee Defence -24 |
| The Enfeebling Foe Upgraded [T] | Hex | lasts 34 s, recharge 30 s, 10 Winds of Magic, reach 200 m, max 1 enemy unit, miscast 50% | enemies: Melee Attack -24, Melee Defence -24. game notes: Extended effect duration |
| The Hunger | Regeneration | passive | only while: In melee and Leadership is higher than broken. self: heals 0.1% health every 1 s. game notes: Replenishes hit points of combatants |
| The Penumbral Pendulum | Wind | lasts 2 s, recharge 40 s, 12 Winds of Magic, reach 200 m, max 1 enemy unit | only on: Grounded and Not on or below a platform. damage area: 18 + 18 armour-piercing per hit, radius 4 m, 2 s, also hurts allies. game notes: Small, forward-moving area of effect, Strong vs multiple units, Weak vs a single combatant |
| The Penumbral Pendulum Upgraded [T] | Wind | lasts 2 s, recharge 40 s, 16 Winds of Magic, reach 200 m, max 1 enemy unit, miscast 50% | only on: Grounded and Not on or below a platform. damage area: 18 + 32 armour-piercing per hit, radius 4 m, 2 s, also hurts allies. game notes: Small, forward-moving area of effect, Strong vs multiple units, Weak vs a single combatant, Increased armour-piercing damage |
| The Withering | Hex | lasts 40 s, recharge 43 s, 5 Winds of Magic, reach 200 m, max 1 enemy unit | enemies: Armour -30, Leadership -8 |
| The Withering Upgraded [T] | Hex (Area) | lasts 40 s, recharge 43 s, 11 Winds of Magic, reach 200 m, radius 35 m, miscast 50% | enemies: Armour -30, Leadership -8. game notes: Added effect area |
