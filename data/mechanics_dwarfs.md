# Dwarfs: faction mechanics

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Read from the campaign scripts and tables, not from descriptions. Unit lists such as [U4]: `skills_dwarfs_lookup.md` for [U1] to [U31], `lookup_dwarfs_groups.md` for higher numbers.
`[T]` for the whole file: one source.

## Commandments

| Commandment | Effects | Who |
|---|---|---|
| Venerate the Ancestors | Corruption: -3 & Control: +4 (local province*) | every faction |
| High King's Tribute | Oathgold from buildings: +10%; Income from all buildings: +5% | every faction |
| Empower the Guilds | Construction cost: -10% for all buildings; Tradable resources produced: +5% (factionwide); Growth: +15 (local province*) | every faction |
| Masters of Steel and Stone | Recruitment cost: -10% & Local recruitment capacity: +1 (local province*) | every faction |

## Age of Reckoning

- One age lasts 15 turns. At its end the share of settled grudges decides the level.
- Target = 75% of the grudges of all factions you have met, plus 1000. This is multiplied by 100% plus three changes: the level of the last age (level 0 +20%, level 1 -20%, level 2 -10%, level 3 0%, level 4 +10%, level 5 +20%; level 0 means the age was delayed), the difficulty (Easy -20%, Normal 0%, Hard +5%, Very Hard +10%, Legendary +20%) and effects that change the requirement.
- There is no target while all grudges in the world together are 5000 or less, or while you have met nobody with grudges.
- Grudges are settled by winning a battle against the army that carries them, or by taking the settlement. Several Dwarf factions in the battle share them.
- When an age ends with level 1 or more, a dilemma offers to delay the next one. A delayed age counts as level 0 for the next target.
- A delayed age settles nothing. It ends at level 0, without the rewards and without the higher upkeep of levels 1 and 2. The effects of the level reached before it keep running for these 15 turns.

| Level | Name | Share of the target | Effects during the next age | Grudge Settlers units added to the pool, one each |
|---|---|---|---|---|
| 0 | - | first cycle or delay | - | - |
| 1 | Elgi | 0% to 24% | Upkeep: +100% for Grudge Settler units [U46] (all armies); Growth: -15 & Control: -2 (all provinces) | - |
| 2 | Skruff | 25% to 49% | Grudge Settler Quarrellers and Slayers added to available Grudge Settler mercenaries (faction*); Upkeep: +50% for Grudge Settler units [U46] (all armies) | Quarrellers (Great Weapons), Slayers |
| 3 | Tromm | 50% to 74% | Grudge Settler Quarrellers, Slayers, Grudge Throwers and Longbeards added to available Grudge Settler mercenaries (faction*); Growth: +10 & Control: +1 (all provinces) | Quarrellers (Great Weapons), Slayers, Grudge Throwers, Longbeards (Great Weapons) |
| 4 | Gorm | 75% to 99% | Grudge Settler Quarrellers, Slayers, Grudge Throwers, Longbeards, Irondrakes and Hammerers added to available Grudge Settler mercenaries (faction*); Upkeep: -25% for Grudge Settler units [U46] (all armies); Growth: +25 & Control: +3 (all provinces) | Quarrellers (Great Weapons), Slayers, Grudge Throwers, Longbeards (Great Weapons), Irondrakes, Hammerers |
| 5 | Gnollengrom | 100% | Spawns a temporary army of Grudge Settler units & All Grudge Settler units added to available Grudge Settler mercenaries (faction*); Upkeep: -50% for Grudge Settler units [U46] (all armies); Growth: +50 & Control: +5 (all provinces) | Quarrellers (Great Weapons), Slayers, Grudge Throwers, Longbeards (Great Weapons), Irondrakes, Hammerers, Gyrocopters (Trollhammers), Flame Cannons |

At level 5 an army led by a Daemon Slayer appears next to the faction leader, or at the home settlement if he is wounded or at sea. It has 9 units drawn at random from the Grudge Settlers units, more with effects such as The Way of the Clans. It leaves when the next age ends. Effects on it: Grudge Settler armies last until the end of the current Age of Reckoning or their deaths (own army*); None of your units will replenish.

### Where grudges come from

