# Check of the Belegar brief

Gemini's brief for Belegar Ironhammer against patch 9.0.6. Facts only, no judgement of the strategy.

- First answer, 2026-12-29: the whole brief in eight parts, saved in four files: `strategy/belegar.md` (parts 1, 2 and 8), `strategy/belegar_builds.md` (parts 3, 5 and 6), `strategy/belegar_places.md` (part 4), `strategy/belegar_late.md` (part 7). Six points went back to Gemini.
- Second answer, 2026-12-29: 98 corrected rows and two lines. 53 rows and both lines stand in the place of the old ones, 45 places are new. His reasons stand at the end of section 2 of `strategy/belegar.md`. **All six points are settled, the brief is clean.**
- Third answer, 2026-12-29: the gaps of the finished page, 68 rows, saved unchanged as `strategy/belegar_additions.md`. **Clean, nothing goes back to Gemini.**

Left out when saving: only the last line of each part, which announces the next one. 91 table rows had a line break before their last column (15 in part 7, 76 in part 8) and were joined again. Every word is as pasted.

## Third answer: the gaps of the page

20 places against one enemy, 45 times the step Contact, and 3 pieces of gear until there is Wine. All rows are there. Checked by script: names of units, armies and enemies, counts after each swap, items, prices and slots. Read by hand: every step against the places of the same battle, every number and every claim about an enemy.

| Part | Result |
|---|---|
| Places | Right. 9 rows say that the place on the map is right, 11 are new. All of them fit on the map without a unit in the way of another |
| Contact | Right. Every step fits the places of its battle. The Thunderbarges wait where his places keep them back, and go in at once where no long gun can reach them |
| Gear until Wine | Right. Old Guard's Armour for King Lunn Ironhammer and Halkenhaf Stonebeard: +15% ward save against Greenskins, Ogres and Skaven, 90 Oathgold and Iron. Veteran's Armour for the Thanes: +5 melee defence, +35 armour, 200 Oathgold |

Two rows for Anyone replace older rows of `strategy/belegar_places.md`, which are deleted there: Contact of Cold Steel and Gromril, and of Underway Ambushers. The new steps name no unit of a single enemy, so they fit every battle.

Not exact, handled on the page:

| Where | He says | On the page |
|---|---|---|
| Cold Steel and Gromril against Wissenland & Nuln | "Physical heroes ignore magical Amethyst damage" | The fact stands beside it. Nobody ignores magical damage. The Lord and the Thanes only have no 55% physical resistance to lose |
| Both rows for Anyone | The reason speaks about the table, not about the battle | The reason of the older row stands there. For Cold Steel and Gromril only without a chosen enemy, because it is about Daemons and Chaos Dwarfs |
| Exile Rush against Greenskins | Irondrakes 20 m behind the gap, beside the Thunderers | The Hammerers stand behind the same gap, so on the map the Irondrakes stand beside the Thunderers, a few metres further back than he says |

The general step "Hold the Thunderbarges out of range" is left out in the battles where his new step sends them in at once.

One small gap is left, and it changes nothing: Slayer Oathsworn against High Elves. The general step sends the Giant Slayers in "immediately", his place holds them back until the Cannons have suppressed the Sisters of Avelorn. The page shows the place and leaves the sentence out.

## Second answer: all six points settled

| Point | His answer | Checked |
|---|---|---|
| 1. Flyers and artillery | Sky Fleet stays the best army against these six enemies. The Gyrocopters go for the guns first, the Thunderbarges, Gyrobombers and Gyrocopters (Brimstone Guns) wait beyond 450 m, against The Empire and Wissenland & Nuln beyond 480 m | Right. Every waiting distance is longer than the range of every gun he names. All 12 battles have a place for every aircraft |
| 2. Clan Mors | Only the two Crooked Moon factions count for the Short Victory | Right |
| 3. The Dragonback Grudge | Dramar Hammerfist leaves the army for one turn before Ekrund falls and uses Steal Technology, or Throni Ironbrow uses Damage Walls | Both have the action from the start, without a skill point. It can fail, see below |
| 4. Aura of Endurance | Belegar and the Lord stand 12 m ahead, not 20. Two tips and a lane, as we read it | Measured again: 60% of each inner unit in True King's Throng, 58% in Gromril Anvil, 53% in Belegar Ironwall and Cold Steel and Gromril |
| 5. Khorne | Cold Steel and Gromril stays, with the true reason. True King's Throng keeps its Hammerers and gives up 2 Bugman's Rangers | Right. The army still has 20 units, and the last Bugman's Rangers have a place. Ancestor Tombs at tier 5 do make shots magical: the tables use the same entry as for the shots of Gyrobombers and Organ Guns |
| 6. Waywatchers | The swap stays: 280 m against 190 m, and 15 armour | Right |

