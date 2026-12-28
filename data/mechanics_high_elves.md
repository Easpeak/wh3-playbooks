# High Elves: faction mechanics

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Read from the campaign scripts and tables, not from descriptions. Unit lists such as [U4]: `skills_high_elves_lookup_1.md` to `skills_high_elves_lookup_2.md` for [U1] to [U47], `lookup_high_elves_groups.md` for higher numbers.
`[T]` for the whole file: one source.

## Commandments

| Commandment | Effects | Who |
|---|---|---|
| Reaver Patrols | Campaign movement range: -10% for enemy armies starting their turn in this region (enemy armies in province); Enemy Hero action success chance: -15% (local province); Ambush success chance: +10% (own armies in the province*); Chance of intercepting an army using Tunnelling, beast-paths or Worldroots: +15% | Eataine |
| Tribute to the Phoenix King | Influence: +3 per turn (faction*); Income from all buildings: +3%; Income from trade tariffs: +4% (factionwide) | Eataine |
| Rebuild Lost Splendour | Construction cost: -10% for all buildings; Growth: +20 (local province*) | Eataine |
| Rally Citizen Militia | Recruit rank: +1 for all units & Local recruitment capacity: +1 (local province*) | Eataine |
| Banish Corruption | Corruption: -5 (local province*) | Eataine |

## Rites of Eataine

| Rite | Price | Cooldown | Unlocked by | Effect |
|---|---|---|---|---|
| Invocation of Asuryan | 2000 gold | 15 | faction leader at rank 5 | Influence: +5 per turn (faction*); Construction cost: -15% for Dragonship buildings (all armies*); Construction cost: -15% for Sea Patrol Outpost buildings; Construction cost: -15% for all buildings (all settlements*); Control: +4 (all provinces) (5 turns) |
| Invocation of Hoeth | 2000 gold | 15 | build Archive | Hero action success chance: +40% for Mages and Loremasters of Hoeth; Experience gain: +50% for Archmages, Mages and Loremasters of Hoeth; Experience per turn: +200 for Archmages, Mages and Loremasters of Hoeth; Winds of Magic power reserve: +10 per turn (all armies) (5 turns) |
| Invocation of Isha | 2000 gold | 30 | own 3 settlements (colonies count) | Corruption: -10 (all provinces); Casualty replenishment rate: +8% (all armies*); Immune to all attrition (all armies) (10 turns) |
| Invocation of Vaul | 1500 gold | 20 | research 3 technologies | Army ability: "Vaul's Hammer" during siege battles (all armies); Armour: +15 & Recruit rank: +2 & Recruitment cost: -10% for Swordmasters of Hoeth, White Lions of Chrace, Phoenix Guard and Dragon Princes units [U58] (all armies*) (10 turns) |

## Intrigue at the Court

Opens on turn 5 or as soon as the faction has 40 Influence. Prices are base prices, some of them change in the game.

| Action | Influence | Gold | Cooldown | What it does |
|---|---|---|---|---|
| Pay Tribute | - | 1000 gold | 5 | Pay tribute to the Phoenix King and receive the following in return: Gives 20 Influence. |
| Cede Patronage | - | - | 0 | Remove your Lord from this Patronage position. Once removed, the Lord won't be able to take patronage for one turn. |
| Increase Standing | 100 Influence | - | 0 | Use your Influence to increase your standing with this province. |
| Protect Patronage | 100 Influence | - | 0 | Protect your threatened position by exerting your influence on your opponent. |
| Transfer Patronage | - | - | 1 | Remove your current Lord from this Patronage position and let another one of your faction take their place. |
| Take Patronage | 30 Influence | - | 0 | Instate your Lord into this province's Patronage and receive its benefits. Other factions might attempt to overtake your position. |
| Threaten Patronage | - | - | 0 | Attempt to take this Patronage position from another player's Lord. If they fail to protect it, you will gain it after one turn. Spent Influence will not be refunded if the player protects their position. |

### Favour of the Phoenix King

