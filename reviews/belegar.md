# Review: Belegar Ironhammer, Clan Angrund

Page: `belegar_playbook.html`, made for patch 9.0.5. Data: patch 9.0.6, `data/README.md`. Checked on 2026-12-28.

Two points are settled since then, 2026-12-29: the trait Clan Angrund Ancestor gives each Ancestor +1 Hero capacity of his kind, so he takes no place away. The Dragonback Grudge asks for a Hero action against Ekrund. Both stand in `data/factions_dwarfs.md`. The check of Gemini's brief is `belegar_brief.md`.

How to read this: `README.md` in this folder. A review lists where the page and the data disagree. It proposes no strategy. "Match" means the names that could be meant, not a recommendation.

## The points that matter most

1. **The page is wrong about what hurts the Ancestors.** Its first rule, in six tabs, is to hide them from Warplock Jezzails and Plague Monks, because these do magical damage. In the game files both do normal damage, so the 55% physical resistance of the Ancestors works against them. What does magical damage among the Skaven, besides others: Warp Lightning Cannons, Plagueclaw Catapults, Poisoned Wind Globadiers and Mortars, Warpfire Throwers, Plague Monk Censer Bearers, Doomwheels, Ikit Claw.
2. **Karak Hirn can join for free, and the page never says so.** On turn 1 a mission starts: win 2 battles against Broken Nose. Its reward is a choice, and one option is to confederate Karak Hirn.
3. **Karak Eight Peaks belongs to neither Queek nor Skarsnik.** The Crooked Moon Mutinous Gits hold it with an army that the script makes stronger on Hard. Skarsnik gets a hidden boost for the whole campaign when you play Belegar.
4. **Rune of Wrath & Ruin does not slow anything, and it hurts your own troops.** The page tells the player to cast it on his own hero with "zero friendly fire".
5. **Quartermaster and Wary do not exist for Dwarfs.** Tab 2 is already right about it, but Tabs 1, 5, 7 and 8 still build on them.
6. **Two plans cannot work as written:** Valaya's Protection before the war with Ikit Claw needs at least 9 other technologies first, and Zarakzil can never have walls.
7. **The tables count the four Ancestors against the Hero limit.** The page says "zero Hero cap" in Tabs 2, 3 and 9. Their upkeep of 0 is right.
8. **Lords are not confederated through the Age of Reckoning,** but through the Book of Grudges, at a price.

## Confirmed, no change needed

- **The skill build in Tab 2.** 49 points from rank 2 to 50 and the three variants for ranks 46 to 50: every name, line, rank, gate, maximum and number fits the data. The two texts beside the table are right too: Enquiring Mind at rank 12 as the fastest way to lower upkeep, and the ranks of his two quest items.
- Belegar: health 5,988, melee attack 60, melee defence 60, Expert Charge Defence, Siege Attacker, +20% missile block for his army.
- Missile block in his army: Ironbreakers and Longbeards 75%, Bugman's Rangers 55%.
- Upkeep +50% until Karak Eight Peaks is taken. It ends in the moment the settlement is taken.
- An Oath Fulfilled, the reward for Karak Eight Peaks: lord recruit rank +5, Control +4 in all provinces, +100 unit experience per turn, leadership +10 against Greenskins.
- Faction: Vanguard Deployment in Underway battles, leadership +10 when laying siege, one more High King Decree at the start.
- Copper Mountain, Oathgold Mine, Deep Magma Caverns, Peg Street Pawnshop, The Silver Hall, Reclaimed Hold, Ironbrow's Weapons Shops: the numbers are right.
- All traits for beaten lords in Tab 5.
- Gear: every item in Tab 5 exists. Prices and effects are right except for the rows below.
- Upkeep of the two holding armies in Tab 7 fits the base numbers.
- All four armies in Tab 3 add up to 20.
- Three special Deeps with 7 free slots and without Blocked Tunnels: Karak Eight Peaks, Skavenblight, Zharr-Naggrund.

