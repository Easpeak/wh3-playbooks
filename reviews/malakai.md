# Review: Malakai Makaisson, Masters of Innovation

Page: `malakai_playbook.html`, made for patch 9.0.5. Data: patch 9.0.6, `data/README.md`. Checked on 2026-12-26.

How to read this: `README.md` in this folder. A review lists where the page and the data disagree. It proposes no strategy. "Match" means the skills that could be meant, not a recommendation.

## The points that matter most

1. **The skill build cannot be followed.** Only 9 of 49 rows name a skill that is on Malakai's tree with points it allows. The rest are nicknames, skills of other races, or too many points.
2. **Rune of Wrath & Ruin does not slow anything.** The page uses it as a 72% slow in Tabs 3, 4, 5 and 6. The slow belongs to Rune of Slowness.
3. **Felix heals only Lords and Heroes, and only in melee.** The page counts on him healing Ironbreakers and a Malakai who stays at range.
4. **The airship cannot recruit Ironbreakers.** The flagship army is described as recruited entirely from the airship.
5. **Several ranges are wrong**, among them Thunderbarge 100 (page 200), Gyrocopters (Brimstone Guns) 60 (page 100) and Goblin Hewers 80 (page 190). The map in Tab 4 draws the wrong ones.
6. **Pit of Shades also hurts allies.** The page tells the player to drop it on Gotrek and calls it zero friendly fire.
7. **Adventure units are not free.** Each adventure costs 2,000 to 5,000 gold to start, and the units have upkeep.
8. **Tab 8 names wrong owners** for several settlements on turn 1, and the wrong way to confederate Thorgrim, Ungrim and Belegar.

## Confirmed, no change needed

- Malakai: health 4,620, armour 0, range 180, Unbreakable, 3 shots of 50 + 100 damage.
- Lord effect: -15% upkeep and +3 recruit rank for Artillery and Flying War Machines in all armies. +20% missile strength for them in his own army.
- Gotrek and Felix from turn 1. Ulrika only for Malakai among the Dwarfs.
- All rewards of the seven adventures in Tab 6, except the points listed below.
- All five traits for beaten lords in Tab 5.
- Hard: 2% more upkeep per extra army, -2 Control.
- The Silver Hall, Copper Mountain, Oathgold Mine (Galbaraz), Reclaimed Hold (Silver Pinnacle), The Great Temple of Hashut (Desecrated).
- All four armies in Tab 3 add up to 20.

