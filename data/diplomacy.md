# Friends and enemies: what the game tables say

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_rivals.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
`[T]` for the whole file: only the game tables. The tables give the values, not when the AI declares a war. Rulers have likes and dislikes of their own on top: look at the tooltip of the faction in the game.
Strategic threat = the column strategic_threat_multiplier_mod. In diplomacy the game names "Strategic Threat" as a reason of its own, and the tables tie it to expansion. How fast it grows with your conquests is not in the tables.

## Base relations of the Dwarfs

From him = the value of the row "Dwarfs" in his table. To him = the value in the table of the Dwarfs. The last column multiplies bad and good deeds in his eyes. It is the start of a relation, before treaties, gifts and deeds.

| Race | From him | To him | Bad deeds / good deeds |
|---|---|---|---|
| Dwarfs | 0 | 0 | x1 / x1 |
| Grand Cathay | 0 | 0 | x1 / x1 |
| Kislev | 0 | 0 | x1 / x1 |
| Ogre Kingdoms | 0 | 0 | x1 / x1 |
| Southern Realms | 0 | 0 | x1 / x1 |
| The Empire | 0 | 0 | x1 / x1 |
| Bretonnia | -10 | -10 | x1 / x1 |
| High Elves | -10 | -10 | x1 / x1 |
| Lizardmen | -10 | -10 | x1 / x1 |
| Tomb Kings | -10 | -20 | x1 / x1 |
| Undead Legions | -10 | -20 | x1 / x1 |
| Wood Elves | -20 | -40 | x1 / x1 |
| Dark Elves | -40 | -40 | x1.25 / x0.75 |
| Norsca | -40 | -40 | x1.25 / x0.75 |
| Vampire Coast | -40 | -40 | x1.25 / x0.75 |
| Vampire Counts | -40 | -40 | x1.25 / x0.75 |
| Beastmen | -100 | -100 | x1.5 / x0.5 |
| Chaos Dwarfs | -100 | -100 | x2 / x0.1 |
| Daemons of Chaos | -100 | -100 | x1.5 / x0.5 |
| Greenskins | -100 | -100 | x1.5 / x0.5 |
| Khorne | -100 | -100 | x1.5 / x0.5 |
| Nurgle | -100 | -100 | x1.5 / x0.5 |
| Savage Orcs | -100 | -100 | x1.5 / x0.5 |
| Skaven | -100 | -100 | x1.5 / x0.5 |
| Slaanesh | -100 | -100 | x1.5 / x0.5 |
| Tzeentch | -100 | -100 | x1.5 / x0.5 |
| Warriors of Chaos | -100 | -100 | x1.5 / x0.5 |

## Base relations of the High Elves

From him = the value of the row "High Elves" in his table. To him = the value in the table of the High Elves. The last column multiplies bad and good deeds in his eyes. It is the start of a relation, before treaties, gifts and deeds.

| Race | From him | To him | Bad deeds / good deeds |
|---|---|---|---|
| Bretonnia | 0 | 0 | x1 / x1 |
| Grand Cathay | 0 | 0 | x1 / x1 |
| High Elves | 0 | 0 | x1 / x1 |
| Kislev | 0 | 0 | x1 / x1 |
| Lizardmen | 0 | 0 | x1 / x1 |
| Ogre Kingdoms | 0 | -10 | x1 / x1 |
| Southern Realms | 0 | 0 | x1 / x1 |
| The Empire | 0 | 0 | x1 / x1 |
| Wood Elves | 0 | 0 | x1 / x1 |
| Dwarfs | -10 | -10 | x1 / x1 |
| Tomb Kings | -10 | -20 | x1 / x1 |
| Undead Legions | -10 | -20 | x1 / x1 |
| Vampire Counts | -25 | -25 | x1 / x1 |
| Norsca | -40 | -40 | x1.25 / x0.75 |
| Slaanesh | -40 | -40 | x1.25 / x0.75 |
| Vampire Coast | -40 | -40 | x1.25 / x0.75 |
| Chaos Dwarfs | -60 | -100 | x1.5 / x0.5 |
| Beastmen | -100 | -100 | x1.5 / x0.5 |
| Daemons of Chaos | -100 | -100 | x1.5 / x0.5 |
| Dark Elves | -100 | -100 | x1.5 / x0.5 |
| Greenskins | -100 | -100 | x1.5 / x0.5 |
| Khorne | -100 | -100 | x1.5 / x0.5 |
| Nurgle | -100 | -100 | x1.5 / x0.5 |
| Savage Orcs | -100 | -100 | x1.5 / x0.5 |
| Skaven | -100 | -100 | x1.5 / x0.5 |
| Tzeentch | -100 | -100 | x1.5 / x0.5 |
| Warriors of Chaos | -100 | -100 | x1.5 / x0.5 |