## Tab 1: Exec Summary

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| "Quartermaster 3/3 by rank 5" cuts the upkeep (also in the opening checklist, turns 8 to 10, and in Tab 7) | No Dwarf has it. The only skill of his that lowers upkeep is Enquiring Mind, -8%, last of the Blue line, rank 12 at the earliest. `skills_dwarfs_shared.md` | Wrong | Yes |
| Warplock Jezzails, Plague Monks and Daemons do magical damage: pull Lunn and Halkenhaf behind the line (also Tabs 3, 4, 5, 6 and 7) | Warplock Jezzails: 6 + 30, not magical. Plague Monks: 24 + 8, not magical. Daemons: right. `enemies_skaven_1.md` | Wrong | Yes |
| Nothing on Karak Hirn (Tab 9 names it only as a trade partner) | Mission "The Immediate Threat" from turn 1: win 2 battles against Broken Nose. Then a choice: Karak Hirn joins you, or 2,000 gold, or better relations. Karak Hirn holds Karak Hirn and Mighdal Vongalbarak. The mission is cancelled if Karak Hirn is destroyed. `factions_dwarfs.md` | Missing on the page | Yes |
| Nothing on the other grudges of turn 1 | The Dragonback Grudge (Ekrund): 300 settled grudges and 2,500 gold. The Perfidious Sneak Grudge (4 battles won against Crooked Moon): 2,500 gold and a Master Rune of Spite. The Mad Rodent Grudge (5 battles won against Clan Mors): 2,500 gold. `factions_dwarfs.md` | Missing on the page | Yes |
| "Zero Hero cap" for the four Ancestors (Tabs 2, 3 and 9) | By the tables all four count like a normal Thane, Runesmith or Master Engineer. Upkeep 0 is right. `factions_dwarfs.md` | Wrong by the tables, a look at the Hero panel would settle it | Yes |
| Unify The Vaults: Zarakzil, then Karak Izor | The province has a third settlement, Karak Bhufdar. Broken Nose holds both it and Karak Izor. `map_belegar_1.md` | Missing on the page | Yes |
| Build walls in Karak Izor and Zarakzil | Karak Izor can have walls. Zarakzil is a minor settlement, its battles stay unwalled. `map_belegar_1.md`, `buildings_dwarfs_settlement.md` | Wrong | Yes |
| Wipe Skrag in Tilea and the Border Princes | On turn 1 his faction, the Disciples of the Maw, holds one settlement: Karak Angazhar, Mountain climate, next to Karak Izor and Karak Hirn. It is at war with the Border Princes. `map_belegar_1.md`, `rivals_2.md` | Missing on the page | Yes |
| Trade and non-aggression with Tilea, Border Princes, Bretonnia, Empire and Dwarf holds | On turn 1 there are only two treaties: non-aggression with the Border Princes, and non-aggression, trade and military access with Karak Hirn. `factions_dwarfs.md` | Page does not say so | No |
| Starting army: Hammerers and Rangers | Starting armies are not in the tables | Missing data, screenshot of turn 1 | Yes |
| "0% AI Battle Stat Modifier" for a fair auto-resolve | Game settings and auto-resolve are not in the data | Missing data | No |
| Selling Tilean towns brings 15,000 to 25,000 gold (also Tabs 7 and 8) | What the AI pays is not in the data | Missing data | No |

## Tab 2: 49-Pt Leveling

No errors in the skills. See "Confirmed" above. The box "Automatic unlocks" repeats the Hero limit of Tab 1. One point for the strategist: the four Ancestors begin at rank 5 with four skills already taken by the script, and the page has no level path for them. In the table Level path these four skills are the ranks 2 to 5, and the choices start at rank 6. `factions_dwarfs.md`, table "Characters at the start".

## Tab 3: 20/20 Armies