## Tab 1: Exec Summary

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Airship Camp gives ambush protection, "100% immunity" (also Tabs 6, 8, 9) | Airship Camp: Ambush defence chance +75%, immune to most attrition. `mechanics_dwarfs.md` | Wrong | Yes |
| Airship Traversal has 0% interception risk (also Tab 9) | Not in the tables. Known: it can start battles, and it needs an army that has not moved this turn. `mechanics_dwarfs.md` | Missing data, look in the game | Yes |
| Finish the upgrade missions first, or they lock out after the Legendary Battle (also Tabs 6 and 9) | The script never cancels a mission when the final battle is won. `mechanics_dwarfs.md` | Wrong by the script, a look in the game would settle it | Yes |
| Activate Dragonsbane on turn 5 for free Cannons | Turn 5 is right. Starting it costs 2,000 gold. It gives 3 Cannons (Malakai's Adventures), hire price 0, upkeep 200 each before discounts. `mechanics_dwarfs.md`, `units_dwarfs_special.md` | Wrong | Yes |
| Turns 8 to 10: activate Dreadquake Destruction | The next adventure can start 5 turns after the last one, so turn 10 at the earliest. Price 2,500 gold. It gives 2 Gyrocopters and 1 Gyrocopters (Brimstone Guns). `mechanics_dwarfs.md` | Wrong | No |
| Starting units: Doomseekers, Brimstone Gyrocopter, Cannon, Miners | Starting armies are not in the tables | Missing data, screenshot of turn 1 | Yes |
| Throt, Throgg, Azazel, Daniel, Epidemius, Archaon and Astragoth all declare war early | On turn 1 the faction is at war with Maggoth Kin only. What the AI does is not in the data. `factions_dwarfs.md` | Missing data | No |
| "0% AI Battle Stat Modifier" for a fair auto-resolve | Game settings and auto-resolve are not in the data | Missing data | No |
| Alt Build B: Goblin Hewers with Stalk and Perfect Vigour | Only after missions 2 and 3 of Goblin's Monstrosity. `mechanics_dwarfs.md` | Unclear, the page does not say it needs the adventure first | Yes |

## Tab 2: 49-Pt Leveling

Skill data: `skills_dwarfs_lords.md` for his own skills, `skills_dwarfs_shared.md` for the standard lines Red 1, Blue 1 and Yellow 4.

| Rank | Page says | Data says | Type | Changes the build? |
|---|---|---|---|---|
| 2 | Route Marcher, +10% movement | Route Marcher, Blue line, +5% (confirmed in the game) | Wrong | No |
| 3 | Red Opener | Match: Inspiring Presence, 1 point | Unclear | No |
| 4 to 6 | Artillery / War Machines Red T1, 3 points | Match: Tactician 3 (Bolt Throwers, Cannons, Goblin Hewers, Grudge Throwers, Organ Guns) or Fire & Fury 3 (Irondrakes, Flame Cannons, Cannons of Malakai's Adventures). At 3 points Tactician gives missile strength and ammunition, Fire & Fury gives missile strength and reload | Unclear | Yes |
| 7 to 9 | Gyrocopters / Thunderbarge Red T1, 3 points | Match: Tradition & Innovation 3. It gives ammunition and range, not damage | Unclear | Yes |
| 10 | Malakai Unique Opener / Airship Mastery | Match: Inventor, 1 point, from rank 12. It gives Master Engineer capacity and research, nothing for the airship | Wrong | Yes |
| 11 | Deranged Munitions Upgraded | This is an ability. The skill is Master Engineer, 1 point. Needs Inventor and 2 points in Slayer [a], Tinkerer, Artillery Master or Architect | Wrong | Yes |
| 12 | Unique Node 2: Airship Growth & Build Cost | Match: Architect. Airship buildings cost 20% less, no growth | Unclear | Yes |
| 13 | Unique Node 3: Artillery & Airship Synergy | Match: Tinkerer or Artillery Master | Unclear | Yes |
| 14 | Unique Node 4: Cinderblast / Artillery Master | Two different skills. Artillery Master stands in the group after Inventor. Cinderblast Cluster Bombs stands in another line and needs Survivalist and 4 points in the group above it | Wrong | Yes |
| 15 | Unique Capstone: Spirit of Grungni Mastery | No such skill. The end of that line is Master Engineer. No skill improves the Spirit of Grungni in battle, the airship buildings do | Wrong | Yes |
| 16 to 18 | Quartermaster, 3 points, -15% army upkeep (also Tab 1 and "Pacing Verdict") | No Dwarf has it. In the Blue line only Enquiring Mind lowers upkeep: -8%, last skill of the line | Wrong | Yes |
| 19, 50 | Wary (also "Trap Skills") | No Dwarf has it. Match by effect: Alert 3, which stands after Iron-Willed | Wrong | Yes |
| 20 | Draftmaster / Blue T2 Opener, 3 points | No Dwarf has Draftmaster. The gate to Lightning Strike is Iron-Willed, 1 point, after 4 points in Miner's Instinct, Wall Breaker, Pure-Beard or Mason | Wrong | Yes |
| 20 | Immortality for free | Not on his skill tree. Free skills on it: Determined Deathblow at 5, Extremely Daring Deathblow [a] at 10, Army of Renown at 10, 20 and 30 | Unclear, look in the game | No |
| 21 to 23 | Lightning Strike 3 | Right name and points. Needs Iron-Willed, which the page never takes | Wrong | Yes |
| 24 | Renowned & Feared | No Dwarf has it. Match by place: Enquiring Mind, 1 point, needs 4 points after Iron-Willed | Wrong | Yes |
| 25 | Artillery Rank 7+ Red T2, before Rally! | Match: Morgrim's Favoured. Needs Rally! first | Wrong order | Yes |
| 26 | Air / War Machines Rank 7+ Red T2, before Rally! | Match: Dawi Firepower, which also covers Thunderers, Quarrellers, Rangers and Irondrakes. Needs Rally! first | Wrong order | Yes |
| 28 | Stand Your Ground! after Rally! | Needs 1 point in Blessed by Grungni, Dawi Firepower, Honoured by Grimnir or Morgrim's Favoured. Its numbers are right | Unclear | Yes |
| 29 to 31 | Ranged Precision / Missile Mastery, 3 points | Match: Survivalist 2 opens the line, then Always Ready 2 (reload) or Bandolier 2 (ammunition) | Unclear | Yes |
| 32 to 34 | Hard to Hit, 3 points | Hard to Hit [a], 2 points. Needs Survivalist | Wrong | Yes |
| 35 to 37 | Scarred Veteran, 3 points | Not on his tree. Match by effect: Survivalist 2, hit points +15% | Wrong | Yes |
| 38 | Deadly Onslaught, needs 4 points in Yellow T1 | Needs Cinderblast Cluster Bombs and 4 points in Blade Shield [a], Piercing Shots, Gunsight or Relentless [a] | Wrong | Yes |
| 39 | Determined / Extremely Daring Deathblow for 1 point | Both are free, at rank 5 and 10. The point goes into Deathblow, which comes before them | Wrong | Yes |
| 40 to 42 | Reload / Missile Damage T2, 3 points | Match: Piercing Shots 2, Gunsight 1, Always Ready 2 | Unclear | Yes |
| 43 to 45 | Blade Master / Wound-Maker, 3 points | Neither is on his tree. Match by effect: Ancestral Grudge [a] 2, Blade Shield [a] 2 | Wrong | Yes |
| 46 to 48, option A | Missile Infantry Red T1 for Thunderers, Trollhammers and Slayer Pirates | Match: Thunderer 3. It covers Quarrellers, Thunderers and Rangers. Irondrakes (Trollhammer Torpedoes) are under Fire & Fury, Slayer Pirates under Grimnir's Heirs | Wrong | Yes |
| 49, option A | Missile Infantry Rank 7+ Red T2 | Match: Dawi Firepower, already used at rank 26 | Wrong, taken twice | Yes |
| 46 to 49, option B | Heavy Infantry / Slayers Red T1 and Rank 7+ | Match: Grimnir's Heirs 3 and Honoured by Grimnir 1 | Unclear | No |
| 46 to 50, option C | Wary, Draftmaster | Neither exists for Dwarfs, see above | Wrong | Yes |
| Box | Rank 25: Bloodletting, mission 6 | It is mission 4. The effect is right | Wrong | No |
| Box | Two quest items | Makaisson's Persuader at rank 8, The Eyes of Grungni at rank 12 with a quest battle. `items_dwarfs_1.md` | Page gives no ranks | No |

Not on the page at all: the line Yellow 4 with Tapestry of Oaths, Ritualistic Scarring and Slayers... to Me!, and the single skills Brass-Lunged, Oath of Forging, Lord of the Deeps, Obstinacy, Rune of Grimnir and Mentor [a].

## Tab 3: 20/20 Armies

Unit data: `units_dwarfs.md`, `units_dwarfs_special.md`, `characters_dwarfs.md`.

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Ironbreakers from "Runeforge T4 / Airship". The flagship army comes "straight out of the airship" | The airship cannot recruit Ironbreakers, Hammerers or any Rangers. Ironbreakers need a Runeforge. Airship Camp opens the global recruitment pool. `buildings_dwarfs_airship.md` | Wrong | Yes |
| Thunderers from Gunsmith's Forge T3 | Arms Forge, settlement tier 2, or Arms Store on the airship | Wrong | Yes |
| Steam Gyrocopters from Foundry T4 | Gyrocopters: Tinker's Den, tier 2, or Engineering Workbench on the airship | Wrong | Yes |
| Goblin Hewers from Slayer Shrine | Gunsmith's Forge tier 3, or Streamlined Smelters on the airship | Wrong | Yes |
| Gyrocopters (Brimstone Guns): 100 m, armour-piercing, anti-large | Range 60. Per shot 14 + 4 damage and 10 + 2 explosion, so little of it pierces armour. No bonus against large. Flaming | Wrong | Yes |
| Gyrocopters: 90 m | Range 100 | Wrong | No |
| Goblin Hewers: 190 m | Range 80 | Wrong | Yes |
| Thunderbarge: 200 m | Range 100 for all its guns: 2 cannons, 12 grudge rakers, 2 cinderblast bombs | Wrong | Yes |
| Bugman's Rangers: 145 m | Range 160 | Wrong | No |
| Master Engineer: 145 m gun | Range 180 | Wrong | No |
| Doomseekers as anti-large | Doomseekers have +15 against infantry. Giant Slayers have +30 against large. The page treats them as one unit | Wrong | Yes |
| Cannon as anti-large sniper | 84 + 336 damage, no bonus against large | Wrong | No |
| Grapeshot switch | Range 200, five projectiles of 18 + 80 damage. It comes from mission 1 of Dragonsbane | Page gives no numbers | No |
| Runelord: "Wrath & Ruin (-72% Spd)" | Rune of Wrath & Ruin does damage only. Rune of Slowness: speed x0.55 for 30 s, Master Rune of Slowness: x0.4 for 45 s, one enemy unit. `skills_dwarfs_lookup.md` | Wrong | Yes |
| Felix heals Gotrek, Malakai and Ironbreakers | Blood Oath: only Lords and Heroes, only in melee, at most 2 units, radius 35 m. `skills_dwarfs_lookup.md`, `skills_gotrek_felix_ulrika.md` | Wrong | Yes |
| Longbeards (Shields) | The unit is called Longbeards | Wrong name | No |
| Thunderbarge and others: the adventure perks | Each needs its mission. The Adventure version of the Thunderbarge has no upkeep, the normal one 800 | Page does not say so | Yes |

## Tab 4: Tactical Map

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Range arcs | Thunderbarge 100, Gyrocopters (Brimstone Guns) 60, Gyrocopters 100, Goblin Hewers 80, Bugman's Rangers 160, Master Engineer 180. Right: Thunderers 145, Trollhammers 170, Malakai 180, Ulrika 180, Organ Guns 300, Cannons 440, Gyrobombers 130 | Wrong | Yes |
| Malakai with a 35 m "Artillery Master" aura | Radius 55 m, and only with the skill Artillery Master | Wrong | Yes |
| Ironbreakers throw Blasting Charges at 50 m | Range 60, minimum range 7 | Wrong | No |
| Thunderbarge "Afterburner" (also Tab 6) | The ability is called Thunderburner. It damages the Thunderbarge itself | Wrong name | No |

## Tab 5: Heroes & Forge

Hero data: `skills_dwarfs_heroes.md`. Items: `items_dwarfs_1.md`, `items_dwarfs_2.md`.

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Thane: Ironbeard, then Guardian | Guardian comes from Keeper of the Gate. Ironbeard, Keeper of the Gate and Wanderer lock each other | Wrong | Yes |
| Thane: Hard to Hit, Scarred Veteran, Deadly Onslaught | Names are right. Blade Master [b] comes first, then 4 points, Foe-Seeker, 4 points, Deadly Onslaught | Unclear | Yes |
| Runesmith: Wrath & Ruin (-72% Spd), Negation | See Tab 3. Negation is right: 40% damage resistance | Wrong | Yes |
| Master Engineer: Extra Powder, Restock, Campaign Movement, Sniper rifle nodes | Match: Break Open the Casks! and Requisition 3; Restock! is built in; Increase Mobility 3; Dead Eye, Hand-Loaded 3 and Barak Varr Handshake. Dead Eye and Grudge-Raker lock each other | Unclear | Yes |
| Dragon Slayer: Replenish Troops, Anti-Large Yellow | Replenish Troops 3 is right. Match for the rest: Distinguished Slayer, Big Game Slayer, Dragonsbane | Unclear | No |
| Gotrek: Doom-Seeker line | Match: Fate of Grimnir, then Treasure Hunter, On the Offensive, Hardened Adventurer, Unwavering. `skills_gotrek_felix_ulrika.md` | Unclear | No |
| Felix: Blood Oath upgrades | One skill: To the Bitter End. Needs Helping Hand (rank 12) and 3 points in its group | Unclear | Yes |
| Ulrika: Pit of Shades 2/2 first, Pendulum 2/2, Miasma, Arcane Conduit, The Hunger | Melkoth's Mystifying Miasma 2 comes first. The Penumbral Pendulum has 3 points. Pit of Shades has 3 and needs Evasion. The Hunger comes from Bloodforged, which needs Blight of the Skaven (rank 14) and 4 points | Wrong order | Yes |
| Ulrika by "dilemma" | Faction leader at rank 11, then build the Shooting Gallery on the airship, then hold 15,000 gold. `mechanics_dwarfs.md` | Page gives no conditions | Yes |
| Runesmith and Dragon Slayer: recruit at T3 Gromril Forge and T4 Monument | Recruitment starts at Armoury (tier 2) and Slayer Shrine (tier 3). The page names the buildings that raise the limit. Dragon Slayers also come from the airship. `buildings_dwarfs_core.md` | Unclear | No |
| Ranger's Crossbow: +20% range | +10% range, +50 base missile damage, +15% reload | Wrong | No |
| Horn of the Ancestors: Furs + Timber | Carved Obsidian + Timber | Wrong | No |
| Glaive Gun for the Master Engineer or a secondary Lord | Only Malakai, Dramar Hammerfist and Master Engineers can carry it | Wrong | No |
| Dragonhide Cloaks, Arachnarok Trophy, Rune of the Furnace as banners | They can only be given to a Slayer unit | Page does not say so | Yes |
| Master Rune of Grungni: 20% Ward, 40% Missile Res aura | +10% ward save for the unit, aura of +20% missile resistance, 35 m | Wrong | Yes |
| Rune of Seeking, Rune of Reloading | Flakkson's Rune of Seeking exists. No Rune of Reloading in the data. Rune of Burning is the other artillery rune found | Wrong | Yes |
| Malakai has 3 rune slots | Number of slots is not in the data | Missing data, look in the game | No |

## Tab 6: Adventures & Micro

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| "Free" mercenaries | Prices to start: Dragonsbane 2,000, Dreadquake Destruction 2,500, Goblin's Monstrosity 3,000, Vampireslayer 3,500, Anger of the Forest 4,000, Bloodletting 4,500, The Skaven Scheme 5,000 gold. Units have upkeep, except the Thunderbarge. `mechanics_dwarfs.md` | Wrong | Yes |
| The first battle won unlocks four more adventures, three unlock The Skaven Scheme | The game says that locked adventures open after final battles. The numbers are not in the tables | Missing data. The panel shows the number in red on a locked adventure | Yes |
| Nothing on when a final battle opens | After 3 missions for Dragonsbane and Dreadquake Destruction, after 4 for the other five | Page does not say so | Yes |
| Deranged Munitions: reload and missile buff | One allied unit, 30 s, missile damage x1.5 and magical attacks. No reload. The upgraded form covers a radius of 35 m | Wrong | Yes |
| Scenario 3: summon the Spirit of Grungni at T = 5 s | First use after 120 s, one use | Wrong | Yes |
| Scenario 2: Pit of Shades centred on Gotrek, "Zero Friendly Fire" | Pit of Shades and The Penumbral Pendulum also hurt allies. `skills_dwarfs_lookup.md` | Wrong | Yes |
| Scenario 2: Blood Oath heals nearby Ironbreakers | See Tab 3 | Wrong | Yes |
| Scenario 3: pull back at 50% so Emergency Repairs heals to full | It starts by itself below 50% health, once per battle, 10% health per second for 2 s | Wrong | Yes |
| Scenario 6 (also Tabs 3 and 4): Wrath & Ruin freezes Bloodthirsters | See Tab 3. The rune also works on grounded targets only | Wrong | Yes |

## Tab 7: Holding & Risks

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Adventure mercenaries cost 0 upkeep while in the pool | The upkeep numbers belong to hired units. Nothing in the data gives the pool a cost, but the 2,000 to 5,000 gold are paid at the start | Unclear | Yes |
| Upkeep of the holding armies | Fits the base numbers in `units_dwarfs.md` | Confirmed | No |
| "Reliably wins" in auto-resolve | Auto-resolve is not in the data | Missing data | Yes |
| Evidence audit: Adventure rewards and stats "strong, directly verified" | The points above show otherwise for ranges, runes, healing and prices | Wrong | No |

## Tab 8: Empire & Airship

Owners and climates on turn 1: `map_settlements_1.md`, `map_settlements_2.md`. Landmarks: `buildings_dwarfs_landmarks_1.md` and `_2`.

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Gianthome Mountains = Kraka Drak + Sjoktraken | A third settlement: Lair of the Troll King, also held by Maggoth Kin | Missing on the page | Yes |
| Confederate Thorgrim, Ungrim and Belegar through the Age of Reckoning (also Tab 9) | Through the Book of Grudges, tab Legendary Lords. Price 7,500 settled grudges per lord, plus 10% for each settlement his faction owns. 5 turns pause between two. `mechanics_dwarfs.md` | Wrong | Yes |
| Mount Gunbad comes with Thorgrim or Ungrim | On turn 1 it belongs to Crooked Moon. Brightstone Mine gives Golden Idols and 800 gold, no Gemstones | Wrong | Yes |
| Karak Izor comes with Belegar | On turn 1 it belongs to Broken Nose. Belegar starts in Zarakzil | Wrong | Yes |
| Karag Dromar: confederate Zhufbar or free it from Vampires or Azhag | On turn 1 it belongs to Clan Scruten | Wrong | No |
| Praag / Kislev (Ice Court) | Praag belongs to the Ropsmenn Clan. The Ice Court holds Kislev and Zavastra | Wrong | No |
| Tower of Zharr, home of Zhatan | No settlement with that name. The Warhost of Zharr holds The Volary and Granite Spikes | Wrong | Yes |
| Silver Pinnacle on the way | On turn 1 it belongs to The Lahmian Sisterhood | Page does not say so | No |
| Karaz-a-Karak: +50% income in its province, +25% in neighbouring ones | The hold gives 100 to 300 gold, growth and Control. No such percentages in the data | Wrong | Yes |
| 7-slot Deeps | 8 building slots with the Entrance Halls, so 7 free ones. A normal capital has 6, a minor settlement 4 | Confirmed | No |
| Nothing on the price of a Deeps | A Great Gate costs 9,000 gold, 2 growth points and 1 of the High King Decrees. Malakai starts with 1 | Missing on the page | Yes |
| Guild Foundries for the wide empire | Guild Foundries change the income of the settlement by -5% per settlement owned and +5% per turn number. Repurposed Guild Foundries have no such rule. `buildings_dwarfs_deeps.md` | Unclear which one is meant | Yes |
| Drinking Halls in the Deeps | Locked until Construction Guilds, Toolmakers' Guild and Warrior's Guild are researched | Page does not say so | Yes |
| Repurposed Counting Room needs Control 50 for +5 research | +5 research always, +5 more at Control 50. The -1% upkeep needs Control 50 | Wrong | No |
| Beer Hall, Mess Hall and Cargo Racks double airship growth | The hull gives +10. Cargo Racks +5, Storage Hold +10. Beer Hall and Mess Hall lower upkeep and give no growth. `buildings_dwarfs_airship.md` | Wrong | Yes |
| Engineering Workbench to Assembly Line unlock Cannons, Organ Guns and Thunderers | They unlock Gyrocopters, Gyrobombers and the Thunderbarge. Cannons and Organ Guns come from Streamlined Smelters and Automated Foundry, Thunderers from Arms Store. `buildings_dwarfs_airship.md` | Wrong | Yes |
| Phase 2: Firing Range, Signals Network, Larger Propellers and Optimised External Access Port add missile strength, ammunition and lower upkeep | Firing Range gives recruit rank and experience. No airship building gives missile strength or ammunition. Lower upkeep comes from Beer Hall, Mess Hall and Air Distillery | Wrong | Yes |
| Guard Hall = walls | Guard Hall adds defences, but battles there are still unwalled. `buildings_dwarfs_settlement.md` | Wrong | Yes |
| High King's Authority after Rat Poison | Needs Dwarf Treasuries. `technologies_dwarfs.md` | Wrong | Yes |
| Early detour: Valaya's Protection against Throt | Needs Scrutinise Guild Leaders, which needs Underway Trade Caravans and 7 of the first Guilds technologies | Wrong | Yes |
| Superior Black Powder: +10% range and missile strength | Right, but only for Thunderers and Slayer Pirates | Unclear | No |
| Short Victory: Silver Hall and airship frame | Also: 4 final battles of the adventures, an Age of Reckoning at Gorm twice, and one Legendary Grudge. `factions_dwarfs.md` | Missing on the page | Yes |

## Tab 9: Lore & Roleplay

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Garagrim by levelling and Slayer infrastructure | Faction leader at rank 10, then 8 Slayer type units, exact list in `mechanics_dwarfs.md` | Page gives no conditions | No |
| Gotrek and Felix use no Hero limit | Upkeep 0 is right. The Hero limit is not in the data | Missing data | No |
| Clan Moulder is a Legendary Grudge | The Thaggoraki Menace: destroy Clan Skryre and Clan Moulder, and hold Skavenblight and Hell Pit | Unclear, Hell Pit alone is not enough | Yes |

## Checks only the user can do

| Question | Where to look |
|---|---|
| Starting army of Malakai | Screenshot of turn 1 |
| How many final battles does each locked adventure need? | Malakai's Adventures panel, red text |
| Do missions stay open after the final battle of their adventure? | The same panel, after the first final battle |
| Does Fire & Fury give Cannons (Malakai's Adventures) the bonus? | Unit card in his army, before and after the skill |
| Can Airship Traversal be intercepted? | Tooltip of the stance |
