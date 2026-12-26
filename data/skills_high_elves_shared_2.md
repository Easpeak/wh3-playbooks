# High Elves: shared skills, part 2 of 3

Game: Total War: WARHAMMER III, Vanilla, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_skills.py`. Do not edit by hand, run the script again.
Source: game database tables, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Goes with `skills_high_elves_lords_1.md` to `skills_high_elves_lords_3.md`, `skills_high_elves_heroes.md` and `skills_high_elves_lookup_1.md` to `skills_high_elves_lookup_2.md`.
Checked against totalwarhammerplanner.com (Vanilla 3) on 2026-12-26: 524 of 524 skills identical; 37 of 65 skill trees identical, 28 not on the planner. Includes Gotrek, Felix and Ulrika.
This part: Shared skills to Yellow line.

## Shared skills

Every skill that two or more characters have. Skills of a single character are in that character's section.

### Red line

| Skill | Points | Rank | Effect |
|---|---|---|---|
| Inspiring Presence | 1 | - | Unit experience gain per turn: +75 (Lord's army); Character's aura leadership effect: +5 |
| Naval Discipline [b] | 1 | - | Ability: "Naval Discipline" |
| Militia Master | 3 | - | Melee defence: +4/+4/+6 & Melee attack: none/+4/+6 for Ship's Company, Spearmen, Silverin Guard, Rangers, Archers and Lothern Sea Guard units [U3] (Lord's army) |
| Bow Master [a] | 3 | - | Ammunition: +8%/+12%/+20% for Archers, Lothern Sea Guard, Shadow Warriors, Shadow-walkers, Sisters of Avelorn, Skycutters and Bolt Thrower units [U4] (Lord's army); Reload time reduction: none/+4%/+8% for Archers, Lothern Sea Guard, Shadow Warriors and Shadow-walkers units [U5] (Lord's army) |
| Cavalry Master | 3 | - | Speed: +5%/+7%/+10% & Charge bonus: none/+9/+12 for Ellyrian Reavers and Silver Helms units [U6] (Lord's army); Missile strength: none/+6%/+8% for Ellyrian Reavers units [U7] (Lord's army) |
| Vanguard Master | 3 | - | Charge bonus: +6/+9/+12 & Melee attack: none/+4/+6 for Chariot, War Lion, Dragon Princes and Merwyrm units [U8] (Lord's army); Missile strength: none/+9%/+12% for Tiranoc Chariot units [U9] (Lord's army) |
| Sky Master | 3 | - | Weapon strength: +6%/+9%/+12% & Charge bonus: none/+9/+12 for Great Eagle, Phoenix and Dragon units [U10] (Lord's army) |
| Master Strategist | 3 | - | Melee attack: +4/+4/+6 & Melee defence: none/+4/+6 for Swordmasters of Hoeth, White Lions of Chrace, Phoenix Guard, Oceanids and Sea Elemental units [U11] (Lord's army) |
| Loose! | 1 | - | Passive ability: "Loose!" |
| Rally! | 1 | - | Ability: "Rally!" |
| Immovable Force | 1 | - | Spell resistance: 15% & Melee defence: +5 & Weapon strength: +10% for Ship's Company, Spearmen, Silverin Guard, Silver Helms, Swordmasters of Hoeth, White Lions of Chrace and Merwyrm units (Rank 7 and above) [U12] (Lord's army) |
| Favourable Winds | 1 | - | Armour: +10 & Missile strength: +12% & Missile resistance: 15% for Archers, Lothern Sea Guard, Shadow Warriors, Shadow-walkers, Sisters of Avelorn, Skycutters and Bolt Thrower units (Rank 7 and above) [U13] (Lord's army) |
| Silver Torrent | 1 | - | Missile resistance: 15% & Speed: +10% & Weapon strength: +12% for Rangers, Great Eagle, War Lion, Chariot, Ellyrian Reavers, Oceanids and Sea Elemental units (Rank 7 and above) [U14] (Lord's army) |
| Heart of the Flame | 1 | - | Armour: +10 & Melee defence: +5 & Physical resistance: 10% for Dragon, Phoenixes, Dragon Princes and Phoenix Guard units (Rank 7 and above) [U15] (Lord's army) |
| Darken the Skies | 1 | - | Replaces: "Loose!"; Passive ability: "Darken the Skies" |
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
| Increase Trade | 3 | 1/5/10 | Increase Trade action: Tradable resource production increased by an additional +6%/+16%/+30% |
| Iron Disciplinarian | 3 | - | Control: +1/+2/+3 (local province) |
| Renowned Admiral | 3 | - | Dragonship crew growth: +1/+2/+3 (own army*) |
| Spread Control | 3 | 1/5/10 | Spread Control action: Control is modified by an additional 1/2/3; Control: -1/-2/-3 (local enemy province); Control: +1/+2/+3 (local province) |
| Stimulate Growth | 3 | 1/5/10 | Stimulate Growth action: Growth is modified by an additional 10/20/30; Growth: -10/-20/-30 (local enemy province); Growth: +10/+20/+30 (local province) |
| Damage Building | 3 | 1/5/10 | Damage Building action: Additional 5%/15%/30% damage caused |
| Damage Walls | 3 | 1/5/10 | Damage Walls action: 1/2/3 additional wall breaches |
| Looter | 3 | - | Income from looting settlements: +3%/+8%/+15% (Lord's army) |
| Merchant Lord | 3 | - | Tradable resources produced: +2%/+5%/+9% (factionwide) |
| Secure Influence | 3 | 1/5/10 | Secure Influence action: Influence is increased by an additional 1/2/3 |
| Steal Technology | 3 | 1/5/10 | Steal Technology action: Research rate is increased by an additional 3/6/10 |
| Assassinate | 3 | 1/5/10 | Assassinate action: Additional 3%/8%/15% success chance |
| Bonded Service | 3 | - | Recruitment cost: -5%/-10%/-15% (Lord's army) |
| Wound | 3 | 1/5/10 | Wound action: Additional 5%/12%/21% chance of wounding target |
| Assault Units | 3 | 1/5/10 | Assault Units action: Additional 3%/8%/15% casualties inflicted |
| Block Army | 3 | 1/5/10 | Block Army action: Movement range is modified by an additional -3%/-8%/-15% |
| Elven Healing | 3 | - | Casualty replenishment rate: +2%/+4%/+6% & Attrition: -10%/-20%/-30% casualties suffered from all attrition (Lord's army) |
| Hinder Replenishment | 3 | 1/5/10 | Hinder Replenishment action: Replenishment is modified by an additional -10%/-20%/-40% |
| Draftmaster [a] | 1 | - | Recruit rank: +1 for all units (Lord's army); Local recruitment capacity: +1 (local province) |
| Draftmaster [b] | 1 | - | Recruit rank: +1 for all units; Horde recruitment capacity +1 (Lord's army*) |
| Specialist | 3 | - | Hero action cost: -10%/-20%/-40%; Hero action success chance: +1%/+3%/+6% |
| Lightning Strike | 3 | - | Enemy battle reinforcement time: +25%/+50%/+50% & Battle reinforcement time: -10%/-20%/-30% & Reinforcements supporting this army can have their arrival point adjusted by +250/+600/+1000 metres without incurring any time penalty (Lord's army*); Enables lightning strike battles when reinforcements are present (level 3) |
| Quartermaster | 3 | - | Upkeep: -3%/-6%/-10% (Lord's army) |
| Wary | 3 | - | Enemy Hero action success chance: -3%/-8%/-15%; Ambush defence chance: +8%/+16%/+30% (Lord's army) |
| Ancient Cunning | 3 | - | Ambush success chance: +6%/+16%/+30% (Lord's army) |
| Elven Scholar | 3 | - | Magic item drop chance from battle: +8%/+16%/+24% (own army*); Research rate: +5/+10/+15 (faction, while on the map*) |
| Renowned & Feared | 1 | - | Enemy Hero action success chance: -10%; Hero self-defence: +25% chance of wounding aggressors; Campaign movement range: +5%; Recruit rank: +1 for all units & Upkeep: -8% (Lord's army) |

### Yellow line

| Skill | Points | Rank | Effect |
|---|---|---|---|
| Barded Ithilmar Steed [d] | 1 | auto 11 | Mount: Elven Steed |
| Barded Ithilmar Steed [e] | 1 | auto 4 | Mount: Elven Steed |
| Barded Ithilmar Steed [f] | 1 | auto 4 | Mount: Barded Ithilmar Steed |
| Barded Ithilmar Steed [g] | 1 | auto 7 | Mount: Elven Steed |
| Great Eagle [c] | 1 | auto 8 | Mount: Great Eagle |
| Great Eagle [d] | 1 | auto 10 | Mount: Great Eagle |
| Ithilmar Chariot [a] | 1 | auto 14 | Mount: Ithilmar Chariot |
| Skycutter Chariot [b] | 1 | auto 12 | Mount: Skycutter Chariot |
| Skycutter Chariot [c] | 1 | auto 14 | Mount: Skycutter Chariot |
| Barded Ithilmar Steed [a] | 1 | auto 7 | Mount: Barded Ithilmar Steed |
| Griffon | 1 | auto 14 | Mount: Griffon |
| Ithilmar Chariot [c] | 1 | auto 12 | Mount: Ithilmar Chariot |
| Leviathan Slayer | 1 | 9 | Bonus vs Large: +15; Physical resistance: 10% |
| Lileath's Blessing | 1 | 4 | Winds of Magic power reserve capacity: +8 (own army) |
| Speed of Asuryan | 1 | 4 | Melee defence: +3; Speed: +15% |
| Sun Dragon [b] | 1 | auto 22 | Mount: Sun Dragon |
| Glamour of Hoeth [b] | 1 | 14 | Passive ability: "Glamour of Hoeth"; Attribute: Expert Charge Defence; Attribute: Expert Charge Defence for Swordmasters of Hoeth units [U28] (Hero's army) |
| Moon Dragon [a] | 1 | auto 22 | Mount: Moon Dragon |
| Moon Dragon [b] | 1 | auto 16 | Mount: Moon Dragon |
| Ward of Loec | 1 | 8 | Missile resistance: 10% |
| Great Eagle [a] | 1 | auto 16 | Mount: Great Eagle |
| Great Eagle [b] | 1 | auto 12 | Mount: Great Eagle |
| Ward of Hoeth | 1 | 8 | Spell resistance: 10% |
| Sun Dragon [a] | 1 | auto 16 | Mount: Sun Dragon |
| Favoured of Isha | 1 | 16 | Control: +1 (all provinces); Corruption: -3 (local province); Ward save: +5% |
| Star Dragon [b] | 1 | auto 20 | Mount: Star Dragon |
| Greater Ward | 1 | 8 | Ward save: +10% |
| Army of Renown | 3 | auto 10/20/30 | Regiments of Renown army capacity: +2/+4/+6 (own army) |
| Soldiers of Renown | 3 | auto 10/20/30 | Regiments of Renown army capacity: +1/+2/+3 (own army) |
| Immortality [a] | 1 | auto 20 | This Lord will be wounded instead of killed in battle |
| Immortality [b] | 1 | auto 20 | When normally killed in action, this Hero will be wounded instead |
| Mentor [a] | 3 | 30/40/50 | Character experience gain: +20%/+35%/+50% (Heroes in Lord's army); Character will share +15%/+30%/+50% of experience earned between all other active Lords |
| Mentor [b] | 3 | 30/40/50 | Character will share +15%/+30%/+50% of experience earned between all other active Heroes of the same type |
| Crackling Potency | 1 | 12 | Bound spell: "Chain Lightning"; Campaign line of sight: +25% |
| Deflective Pattern | 1 | 10 | Upkeep: -5% for Swordmasters of Hoeth units [U28] (Hero's army); Attribute: Ballistic Plating & Attribute: Immune to Contact Effects for Swordmasters of Hoeth and Loremasters of Hoeth units [U42] (Hero's army) |
| War by Wealth | 1 | 12 | Income from post-battle loot: +25%; Vigour loss reduction: -15% (Lord's army) |
| Absolute Control | 1 | 14 | Cooldown: -10% to all spells; Winds of Magic cost: -10% for all spells |
| Chronicler's Wisdom | 1 | 10 | Winds of Magic cost: -15% for all spells; Spell resistance: 10% (Hero's army) |
| Diplomat of the Everqueen | 1 | 12 | Diplomatic relations: +5 with High Elves (faction*) |
| Guardian [b] | 1 | 14 | Passive ability: "Guardian" |
| High Navigator | 1 | - | Campaign movement range: +10% whilst at sea & Campaign movement range: +10% (own army*); Tradable resources produced: +5% (factionwide) |
| Potential Energy | 1 | - | Winds of Magic power reserve capacity: +10 (own army*); Speed: +10% |
| Regent of the Kingdom | 1 | 12 | Income from all buildings: +10% (local region); Recruitment cost: -10% & Upkeep: -5% (Lord's army) |
| Focused Mind | 1 | 10 | Hero action success chance: +4%; Miscast base chance: -15% |
| Informed | 1 | - | Hero action cost: -50% & Hero action success chance: +15% (Heroes in local region); Ambush success chance: +10% (Lord's army) |
| Keen Mind | 1 | - | Replenish Troops action: Replenishment rate is increased by an additional 5%; Ward save: +5% (accompanying Lord) |
| Pace-Setter | 1 | - | Character's aura leadership effect: +5; Leadership aura size: +75%; Vigour loss reduction: -15% (Lord's army) |
| Peerless Abjuration | 1 | - | Barrier hit points: +500; Enemy Winds of Magic power reserve capacity: -15 (local region); Spell resistance: 10% (Lord's army) |
| Sundry Skillset | 1 | 10 | Character experience gain: +15% (accompanying Lord); Winds of Magic power reserve capacity: +5 (own army); Armour-piercing weapon damage: +75 |
| Tactful | 1 | 12 | Diplomatic relations: +2 with all factions (faction*) |
| Unstoppable Force | 1 | - | Melee attack: +5 & Weapon strength: +10% (Lord's army) |
| Aberrant Sensitivity | 1 | - | Ward save: +10% when fighting against armies that spread corruption & Ambush defence chance: +20% (Lord's army); Enemy Hero action success chance: -10% |
| By Order of the Phoenix Court | 1 | - | Casualty replenishment rate: +5% & Speed: +10% (Lord's army) |
| Forthcoming | 1 | 12 | Income from all buildings: +10% (local region); Income from trade tariffs: +5% (faction*) |
| Fortified | 1 | - | Armour: +15; Missile block chance: +20%; Missile resistance: 10% |
| Greater Arcane Conduit | 1 | - | Passive ability: "Greater Arcane Conduit" |
| Magical Heirlooms | 1 | 14 | Armour-piercing weapon damage: +40; Enables magical attacks |
| Student of the White Tower | 1 | 20 | Cooldown: -10% to all spells |
| Unmatched Swiftness | 1 | - | Attribute: Strider; Missile resistance: 10%; Reload time reduction: +20% |
| Courageous Lineage | 1 | - | Bonus vs Large: +15; Hit points: +8%; Vigour loss reduction: -40% |
| Discreet | 1 | 12 | Influence: +2 per turn (faction*) |
| Excellent Efficiency | 1 | 25 | Winds of Magic cost: -10% for all spells |
| Master Archer | 1 | - | Passive ability: "Sight Beyond Sight"; Missile strength: +10% (Lord's army) |
| Scholarly Brilliance | 1 | - | Spell intensity: +10%; Winds of Magic power reserve capacity: +10 & Magic item drop chance from battle: +30% (own army*) |
| The Glittering Host | 1 | - | Melee defence: +5 for Infantry units (Rank 7 and above) [U35] (Lord's army); Physical resistance: 10% for Infantry units [U36] (Lord's army) |
| Dedicated to Mathlann | 1 | 10 | Upkeep: -5% & Leadership: +5 for Ship's Company and Lothern Sea Guard units [U25] (Lord's army); Melee defence: +4; Income from Ports: +1% (factionwide) |
| Spirited Presence | 1 | 14 | Ward save: +8%; Wound recovery time: -1 turns |
| Vaul's Legacy [a] | 1 | 18 | Base weapon damage: -50; Armour-piercing weapon damage: +100; Bonus vs Infantry: +15 |
| Vaul's Legacy [b] | 1 | 18 | "Reaver Arrows" ammunition (projectiles will cause explosive magic damage) |
| Dedicated to Vaul | 1 | 10 | Income from Industry buildings: +1% (factionwide); Leadership: +5 & Upkeep: -5% for Dragon Princes units [U23] (Lord's army); Armour: +10 |
| Sense of Duty | 1 | - | Replaces: "Martial Prowess"; Passive ability: "Martial Mastery"; Passive ability: "Hold the Line!" |
| Revered Tactician | 1 | 12 | Passive ability: "Tactician"; Character's aura leadership effect: +5; Leadership aura size: +50% |
| Seeking Arrows | 1 | - | Armour-piercing missile damage: +20%; Range: +3% |
| Swordplayer | 1 | - | Armour-piercing weapon damage: +12; Charge bonus: +5; Melee attack: +3 |
| Blade Stewardship | 1 | 8 | Missile resistance: 5% & Upkeep: -5% for Infantry units [U36] (Hero's army); Attribute: Immune to Flanking when unmounted |
| Cascading Fire-Cloak [c] | 2 | - | Spell: "Cascading Fire Cloak"; Winds of Magic cost: none/-1 for "Cascading Fire Cloak"; Cooldown: none/-50% to "Cascading Fire Cloak" |
| Dedicated to Asuryan | 1 | 10 | Upkeep: -5% & Leadership: +5 for Phoenix Guard units [U27] (Lord's army); Speed: +15%; Control: +2 (local province) |
| Plague of Rust [b] | 3 | - | Spell: "Plague of Rust" (level 1 only); Overcast spell: "Plague of Rust Upgraded" (level 2); Cooldown: none/-30%/-50% to "Plague of Rust"; Miscast base chance: none/none/-15% for "Plague of Rust Upgraded"; Winds of Magic cost: none/none/-1 for "Plague of Rust"; Winds of Magic cost: none/none/-1 for "Plague of Rust Upgraded" |
| Unending Volley | 1 | - | Ability: "Unending Volley" for Skycutter and Eagle Claw Bolt Throwers units [U37] (Lord's army); Reload time reduction: +10% (Lord's army) |
| Valour of Ages | 2 | - | Weapon strength: +10%/none when fighting against Dark Elves; Weapon strength: +3%/+8%; Weapon strength: none/+15% when fighting against Greenskins, Skaven, Dark Elves, Beastmen, Warriors of Chaos, Daemons of Chaos, Chaos Dwarfs and Norsca |
| Always Prepared | 1 | - | Upkeep: -5% (Lord's army); Ambush defence chance: +20% (own army*) |
| Aspect of the Dread Knight [b] | 3 | - | Spell: "Aspect of the Dread Knight" (level 1 only); Overcast spell: "Aspect of the Dread Knight Upgraded" (level 2); Cooldown: none/-30%/-50% to "Aspect of the Dread Knight"; Miscast base chance: none/none/-15% for "Aspect of the Dread Knight Upgraded"; Winds of Magic cost: none/none/-1 for "Aspect of the Dread Knight"; Winds of Magic cost: none/none/-2 for "Aspect of the Dread Knight Upgraded" |
| Deadeye | 2 | - | Ammunition: +15%/+30%; Reload time reduction: +7%/+15% |
| Dedicated to Hoeth | 1 | 10 | Leadership: +5 & Upkeep: -5% for Swordmasters of Hoeth units [U28] (Lord's army); Corruption: -2 (local province); Winds of Magic power reserve capacity: +5 (own army) |
| Envelop in Mist | 1 | 12 | Ability: "Envelop in Mist"; Speed: +5% (own army) |
| Net of Amyntok [a] | 2 | - | Overcast spell: "Net of Amyntok Upgraded"; Cooldown: -30%/-50% to "Net of Amyntok"; Spell: "Net of Amyntok" (level 1 only); Miscast base chance: none/-15% for "Net of Amyntok Upgraded"; Winds of Magic cost: none/-2 for "Net of Amyntok"; Winds of Magic cost: none/-3 for "Net of Amyntok Upgraded" |
| Pha's Protection [b] | 3 | - | Spell: "Pha's Protection" (level 1 only); Overcast spell: "Pha's Protection Upgraded" (level 2); Cooldown: none/-30%/-50% to "Pha's Protection"; Miscast base chance: none/none/-15% for "Pha's Protection Upgraded"; Winds of Magic cost: none/none/-1 for "Pha's Protection"; Winds of Magic cost: none/none/-2 for "Pha's Protection Upgraded" |
| Reins Stewardship | 1 | 8 | Speed: +15% when riding an Ithilmar steed or chariot; Charge bonus: +5 & Speed: +5% for cavalry and chariot units [U43] (Hero's army) |
| The Enfeebling Foe [b] | 3 | - | Spell: "The Enfeebling Foe" (level 1 only); Overcast spell: "The Enfeebling Foe Upgraded" (level 2); Cooldown: none/-30%/-50% to "The Enfeebling Foe"; Miscast base chance: none/none/-15% for "The Enfeebling Foe Upgraded"; Winds of Magic cost: none/none/-1 for "The Enfeebling Foe"; Winds of Magic cost: none/none/-2 for "The Enfeebling Foe Upgraded" |
| Blade Master [a] | 2 | - | Melee attack: +6/+12 |
| Flaming Sword of Rhuin [b] | 3 | - | Spell: "Flaming Sword of Rhuin" (level 1 only); Overcast spell: "Flaming Sword of Rhuin Upgraded" (level 2); Cooldown: none/-30%/-50% to "Flaming Sword of Rhuin"; Miscast base chance: none/none/-15% for "Flaming Sword of Rhuin Upgraded"; Winds of Magic cost: none/none/-2 for "Flaming Sword of Rhuin"; Winds of Magic cost: none/none/-2 for "Flaming Sword of Rhuin Upgraded" |
| From the Fog | 1 | - | Block Army action: Movement range is modified by an additional -15%; Hero action success chance: +10%; Enemy Hero action success chance: -20% |
| Glittering Robe [b] | 3 | - | Spell: "Glittering Robe" (level 1 only); Overcast spell: "Glittering Robe Upgraded" (level 2); Cooldown: none/-30%/-50% to "Glittering Robe"; Miscast base chance: none/none/-15% for "Glittering Robe Upgraded"; Winds of Magic cost: none/none/-1 for "Glittering Robe"; Winds of Magic cost: none/none/-2 for "Glittering Robe Upgraded" |
| Light of Battle [b] | 3 | - | Spell: "Light of Battle" (level 1 only); Overcast spell: "Light of Battle Upgraded" (level 2); Cooldown: none/-30%/-50% to "Light of Battle"; Miscast base chance: none/none/-15% for "Light of Battle Upgraded"; Winds of Magic cost: none/none/-1 for "Light of Battle"; Winds of Magic cost: none/none/-2 for "Light of Battle Upgraded" |
| Sky Stewardship | 1 | 8 | Melee attack: +5 & Armour: +5 for Flying units [U44] (Hero's army); Melee attack: +10 when on Great Eagle mount |
| Soulblight [a] | 2 | - | Overcast spell: "Soulblight Upgraded"; Cooldown: -30%/-50% to "Soulblight"; Spell: "Soulblight" (level 1 only); Miscast base chance: none/-15% for "Soulblight Upgraded"; Winds of Magic cost: none/-2 for "Soulblight"; Winds of Magic cost: none/-3 for "Soulblight Upgraded" |
| Soulblight [b] | 3 | - | Spell: "Soulblight" (level 1 only); Overcast spell: "Soulblight Upgraded" (level 2); Cooldown: none/-30%/-50% to "Soulblight"; Miscast base chance: none/none/-15% for "Soulblight Upgraded"; Winds of Magic cost: none/none/-2 for "Soulblight"; Winds of Magic cost: none/none/-3 for "Soulblight Upgraded" |
| The Withering [b] | 3 | - | Spell: "The Withering" (level 1 only); Overcast spell: "The Withering Upgraded" (level 2); Cooldown: none/-30%/-50% to "The Withering"; Miscast base chance: none/none/-15% for "The Withering Upgraded"; Winds of Magic cost: none/none/-1 for "The Withering"; Winds of Magic cost: none/none/-2 for "The Withering Upgraded" |
| Ulthuan's First Line | 1 | - | Melee defence: +5 when fighting at sea & Armour: +15 (Lord's army); Melee defence: +5 (characters's army when in own territory) |
| Chain Lightning [a] | 1 | - | Winds of Magic cost: -3 for "Chain Lightning"; Cooldown: -50% to "Chain Lightning"; Spell: "Chain Lightning" |
| Dedicated to Kurnous | 1 | 10 | Leadership: +5 for White Lions of Chrace units [U29] (Lord's army); Upkeep: -5% for White Lions of Chrace, War Lions and Lion Chariot units [U30] (Lord's army); Attribute: Vanguard Deployment; Income from post-battle loot: +10% |
| Devastating Charge | 2 | - | Charge bonus: +15/+30 |
| Doom & Darkness [b] | 3 | - | Spell: "Doom & Darkness" (level 1 only); Overcast spell: "Doom & Darkness Upgraded" (level 2); Cooldown: none/-30%/-50% to "Doom & Darkness"; Miscast base chance: none/none/-15% for "Doom & Darkness Upgraded"; Winds of Magic cost: none/none/-1 for "Doom & Darkness"; Winds of Magic cost: none/none/-2 for "Doom & Darkness Upgraded" |
| Gehenna's Golden Hounds [b] | 3 | - | Spell: "Gehenna's Golden Hounds" (level 1 only); Overcast spell: "Gehenna's Golden Hounds Upgraded" (level 2); Cooldown: none/-30%/-50% to "Gehenna's Golden Hounds"; Miscast base chance: none/none/-15% for "Gehenna's Golden Hounds Upgraded"; Winds of Magic cost: none/none/-2 for "Gehenna's Golden Hounds"; Winds of Magic cost: none/none/-3 for "Gehenna's Golden Hounds Upgraded" |
| Indomitable [a] | 2 | - | Leadership: +6/+12 |
| Knowledge of High Elf Affairs | 1 | 10 | Income from Entertainment buildings: +3% (factionwide); Diplomatic relations: +2 with High Elves & Income from trade tariffs: +3% (faction*) |
| Net of Amyntok [b] | 3 | - | Spell: "Net of Amyntok" (level 1 only); Overcast spell: "Net of Amyntok Upgraded" (level 2); Cooldown: none/-30%/-50% to "Net of Amyntok"; Miscast base chance: none/none/-15% for "Net of Amyntok Upgraded"; Winds of Magic cost: none/none/-2 for "Net of Amyntok"; Winds of Magic cost: none/none/-3 for "Net of Amyntok Upgraded" |
| Supernatural Mist | 1 | - | Passive ability: "Supernatural Mist"; Winds of Magic power reserve capacity: +10 (own army) |