Unit data: `units_dwarfs.md`, `characters_dwarfs.md`.

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Ancestors have "lower HP pools" | Health is the same as that of a normal Hero of their kind: Thanes 4,168, engineer and runesmith 3,908. What they lack: armour 0, no missile and no spell resistance. What they have: 55% physical resistance, Unbreakable, Causes Terror, Strider, magical attacks. `characters_dwarfs.md` | Wrong | Yes |
| Thunderers from Gunsmith's Forge T3 | Arms Forge, settlement tier 2 | Wrong | Yes |
| Gyrocopters from Foundry T4 | Tinker's Den, settlement tier 2 | Wrong | Yes |
| Bugman's Rangers and Rangers | Clan Angrund can recruit Rangers from a Ranger Outpost at settlement tier 1, other Dwarfs need tier 2. Bugman's Rangers need Ranger Barracks, tier 3. `buildings_dwarfs_core.md` | Page does not say so | Yes |
| Bugman's Rangers: 145 m | Range 160 | Wrong | No |
| Gyrocopters (Brimstone Guns): 100 m, armour-piercing, bonus against large | Range 60. Per shot 14 + 4 damage and 10 + 2 explosion, so little of it pierces armour. No bonus against large. Flaming | Wrong | Yes |
| Gyrocopters (Brimstone Guns) snipe Warplock Jezzails | Jezzails shoot 275 m, the Brimstone Guns 60 m | Wrong | Yes |
| Cannons: bonus against large | 84 + 336 damage, no bonus against large | Wrong | No |
| Master Engineer and Dramar: 145 m gun | Range 180 | Wrong | No |
| Longbeards (Shields) | The unit is called Longbeards | Wrong name | No |
| Wrath & Ruin (-72% speed), for Throni and the Runelord (also Tabs 4, 5, 6 and 9) | Rune of Wrath & Ruin does damage only, on the ground only. Rune of Slowness: speed x0.55 for 30 s on one enemy unit. `skills_dwarfs_lookup.md` | Wrong | Yes |
| Ballistic Instructor "removed in WH3" | On no skill tree of the game | Confirmed | No |
| "Max 1 Engineer per army", the 35 m aura "does not stack" | Nothing in the data limits engineers to one per army. The 35 m auras come from the items Gatekeeper's Helm and Prospector's Spyglass, not from the engineer. Whether two of them add up is not in the data | Missing data | No |
| Runelord at rank 6: "only a few turns away from the Anvil of Doom" | The rank of the mount is not in the data files | Missing data | No |

## Tab 4: Tactical Map

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Range arcs | Bugman's Rangers 160, Gyrocopters (Brimstone Guns) 60, Master Engineer 180. Right: Thunderers 145, Trollhammers 170, Organ Guns 300, Cannons 440 | Wrong | Yes |
| "Dramar / Belegar aura 35 m" | Belegar has a 35 m aura only with the skill Aura of Endurance. Mighty Oath Stone works on all allies within 55 m. `skills_dwarfs_lookup.md` | Unclear | Yes |
| Control group 2 mixes Thunderers with hidden Rangers | Rangers and Bugman's Rangers have Stalk and Vanguard Deployment, Thunderers have neither | Unclear, the page does not say how the group stays hidden | No |

## Tab 5: Ancestors & Forge