Not exact, the fact goes beside the text on the page:

| Where | He says | Game files say |
|---|---|---|
| Reasons, point 3 | Sending Dramar "guarantees the mission fires" | The action has a base chance of 50% for Steal Technology and 60% for Damage Walls, and a failure can wound the Hero. The trait of the Ancestors only stops actions of enemy Heroes against them. From `agent_actions` and `action_results_additional_outcomes` in the dump, not yet in `data/` |
| Optional rule Oath of the Restless Dead | All four Ancestors stay in the army until Karak Eight Peaks falls | The plan for Ekrund takes one of them out for a turn |
| Khorne, last Bugman's Rangers | The reason speaks about the count of units, not about the battle | Leave the reason off the page |

For the page: the step Contact of both air fleets still sends the Thunderbarges in early, which no longer fits the new places against these six enemies. 102 battles have new places, and only one of them has a step of its own. When the page is built, `GAPS` finds all of these at once, and one file goes to Gemini.

## Passed in the first answer

- `tools/check_brief.py`: 76 lines PASS, one FAIL that is no mistake of the brief, see "The check itself".
- 49 points in the main build, in all three variants and in every level path of 14 characters. Every rank, need, lock and maximum fits.
- 15 armies with 20 units each. 106 control groups, 76 swaps, 15 late enemies, 120 answers, 15 front lines, 120 places, 192 places against late enemies (237 with the second answer), 3 holding armies: every name exists and every count adds up. Every swapped unit has a place.
- 40 technologies in a valid order. 117 rows of gear, Runes and banners with the right price. 22 traits.
- The starting army fits the screenshot: 3 Dwarf Warriors, 1 Hammerers, 2 Miners and 2 Rangers cost 2,048 gold with +50% upkeep, exactly the number on it.
- Read by hand against the data: the number in every reason for a skill, item, Rune, trait and ability. Climate, owner, distance, neighbours, resource and landmark of all 26 rows of the map. All buildings, The Deeps, commandments, Age of Reckoning, Book of Grudges, Legendary Grudges, both victories, treaties and diplomacy values. Garagrim Ironfist, Gotrek and Felix.
- Ranges, armour, resistances and Regeneration of the enemy units he names, for 13 races. What is wrong stands below.
- The errors of the old page (`reviews/belegar.md`) are gone.
- The artillery boxes: in a 2x2 box all four guns stand about 26 m from the engineer, in the triangle and in the 2x3 grid they are inside 35 m too.

## First answer: wrong, and it changes a reason or a plan. All settled

### 1. Flyers do not take the targets away from artillery

Sky Fleet is the best army against Skaven, Clan Mors, The Empire, Wissenland & Nuln, Chaos Dwarfs and Vampire Coast, because flyers "dodge 480 m rockets completely" and give Dreadquake Mortars "zero targets". In the tables these guns can aim at flying units. The ground units of both air fleets hide, so the flyers are the only targets.

| Gun | Range | Own weapon | Range |
|---|---|---|---|
| Helstorm Rocket Battery, also Amethyst | 480 m | Gyrobombers | 130 m |
| Great Cannons, Carronades, Queen Bess, Dreadquake Mortar, Warp-Doom Magma-Cannon | 450 m | Thunderbarge | 100 m |
| Warp Lightning Cannons, +70 vs large | 430 m | Gyrocopters | 100 m |
| Deathshrieker Rocket Launcher, Demolition Rocket, +500 vs large | 420 m | Gyrocopters (Brimstone Guns) | 60 m |
| Plagueclaw Catapults | 400 m | | |
| Luminark of Hysh | 320 m | | |
| Warplock Jezzails | 275 m | | |

Marked as unable to aim at flying units: the standard rocket of the Deathshrieker Rocket Launcher and grenade launchers. Thunderbarge: speed 30, 11,560 health, 28 x 28 m. Not in the tables: how often a slow shell hits a moving flyer. The same point went back for Malakai on 2026-12-26, where the answer was to hold the Thunderbarges out of range until the guns are gone.