| Event | Grudges |
|---|---|
| Army stands in Dwarf land, per turn | 10 |
| Raiding | 25 |
| Attack on a Dwarf army or settlement | 30 |
| Hero action against Dwarfs, success or failure | 25 or 10 |
| Settlement occupied, sacked or razed, per tier | 45, 25 or 50 |
| Dwarf units killed, per 1000 points of army value | 2 |
| Treaty broken | 45 |
| War declared | 75 |
| Treaty signed | -30 |
| Peace signed | -70 |
| Settlement of the old Dwarf realm in other hands | 250 legendary, 100 hold, 50 other |

Multiplied by culture: x1.3 for Beastmen, Chaos Dwarfs, Daemons of Chaos, Greenskins, Khorne, Nurgle, Skaven, Slaanesh, Tzeentch, Warriors of Chaos; x1.15 for Dark Elves, High Elves, Norsca, Undead Legions, Vampire Coast, Vampire Counts, Wood Elves.

- Legendary settlements of the old realm: Karak Azul, Karak Eight Peaks, Karak Izor, Karak Kadrin, Karak Zorn, Karaz-a-Karak, Kraka Drak.
- Holds of the old realm: Barak Varr, Ekrund, Karak Azorn, Karak Bhufdar, Karak Hirn, Karak Norn, Karak Ungor, Karak Vlag, Karak Ziflin, Mount Silverspear, Silver Pinnacle, Uzkulak, Zhufbar.
- Other settlements of the old realm: Ash Ridge Mountains, Barag Dawazbag, Bitterstone Mine, Black Crag, Black Iron Mine, Crooked Fang Fort, Death Pit, Dok Karaz, Dragonhorn Mines, Dringorackaz, Eye of the Panther, Fallen King Mountain, Gnashrak's Lair, Granite Massif, Grimhold, Grom Peak, Iron Rock, Karag Dromar, Karag Dron, Karag Orrud, Karak Angazhar, Karak Azgal, Karak Azgaraz, Karak Dum, Karak Krakaten, Karak Raziak, Karak Vrag, Khazid Irkulaz, Kradtommen, Mighdal Vongalbarak, Mine of the Bearded Skulls, Misty Mountain, Mount Gunbad, Mount Squighorn, Oakenhammer, Sjoktraken, Spitepeak, Stonemine Tower, The High Place, The Pillars of Grungni, Thrice-cursed Peak, Valaya's Sorrow, Varenka Hills, Vulture Mountain, World's Edge Archway, Zarakzil.

Grudges on turn 1: Clan Moulder 180, Clan Skryre 180, Naggarond 150, Servants of the Conclave 125, Clan Septik 110, Exiles of Khorne 100, Maggoth Kin 100, Sylvania 100, Slaughterhorn Tribe 75, Legion of the Gorequeen 75, Disciples of Hashut 75, The Legion of Azgorh 75, The Warhost of Zharr 75, Goromadny Tribe 75, Aesling 75, The Drakenhof Conclave 75, Templehof 60, Arachnos 50, Disciples of the Maw 50, The Silver Host 25, Overlords of Zharrduk 25.

## Confederating Dwarf legendary lords

- Book of Grudges, tab Legendary Lords. Price per lord: 7500 Settled Grudges, plus 10% of that for each settlement his faction owns at the time. 5 turns pause between two of them.
- Factions: Clan Angrund, Ironbrow's Expedition, Karak Kadrin, Karaz-a-Karak, Masters of Innovation, The Ancestral Throng. The lord you play is not on the list.
- The book opens once the faction has 400 settled grudges.
- This is separate from the Age of Reckoning, which has its own rewards.

## Legendary Grudges

Every faction with the Dwarf culture counts as Dwarfs for the settlements.

