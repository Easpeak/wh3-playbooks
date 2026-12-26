# Dwarfs: shared skills

Game: Total War: WARHAMMER III, Vanilla, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_skills.py`. Do not edit by hand, run the script again.
Source: game database tables, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Goes with `skills_dwarfs_lords.md`, `skills_dwarfs_heroes.md` and `skills_dwarfs_lookup.md`.
Checked against totalwarhammerplanner.com (Vanilla 3) on 2026-12-26: 302 of 302 skills identical; 23 of 24 skill trees identical, 1 not on the planner. Includes Gotrek, Felix and Ulrika.

## How to read these files

- **Points** is the most you can put into a skill: 1, 2 or 3.
- **Effect** with slashes is the total at 1, 2 and 3 points, not the gain per point. `none` means that level does not have it.
- **Rank** or `R8` means available from character rank 8. `auto 10` means free at rank 10, no point needed.
- **Needs** follows the game: "4 points in the group above" means 4 points spent in the row directly above it.
- In **Effect**, `;` separates independent effects. `&` joins stats that share the same units and scope.
- `[U6]` is the exact unit list in `skills_dwarfs_lookup.md`. It wins over the in-game wording if the two differ.
- `[a]`, `[b]` separate different skills that share one in-game name. The letters are not in the game.
- Round brackets such as (Lord's army) give the scope. A star, as in (own army*), means the game does not print that scope and it comes from the table. No scope means the character only.
- `[T]` means found in the game tables only. `[CHECK]` means the tables and the planner disagree. No mark means both agree.

## Names that are not Dwarf skills

- Quartermaster: on no tree of this race, only on other races.
- Wary: on no tree of this race, only on other races.
- Ballistic Instructor: on no skill tree in the game.

## Standard lines

Two or more characters share these exact lines.

**Red 1**, used by Belegar Ironhammer, Grombrindal (The White Dwarf), Malakai Makaisson, Thorek Ironbrow, Thorgrim Grudgebearer, Ungrim Ironfist, Mikael Leadstrong, Daemon Slayer, Lord, Runelord

| Needs | Skills and points |
|---|---|
| - | Inspiring Presence 1 |
| Inspiring Presence | Axe Lord 3, Thunderer 3, Tradition & Innovation 3, Fire & Fury 3, Grimnir's Heirs 3, Tactician 3 |
| 6 points in the group above | Rally! 1 |
| Rally! | Blessed by Grungni 1, Dawi Firepower 1, Honoured by Grimnir 1, Morgrim's Favoured 1 |
| 1 point in the group above | Stand Your Ground! 1 |

**Red 2**, used by Throni Ironbrow, Runesmith

| Needs | Skills and points |
|---|---|
| - | Harden Armour 3 (R5/9/13), Sharpen Weapons 3 (R5/9/13) |

**Blue 1**, used by Malakai Makaisson, Thorgrim Grudgebearer, Ungrim Ironfist, Mikael Leadstrong, Daemon Slayer, Lord, Runelord

| Needs | Skills and points |
|---|---|
| - | Route Marcher 1 |
| Route Marcher | Miner's Instinct 3, Wall Breaker 3, Pure-Beard 3, Mason 3 |
| 4 points in the group above | Iron-Willed 1 |
| Iron-Willed | Lightning Strike 3, Reassuring Presence 3, Inspirational Leader 3, Alert 3 |
| 4 points in the group above | Enquiring Mind 1 |

**Blue 2**, used by Halkenhaf Stonebeard, Hans Valhirsson, King Lunn Ironhammer, Thane

| Needs | Skills and points |
|---|---|
| - | Training 3 (R1/5/10), Spread Control 3 (R1/5/10), Assault Garrison 3 (R1/5/10), Assassinate 3 (R1/5/10), Assault Units 3 (R1/5/10), Specialist 3 |

**Blue 3**, used by Belegar Ironhammer, Thorek Ironbrow

| Needs | Skills and points |
|---|---|
| - | Route Marcher 1 |
| Route Marcher | Miner's Instinct 3, Wall Master 3, Pure-Beard 3, Mason 3 |
| 4 points in the group above | Iron-Willed 1 |
| Iron-Willed | Lightning Strike 3, Reassuring Presence 3, Inspirational Leader 3, Unflappable 3 |
| 4 points in the group above | Enquiring Mind 1 |

**Blue 4**, used by Garagrim Ironfist, Dragon Slayer

| Needs | Skills and points |
|---|---|
| - | Replenish Troops 3 (R1/5/10), Spread Control 3 (R1/5/10), Assault Units 3 (R1/5/10), Assassinate 3 (R1/5/10), Assault Garrison 3 (R1/5/10), Specialist 3 |

**Blue 5**, used by Dramar Hammerfist, Master Engineer

| Needs | Skills and points |
|---|---|
| - | Increase Mobility 3 (R1/5/10), Boost Income 3 (R1/5/10), Steal Technology 3 (R1/5/10), Wound 3 (R1/5/10), Block Army 3 (R1/5/10), Specialist 3 |

**Blue 6**, used by Throni Ironbrow, Runesmith

| Needs | Skills and points |
|---|---|
| - | Scouting 3 (R1/5/10), Cleanse Corruption 3 (R1/5/10), Damage Walls 3 (R1/5/10), Wound 3 (R1/5/10), Hinder Replenishment 3 (R1/5/10), Specialist 3 |

**Yellow 1**, used by Belegar Ironhammer, Grombrindal (The White Dwarf), Thorgrim Grudgebearer, Mikael Leadstrong, Lord

| Needs | Skills and points |
|---|---|
| - | Rune-Warded Armour 1 (R8), Mastercrafted Weapon 1 (R8), Aura of Endurance 1 (R8) |

**Yellow 2**, used by Belegar Ironhammer, Thorgrim Grudgebearer, Mikael Leadstrong, Lord

| Needs | Skills and points |
|---|---|
| - | Full Plate Armour [a] 1 |
| Full Plate Armour [a] | Resolute [a] 2, Hard to Hit [a] 2, Scarred Veteran [a] 2, Ancestral Grudge [a] 2 |
| 4 points in the group above | Foe-Seeker 1 |
| Foe-Seeker | Wound-Maker [a] 2, Blade Master [a] 2, Blade Shield [a] 2, Relentless [a] 2 |
| 4 points in the group above | Deadly Onslaught 1 |

**Yellow 3**, used by Halkenhaf Stonebeard, Hans Valhirsson, King Lunn Ironhammer, Thane

| Needs | Skills and points |
|---|---|
| - | Keeper of the Gate 1 (R8), Ironbeard 1 (R8), Wanderer 1 (R8) |

**Yellow 4**, used by Malakai Makaisson, Ungrim Ironfist, Daemon Slayer

| Needs | Skills and points |
|---|---|
| - | Tapestry of Oaths 1 (R6) |
| Tapestry of Oaths | Ritualistic Scarring 1 (R10) |
| Ritualistic Scarring | Slayers... to Me! 1 (R14) |

**Yellow 5**, used by Halkenhaf Stonebeard, King Lunn Ironhammer, Thane

| Needs | Skills and points |
|---|---|
| - | Ancestral Grudge [b] 1 (R4), Resolute [b] 1 (R7), Relentless [b] 3 (R11), Rune of Grimnir 1 (R8), Immortality [b] 1 (auto 20), Mentor [b] 3 (R30/40/50) |

**Yellow 6**, used by Halkenhaf Stonebeard, Hans Valhirsson, King Lunn Ironhammer

| Needs | Skills and points |
|---|---|
| - | Ancestral Might 1 (R12) |
| Ancestral Might | Unfaltering 1, Dawi Authority 1, Inherited Arms 1 |
| 2 points in the group above | Revered Thane 1 |

**Yellow 7**, used by Halkenhaf Stonebeard, Hans Valhirsson, King Lunn Ironhammer

| Needs | Skills and points |
|---|---|
| - | Blade Master [b] 1 |
| Blade Master [b] | Devastating Charge [b] 3, Hard to Hit [b] 3, Deadly Blade [b] 3 |
| 3 points in the group above | Foe-Seeker 1 |
| Foe-Seeker | Wound-Maker [b] 3, Scarred Veteran [b] 3, Blade Shield [b] 3 |
| 3 points in the group above | Deadly Onslaught 1 |

**Yellow 8**, used by Thorek Ironbrow, Runelord

| Needs | Skills and points |
|---|---|
| - | Invoke Runes of Grimnir 1 (R8), Invoke Runes of Grungni 1 (R8), Invoke Runes of Valaya 1 (R8) |

**Yellow 9**, used by Thorek Ironbrow, Runelord

| Needs | Skills and points |
|---|---|
| - | Rune of Speed [a] 1 |
| Rune of Speed [a] | Rune of Oath & Steel [a] 1, Rune of Wrath & Ruin [a] 2, Damping 1, Rune of Slowness [a] 2 |
| 4 points in the group above | Forgefire 1 |
| Forgefire | Rune of Breaking [a] 2, Rune of Negation [a] 2, Rune of Hearth & Home 1, Wardbreaker 1 |
| 4 points in the group above | Strike the Runes 1 |

**Yellow 10**, used by Garagrim Ironfist, Dragon Slayer

| Needs | Skills and points |
|---|---|
| - | Follower of Grimnir 1 (R8), Toughened Skin 1 (R8), Experienced Wanderer 1 (R8) |

**Yellow 11**, used by Dramar Hammerfist, Master Engineer

| Needs | Skills and points |
|---|---|
| - | Ancestral Grudge [b] 1 (R4), Flash Bomb 1 (R6), Resolute [b] 1 (R7), Relentless [b] 3 (R11), Rune of Grimnir 1 (R8), Immortality [b] 1 (auto 20), Mentor [b] 3 (R30/40/50) |

**Yellow 12**, used by Dramar Hammerfist, Master Engineer

| Needs | Skills and points |
|---|---|
| - | Dead Eye 1 |
| Dead Eye | Hand-Loaded 3, Bare Essentials 1, Ballistics Calibration 1 |
| 3 points in the group above | Barak Varr Handshake 1 |

**Yellow 13**, used by Dramar Hammerfist, Master Engineer

| Needs | Skills and points |
|---|---|
| - | Grudge-Raker 1 |
| Grudge-Raker | Carry a Big Stick 1, Percussive Maintenance 2, Technical Enhancements 2 |
| 3 points in the group above | Cinderblast Shell 1 |

**Yellow 14**, used by Throni Ironbrow, Runesmith

| Needs | Skills and points |
|---|---|
| - | Master of the Forge 2 (R3/10), Ancestral Grudge [b] 1 (R4), Resolute [b] 1 (R7), Rune of Grimnir 1 (R8), Relentless [b] 3 (R11), Immortality [b] 1 (auto 20), Mentor [b] 3 (R30/40/50) |

**Yellow 15**, used by Throni Ironbrow, Runesmith

| Needs | Skills and points |
|---|---|
| - | Rune of Speed [b] 2 |
| Rune of Speed [b] | Rune of Oath & Steel [b] 3, Rune of Wrath & Ruin [b] 3, Damping 1, Rune of Slowness [b] 3 |
| 4 points in the group above | Forgefire 1 |
| Forgefire | Rune of Breaking [b] 3, Rune of Negation [b] 3, Rune of Hearth & Home 1, Wardbreaker 1 |
| 4 points in the group above | Strike the Runes 1 |

## Shared skills

Every skill that two or more characters have. Skills of a single character are in that character's section.

### Red line

| Skill | Points | Rank | Effect |
|---|---|---|---|
| Harden Armour | 3 | 5/9/13 | Unlocks Hero action: Harden Armour; Harden Armour action: armour is increased by an additional none/3/5 |
| Inspiring Presence | 1 | - | Unit experience gain per turn: +75 (Lord's army); Character's aura leadership effect: +5 |
| Axe Lord | 3 | - | Melee defence: +4/+4/+6 & Melee attack: none/+4/+6 for Miners, Dwarf Warriors, and Longbeards units [U4] (Lord's army) |
| Sharpen Weapons | 3 | 5/9/13 | Unlocks Hero action: Sharpen Weapons; Sharpen Weapons action: missile and melee damage is increased by an additional none/3%/5% |
| Thunderer | 3 | - | Ammunition: +10%/+10%/+15% & Missile strength: none/+6%/+8% for Quarrellers, Thunderers, and Rangers units [U5] (Lord's army) |
| Tradition & Innovation | 3 | - | Ammunition: +10%/+15%/+20% & Range: none/+5%/+10% for Gyrocopters, Gyrobombers and Thunderbarge units [U6] (Lord's army) |
| Fire & Fury | 3 | - | Missile strength: +4%/+6%/+8% & Reload time reduction: none/+4%/+8% for Irondrakes and Flame Cannon units [U7] (Lord's army) |
| Grimnir's Heirs | 3 | - | Melee attack: +4/+4/+6 & Weapon strength: none/+6%/+12% for Slayers, Doomseekers, Giant Slayers, Slayer Pirates, Hammerers and Ironbreakers units [U8] (Lord's army) |
| Tactician | 3 | - | Missile strength: +6%/+6%/+8% & Ammunition: none/+10%/+20% for Bolt Throwers, Grudge Thrower, Cannon, Goblin Hewer and Organ Gun units [U9] (Lord's army) |
| Rally! | 1 | - | Ability: "Rally!" |
| Blessed by Grungni | 1 | - | Armour: +12 & Spell resistance: 15% & Melee defence: +5 for Miners, Dwarf Warriors, and Longbeards units (Rank 7 and above) [U10] (Lord's army) |
| Dawi Firepower | 1 | - | Missile strength: +12% & Missile resistance: 15% & Reload time reduction: +10% for Quarrellers, Thunderers, Rangers, Irondrakes, Gyrocopters, Gyrobombers and Thunderbarge units (Rank 7 and above) [U11] (Lord's army) |
| Honoured by Grimnir | 1 | - | Melee attack: +5 & Physical resistance: 10% & Weapon strength: +12% for Slayers, Giant Slayers, Doomseekers, Slayer Pirates, Hammerers and Ironbreakers units (Rank 7 and above) [U12] (Lord's army) |
| Morgrim's Favoured | 1 | - | Ammunition: +20% & Missile strength: +12% & Reload time reduction: +10% for Bolt Thrower, Grudge Thrower, Goblin Hewer, Cannon, Organ Gun and Flame Cannon units (Rank 7 and above) [U13] (Lord's army) |
| Stand Your Ground! | 1 | - | Replaces: "Rally!"; Ability: "Stand Your Ground!" |

### Blue line

| Skill | Points | Rank | Effect |
|---|---|---|---|
| Increase Mobility | 3 | 1/5/10 | Increase Mobility action: Movement range is increased by an additional 5%/10%/15% |
| Replenish Troops | 3 | 1/5/10 | Replenish Troops action: Replenishment rate is increased by an additional 3%/6%/9% |
| Route Marcher | 1 | - | Campaign movement range: +5% |
| Scouting | 3 | 1/5/10 | Scouting action: Magic item drop chance is increased by an additional 5%/10%/15% |
| Training | 3 | 1/5/10 | Training action: Unit experience gain is increased by an additional 10%/20%/30% |
| Boost Income | 3 | 1/5/10 | Boost Income action: Income is modified by an additional 2%/4%/6%; Income from all buildings: -2%/-4%/-6% & Income from all buildings: +2%/+4%/+6% (local province) |
| Cleanse Corruption | 3 | 1/5/10 | Cleanse Corruption action: Corruption is reduced by an additional 1/2/3; Corruption: -1/-2/-3 (local province) |
| Miner's Instinct | 3 | - | Chance of intercepting an army using Tunnelling, beast-paths or Worldroots: +6%/+16%/+30% |
| Spread Control | 3 | 1/5/10 | Spread Control action: Control is modified by an additional 1/2/3; Control: -1/-2/-3 (local enemy province); Control: +1/+2/+3 (local province) |
| Assault Units | 3 | 1/5/10 | Assault Units action: Additional 3%/8%/15% casualties inflicted |
| Damage Walls | 3 | 1/5/10 | Damage Walls action: 1/2/3 additional wall breaches |
| Steal Technology | 3 | 1/5/10 | Steal Technology action: Research rate is increased by an additional 3/6/10 |
| Wall Breaker | 3 | - | Attrition: +5% when under siege (enemy armies in local region); Attrition suffered by defender: none/+8%/+15% when laying siege or encircling (local region) |
| Wall Master | 3 | - | Attrition: +5%/+15%/+20% when under siege (enemy armies in local region); Attrition suffered by defender: none/+8%/+15% when laying siege or encircling (local region) |
| Assassinate | 3 | 1/5/10 | Assassinate action: Additional 3%/8%/15% success chance |
| Pure-Beard | 3 | - | Corruption: -1/-2/-3 (local province) |
| Wound | 3 | 1/5/10 | Wound action: Additional 5%/12%/21% chance of wounding target |
| Assault Garrison | 3 | 1/5/10 | Assault Garrison action: Additional 5%/15%/30% casualties inflicted |
| Block Army | 3 | 1/5/10 | Block Army action: Movement range is modified by an additional -3%/-8%/-15% |
| Hinder Replenishment | 3 | 1/5/10 | Hinder Replenishment action: Replenishment is modified by an additional -10%/-20%/-40% |
| Mason | 3 | - | Construction cost: -2%/-5%/-9% for Province Capital/Settlement buildings (local region) |
| Iron-Willed | 1 | - | Casualty replenishment rate: +30% for this Lord (Lord's army); Wound recovery time: -1 turns |
| Specialist | 3 | - | Hero action cost: -10%/-20%/-40%; Hero action success chance: +1%/+3%/+6% |
| Lightning Strike | 3 | - | Enemy battle reinforcement time: +25%/+50%/+50% & Battle reinforcement time: -10%/-20%/-30% & Reinforcements supporting this army can have their arrival point adjusted by +250/+600/+1000 metres without incurring any time penalty (Lord's army*); Enables lightning strike battles when reinforcements are present (level 3) |
| Reassuring Presence | 3 | - | Attrition: -10%/-20%/-30% casualties suffered from all attrition (Lord's army) |
| Inspirational Leader | 3 | - | Casualty replenishment rate: +2%/+4%/+6% (Lord's army) |
| Alert | 3 | - | Ambush defence chance: +6%/+16%/+30% (Lord's army); Chance of intercepting an army using Tunnelling, beast-paths or Worldroots: none/+5%/+10% |
| Unflappable | 3 | - | Ambush defence chance: +20%/+40%/+80% (Lord's army); Chance of intercepting an army using Tunnelling, beast-paths or Worldroots: none/+20%/+40% |
| Enquiring Mind | 1 | - | Enemy Hero action success chance: -10%; Hero self-defence: +25% chance of wounding aggressors; Recruit rank: +1 for all units & Upkeep: -8% (Lord's army); Research rate: +10 (faction, while on the map*) |

### Yellow line

| Skill | Points | Rank | Effect |
|---|---|---|---|
| Deathblow | 1 | - | Passive ability: "Deathblow" |
| Determined Deathblow | 1 | auto 5 | Replaces: "Deathblow"; Passive ability: "Determined Deathblow" |
| Flash Bomb | 1 | 6 | Ability: "Flash Bomb" |
| Extremely Daring Deathblow [a] | 1 | auto 10 | Replaces: "Determined Deathblow"; Passive ability: "Extremely Daring Deathblow" |
| Master of the Forge | 2 | 3/10 | Oathgold from buildings: +20%/+40% (local province) |
| Ancestral Grudge [b] | 1 | 4 | Weapon strength: +8%; Weapon strength: +15% when fighting against Greenskins |
| Brass-Lunged | 1 | 4 | Leadership aura size: +25% |
| Lord of the Deeps | 1 | 8 | Leadership: +6 when fighting against Skaven & Leadership: +6 during subterranean siege battles & Leadership: +6 during subterranean intercept battles (Lord's army) |
| Relentless [b] | 3 | 11 | Speed: +3%/+8%/+15% |
| Resolute [b] | 1 | 7 | Charge bonus: +15 |
| Runemaster | 1 | - | Shared cooldown: -15% for all Master Rune Magic; Miscast base chance: -15% |
| Oath of Forging | 1 | 6 | Oathgold from buildings: +10% (local province) |
| Obstinacy | 1 | 10 | Vigour loss reduction: -15% (Lord's army) |
| Rune of Grimnir | 1 | 8 | Missile resistance: 10% |
| Obdurate | 1 | 6 | Leadership: +9 |
| Army of Renown | 3 | auto 10/20/30 | Regiments of Renown army capacity: +2/+4/+6 (own army) |
| Soldiers of Renown | 3 | auto 10/20/30 | Regiments of Renown army capacity: +1/+2/+3 (own army) |
| Immortality [a] | 1 | auto 20 | This Lord will be wounded instead of killed in battle |
| Immortality [b] | 1 | auto 20 | When normally killed in action, this Hero will be wounded instead |
| Mentor [a] | 3 | 30/40/50 | Character experience gain: +20%/+35%/+50% (Heroes in Lord's army); Character will share +15%/+30%/+50% of experience earned between all other active Lords |
| Mentor [b] | 3 | 30/40/50 | Character will share +15%/+30%/+50% of experience earned between all other active Heroes of the same type |
| Ancestral Might | 1 | 12 | Melee attack: +5; Weapon strength: +15% |
| Break Open the Casks! | 1 | - | Cooldown: -15% for "Restock!"; Ability number of uses: +1 for "Restock!" |
| Distinguished Slayer | 1 | 12 | Melee defence: +5; Ward save: +5% |
| Runic Imbuement | 1 | 12 | Enables magical attacks; Weapon strength: +10% |
| Army of One, Slayer of Many [a] | 1 | - | Passive ability: "Worthy Foe"; Attribute: Causes Fear; Attribute: Causes Terror |
| Requisition | 3 | - | Ammunition: +8%/+12%/+20% (Hero's army) |
| Stubborn Mastery | 1 | - | Spell resistance: 10% (Hero's army) |
| Unfaltering | 1 | - | Hit points: +10% |
| Dawi Authority | 1 | - | Enemy Hero action success chance: -10%; Ambush defence chance: +10% (Hero's army); Control: +4 (local province) |
| Learned Intuition | 1 | - | Magic item drop chance from battle: +15% (own army*); Ambush defence chance: +20% (Hero's army); Chance of intercepting an army using Tunnelling, beast-paths or Worldroots: +15% |
| Triangulation | 3 | - | Missile strength: +3%/+7%/+12% (Hero's army) |
| Accomplished Runesmithing | 1 | - | Cooldown: -10% to Rune abilities |
| Inherited Arms | 1 | - | Armour: +20; Melee defence: +5 |
| Overseer | 3 | - | Leadership aura size: +10%/+20%/+40% |
| Revered Thane | 1 | - | Passive ability: "Glittering Scales"; Physical resistance: 10% |
| Sapper | 3 | - | Speed: +3%/+8%/+15% for all Missile units [U26] (Hero's army) |
| Zhufbar 42-Pounders | 2 | - | Army ability: "Zhufbar 42-Pounders" & Ability number of uses: none/+1 for "Zhufbar 42-Pounders" (own army*) |
| Dead Eye | 1 | - | Range: +15% |
| Follower of Grimnir | 1 | 8 | Weapon strength: +15% |
| Invoke Runes of Grimnir | 1 | 8 | Leadership: +4 & Melee attack: +3 (Lord's army) |
| Rune of Speed [b] | 2 | - | Overcast Rune Magic: "Master Rune of Speed"; Rune Magic: "Rune of Speed"; Cooldown: none/-15% for "Rune of Speed" |
| Rune-Warded Armour | 1 | 8 | Missile block chance: +10%; Physical resistance: 10% |
| Hand-Loaded | 3 | - | Missile strength: +4%/+12%/+20% |
| Invoke Runes of Grungni | 1 | 8 | Armour: +10 & Physical resistance: 5% (Lord's army) |
| Keeper of the Gate | 1 | 8 | Passive ability: "Guardian"; Attribute: Expert Charge Defence; Vigour loss reduction: -33% for Hammerers units [U27] (all units in army) |
| Mastercrafted Weapon | 1 | 8 | Melee attack: +5; Weapon strength: +15% |
| Rune of Oath & Steel [b] | 3 | - | Rune Magic: "Rune of Oath & Steel"; Overcast Rune Magic: "Master Rune of Oath & Steel" (level 2); Cooldown: none/none/-15% for "Rune of Oath & Steel" |
| Toughened Skin | 1 | 8 | Missile resistance: 10% |
| Aura of Endurance | 1 | 8 | Passive ability: "Aura of Endurance" |
| Bare Essentials | 1 | - | Attribute: Stalk; Armour: -30; Speed: +20% |
| Experienced Wanderer | 1 | 8 | Attribute: Strider; Speed: +10% |
| Invoke Runes of Valaya | 1 | 8 | Casualty replenishment rate: +5% & Vigour loss reduction: -20% (Lord's army) |
| Ironbeard | 1 | 8 | Attacks cause "Flammable" effect, reducing fire resistance; Fire resistance: 75%; Ammunition: +50% for Irondrakes, Ironbreakers and Miners units [U28] (all units in army) |
| Rune of Wrath & Ruin [b] | 3 | - | Rune Magic: "Rune of Wrath & Ruin"; Overcast Rune Magic: "Master Rune of Wrath & Ruin" (level 2); Cooldown: none/none/-15% for "Rune of Wrath & Ruin" |
| Ballistics Calibration | 1 | - | Ability: "Ballistics Calibration" |
| Wanderer | 1 | 8 | Attribute: Snipe for Rangers units [U29] (all units in army); Attribute: Stalk; Attribute: Vanguard Deployment |
| Barak Varr Handshake | 1 | - | "Sharpshooter" ammunition (increased range and anti-Infantry) |
| Rune of Slowness [b] | 3 | - | Rune Magic: "Rune of Slowness"; Overcast Rune Magic: "Master Rune of Slowness" (level 2); Cooldown: none/none/-15% for "Rune of Slowness" |
| Rune of Breaking [b] | 3 | - | Rune Magic: "Rune of Breaking"; Overcast Rune Magic: "Master Rune of Breaking" (level 2); Cooldown: none/none/-15% for "Rune of Breaking" |
| Rune of Negation [b] | 3 | - | Rune Magic: "Rune of Negation"; Overcast Rune Magic: "Master Rune of Negation" (level 2); Cooldown: none/none/-15% for "Rune of Negation" |
| Blade Master [b] | 1 | - | Melee attack: +5 |
| Full Plate Armour [a] | 1 | - | Armour: +6 |
| Grudge-Raker | 1 | - | "Grudge Raker" ammunition (decreased range and increased number of projectiles) |
| Rune of Speed [a] | 1 | - | Overcast Rune Magic: "Master Rune of Speed"; Cooldown: -20% for "Rune of Speed" |
| Tapestry of Oaths | 1 | 6 | Missile strength: +10% for Slayer Pirates and Goblin Hewer units [U15] (Lord's army); Weapon strength: +10% for Slayers, Giant Slayers, Slayer Pirates, Goblin Hewer and Doomseekers units [U16] (Lord's army) |
| Carry a Big Stick | 1 | - | Attribute: Causes Fear; Attribute: Vanguard Deployment |
| Devastating Charge [b] | 3 | - | Charge bonus: +6/+16/+30 |
| Resolute [a] | 2 | - | Charge bonus: +15/+30 |
| Ritualistic Scarring | 1 | 10 | Missile resistance: 15% for Slayers, Giant Slayers, Slayer Pirates, Goblin Hewer and Doomseekers units [U16] (Lord's army) |
| Rune of Oath & Steel [a] | 1 | - | Cooldown: -20% for "Rune of Oath & Steel"; Overcast Rune Magic: "Master Rune of Oath & Steel" |
| Hard to Hit [a] | 2 | - | Melee defence: +6/+12 |
| Hard to Hit [b] | 3 | - | Melee defence: +3/+7/+12 |
| Percussive Maintenance | 2 | - | Melee defence: +6/+12; Hit points: +10%/+20% |
| Rune of Wrath & Ruin [a] | 2 | - | Overcast Rune Magic: "Master Rune of Wrath & Ruin"; Rune Magic: "Rune of Wrath & Ruin"; Cooldown: none/-20% for "Rune of Wrath & Ruin" |
| Slayers... to Me! | 1 | 14 | Casualty replenishment rate: +10% & Upkeep: -10% for Slayers, Giant Slayers, Slayer Pirates, Goblin Hewer and Doomseekers units [U16] (Lord's army) |
| Damping | 1 | - | Enemy Winds of Magic power reserve capacity: -10 (local region) |
| Scarred Veteran [a] | 2 | - | Hit points: +7%/+15% |
| Stubborn Defiance [c] | 3 | - | Physical resistance: 5%/7%/10% |
| Technical Enhancements | 2 | - | Armour-piercing weapon damage: +20/+40; Armour: +8/+15 |
| Ancestral Grudge [a] | 2 | - | Weapon strength: +5%/+8%; Weapon strength: +7%/+15% when fighting against Greenskins |
| Cinderblast Shell | 1 | - | Ability: "Cinderblast Shell" |
| Rune of Slowness [a] | 2 | - | Overcast Rune Magic: "Master Rune of Slowness"; Rune Magic: "Rune of Slowness"; Cooldown: none/-20% for "Rune of Slowness" |
| Foe-Seeker | 1 | - | Ability: "Foe-Seeker" |
| Forgefire | 1 | - | Passive ability: "Forgefire" |
| Rune of Breaking [a] | 2 | - | Overcast Rune Magic: "Master Rune of Breaking"; Rune Magic: "Rune of Breaking"; Cooldown: none/-20% for "Rune of Breaking" |
| Wound-Maker [a] | 2 | - | Weapon strength: +10%/+20% |
| Wound-Maker [b] | 3 | - | Weapon strength: +5%/+12%/+20% |
| Blade Master [a] | 2 | - | Melee attack: +6/+12 |
| Deadly Blade [b] | 3 | - | Melee attack: +3/+7/+12 |
| Rune of Negation [a] | 2 | - | Overcast Rune Magic: "Master Rune of Negation"; Rune Magic: "Rune of Negation"; Cooldown: none/-20% for "Rune of Negation" |
| Blade Shield [a] | 2 | - | Melee defence: +6/+12 |
| Rune of Hearth & Home | 1 | - | Passive ability: "Rune of Hearth & Home" |
| Scarred Veteran [b] | 3 | - | Hit points: +3%/+8%/+15% |
| Blade Shield [b] | 3 | - | Melee defence: +3/+7/+12 |
| Relentless [a] | 2 | - | Speed: +7%/+15% |
| Wardbreaker | 1 | - | Spell resistance: -10% & Missile resistance: -10% (enemy armies in local province) |
| Deadly Onslaught | 1 | - | Ability: "Deadly Onslaught" |
| Strike the Runes | 1 | - | Shared cooldown: -10% for all Rune Magic |