### 2. Clan Mors is not part of the Short Victory

What if "Queek Headtaker or Skarsnik seizes Karak Eight Peaks" says both are "already required kills for Short Victory". Act III says the same. The Short Victory asks only for the Crooked Moon Mutinous Gits and Crooked Moon. The Mad Rodent Grudge asks for 5 won battles against Clan Mors. Clan Mors must be destroyed only for the Legendary Grudge Karak Eight Peaks.

### 3. The Dragonback Grudge needs a Hero action, not a conquest

The brief finishes it by taking Ekrund. The text of the goal in the game files is: "Use a Hero to successfully perform an action against the following settlement". So a Hero has to act against Ekrund while somebody else holds it. Our data file said the tables have no words for this goal. That was our mistake, the words stand in `mission_text`. It is corrected in `data/factions_dwarfs.md`. All four Ancestors are in the army from turn 1, so the plan has nobody for the job. Not in the tables: whether the mission ends when you take Ekrund first.

### 4. Aura of Endurance does not reach the line from 20 m ahead

It has a radius of 35 m. Measured with his own gaps, a unit counts when half of it is inside:

| Army | Who, 20 m ahead | He says | Measured |
|---|---|---|---|
| True King's Throng, gap 15 m | Belegar Ironhammer | Both inner Ironbreakers inside | 13% of each |
| Belegar Ironwall, gap 18 m | Belegar Ironhammer | Both inner Ironbreakers inside | None |
| Gromril Anvil, gap 18 m | Lord | Both inner Longbeards inside | None |
| Cold Steel and Gromril, gap 18 m | Lord | Both inner Ironbreakers inside | None |

From 12 m ahead, half of each inner unit is inside. The heroes on the tips stand 34.5 m (gap 15 m) and 36 m (gap 18 m) from him. In Exile Rush the two middle Dwarf Warriors would be inside, but Belegar takes the skill at rank 31 and that army is for turns 1 to 15. Mighty Oath Stone (55 m) and Rune of Hearth & Home (55 m) do reach both inner units.

Two pairs at 45 degrees have two tips with a lane between them. The brief speaks of three tips and a "center tip" in six armies. The page will read it as: Belegar or the Lord in the middle in front of the lane, the other two on the tips.

### 5. Khorne has no fire resistance, but physical resistance

"Non-flaming" is the reason for Cold Steel and Gromril against Khorne, and its guns "remain 100% effective". No unit of Khorne has fire resistance. The Daemons have physical resistance: 25% Bloodthirster and Skarbrand the Exiled, 20% Bloodletters, Bloodcrushers, Flesh Hounds, Chaos Furies, Skullcannon and Soul Grinder. It lowers the damage of Thunderers, Cannons, Organ Guns and Giant Slayers. Magical attacks are not lowered: Hammerers, Doomseekers, the Ancestors, and every unit once Ancestor Tombs stand at tier 5. The swap for True King's Throng takes out the Hammerers for Giant Slayers. The brief names none of this.

### 6. Waywatchers are not weak to fire

Six rows call "Treemen and Waywatchers" or "Tree Spirits and Waywatchers" weak to fire. Only the Tree Spirits have -25%. Waywatchers have 15 armour and no weakness, so Flame Cannons hurt them like any other unit in light armour. It is part of the reason for swapping Organ Guns or Hammerers for Flame Cannons.

## First answer, not exact: the fact goes beside the text on the page