## The steps of a relation

hostile from -230, very unfriendly from -70, unfriendly from -30, neutral from 0, friendly from 30, very friendly from 70, best friends from 230.

## What makes a friend angry

Value = change of the relation. Falloff = the number in the table, most likely the turns until it fades. Who sees it besides the one it is done to, and how much of it, is not in the tables.

| Deed | Most races: value | Falloff | Dwarfs and Chaos Dwarfs: value | Falloff | Strategic threat |
|---|---|---|---|---|---|
| Break a military alliance | -90 | 25 | -110 | 50 | - |
| Break a vassalage | -80 | 25 | -100 | 50 | - |
| Break a defensive alliance | -60 | 25 | -80 | 50 | - |
| Destroy a faction | -60 | 25 | -60 | 50 | - |
| Threaten him with an ultimatum | -50 | 25 | -50 | 50 | - |
| Raze a settlement | -40 | 20 | -40 | 50 | +50% |
| Break a non-aggression pact | -40 | 25 | -60 | 50 | - |
| Break military access | -40 | 25 | -60 | 50 | - |
| Refuse to join the war of an ally | -30 | 25 | -30 | 50 | - |
| Break a trade agreement | -30 | 25 | -50 | 50 | - |
| Demand tribute | -30 | 25 | -30 | 50 | - |
| Sack a settlement | -25 | 15 | -25 | 50 | +15% |
| Loot a settlement | -15 | 15 | -15 | 50 | +20% |
| Occupy a settlement | -10 | 15 | -15 | 50 | +20% |
| Attack an army | -10 | 10 | -10 | 50 | - |
| Refuse to support an ally in battle | -10 | 25 | -10 | 50 | - |
| Raid | -10 | 12 | -10 | 50 | - |
| March through his land without military access | -10 | 12 | -10 | 25 | - |
| Refuse a gift | -10 | 25 | -10 | 50 | - |
| Give up an outpost in his settlement | -10 | 25 | -10 | 50 | - |
| Hostile hero action | -5 | 15 | -5 | 50 | - |

## What makes a friend

The same columns.

| Deed | Most races: value | Falloff | Dwarfs and Chaos Dwarfs: value | Falloff | Strategic threat |
|---|---|---|---|---|---|
| Bring a dead faction back | 50 | 25 | 50 | 50 | - |
| Give a settlement | 40 | 25 | 40 | 25 | - |
| Large gift of gold | 40 | 40 | 40 | 40 | - |
| Medium gift of gold | 20 | 20 | 20 | 20 | - |
| Small gift of gold | 10 | 10 | 10 | 10 | - |
| Make peace | 20 | 25 | 10 | 25 | -30% |
| Support him in battle | 10 | 25 | 10 | 25 | - |

## What counts as treachery

The tables call these deeds treachery and give points for them. The link to the reliability that the game shows for each faction is not in the tables. By the names of the exceptions, joining the war of an ally is excused, and so is a pact or trade agreement broken against somebody who trespasses.

| Deed | Treachery points | Within turns |
|---|---|---|
| War after peace | 30 | 10 |
| War after breaking a defensive alliance | 25 | 10 |
| War after breaking a military alliance | 25 | 10 |
| War after breaking a vassalage | 25 | 10 |
| Refuse to join the war of an ally | 15 | - |
| Threaten him with an ultimatum | 15 | - |
| War after breaking a client state | 15 | 10 |
| War after breaking a non-aggression pact | 15 | 10 |
| War after breaking a trade agreement | 15 | 10 |
| War after breaking military access | 15 | 10 |
| Break a defensive alliance soon after signing it | 10 | 10 |
| Break a military alliance soon after signing it | 10 | 10 |
| Break a non-aggression pact soon after signing it | 10 | 10 |
| Break a trade agreement soon after signing it | 10 | 10 |
| Break military access soon after signing it | 10 | 10 |
| War after accepting a gift | 10 | 10 |
| Hostile hero action against an ally | 4 | - |
| Refuse to support an ally in battle | 4 | - |