Hero data: `skills_dwarfs_heroes.md`. Items: `items_dwarfs_1.md`, `items_dwarfs_2.md`.

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| King Lunn and Halkenhaf: Ironbeard, then Guardian | Guardian comes from Keeper of the Gate. Keeper of the Gate, Ironbeard and Wanderer lock each other | Wrong | Yes |
| King Lunn and Halkenhaf: the combat line from the start | They already have Blade Master [b], Devastating Charge, Hard to Hit and Deadly Blade at rank 5. Their own line opens with Ancestral Might at rank 12. The page does not name it | Missing on the page | Yes |
| Dramar: Extra Powder, Restock, Campaign Movement, sniper skills | Match: Requisition 3, Restock! is built in, Increase Mobility, Dead Eye with Hand-Loaded 3 and Barak Varr Handshake. He already has Break Open the Casks!, Increase Mobility, Wound and Boost Income. Dead Eye and Grudge-Raker lock each other | Unclear | Yes |
| Throni: Rune of Wrath & Ruin 2, Rune of Negation 2, Rune of Oath & Steel | Each has 3 points for him, not 2. He already has the first point of Rune of Speed, Wrath & Ruin, Oath & Steel and Damping. Negation needs Forgefire, which needs 4 points in the group above | Wrong | Yes |
| Rune of Oath & Steel: armour and melee defence | Armour +30 for all allies within 35 m. No melee defence | Wrong | Yes |
| Ranger's Crossbow: +20% range | +10% range, +50 base missile damage, +15% reload | Wrong | No |
| Horn of the Ancestors: Furs + Timber | Carved Obsidian + Timber | Wrong | No |
| The Pawnshop in Sartosa unlocks The Ankor Chain | It needs Golden Idols and Salt. The Pawnshop gives no Salt. Ironwarden's Tankard and Old Guard's Tankard are right: Dwarf Beer | Wrong | No |
| Master Rune of Spite turns Belegar into a "Mortis Engine" | 4 damage per second to up to 4 models within 35 m, only while he fights in melee. One copy in a campaign, and one more as the reward of The Perfidious Sneak Grudge | Unclear, the number is small | Yes |
| Master Rune of Grungni: 20% ward, 40% missile resistance aura | +10% ward save for the unit, +20% missile resistance for allies within 35 m | Wrong | Yes |
| Master Rune of Groth One-Eye: Unbreakable aura | Leadership +8 within 35 m, the unit causes fear or terror. Nothing makes anybody Unbreakable | Wrong | Yes |
| Rune of Seeking, Rune of Reloading | Flakkson's Rune of Seeking exists. No Rune of Reloading in the data | Wrong | Yes |
| Skrag's trait "does nothing for Dwarfs" | It lowers the chance of a miscast by 10%. The Master Runes of Throni and of Runelords have a miscast chance of 50% | Unclear | No |
| Gorbad's trait widens Belegar's Aura of Endurance | It widens the leadership aura by 25%. Aura of Endurance is an ability with a fixed radius of 35 m | Wrong | No |
| Skarsnik's trait stacks with Wary | No Dwarf has Wary. Match by effect: Unflappable 3 | Wrong | No |
| Gorbad Ironclaw at Iron Rock | He holds Black Crag and Karag Dron. Iron Rock belongs to Scabby Eye. `rivals_1.md` | Wrong | Yes |
| Iron from the mines of The Vaults | Iron: Karak Hirn, Iron Rock. The Vaults have Timber (Karak Bhufdar). `map_belegar_1.md` | Wrong | Yes |

## Tab 6: Runes & Micro

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Cast Wrath & Ruin centred on your own hero, "zero friendly fire" (also scenarios 1, 3 and 6) | It also hurts allies, radius 15 m. `skills_dwarfs_lookup.md` | Wrong | Yes |
| Mighty Oath Stone: melee defence and leadership for Belegar | Melee defence +24 and Expert Charge Defence for him and all allies within 55 m, 25 s. No leadership | Wrong | Yes |
| Rune of Negation as single target or area | One allied unit within 100 m, 24 s. The 40% damage resistance is right | Unclear | Yes |
| Scenario 2: hold the Ancestors back until Jezzails and Plague Monks are dead | See Tab 1. Against Warp Lightning Cannons, Plagueclaw Catapults and Poisoned Wind the advice fits | Wrong | Yes |
| Scenario 1: Ogres and early Greenskins do no magical damage | Right for Ogre Bulls, Gorgers, Skrag and all Greenskin infantry. Magical: Yhetees, Thundertusk, Firebelly, Greasus. `enemies_ogre_kingdoms.md` | Confirmed, with exceptions | No |
| Scenario 3: 2 or 3 Cannons and Grudge Throwers against a normal garrison | The army of the Mutinous Gits gets on turn 1 on Hard: 2 Black Orcs (Great Weapons), 4 Orc Big 'Uns, 2 Night Goblin Archers, 2 Orc Arrer Boyz, 1 Trolls, on top of its own units. Its lord gains experience every turn, so waiting makes him stronger. `factions_dwarfs.md` | Missing on the page | Yes |
| Scenario 4: every stack caught in the Underway is wiped out | Not in the data | Missing data | No |
| Scenario 5: Gyrocopters (Brimstone Guns) snipe Jezzails | See Tab 3 | Wrong | Yes |