| Where | Brief says | Game files say |
|---|---|---|
| Places, swaps, late enemies | Physical heroes "ignore" magical attacks, or are "immune" or "safe" | They take full damage from them, like everybody without a ward save. Only the 55% of the Ancestors is lost. The 35% spell resistance works against spells |
| Khorne, both air fleets | Bloodthirsters are the only flying threat | Chaos Furies (Khorne) and Valkia the Bloody fly too |
| High Elves | 40% fire resistance of Phoenixes | Arcane Phoenix and Flamespyre Phoenix. Frostheart Phoenix has none |
| Alaric's Armour | King Lunn in Ranger Vanguard, and the Lord in Cold Steel and Gromril | One copy in a campaign. He names Ironwarden's Shield for more Lords |
| Ironwarden's Shield on King Lunn and Halkenhaf | 75% missile block in all | Belegar gives his army +20% on top, so the sum is 95%. Whether the game has a limit is not in the tables |
| Throni Ironbrow | Sharpen Weapons and Harden Armour work passively | The skills open two Hero actions and make them stronger |
| Entrenchment | Leave it when the unit moves | Not a condition. The conditions are: on the ground, not climbing, not manning equipment |
| Liquid Fortification | Makes Belegar "unkillable", King Lunn and the Thanes nearly so | 0.1% of health per second, and only while his leadership is above wavering |
| Risk Bankruptcy, last column | Without a second army you dodge the +50% upkeep | The +50% is on every army, the first one too. One army dodges only the supply lines |
| Lightning Strike 3 | Isolates the garrison of Karak Eight Peaks | Not in the data whether it works on a siege |
| Sky Fleet of Angrund | King Lunn and Halkenhaf both take Keeper of the Gate | Allowed. Whether two times Guardian adds up is not in the tables |
| Late enemy, tiers | Units of tier 3 to 5 | Glade Guard (Starfire Shafts) are tier 1, Cairn Wraiths, Carronades, Syreens and Iron Daemon tier 2 |

"Iron Daemon, Dreadquake Mortar" is the name of one unit. The row for the Chaos Dwarfs names nothing twice.

Not in the data, so not checked: guard mode and fire at will, the "airborne leadership penalty", whether Encamp or Underway stance stops ambushes, attrition in the Underway, how fast the 10 units of Exile Emergency Relief can be recruited, whether a confederated Malakai brings Ulrika Magdova, and what the AI does.

The map has no row for Magritta (125 W), Fyrus (125 S) and Montenas (125 W). Matorca and Akendorf stand only in brackets, with Karak Angazhar. All others of the nearest 35 have a tier.

## His data requests

| Question | Answer |
|---|---|
| The Dragonback Grudge | See point 3 |
| The Immediate Threat, exact words | The choice is called The Rightful King. "Confederate": Karak Hirn joins you. "Take Tribute": 2,000 gold. "Spread the Word": better relations, value 3. The tables name no price or penalty for any of them |
| Hero capacity of the Ancestors | Settled from the files: the trait Clan Angrund Ancestor gives +1 Hero capacity for its own kind, so each of them is even. It also gives -100% success for enemy Hero actions against him, and one more effect each: weapon strength +20% for one Thane, +10 vs large for the other. Now in `data/factions_dwarfs.md` |
| Hero capacity on turn 1 | Not in the tables |
| Do two auras of the same item add up? | Not in the tables |
| Units of the Southern Realms | Not in our data yet, needed only for a war with them |
| What the AI pays for a settlement, auto-resolve | Not in the tables |
| Sartosa: tier A detour, or skip it | The user, 2026-12-29: not planned, but a good option if the campaign leads there. What that means for the Forge stands below |

## Settled by the user on 2026-12-29

- **Entrenchment works on Cannons.** Checked in the game. The brief is right to use it on artillery. The condition "not manning equipment" does not shut out a gun crew.
- **Sartosa is optional.** The brief already says "optionally" in the timeline, and the achievement Pawnshop of the Sea has a second way without it. The tier and "Take" in the map table are still Gemini's. The page has to say that the detour is not part of the plan.

**One gap follows from it: Wine.** Of the trade goods his gear needs, only Wine hangs on Sartosa. Dwarf Beer comes from a Refectory at tier 2. The brief names two sources of Wine, Sartosa and trade. The next settlement with Wine is Bilbali of Estalia (144 W, beside Skavenblight), and which goods a trade partner sends is not in our data. Ironwarden's Shield needs it, the armour of King Lunn Ironhammer in three of four builds, of Halkenhaf Stonebeard in all, and of most Thanes. For Felix the brief names Veteran's Armour until Starmetal Plate is possible, for the others it names nothing. Settled with the third answer, see above.

## The check itself

`tools/check_brief.py` now reads a brief in eight parts: sections that come back later, level paths split by build, and technologies written as a chain. Seven planted errors (rank, count, order, price, name, swap, place) are all found, and the result for Malakai is the same as before.

The script finds no error. Two tests were changed for that: "who gets a Rune first" counts copies from missions, because Master Rune of Spite comes once from the forge and once as the reward of The Perfidious Sneak Grudge, and it asks for a row only when more characters wear a Rune than there are copies. The table "Gear until Wine" has a test of its own.