| Level | Favour of the Phoenix King | Effect |
|---|---|---|
| 1 | 0 to 9 | Available Patronage positions: 1 (faction*) |
| 2 | 10 to 29 | Available Patronage positions: 2 (faction*) |
| 3 | 30 to 64 | Available Patronage positions: 3 (faction*) |
| 4 | 65 to 114 | Available Patronage positions: 4 (faction*) |
| 5 | 115 to 184 | Available Patronage positions: 5 (faction*) |
| 6 | 185 to 274 | Available Patronage positions: 6 (faction*) |
| 7 | 275 to 389 | Available Patronage positions: 7 (faction*) |
| 8 | 390 to 529 | Available Patronage positions: 8 (faction*) |
| 9 | 530 to 699 | Available Patronage positions: 9 (faction*) |
| 10 | 700 to 900 | Available Patronage positions: 11 (faction*) |

- Lost by the script: -30 for a won battle against High Elves, -10 for a lost defensive battle, -20 for a friendly treaty with a rival race (Dark Elves, Greenskins, Skaven, Vampire Coast, Chaos Dwarfs, Norsca, Warriors of Chaos and the daemon races).
- The maximum falls while other races hold land on Ulthuan: -45 per province capital, -30 per gate, -15 per minor settlement.

### Patronage of the provinces of Ulthuan