## Tab 7: Holding & Risks

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Guard Hall = walls | Guard Hall adds defences, but battles there are still unwalled. `buildings_dwarfs_settlement.md` | Wrong | Yes |
| Quartermaster 3 in ranks 3 to 5 | See Tab 1 | Wrong | Yes |
| "Reliably wins" in auto-resolve | Auto-resolve is not in the data | Missing data | Yes |
| Risk 1: Jezzails and Plague Monks melt the Ancestors | See Tab 1 | Wrong | Yes |
| Nothing on losing Karak Eight Peaks again | Control -5 in all provinces until it is retaken. The +50% upkeep does not come back. `factions_dwarfs.md` | Missing on the page | Yes |
| Nothing on Skarsnik's strength | Crooked Moon gets for the whole campaign: upkeep -25%, income +50%, +100 unit experience per turn, Control +4. `factions_dwarfs.md` | Missing on the page | Yes |

## Tab 8: Empire & Eight Peaks

Land: `map_belegar_1.md` to `_3`. Landmarks: `buildings_dwarfs_landmarks_1.md` and `_2`.

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Take Karak Eight Peaks from Queek or Skarsnik | The Crooked Moon Mutinous Gits hold it and Valaya's Sorrow. Queek starts in Misty Mountain, Skarsnik in Mount Gunbad, and both are at war with the Mutinous Gits, so they can take it first | Wrong | Yes |
| Ancestor Tombs cost 15,000 gold | 10,000 gold and 10 turns. The two levels before it cost 6,000 and 8,000 | Wrong | Yes |
| Ancestor Tombs: magical attacks in Karak Eight Peaks and the provinces next to it | The game text says factionwide | Wrong | Yes |
| Nothing on the price of the settlement itself | Karak Eight Peaks is cheap to upgrade: 800, 1,600, 3,200, 4,800 and 7,200 gold. A normal capital: 1,200, 2,500, 5,000, 10,000 and 20,000 | Missing on the page | Yes |
| Nothing on Grand Underway Junction | A second landmark in Karak Eight Peaks, tier 3: income +10% in the province, growth +5 everywhere, Ironbreakers -5% upkeep and +3 recruit rank, 2 Ironbreakers in the garrison | Missing on the page | Yes |
| Nothing on the price of a Deeps | A Great Gate costs 9,000 gold, 2 growth points and 1 High King Decree. Clan Angrund starts with 2 | Missing on the page | Yes |
| Hall of Remembering: +3 Grudge Settler units per special Deeps | Only the Ornate level gives +3. All three levels together: 9,000 gold and 2,200 Oathgold, and each age asks for 10% more settled grudges. `buildings_dwarfs_deeps.md` | Unclear | Yes |
| Guild Foundries for the wide empire | Guild Foundries change the income of the settlement by -5% per settlement owned and +5% per turn number. Repurposed Guild Foundries have no such rule | Unclear which one is meant | Yes |
| Seal the Hold! for the tall empire | It lowers growth by 100 in the province. Its best effects need 5 or fewer settlements | Page does not say so | Yes |
| Valaya's Protection before marching into Ikit and Queek (also scenario A) | Needs Scrutinise Guild Leaders, which needs Underway Trade Caravans, which needs any 7 of the first Guilds technologies. `technologies_dwarfs.md` | Wrong | Yes |
| High King's Authority after Rat Poison | Needs Dwarf Treasuries | Wrong | Yes |
| Scenario A: Wary 1 at rank 6 | No Dwarf has it | Wrong | Yes |
| Confederate Thorgrim, Ungrim, Thorek and Malakai through the Age of Reckoning (also Tab 9) | Through the Book of Grudges, tab Legendary Lords. Price 7,500 settled grudges per lord, plus 10% for each settlement his faction owns. 5 turns pause between two. `mechanics_dwarfs.md` | Wrong | Yes |
| Sartosa: hold it as tier S | Temperate climate: unsuitable. Construction +30%, income -15%, Control -1, replenishment -8%. The amounts of the Pawnshop are 2 or 3 of each resource | Page does not say so | Yes |
| Karag Dromar: confederate Zhufbar or free it from Vampires | On turn 1 it belongs to Clan Scruten | Wrong | No |
| Mount Gunbad: gold and Gemstones | Brightstone Mine gives Golden Idols and 800 gold, no Gemstones | Wrong | No |
| Karaz-a-Karak: +50% income in its province, +25% in neighbouring ones | No such percentages in the data. Throne Hall of the High King: +5% income in the province, +2 lord recruit rank everywhere | Wrong | Yes |
| Great Halls of Nagashizzar: 450 gold | 200 gold. The +50 Vampiric corruption is right | Wrong | No |
| Reclaimed Hold in Silver Pinnacle | Right, but Sealed Tombs must stand 10 turns first, and the Undead attack during that time. On turn 1 The Lahmian Sisterhood holds it | Page does not say so | No |
| Short Victory: only Karak Eight Peaks is named | Also: one Legendary Grudge, destroy the Mutinous Gits and Crooked Moon, 60 ranks together across Belegar and his Ancestors, and an Age of Reckoning at Gorm twice. Reward: growth +30 and upkeep -10% for all armies. `factions_dwarfs.md` | Missing on the page | Yes |
| "The only Dwarf who can grab two special Deeps by turn 35" | Travel time is not in the data | Missing data | No |