| Grudge | Goal | Reward |
|---|---|---|
| Retake the Realms | Dwarfs hold the provinces Northern World's Edge Mountains, Peak Pass, Black Water, The Silver Road, Death Pass, Southern World's Edge Mountains, Blightwater, Blood River Valley | Restores Underway Network: Old World Mountains and Grey Mountains (faction*); 2500 settled grudges; Underway travel to Karak Azgal, Karak Eight Peaks, Karak Izor, Karak Kadrin, Karak Norn, Karak Vlag, Karak Ziflin, Karaz-a-Karak |
| The Final War of Vengeance | destroy Avelorn, Yvresse, Eataine; Dwarfs hold Lothern, Tor Yvresse, Gaean Vale | Unlocks the landmark building in Vaul's Anvil (faction*); 2500 settled grudges; unlocks Hall of Dragons; one of these items every few turns: Reaver Bow, Crown of Authority, Amulet of Foresight, Winged Staff, Enchanted Spyglass, Ruby Guardian Phoenix, Helm of Khaine, Blessed Tome, Sapphire Guardian Phoenix, Blade of Sea Gold, Chest of Sustenance, Gilded Horn of Galon Konook, Winged Boots, Diamond Guardian Phoenix, Sea Gold Parrying Blade, Emerald Collar, Enchanted Ithilmar Breastplate, Ring of Hukon |
| Karak Zorn's Scorn | destroy Order of Loremasters, The Drakenhof Conclave, Last Defenders, Court of Lybaras, Exiles of Khorne; build Hall of the Ancestors | 2500 Oathgold; 2500 settled grudges |
| The Thaggoraki Menace | destroy Clan Skryre, Clan Moulder; Dwarfs hold Skavenblight, Hell Pit | Army ability: "Call the Miners" (when in own territory); 2500 settled grudges |
| The Fallen Ones | destroy Disciples of Hashut, Servants of the Conclave, The Legion of Azgorh, Overlords of Zharrduk, Grimgor's 'Ardboyz | Gain a Dwarf Ancestor relic & Restores Underway Network: Uzkulak and Karak Azorn (faction*); 2500 settled grudges; Underway travel to Karak Azorn, Uzkulak; one of these items every few turns: The Runic Braces of Skavor, The Ever-Burning Helmet of Grungni, The Healing Salve of Valaya, The Runic Tablet of Thungni, The Hammer of Smednir, The Focal Lense of Morgrim |
| The Forest Elgi | destroy Talsyn, Argwylon; Dwarfs hold The Oak of Ages, Waterfall Palace, Vaul's Anvil, Crag Halls of Findol, King's Glade | Unlocks the landmark building in Oak of Ages (faction*); 2500 settled grudges; unlocks Lumber Camp |
| The Umgi of Chaos | Dwarfs hold Monolith of Borkill the Bloody-Handed, Graeling Moot, Doomkeep, Sarl Encampment, The Tower of Khrakk, Lair of the Troll King, The Forbidden Citadel | Cooldown after Underway Network travel: -3 turns (faction*); 2500 settled grudges |
| The Elgi Oath-Breaker | destroy Naggarond, Cult of Pleasure, Har Ganeth; Dwarfs hold Naggarond | A unique Dwarf Lord is added to your recruitment pool (faction*); 2500 settled grudges |
| Karak Eight Peaks | destroy Crooked Moon, Clan Mors; Dwarfs hold Karak Eight Peaks | +2 Grudge Settler unit capacity per army (faction*); 2500 settled grudges |
| The Shame of Silver Pinnacle | Dwarfs hold Silver Pinnacle; build Sealed Tombs | Unlocks the landmark building upgrade in Silver Pinnacle (faction*); 2500 settled grudges; unlocks Reclaimed Hold |

## The Deeps

- Every Great Gate costs 1 of the High King Decrees. On turn 1: Karaz-a-Karak 2, Clan Angrund 2, other Dwarf factions 1. The second and the third level of the Entrance Halls give 1 back each.
- Drinking Halls stays locked until the technologies Construction Guilds, Toolmakers' Guild, Warrior's Guild are researched.
- Building slots, the Entrance Halls included: province capital 6, minor settlement 4, Karak Eight Peaks 8, Skavenblight 8, Zharr-Naggrund 8.
- Slots counted from the Entrance Halls as 0. In a province capital slots 1, 2, 4 and 5 start with Blocked Tunnels and slot 3 rolls for a special find. In a minor settlement 1 and 3 are blocked and 2 rolls. In a mountain climate the second level of the Entrance Halls clears slots 1 and 4 (capital) or 3 (minor), the third level clears all. Construction Guilds removes and prevents Blocked Tunnels everywhere.
- Karak Eight Peaks, Skavenblight and Zharr-Naggrund have their own, larger Deeps without Blocked Tunnels.
- The special find, only for a human player: always a Gold Vein in a settlement with a gold resource, otherwise nothing 90.28%, Gold Vein 2.08%, Dwarf Beer Stash 1.39%, Old Doomsphere 1.39%, Abandoned Laboratory 2.08%, Broken War Machines 1.39%, Warpstone Cache 1.39%.
- Guild Foundries: income of the settlement changes by 5% per turn number and by -5% per settlement the faction owns. Example: turn 40 with 10 settlements gives +150%.
- Hall of Remembering (Sealed) stops the Age of Reckoning: target and rewards are set to zero until the building is removed.
- If the gate or the Entrance Halls are gone at the start of a turn, the whole Deeps of that settlement is removed.