| Province | Holder on turn 1 | Rank 1 | Rank 2 | Rank 3 |
|---|---|---|---|---|
| Avelorn | Alarielle (also when his or her faction is played) | Favour of the Phoenix King: +1 per turn; Ward save: +3% during forest battles (assigned Lord); Casualty replenishment rate: +3% (Lord's army) | Missile strength: +7% for Archer units [U51] (Lord's army); Favour of the Phoenix King: +2 per turn; Ward save: +8% during forest battles (assigned Lord); Casualty replenishment rate: +6% (Lord's army) | Attribute: Vanguard Deployment for Sisters of Avelorn units [U1] (Lord's army); Missile strength: +15% for Archer units [U51] (Lord's army); Favour of the Phoenix King: +3 per turn; Tier III benefit: Fulfills one requirement for confederating Avelorn; Tier III benefit: The position is immune to threats from other Lords; Ward save: +15% during forest battles (assigned Lord); Casualty replenishment rate: +10% (Lord's army) |
| Caledor | Imrik | Favour of the Phoenix King: +1 per turn; Magic item drop chance from battle: +10% & Armour-piercing weapon damage: +15 (assigned Lord) | Enables Sundering attacks for Dragon Prince units (Lord's army); Favour of the Phoenix King: +2 per turn; Magic item drop chance from battle: +20% & Armour-piercing weapon damage: +30 (assigned Lord) | Attribute: Wallbreaker for Dragon units [U33] (Lord's army); Enables Sundering attacks for Dragon Prince units (Lord's army); Favour of the Phoenix King: +3 per turn; Tier III benefit: Fulfills one requirement for confederating the Knights of Caledor; Tier III benefit: The position is immune to threats from other Lords; Magic item drop chance from battle: +30% & Armour-piercing weapon damage: +50 (assigned Lord) |
| Chrace | nobody | Weapon strength: +10% when in own or allied territory (assigned Lord); Favour of the Phoenix King: +1 per turn; Reinforcement range: +10% (Lord's army) | Weapon strength: +20% when in own or allied territory (assigned Lord); Charge bonus: +20% for White Lions of Chrace units [U29] (Lord's army); Favour of the Phoenix King: +2 per turn; Reinforcement range: +25% (Lord's army) | Attribute: Devastating Flanker for War Lion units [U92] (Lord's army); Weapon strength: +40% when in own or allied territory (assigned Lord); Charge bonus: +50% for White Lions of Chrace units [U29] (Lord's army); Favour of the Phoenix King: +3 per turn; Tier III benefit: Fulfills one requirement for confederating Nagarythe; Tier III benefit: The position is immune to threats from other Lords; Reinforcement range: +50% (Lord's army) |
| Cothique | Aislinn | Attrition: -25% casualties suffered from high seas, reef and storm attrition (Lord's army); Armour: +10 when fighting at sea (assigned Lord); Favour of the Phoenix King: +1 per turn | Attrition: -50% casualties suffered from high seas, reef and storm attrition (Lord's army); Armour: +20 when fighting at sea (assigned Lord); Range: +10% for Lothern Sea Guard units [U24] (Lord's army); Favour of the Phoenix King: +2 per turn | Immune to High Seas, Reef and Storm attrition (Lord's army); Armour: +40 when fighting at sea (assigned Lord); Melee defence: +10 for Oceanids and Sea Elemental units [U66] (Lord's army); Range: +20% for Lothern Sea Guard units [U24] (Lord's army); Favour of the Phoenix King: +3 per turn; Tier III benefit: Fulfills one requirement for confederating the Order of the Loremasters; Tier III benefit: The position is immune to threats from other Lords |
| Eataine | Tyrion (also when his or her faction is played) | Income from Industry buildings: +2% (all provinces); Favour of the Phoenix King: +1 per turn; Leadership aura size: +20% (assigned Lord) | Income from Industry buildings: +5% (all provinces); Melee attack: +5 for Phoenix Guard units [U27] (Lord's army); Favour of the Phoenix King: +2 per turn; Character's aura leadership effect: +5 & Leadership aura size: +50% (assigned Lord) | Income from Industry buildings: +10% (all provinces); Melee attack: +10 for Phoenix Guard units [U27] (Lord's army); Missile resistance: +15% for Phoenix units [U39] (Lord's army); Favour of the Phoenix King: +3 per turn; Tier III benefit: Fulfills one requirement for confederating Eataine; Tier III benefit: The position is immune to threats from other Lords; Character's aura leadership effect: +10 & Leadership aura size: +100% (assigned Lord) |
| Ellyrion | nobody | Speed: +10% for Lord when riding a horse mount (assigned Lord); Favour of the Phoenix King: +1 per turn; Campaign movement range: +6% (own army) | Bonus vs Infantry: +10 for Ellyrian Reaver units [U7] (Lord's army); Speed: +20% for Lord when riding a horse mount (assigned Lord); Favour of the Phoenix King: +2 per turn; Campaign movement range: +12% (own army) | Attribute: Perfect Vigour for Silver Helm units [U93] (Lord's army); Bonus vs Infantry: +20 for Ellyrian Reaver units [U7] (Lord's army); Speed: +30% for Lord when riding a horse mount (assigned Lord); Favour of the Phoenix King: +3 per turn; Tier III benefit: Fulfills one requirement for confederating Eataine; Tier III benefit: The position is immune to threats from other Lords; Campaign movement range: +20% (own army) |
| Nagarythe | nobody | Weapon strength: +10% for Spearmen units [U53] (Lord's army); Favour of the Phoenix King: +1 per turn; Corruption: -3 (local province) | Attribute: Stalk during ambushes (assigned Lord); Weapon strength: +20% for Spearmen units [U53] (Lord's army); Favour of the Phoenix King: +2 per turn; Corruption: -6 (local province) | Attribute: Stalk during ambushes (assigned Lord); Weapon strength: +30% for Spearmen units [U53] (Lord's army); Favour of the Phoenix King: +3 per turn; Tier III benefit: Fulfills one requirement for confederating Nagarythe; Tier III benefit: The position is immune to threats from other Lords; Corruption: -10 (local province); Ward save: +10% when fighting against Norsca, Warriors of Chaos, Chaos Dwarfs and Daemons of Chaos (Lord's army) |
| Northern Yvresse | Eltharion (also when his or her faction is played) | Physical resistance: 6% during siege battles (assigned Lord); Favour of the Phoenix King: +1 per turn; Recruitment cost: -5% (Lord's army) | Physical resistance: 12% during siege battles (assigned Lord); Ammunition: +50% for Eagle Claw Bolt Thrower units [U94] (Lord's army); Favour of the Phoenix King: +2 per turn; Recruitment cost: -10% (Lord's army) | Physical resistance: 20% during siege battles (assigned Lord); Ammunition: +100% for Eagle Claw Bolt Thrower units [U94] (Lord's army); Armour: +20 for Spearmen, Lothern Sea Guard, Silverin Guard, Spire Guard of Tor Yresse and Sentinels of Astaril units [U95] (Lord's army); Favour of the Phoenix King: +3 per turn; Tier III benefit: Fulfills one requirement for confederating Yvresse; Tier III benefit: The position is immune to threats from other Lords; Recruitment cost: -20% (Lord's army) |
| Saphery | Teclis | Cooldown: -5% to all spells (assigned Lord); Favour of the Phoenix King: +1 per turn; Winds of Magic power reserve: +3 per turn (Lord's army) | Cooldown: -10% to all spells & Winds of Magic power reserve: +6 per turn (Lord's army); Spell resistance: 10% for Swordmasters of Hoeth units [U28] (Lord's army); Favour of the Phoenix King: +2 per turn | Cooldown: -20% to all spells & Attribute: Mastery of Elemental Winds for embedded Mages, Mist Mages and Loremasters of Hoeth Heroes & Winds of Magic power reserve: +10 per turn (Lord's army); Spell resistance: 20% for Swordmasters of Hoeth units [U28] (Lord's army); Favour of the Phoenix King: +3 per turn; Tier III benefit: Fulfills one requirement for confederating the Order of the Loremasters; Tier III benefit: The position is immune to threats from other Lords |
| Southern Yvresse | nobody | Favour of the Phoenix King: +1 per turn; Control: +3 (local province); Melee defence: +5 when defending (assigned Lord) | Armour: +10 for Great Eagle units [U52] (Lord's army); Favour of the Phoenix King: +2 per turn; Control: +6 (local province); Melee defence: +10 when defending (assigned Lord) | Armour: +20 for Great Eagle units [U52] (Lord's army); Reload time reduction: +20% for Skycutter units [U96] (Lord's army); Favour of the Phoenix King: +3 per turn; Tier III benefit: Fulfills one requirement for confederating Yvresse; Tier III benefit: The position is immune to threats from other Lords; Control: +2 (all provinces); Melee defence: +20 when defending (assigned Lord) |
| Tiranoc | Alith Anar | Charge bonus: +15% when attacking (assigned Lord); Favour of the Phoenix King: +1 per turn; Upkeep: -5% (Lord's army) | Charge bonus: +30% when attacking (assigned Lord); Enables flaming attacks for Tiranoc Chariot units [U69] (Lord's army); Favour of the Phoenix King: +2 per turn; Upkeep: -10% (Lord's army) | Attribute: Glorious Charge for Ithilmar Chariot units [U97] (Lord's army); Charge bonus: +50% when attacking (assigned Lord); Enables flaming attacks for Tiranoc Chariot units [U69] (Lord's army); Favour of the Phoenix King: +3 per turn; Tier III benefit: Fulfills one requirement for confederating the Knights of Caledor; Tier III benefit: The position is immune to threats from other Lords; Upkeep: -15% (Lord's army) |

## Champion of Ulthuan (only Tyrion's faction)

| Action | Influence | Cooldown | Condition | Effect |
|---|---|---|---|---|
| White Tower Support | 150 | 5 | needs Order of Loremasters | Army ability: "Apotheosis" & Army ability: "Hand of Glory" & Army ability: "Tempest" (own army*) (5 turns) |
| Shadow Walker Ambush | 75 | 10 | needs Nagarythe | Campaign movement disabled; Missile block chance: -20% & Leadership: -10 & Melee defence: -10 (own army*) (2 turns) |
| Mistwalker Reinforcements | 150 | 5 | needs Yvresse | Army ability: "Envelop in Mist" & Army ability: "Summon the Sentinels" (own army*); Replaces: "Martial Mastery and Martial Prowess" [U19] (own army*); Passive ability: "Grim Discipline" [U19] (all units in army) (5 turns) |
| Dragonscorch | 150 | 10 | needs Knights of Caledor | Battle healing cap: -50% & Casualty replenishment rate: -50% (own army*); The target army suffers 30% damage (faction*) (4 turns); damage army 30 |
| Expeditionary Force | 150 | 10 | needs High Elf Sea Patrol | A small Sea Guard force will arrive near the target port (faction*) |
| Blessing of the Everqueen | 40 | 3 | needs Avelorn | The target region is granted the blessing of the Everqueen, immediately cleansing its corruption (faction*) |
| Supply Host | 75 | 5 | - | Armies replenish in foreign territory & Casualty replenishment rate: +10% & Ammunition: +50% (own army*); Campaign movement range: +15% (5 turns) |
| Garrison Aid | 75 | 5 | - | Ability: "Unending Volley" for Missile units [U17] (settlement garrison); The target region has its settlement garrison restored to full strength (faction*); Defensive supplies: +10000; Melee attack: +10 & Melee defence: +10 (settlement garrison) (5 turns) |
| Elven Militia | 75 | 10 | - | The target region deploys a militia force equal in size to its garrison, which degrades over time (faction*) |
| Defender's Authority | 75 | 5 | - | Immune to diplomatic penalties from trespassing (5 turns) |
| Warrior Council | 75 | 10 | - | All characters in the target force are immediately granted 2500 experience (faction*) |
| Military Relief | 75 | 3 | - | The target army suffers 50% damage and all construction in the local region is instantly completed (faction*); process building queue in settlement 10; damage army non character units 50 |
| Lead by Experience | 40 | 3 | - | All units in the target force immediately increase rank (faction*); Recruit rank: +3 for all units (own army*) (3 turns) |
| Champion's Demand | 150 | 10 | - | The target army is loaned to you and teleported to Tyrion's location You cannot target armies led by a faction leader You will lose control of the army if war is declared with the original owner (faction*); loan army 1 |
| Elven Initiative | 150 | 5 | - | The target army has its movement range fully restored (faction*) |

- Influence for each battle that Eataine wins against another race: pyrrhic victory 5, close victory 10, decisive victory 15, heroic victory 20. On Ulthuan times 2.
- Other High Elf factions get: pyrrhic victory 3, close victory 3, decisive victory 7, heroic victory 7.

## The Sword of Khaine (Sword of Khaine (Thirsting))

Lies in Shrine of Khaine. Only elves can hold it. It grows while a character carries it.

| Level | For the character | For the faction | Turns until it grows |
|---|---|---|---|
| 1 | Ability: "Sword of Khaine"; Attribute: Unbreakable; Armour-piercing weapon damage: +450; Enables magical attacks; Melee attack: +25; Ward save: +20% | Control: -2 (all provinces); Diplomatic relations: -10 with all factions (faction*) | 15 |
| 2 | Ability: "Sword of Khaine"; Attribute: Unbreakable; Armour-piercing weapon damage: +550; Enables magical attacks; Melee attack: +30; Ward save: +25% | Upkeep: +5% (all armies); Control: -5 (all provinces); Diplomatic relations: -20 with all factions (faction*) | 10 |
| 3 | Ability: "Sword of Khaine"; Attribute: Unbreakable; Armour-piercing weapon damage: +650; Enables magical attacks; Melee attack: +35; Ward save: +30% | Upkeep: +10% (all armies); Control: -8 (all provinces); Diplomatic relations: -40 with all factions (faction*) | 10 |

## Legendary heroes and how to get them

Read from `wh3_main_legendary_characters.lua`.

| Hero | Who | Starts at | Missions |
|---|---|---|---|
| Caradryan | Eataine, Order of Loremasters, Avelorn, Nagarythe, Yvresse, Knights of Caledor | faction leader at rank 10 | Build 1 "Shrine of Asuryan". Then: Recruit n units from 5 units of: Arcane Phoenix, Flamespyre Phoenix, Frostheart Phoenix, Keepers of the Flame (Phoenix Guard), Omen of Asuryan (Arcane Phoenix), Phoenix Guard |

Do not use Hero capacity: Caradryan.