## Tab 9: Lore & Roleplay

| Page says | Data says | Type | Changes the build? |
|---|---|---|---|
| Gotrek and Felix: "mid-early rank" and a brewery | Belegar at rank 15, then win the quest battle "The Adventures of Gotrek & Felix". No building. `mechanics_dwarfs.md` | Wrong | Yes |
| Felix heals Belegar and all four Ancestors all the time | Blood Oath: only Lords and Heroes, only in melee, at most 2 units, radius 35 m. `skills_gotrek_felix_ulrika.md` | Wrong | Yes |
| Garagrim: levelling and Slayer infrastructure | Faction leader at rank 10, then 8 Slayer type units, exact list in `mechanics_dwarfs.md` | Page gives no conditions | No |
| The Ancestors come with "The King & The Warlord" | Which DLC a character needs is not in the data | Missing data | No |
| Peace with Skarsnik is never signed, as a roleplay rule | The script switches it off anyway. The Mutinous Gits accept no diplomacy at all. `factions_dwarfs.md` | Confirmed | No |

## Wishes of the user that hold for every lord

He decided these while we worked on Malakai. They are for the strategist.

- The legendary lord and the generic lords are kept completely apart. Each has options, and levels, gear, traits and heroes depend on the army he leads.
- Armies are built around Thanes rather than Runesmiths. Lowering corruption is not their main job.
- The formation always fits the tactics, for each army and against each late enemy.
- Threats include friends who become enemies.
- Keep the Eight Peaks theme. The user likes it.

## Checks only the user can do

| Question | Where to look |
|---|---|
| Starting army of Belegar | Screenshot of turn 1 with the army panel open |
| Do the four Ancestors use up Hero capacity? | Hero panel on turn 1: numbers for Thanes, Runesmiths and Master Engineers |
| What counts for The Dragonback Grudge: taking Ekrund, or also sacking it? | Text of the mission on turn 1 |
| What does the choice after The Immediate Threat say? | The event after 2 victories against Broken Nose |