## Airship stances

Only the army of Malakai Makaisson.

| Stance | Text of the game | Effects |
|---|---|---|
| Airship Camp | Sets up a defensive camp, allowing for building construction, recruitment and replenishment, regardless of territory. | Immune to most attrition; Ambush defence chance: +75%; Campaign movement disabled when recruiting & Enables replenishment and access to the Global recruitment pool (own army*) |
| Airship Traversal | Fly across the world, bypassing impassable terrain with the opportunity to attack unsuspecting enemy armies. | Battle initiation: Enabled; Immune to most attrition; Travel over terrain that would normally be impassable; Minimum requirement to assume: Not moved this turn |

Whether an enemy can intercept Airship Traversal is not in the tables.

## Malakai's Adventures

Only the faction of Malakai Makaisson. The final battle opens when the given number of missions of the adventure is done.

### How an adventure starts

- The panel opens on turn 5. After one adventure is started, the next can be started 5 turns later. Several can run at the same time.
- Starting one costs gold and puts the units below into the Hire Mercenaries panel. They cost nothing to hire. Their upkeep is in `units_dwarfs_special.md`.
- The script never cancels a mission when the final battle of its adventure is won.
- Some adventures are locked until a number of final battles is won. That number is not in the tables. The panel shows it in red on a locked adventure.

