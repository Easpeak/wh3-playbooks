# Dwarfs: lords

Game: Total War: WARHAMMER III, Vanilla, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_skills.py`. Do not edit by hand, run the script again.
Source: game database tables, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Read first: `skills_dwarfs_shared.md`. Unit lists such as [U4] and ability numbers: `skills_dwarfs_lookup.md`.
Budget: 49 points by character rank 50. Skills marked auto cost nothing.

Characters: Belegar Ironhammer, Grombrindal (The White Dwarf), Malakai Makaisson, Thorek Ironbrow, Thorgrim Grudgebearer, Ungrim Ironfist, Mikael Leadstrong, Daemon Slayer, Lord, Runelord.

### Belegar Ironhammer

Legendary Lord. 88 points on offer. Key: `wh_dlc06_skill_node_set_dwf_belegar`

Starts with (0 points):

- **True King of the Eight Peaks**: Leadership: +10 when fighting against Greenskins, Ogres and Skaven & Missile block chance: +20% (Lord's army); Ability: "Mighty Oath Stone"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Bane of Destruction 1 (R7), Brass-Lunged 1 (R4), Lord of the Deeps 1 (R8), Obstinacy 1 (R10), Rune of Grimnir 1 (R8), Army of Renown 3 (auto 10/20/30), Mentor [a] 3 (R30/40/50) |
| Yellow | - | Rally the Holds 1 (R12) |
|  | Rally the Holds | Gather the Old Clans 1, Oaths of Reclamation 1, Tunnel Warfare 1, Ancestral Guidance 1 |
|  | 2 points in the group above | Age of Reconquest 1 |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 2** |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 3** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Bane of Destruction | 1 | 7 | Bonus vs Large: +6 when fighting against Ogres & Bonus vs Infantry: +5 when fighting against Skaven & Melee attack: +9 when fighting against Greenskins & Weapon strength: +15% when fighting against Greenskins (Lord's army) |
| Rally the Holds | 1 | 12 | Global recruitment duration: -1 turn(s) (minimum 1) & Global recruitment capacity: +1 & Diplomatic relations: +15 with Dwarfs (faction*) |
| Gather the Old Clans | 1 | - | Recruit rank: +2 for all units; Local recruitment capacity: +2 (local province) |
| Oaths of Reclamation | 1 | - | Charge bonus: +12 & Leadership: +3 when in foreign territory (Lord's army); Oathgold from buildings: +50% (local province) |
| Tunnel Warfare | 1 | - | Ammunition: +200% for Miners units [U1] (Lord's army); Melee attack: +5 & Melee defence: +5 for Rangers, Bolt Throwers and Miners units [U2] (Lord's army); Missile strength: +20% for Rangers and Bolt Throwers units [U3] (Lord's army) |
| Ancestral Guidance | 1 | - | Hero capacity: +2 for Thanes (faction*); Unlocks Hero recruitment: Thane (all provinces); Physical resistance: 10% (Lord's army) |
| Age of Reconquest | 1 | - | Ability: "Shattering Aura" during siege battles; Campaign movement range: +10%; Construction cost: -30% for Province Capital/Settlement buildings (factionwide) |

### Grombrindal (The White Dwarf)

Legendary Lord. 79 points on offer. Key: `wh_pro01_skill_node_set_dwf_grombrindal`

Starts with (0 points):

- **White Dwarf**: Melee defence: +10 for Quarrellers and Irondrakes units [U30] (Lord's army); Reinforcement range: +50% & Leadership: +10 (Lord's army)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Time of the Ancestors 1 (R10), Brass-Lunged 1 (R4), Oath of Forging 1 (R6), Lord of the Deeps 1 (R8), Obstinacy 1 (R10), Rune of Grimnir 1 (R8), Army of Renown 3 (auto 10/20/30), Mentor [a] 3 (R30/40/50) |
| Yellow | - | Mountainstrider 1 (R12) |
|  | Mountainstrider | Mighty Beard of Defence 1, Mythical Longevity 1, Rouse the Engineers! 1, Age of Vengeance 1 |
|  | 2 points in the group above | Grimnir's Resolve 1 |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | Full Plate Armour [a] 1 |
|  | Full Plate Armour [a] | Resolute [a] 2, Hard to Hit [a] 2, Scarred Veteran [a] 2, Ancestral Grudge [a] 2 |
|  | 4 points in the group above | Foe-Seeker 1 |
|  | Foe-Seeker | Wound-Maker [a] 2, Blade Master [a] 2, Blade Shield [a] 2, Relentless [a] 2 |
|  | 4 points in the group above | Colossal Strike 1 |
| Red | - | standard line **Red 1** |
| Blue | - | Legendary Commerce 1 |
|  | Legendary Commerce | Ancient Acumen 3, Eager Kin 3, Absolutely Relentless 3, Get Up! 3, The White Dwarf's Call 1 |
|  | 4 points in the group above | Lightning Strike 3 |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Time of the Ancestors | 1 | 10 | Turn time: -10 between each passing of the Living Ancestor event |
| Mountainstrider | 1 | 12 | Attribute: Strider; Campaign movement range: +15% (Lord's army*) |
| Mighty Beard of Defence | 1 | - | Armour-piercing weapon damage: +10 when defending & Melee defence: +10 when defending (Lord's army) |
| Mythical Longevity | 1 | - | Wound recovery time: -2 turns; Vigour loss reduction: -50% (Lord's army) |
| Rouse the Engineers! | 1 | - | Ammunition: +33% & Melee Defence: +12 & Missile strength: +20% for Irondrakes and War Machine units [U14] (Lord's army) |
| Age of Vengeance | 1 | - | Base weapon damage: -6 & Armour-piercing weapon damage: +6 & Speed: +35% (Lord's army) |
| Grimnir's Resolve | 1 | - | Cooldown: -50% to "Grombrindal has no Fear"; Ability number of uses: +4 for "Grombrindal has no fear" |
| Colossal Strike | 1 | - | Ability: "Colossal Strike" |
| Legendary Commerce | 1 | - | Income from trade tariffs: +20% (faction*) |
| Ancient Acumen | 3 | - | Recruit rank: +1/+2/+3 for all units (all armies factionwide) |
| Eager Kin | 3 | - | Recruitment cost: -5%/-10%/-15% (all armies factionwide) |
| Absolutely Relentless | 3 | - | Campaign movement range: +5%/+10%/+15% (all characters factionwide) |
| Get Up! | 3 | - | Casualty replenishment rate: +2%/+4%/+6% (all characters factionwide) |
| The White Dwarf's Call | 1 | - | Global recruitment capacity: +1 (faction*) |

### Malakai Makaisson

Legendary Lord. 89 points on offer. Key: `wh3_dlc25_skill_node_set_dwf_malakai_makaisson`

Starts with (0 points):

- **Spirit of Grungni**: Ability: "Deranged Munitions"; Malakai's army has access to the Spirit of Grungni's Airship buildings; Missile strength: +20% for Artillery and Flying War Machine units [U17] (own army*)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Deathblow 1, Brass-Lunged 1 (R4), Oath of Forging 1 (R6), Lord of the Deeps 1 (R8), Obstinacy 1 (R10), Rune of Grimnir 1 (R8), Army of Renown 3 (auto 10/20/30), Mentor [a] 3 (R30/40/50) |
|  | Deathblow | Determined Deathblow 1 (auto 5) |
|  | Determined Deathblow | Extremely Daring Deathblow [a] 1 (auto 10) |
| Yellow | - | Inventor 1 (R12) |
|  | Inventor | Slayer [a] 1, Tinkerer 1, Artillery Master 1, Architect 1 |
|  | 2 points in the group above | Master Engineer 1 |
| Yellow | - | Survivalist 2 |
|  | Survivalist | Always Ready 2, Bandolier 2, Hard to Hit [a] 2, Ancestral Grudge [a] 2 |
|  | 4 points in the group above | Cinderblast Cluster Bombs 1 |
|  | Cinderblast Cluster Bombs | Blade Shield [a] 2, Piercing Shots 2, Gunsight 1, Relentless [a] 2 |
|  | 4 points in the group above | Deadly Onslaught 1 |
| Yellow | - | standard line **Yellow 4** |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Inventor | 1 | 12 | Hero capacity: +2 for Master Engineers (faction*); Unlocks Hero recruitment: Master Engineer (all provinces); Research rate: +10 (faction, while on the map*) |
| Slayer [a] | 1 | - | Missile strength: +10% for all Slayer units [U15] (all armies factionwide); Weapon strength: +10% & Upkeep: -10% for all Slayer units [U16] (all armies factionwide) |
| Tinkerer | 1 | - | Casualty replenishment rate: +10% & Reload time reduction: +10% for Artillery and War Machine units [U17] (Lord's army) |
| Artillery Master | 1 | - | Passive ability: "Artillery Master"; Ammunition: +20%; Reload time reduction: +10% |
| Architect | 1 | - | Construction cost: -20% for Military Support buildings & Construction time: -1 for Military Support buildings (all provinces); Horde building construction cost: -20% (own army*) |
| Master Engineer | 1 | - | Replaces: "Deranged Munitions"; Ability: "Deranged Munitions Upgraded"; Armour-piercing missile damage: +20; Range: +15% |
| Survivalist | 2 | - | Hit points: +7%/+15% |
| Always Ready | 2 | - | Reload time reduction: +7%/+15% |
| Bandolier | 2 | - | Ammunition: +15%/+30% |
| Cinderblast Cluster Bombs | 1 | - | Ability: "Cinderblast Cluster Bomb" |
| Piercing Shots | 2 | - | Explosive missile damage: +7%/+15%; Missile strength: +7%/+15% |
| Gunsight | 1 | - | Range: +10% |

### Thorek Ironbrow

Legendary Lord. 84 points on offer. Key: `wh_dlc17_skill_node_set_dwf_thorek`

Starts with (0 points):

- **The Old Ways Are Best**: Reload time reduction: +15% for Bolt Thrower, Grudge Thrower, and Quarrellers units [U31] (Lord's army); Armour-piercing weapon damage: +3 & Armour: +10 (Lord's army)
- Built in: Rune Magic: "Rune of Speed"; Rune Magic: "Rune of Oath & Steel"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Anvil of Doom [a] 1 (auto 9), Rune of Grimnir 1 (R8), Obstinacy 1 (R10), Army of Renown 3 (auto 10/20/30), Mentor [a] 3 (R30/40/50) |
|  | Anvil of Doom [a] | Veteran Anvilguard 1, Runemaster 1, Greater Locus of Power 1 |
| Yellow | - | Fiery Temper 1 (R12) |
|  | Fiery Temper | Exacting Standards 1, Ornery Overseer 1, Runic Talismans 1, Proven Tools 1 |
|  | 2 points in the group above | Runic Production Lines 1 |
| Yellow | - | standard line **Yellow 8** |
| Yellow | - | standard line **Yellow 9** |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 3** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Anvil of Doom [a] | 1 | auto 9 | Mount: Anvil of Doom |
| Veteran Anvilguard | 1 | - | Melee attack: +8; Melee defence: +8 |
| Greater Locus of Power | 1 | - | Replaces: "Locus of Power"; Passive ability: "Greater Locus of Power" |
| Fiery Temper | 1 | 12 | Cooldown: -20% for "Master Rune of Wrath & Ruin"; Attribute: Causes Fear |
| Exacting Standards | 1 | - | Passive ability: "Master Rune of Stromni Redbeard" for Runesmiths & Shared cooldown: -10% for all Rune Magic (Lord's army) |
| Ornery Overseer | 1 | - | Oathgold from buildings: +200% & Construction time: -20% for all buildings & Construction cost: -15% for all buildings (local province) |
| Runic Talismans | 1 | - | Passive ability: "Master Rune of Spite"; Passive ability: "Master Rune of Grungni"; Ward save: +5% |
| Proven Tools | 1 | - | Armour-piercing missile damage: +50% for Quarrellers units [U18] (Lord's army); "Rune of Burning" (projectiles cause explosive damage and reduce leadership) for Bolt Thrower units & "Flakkson's Rune of Seeking" (anti-large projectiles home in on targets) for Grudge Thrower units (Lord's army) |
| Runic Production Lines | 1 | - | Charge bonus: +15 & Passive ability: "Frenzy" (Lord's army) |

### Thorgrim Grudgebearer

Legendary Lord. 93 points on offer. Key: `wh_main_skill_node_set_dwf_thorgrim`

Starts with (0 points):

- **High King**: Passive ability: "Guardian" & Physical resistance: 15% for Hammerers units [U27] (Lord's army); Leadership aura size: +75%

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Grudge Against the Foul 1, Grudge Against Chaos 1, Grudge Against Undead 1, Grudge Against the Elves 1, Grudge Against Mankind 1, Brass-Lunged 1 (R4), Obdurate 1 (R6), Lord of the Deeps 1 (R8), Obstinacy 1 (R10), Rune of Grimnir 1 (R8), Army of Renown 3 (auto 10/20/30), Mentor [a] 3 (R30/40/50) |
| Yellow | - | Ancient Bloodline 1 (R12) |
|  | Ancient Bloodline | Elite Enforcer 1, Fire Support 1, Advanced Forging 1, High King 1 (R8) |
|  | 2 points in the group above | Right the Wrongs 1 |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 2** |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Grudge Against the Foul | 1 | - | Leadership: +4 when fighting against Greenskins, Ogres and Skaven & Melee attack: +5 when fighting against Greenskins, Ogres and Skaven (Lord's army) |
| Grudge Against Chaos | 1 | - | Weapon strength: +10% for all units when fighting against Norsca, Warriors of Chaos, Chaos Dwarfs, Daemons of Chaos and Beastmen & Leadership: +4 when fighting against Norsca, Warriors of Chaos, Chaos Dwarfs, Daemons of Chaos and Beastmen (Lord's army) |
| Grudge Against Undead | 1 | - | Melee attack: +5 when fighting against Undead factions & Leadership: +4 when fighting against Undead factions (Lord's army) |
| Grudge Against the Elves | 1 | - | Leadership: +4 when fighting against Elves & Melee attack: +5 when fighting against Elves (Lord's army) |
| Grudge Against Mankind | 1 | - | Melee attack: +5 when fighting against Humans & Leadership: +4 when fighting against Humans (Lord's army) |
| Ancient Bloodline | 1 | 12 | Corruption: -1 & Growth: +10 & Control: +2 (all provinces); High King Decrees: +1 (faction*) |
| Elite Enforcer | 1 | - | Hero capacity: +1 for Thanes (faction*); Hero recruit rank: +3 for Thanes (all provinces); Upkeep: -15% for Longbeards and Hammerers units [U19] (Lord's army) |
| Fire Support | 1 | - | Hero capacity: +1 for Master Engineers (faction*); Hero recruit rank: +3 for Master Engineers (all provinces); Research rate: +10 (faction, while on the map*) |
| Advanced Forging | 1 | - | Oathgold from buildings: +10% (factionwide when on map); Hero capacity: +1 for Runesmiths (faction*); Hero recruit rank: +3 for Runesmiths (all provinces) |
| High King | 1 | 8 | Age of Reckoning Grudge Settler army size: +5 & High King Decrees: +1 (faction*); Passive ability: "High King" |
| Right the Wrongs | 1 | - | Attribute: Perfect Vigour when fighting against enemies with 1000+ Grudges & Attribute: Unbreakable when fighting against enemies with 1000+ Grudges (own army); Replenishes 20% campaign movement range after winning a battle; High King Decrees: +1 (faction*) |

### Ungrim Ironfist

Legendary Lord. 92 points on offer. Key: `wh_main_skill_node_set_dwf_ungrim`

Starts with (0 points):

- **Slayer King**: Passive ability: "Journey's End" & Melee attack: +5 & Upkeep: -25% for Slayer units [U16] (Lord's army)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Deathblow 1, Great Green Nemesis 1, Unliving Antagonist 1, Ruinous Rival 1, Brass-Lunged 1 (R4), Oath of Forging 1 (R6), Lord of the Deeps 1 (R8), Obstinacy 1 (R10), Rune of Grimnir 1 (R8), Army of Renown 3 (auto 10/20/30), Mentor [a] 3 (R30/40/50) |
|  | Deathblow | Determined Deathblow 1 (auto 5) |
|  | Determined Deathblow | Extremely Daring Deathblow [a] 1 (auto 10) |
| Yellow | - | Slayer [b] 1 (R12) |
|  | Slayer [b] | Army of One, Slayer of Many [a] 1, Dragon Slayer 1, Daemon Slayer 1, Doomseekers 1 |
|  | 2 points in the group above | Slayer King 1 |
| Yellow | - | standard line **Yellow 4** |
| Yellow | - | Full Plate Armour [a] 1 |
|  | Full Plate Armour [a] | Resolute [a] 2, Hard to Hit [a] 2, Scarred Veteran [a] 2, Ancestral Grudge [a] 2 |
|  | 4 points in the group above | Foe-Seeker 1 |
|  | Foe-Seeker | Wound-Maker [a] 2, Blade Master [a] 2, Blade Shield [a] 2, Relentless [a] 2 |
|  | 4 points in the group above | Heroic Killing Blow 1 |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Great Green Nemesis | 1 | - | Weapon strength: +15% when fighting against Greenskins (Lord's army) |
| Unliving Antagonist | 1 | - | Weapon strength: +15% when fighting against Vampire Counts (Lord's army) |
| Ruinous Rival | 1 | - | Weapon strength: +15% when fighting against Warriors of Chaos, Daemons of Chaos, Chaos Dwarfs and Norsca (Lord's army) |
| Slayer [b] | 1 | 12 | Melee attack: +10; Weapon strength: +10% |
| Dragon Slayer | 1 | - | Bonus vs Large: +10 for Slayers, Slayer Pirates and Giant Slayers units [U20] (Lord's army); Bonus vs Large: +15 |
| Daemon Slayer | 1 | - | Ward save: +5% when fighting against Warriors of Chaos, Norsca and Daemons & Melee attack: +5 when fighting against Warriors of Chaos, Norsca and Daemons (Lord's army); Melee attack: +10 when fighting against Warriors of Chaos, Norsca and Daemons |
| Doomseekers | 1 | - | Casualty replenishment rate: +10% for Ungrim, Slayers, Giant Slayers and Doomseekers units [U21] (Lord's army); Hit points: +10%; Wound recovery time: -1 turns |
| Slayer King | 1 | - | Passive ability: "Journey's End Upgraded" for Slayer units [U16] (Lord's army); Ward save: +10% |
| Heroic Killing Blow | 1 | - | Ability: "Heroic Killing Blow" |

### Mikael Leadstrong

Unique Lord (Lord). 88 points on offer. Key: `wh3_dlc25_dwf_lord_mikael_leadstrong`

Starts with (0 points):

- **Grudge Striker**: Global recruitment duration: -1 turn for all units & Recruitment cost: -15% (Lord's army)

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Oath of Forging 1 (R6), Obdurate 1 (R6), Lord of the Deeps 1 (R8), Obstinacy 1 (R10), Brass-Lunged 1 (R4), Rune of Grimnir 1 (R8), Soldiers of Renown 3 (auto 10/20/30), Mentor [a] 3 (R30/40/50) |
| Yellow | - | Stubborn Campaigner 1 (R12) |
|  | Stubborn Campaigner | Aged Defiance 1, Wisdom of the Ancients 1, Ferocity Unbowed 1 |
|  | 2 points in the group above | Resolute Tenacity 1 |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 2** |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

Choices that lock each other:

- pick one of Rune-Warded Armour / Mastercrafted Weapon / Aura of Endurance

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Stubborn Campaigner | 1 | 12 | Attribute: Perfect Vigour; Campaign movement range: +5% (Lord's army*) |
| Aged Defiance | 1 | - | Physical resistance: 15% for Longbeard units [U22] (Lord's army*) |
| Wisdom of the Ancients | 1 | - | Upkeep: -25% for Longbeards units [U22] (Lord's army*) |
| Ferocity Unbowed | 1 | - | Passive ability: "Frenzy" for Longbeard units [U22] (Lord's army*) |
| Resolute Tenacity | 1 | - | Immune to diplomatic penalties from trespassing; Armies replenish in foreign territory (Lord's army) |

### Daemon Slayer

Lord. 86 points on offer. Key: `wh3_dlc25_skill_node_set_dwf_daemon_slayer`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Deathblow 1, Ancestral Grudge [b] 1 (R4), Resolute [b] 1 (R7), Rune of Grimnir 1 (R8), Soldiers of Renown 3 (auto 10/20/30), Immortality [a] 1 (auto 20), Mentor [a] 3 (R30/40/50) |
|  | Deathblow | Determined Deathblow 1 (auto 5) |
|  | Determined Deathblow | Extremely Daring Deathblow [a] 1 (auto 10) |
| Yellow | - | Distinguished Slayer 1 (R12) |
|  | Distinguished Slayer | Army of One, Slayer of Many [a] 1, Daemons Be Damned! 1, Daemonsbane 1 |
|  | 2 points in the group above | Death Wish 1 |
| Yellow | - | standard line **Yellow 4** |
| Yellow | - | Blade Master [b] 1 |
|  | Blade Master [b] | Devastating Charge [a] 2, Hard to Hit [a] 2, Stubborn Defiance [a] 2, Deadly Blade [a] 2 |
|  | 4 points in the group above | Foe-Seeker 1 |
|  | Foe-Seeker | Wound-Maker [a] 2, Scarred Veteran [a] 2, Relentless [a] 2, Blade Shield [a] 2 |
|  | 4 points in the group above | Deadly Onslaught 1 |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Daemons Be Damned! | 1 | - | Melee attack: +5 when fighting against Daemons of Chaos & Ward save: +5% when fighting against Daemons of Chaos (Lord's army) |
| Daemonsbane | 1 | - | Armour-piercing weapon damage: +50; Melee attack: +5 |
| Death Wish | 1 | - | Bonus vs Large: +10 for Slayers, Slayer Pirates and Giant Slayers units [U20] (Lord's army); Ability: "Glorious Death"; Bonus vs Infantry: +10 for Doomseekers units [U23] (Lord's army) |
| Devastating Charge [a] | 2 | - | Charge bonus: +15/+30 |
| Stubborn Defiance [a] | 2 | - | Physical resistance: 5%/10% |
| Deadly Blade [a] | 2 | - | Melee attack: +6/+12 |

### Lord

Lord. 88 points on offer. Key: `wh_main_skill_node_set_dwf_lord`

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Oath of Forging 1 (R6), Obdurate 1 (R6), Lord of the Deeps 1 (R8), Obstinacy 1 (R10), Brass-Lunged 1 (R4), Rune of Grimnir 1 (R8), Soldiers of Renown 3 (auto 10/20/30), Immortality [a] 1 (auto 20), Mentor [a] 3 (R30/40/50) |
| Yellow | - | Prestigious Descendant 1 (R12) |
|  | Prestigious Descendant | Lords-in-Waiting 1, Ear of the Council 1, Grudges to Settle 1 |
|  | 2 points in the group above | Hack & Slash 1 |
| Yellow | - | standard line **Yellow 1** |
| Yellow | - | standard line **Yellow 2** |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

Choices that lock each other:

- pick one of Rune-Warded Armour / Mastercrafted Weapon / Aura of Endurance

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Prestigious Descendant | 1 | 12 | Unit experience gain: +5% (Lord's army); Character's aura leadership effect: +5 |
| Lords-in-Waiting | 1 | - | Physical resistance: 5% for Miner, Dwarf Warrior and Longbeard units [U4] (Lord's army); Recruit rank: +2 for Miner, Dwarf Warrior and Longbeard units [U4] (local province) |
| Ear of the Council | 1 | - | Recruitment cost: -10% (Lord's army); Local recruitment capacity: +1 (local province) |
| Grudges to Settle | 1 | - | Campaign movement range: +5%; Casualty replenishment rate: +5% (Lord's army) |
| Hack & Slash | 1 | - | Melee defence: +3 & Weapon strength: +15% for Dwarf Melee Infantry [U24] (Lord's army) |

### Runelord

Lord. 86 points on offer. Key: `wh_dlc06_skill_node_set_dwf_runelord`

Starts with (0 points):

- Built in: Rune Magic: "Rune of Speed"; Rune Magic: "Rune of Oath & Steel"

| Line | Needs | Skills and points |
|---|---|---|
| Yellow | - | Anvil of Doom [b] 1 (auto 14), Master of the Forge 2 (R3/10), Obdurate 1 (R6), Ancestral Grudge [c] 1 (R10), Brass-Lunged 1 (R4), Lord of the Deeps 1 (R8), Obstinacy 1 (R10), Rune of Grimnir 1 (R8), Soldiers of Renown 3 (auto 10/20/30), Immortality [a] 1 (auto 20), Mentor [a] 3 (R30/40/50) |
| Yellow | - | Runic Imbuement 1 (R12) |
|  | Runic Imbuement | Protective Wards 1, Slow the Winds 1, Runemaster 1 |
|  | 2 points in the group above | Master of the Ancient Lore 1 |
| Yellow | - | standard line **Yellow 8** |
| Yellow | - | standard line **Yellow 9** |
| Red | - | standard line **Red 1** |
| Blue | - | standard line **Blue 1** |

Choices that lock each other:

- pick one of Invoke Runes of Grimnir / Invoke Runes of Grungni / Invoke Runes of Valaya

| Own skill | Points | Rank | Effect |
|---|---|---|---|
| Anvil of Doom [b] | 1 | auto 14 | Mount: Anvil of Doom |
| Ancestral Grudge [c] | 1 | 10 | Weapon strength: +8%; Weapon strength: +15% when fighting against Greenskins |
| Protective Wards | 1 | - | Melee defence: +5; Physical resistance: 10% |
| Slow the Winds | 1 | - | Enemy Winds of Magic power reserve: -5 per turn (local region) |
| Master of the Ancient Lore | 1 | - | Passive ability: "Master of the Ancient Lore" |