| Adventure | Price | Units for hire |
|---|---|---|
| Dragonsbane | 2000 gold | 3 Cannons (Malakai's Adventures) |
| Dreadquake Destruction | 2500 gold | 1 Gyrocopters (Brimstone Guns) (Malakai's Adventures), 2 Gyrocopters (Malakai's Adventures) |
| Goblin's Monstrosity | 3000 gold | 3 Goblin Hewers (Malakai's Adventures) |
| Vampireslayer | 3500 gold | 3 Gyrobombers (Malakai's Adventures) |
| Anger of the Forest | 4000 gold | 3 Flame Cannons (Malakai's Adventures) |
| Bloodletting | 4500 gold | 3 Organ Guns (Malakai's Adventures) |
| The Skaven Scheme | 5000 gold | 3 Thunderbarge (Malakai's Adventures) |

### Dragonsbane

| Mission | Goal | Reward |
|---|---|---|
| 1 | Kill 800 enemies with Cannon units | Grapeshot Ammunition: "Grapeshot" ammunition switch for Cannon units (all armies*) |
| 2 | Fight 1 battle with Cavalry units in the enemy army | Drilled Cannoneers: Reload time reduction: +10% for Cannons [U54] (all armies factionwide) |
| 3 | Fight 2 battles in a region with Mountain Climate | Weathered Cannoneers: Unit experience gain: +25% for Cannon units [U54] (all armies*) |
| 4 | Build 1 "Refectory" | 2500 gold; 100 Oathgold |
| 5 | Fight 2 battles against High Elves | Veteran Cannoneers: Recruit rank: +2 for Cannons [U54] (all armies factionwide) |
| 6 | Complete the Dilemma chain "Dwarf Refugees" | 2500 gold; 100 Oathgold |
| battle | Win the final battle, open after 3 missions | item Dragonhide Cloaks; Dragons Dismantled: Passive ability: "Awe-Inspiring Sight" for the Spirit of Grungni Army ability [U45] (all armies*) |

### Dreadquake Destruction

| Mission | Goal | Reward |
|---|---|---|
| 1 | Kill 1000 enemies with Gyrocopter, Gyrocopter (Brimstone Gun) units | Survivor Bias: Attribute: 360 Missile Block & Missile block chance: +25% for Gyrocopters units [U55] (all armies*) |
| 2 | Fight Convoy Army | Ambush Veterans: Attribute: Vanguard Deployment for Gyrocopters units [U55] (all armies*) |
| 3 | Fight 3 battles in a region with Wasteland Climate | Top Guns: Unit experience gain: +25% for Gyrocopters units [U55] (all armies*) |
| 4 | Form a Trade Agreement with a Kislev or Cathay faction | 2500 gold; 100 Oathgold |
| 5 | Fight 5 battles against Chaos Dwarfs | Missile Modifications: Missile strength: +10% for Gyrocopters units [U55] (all armies*) |
| 6 | Have 3 of these units: Gyrocopters, Gyrocopters (Trollhammers, Grudge Settlers), Gyrocopters (Brimstone Guns), Gyrocopters (Malakai's Adventures), Gyrocopters (Brimstone Guns) (Malakai's Adventures) | 2500 gold; 200 Settled Grudges |
| battle | Win the final battle, open after 3 missions | item Glaive Gun; Dreadquakes Salvaged: Passive ability: "Emergency Repairs" for all Gyrocopters and Gyrobombers units [U36] (all armies*) |

### Goblin's Monstrosity

| Mission | Goal | Reward |
|---|---|---|
| 1 | Kill 800 enemies with Goblin Hewer units | Attracted Talent: Recruit rank: +2 for Goblin Hewer units [U56] (all armies*) |
| 2 | Fight 2 battles with Monsters or Beasts in the enemy army | Perfect Vigour: Attribute: Perfect Vigour for Goblin Hewer units [U56] (all armies*) |
| 3 | Fight 4 battles against Greenskins | Stalking Hewers: Attribute: Stalk for Goblin Hewer units [U56] (all armies*) |
| 4 | Fight Goblin Search Party | Lightweight Frames: Attribute: Vanguard Deployment for Goblin Hewer units [U56] (all armies*) |
| 5 | Fight 5 battles in a region with Mountain or Wasteland Climate | Weathered Hewers: Unit experience gain: +25% for Goblin Hewer units [U56] (all armies*) |
| 6 | Have 8 of these units: Giant Slayers, Slayers, Dragonback Slayers (Slayers), Slayers (Grudge Settlers), Goblin Hewers, Slayer Pirates, Doomseekers, The Brotherhood of Grimnir (Doomseekers), Goblin Hewers (Malakai's Adventures) | 200 Settled Grudges; 2500 gold |
| battle | Win the final battle, open after 4 missions | item Arachnarok Trophy; Arachnarok Parts: Army ability number of uses: +1 for "Spear of Grungni" for Thunderbarge and Spirit of Grungni units (all armies*) |

### Vampireslayer

| Mission | Goal | Reward |
|---|---|---|
| 1 | Kill 1000 enemies with Gyrobomber units | Incendiary Payloads: Ability: "Fire Bombs" for Gyrobomber units [U57] (all armies*); Ability: "Skyhammer Fire Bombs" for Skyhammer (Gyrobomber) [U58] (all armies*) |
| 2 | Fight 1 army with a spellcaster Lord leading the enemy army | Warding Runes: Ward save: +10% for Gyrobomber units [U59] (all armies*) |
| 3 | Fight 5 battles against Vampire Counts, Vampire Coast or Tomb Kings | Weathered Gyrobombers: Unit experience gain: +25% for Gyrobomber units [U59] (all armies*) |
| 4 | Fight 4 battles in a region with at least 50+ Vampire Corruption | 5000 gold; 100 Oathgold |
| 5 | Fight Undead Armies | Rune-Forged Ammunition: Enables magical attacks for Gyrobomber units [U59] (all armies*) |
| 6 | Have 4 of these units: Skyhammer Squadron (Gyrobombers), Gyrobombers, Gyrobombers (Malakai's Adventures) | 200 Settled Grudges; 5000 gold |
| battle | Win the final battle, open after 4 missions | item Crimson Gemstone; Horde Insights: "Flaming Bombs" ammunition for Spirit Of Grungni and Thunderbarge units (all armies*) |

### Anger of the Forest

| Mission | Goal | Reward |
|---|---|---|
| 1 | Kill 1500 enemies with Flame Cannon units | Entrenching Tools: Passive ability: "Dig In!" for Flame Cannon units [U60] (all armies*) |
| 2 | Fight 3 battles against Wood Elves | Crew Training: Unit experience gain: +25% for Flame Cannon units [U60] (all armies*) |
| 3 | Fight Malevolent Treeman Army | Improved Volatility: Missile strength: +15% for Flame Cannon units [U60] (all armies*) |
| 4 | Form a Trade Agreement with an Empire or Kislev faction | 5000 gold; 100 Oathgold |
| 5 | Fight 5 battles with Monsters, Monstrous Infantry or Beasts in the enemy army | Optimised Loading: Reload time reduction: +10% for Flame Cannon units [U60] (all armies*) |
| 6 | Complete the Dilemma chain "Manling Priorities" | 5000 gold; 200 Oathgold |
| battle | Win the final battle, open after 4 missions | Spirits Pacified: Missile resistance: +30% for Spirit of Grungni [U45] (all armies*); item Heart of Malevolence |

### Bloodletting

| Mission | Goal | Reward |
|---|---|---|
| 1 | Kill 1500 enemies with Organ Gun units | Dig-In the Guns: Passive ability: "Dig In!" for Organ Gun units [U61] (all armies*) |
| 2 | Fight 5 battles in a region with Chaotic Wasteland Climate | Weathered Gun Crews: Unit experience gain: +25% for Organ Gun units [U61] (all armies*) |
| 3 | Kill 5000 enemies | 7500 gold; 250 Settled Grudges |
| 4 | Reach rank 25 with Malakai Makaisson | Improved Firearms: Armour-piercing missile damage: +50% for Malakai; Enables magical attacks for Malakai |
| 5 | Kill the 3 Champions of the other Gods | Live Fire Training: Recruit rank: +2 for Organ Gun units [U61] (all armies*) |
| 6 | Kill the Champion of Khorne. | Improved Reloading Mechanisms: Reload time reduction: +25% for Organ Gun units [U61] (all armies*) |
| battle | Win the final battle, open after 4 missions | Spirit Expansion: Army ability: "Gyrocopter Launch" (all armies*); item Rune of the Furnace |

### The Skaven Scheme

| Mission | Goal | Reward |
|---|---|---|
| 1 | Kill 1600 enemies with Thunderbarge units | Field Repairs: Passive ability: "Emergency Repairs" for Thunderbarge units [U62] (all armies*) |
| 2 | Complete the Dilemma chain "Caravan Detoured" | Extra Ammo Stores: "Flaming" cannon ammunition for Thunderbarges (all armies*) |
| 3 | Fight 5 battles against Skaven | Survivor Bias: Missile resistance: +30% for Thunderbarge units [U62] (all armies*) |
| 4 | Engage Skaven leader's force | Doom Let Loose: Bonus vs Infantry: +10 for Doomseekers units [U23] (all armies*) |
| 5 | Have 4 of these units: Thunderbarge, Thunderbarge (Malakai's Adventures) | 400 Settled Grudges; 1000 gold |
| 6 | Use Ability "Spirit of Grungni" 5 times in battle | Field Days: Unit experience gain: +25% for Thunderbarge units [U62] (all armies*) |
| battle | Win the final battle, open after 4 missions | Bomb Defused: "Flaming" cannon ammunition for Spirit Of Grungni (all armies*); item Rune of Thungni |

### Support radius of the Spirit of Grungni

Signals System: 25. Signals Network: 50. Unit of the script, the game shows a circle on the map.

## Legendary heroes and how to get them

Read from `wh3_main_legendary_characters.lua`.

| Hero | Who | Starts at | Missions |
|---|---|---|---|
| Garagrim Ironfist | every faction of the race | faction leader at rank 10 | Have 8 of these units: Giant Slayers, Slayers, Dragonback Slayers (Slayers), Slayers (Grudge Settlers), Goblin Hewers, Slayer Pirates, Doomseekers, The Brotherhood of Grimnir (Doomseekers), Goblin Hewers (Malakai's Adventures) |
| Gotrek | Karaz-a-Karak | faction leader at rank 15 | Win the quest battle "The Adventures of Gotrek & Felix" |
| Gotrek | Clan Angrund | faction leader at rank 15 | Win the quest battle "The Adventures of Gotrek & Felix" |
| Gotrek | Masters of Innovation | turn 1 | starts with the faction |
| Ulrika Magdova | Masters of Innovation | faction leader at rank 11 | Build 1 "Shooting Gallery". Then: Have 15000 gold in the treasury |

Do not use Hero capacity: Garagrim Ironfist, Gotrek, Ulrika Magdova, Felix.

Rune slots of a lord or hero: 3. Exception: Ulrika Magdova 1.
