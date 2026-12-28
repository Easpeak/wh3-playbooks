# Dwarfs: items, part 2

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Unit lists such as [U4]: `skills_dwarfs_lookup.md` for [U1] to [U31], `lookup_dwarfs_groups.md` for higher numbers. Abilities: `lookup_dwarfs_abilities.md` and `skills_dwarfs_lookup.md`.
`[T]` for the whole file unless noted: only the game tables.
Part 2 of 2: `items_dwarfs_1.md`, `items_dwarfs_2.md`.

## Items from the forge (61 to 90 of 90)

Price in Oathgold plus a trade good that the faction must have. Can be made: "once" means that the recipe has a waiting time of 9001 or 9999 turns, so one time in a campaign. The number of copies is what that one time gives. Items can be moved from one character to another.

| Item | Slot | Price | Effects | Can be made |
|---|---|---|---|---|
| Master Rune of Skalf Blackhammer | Rune | 500 Oathgold | Armour-piercing weapon damage: +10; Weapon strength: +30% | once, 1 copy |
| Master Rune of Snorri Spangelhelm | Rune | 500 Oathgold | Melee attack: +25 | once, 1 copy |
| Master Rune of Spite | Rune | 500 Oathgold | Passive ability: "Master Rune of Spite" | once, 1 copy |
| Rune of Cleaving | Rune | 300 Oathgold | Armour-piercing weapon damage: +50 | once, 3 copies |
| Rune of Fear | Rune | 300 Oathgold | Attribute: Causes Fear; Attribute: Causes Terror; Enemy leadership: -3 (enemy armies in region) | once, 3 copies |
| Rune of Fire | Rune | 300 Oathgold | Enables flaming attacks; Base weapon damage: +70 | once, 3 copies |
| Rune of Fury | Rune | 300 Oathgold | Passive ability: "Frenzy"; Melee attack: +5 | once, 3 copies |
| Rune of Impact | Rune | 300 Oathgold | Enables "Dazed" contact effect (reduced Speed and Melee Defence); Charge bonus: +25 | once, 3 copies |
| Rune of Iron | Rune | 300 Oathgold | Armour: +20; Physical resistance: 5% | once, 3 copies |
| Rune of Luck | Rune | 300 Oathgold | Ward save: +10% | once, 3 copies |
| Rune of Might | Rune | 300 Oathgold | Bonus vs Large: +15 | once, 3 copies |
| Rune of Parrying | Rune | 300 Oathgold | Melee defence: +8 | once, 3 copies |
| Rune of Shielding | Rune | 300 Oathgold | Missile resistance: 15% | once, 3 copies |
| Rune of Striking | Rune | 300 Oathgold | Weapon strength: +20% | once, 3 copies |
| Ancestor Rune | Banner | 300 Oathgold | Passive ability: "Ancestor Rune" & Vigour loss reduction: -25% (assigned non-character unit) | once, 3 copies |
| Flakkson's Rune of Seeking | Banner | 300 Oathgold | Increases Bonus vs. Large and enables projectiles to home in on targets (assigned non-Grudge Settler artillery unit) | once, 3 copies |
| Master Rune of Disguise | Banner | 500 Oathgold | Attribute: Snipe & Attribute: Stalk & Missile resistance: 20% (assigned non-Grudge Settler artillery unit) | once, 1 copy |
| Master Rune of Groth One-Eye | Banner | 500 Oathgold | Attribute: Causes Fear when fighting against Greenskins & Attacks cause "Discouraged" effect, reducing leadership & Passive ability: "Master Rune of Groth One-Eye" & Attribute: Causes Terror (assigned non-character unit) | once, 1 copy |
| Master Rune of Grungni | Banner | 500 Oathgold | Passive ability: "Master Rune of Grungni" & Ward save: +10% (assigned non-character unit) | once, 1 copy |
| Master Rune of Immolation | Banner | 500 Oathgold | Ability: "Master Rune of Immolation" & Missile strength: +20% (assigned non-Grudge Settler artillery unit) | once, 1 copy |
| Master Rune of Stromni Redbeard | Banner | 500 Oathgold | Passive ability: "Master Rune of Stromni Redbeard" & Melee attack: +8 (assigned non-character unit) | once, 1 copy |
| Master Rune of Valaya | Banner | 500 Oathgold | Attribute: Perfect Vigour & Spell resistance: 50% (assigned non-character unit) | once, 1 copy |
| Rune of Battle | Banner | 300 Oathgold | Bonus vs Infantry: +8 & Leadership: +4 & Melee attack: +6 (assigned non-character unit) | once, 3 copies |
| Rune of Burning | Banner | 300 Oathgold | Adds explosive damage that reduces enemy leadership (assigned non-Grudge Settler artillery unit) | once, 3 copies |
| Rune of Courage | Banner | 300 Oathgold | Charge bonus: +15 & Passive ability: "Rune of Courage" (assigned non-character unit) | once, 3 copies |
| Rune of Dismay | Banner | 300 Oathgold | Passive ability: "Rune of Dismay" & Attribute: Causes Terror (assigned non-character unit) | once, 3 copies |
| Rune of Penetration | Banner | 300 Oathgold | Increases armour-piercing missile damage and penetration (assigned non-Grudge Settler artillery unit) | once, 3 copies |
| Rune of Sanctuary | Banner | 300 Oathgold | Spell resistance: 30% & Physical resistance: 15% (assigned non-character unit) | once, 3 copies |
| Rune of Stoicism | Banner | 300 Oathgold | Passive ability: "Rune of Stoicism" & Attribute: Expert Charge Defence & Bonus vs Large: +8 (assigned non-character unit) | once, 3 copies |
| Strollaz' Rune | Banner | 300 Oathgold | Attribute: Vanguard Deployment & Speed: +20% (assigned non-character unit) | once, 3 copies |

## Items from missions, events, technologies and scripts (1 to 30 of 35)

Source as named in the tables. A percentage is the base chance in `wh3_campaign_followers.lua`, which can hold more conditions than are written here.

| Item | Slot | Source | Effects |
|---|---|---|---|
| Glaive Gun | Weapon | mission "Dreadquake Destruction" | Armour-piercing missile damage: +50%; Bonus vs Large: +15; Range: +10% (only Malakai Makaisson, Dramar Hammerfist, Master Engineer) |
| Crimson Gemstone | Talisman | mission "Vampireslayer" | Ability: "Dark Protection"; Passive ability: "The Hunger"; Weapon strength: +25% |
| Heart of Malevolence | Enchanted item | mission "Anger of the Forest" | Ability: "Muster of Malevolents"; Melee defence: +8; Missile resistance: 15% |
| Master Rune of Cleansing | Rune | mission "The Blood-Drinker Grudge" | Weapon strength: +15% when fighting against Undead factions; Corruption: -3 (local province) |
| Rune of Thungni | Rune | mission "The Skaven Scheme" | Ability: "Rune of Thungni"; Physical resistance: 20% |
| Arachnarok Trophy | Banner | mission "Goblin's Monstrosity" | Attribute: Stalk & Enables poison attacks (assigned Slayer unit) |
| Dragonhide Cloaks | Banner | mission "Dragonsbane" | Passive ability: "Glittering Scales" & Fire resistance: 20% (assigned Slayer unit) |
| Rune of the Furnace | Banner | mission "Bloodletting" | Passive ability: "Forgefire" & Melee attack: +10 (assigned Slayer unit) |
| Archivist | Follower | 7% when a character gains a rank, more conditions in the script | Research rate: +10 |
| Brewmaster | Follower | 3% when a character gains a rank, more conditions in the script | Income from Gem Cutters and Obsidian Quarries: +6% (local region) |
| Candle Maker | Follower | 5% script event CharacterCharacterTargetAction, more conditions in the script | Campaign line of sight: +8% |
| Choir Master | Follower | 12% when a character gains a rank, more conditions in the script | Corruption: -2 & Control: +1 (local province) |
| Cooper | Follower | 15% after a won battle, more conditions in the script | Income from Gem Cutters and Obsidian Quarries: +6% (local region) |
| Daughter of Valaya | Follower | 10% when a character gains a rank, more conditions in the script | Income from all buildings: +7% (local region) |
| Dwarf Bride | Follower | 8% when a character gains a rank, more conditions in the script | Income from all buildings: +9% (local region) |
| Dwarfen Tattooist | Follower | 10% when a character gains a rank, more conditions in the script | Corruption: -3 (local province) |
| Goldsmith | Follower | 10% when a character gains a rank in a region with Gold Mining Pit or Gold Mine or Gold Smelter or Goldsmiths' Guild Hall | Income from Iron Mines, Gold Mines and Stone Quarries: +8% (local region) |
| Grudgekeeper | Follower | 20% after a battle against Greenskins | Leadership: +4 when fighting against Greenskins (Lord's army) |
| Guildmaster | Follower | 10% when a character gains a rank, more conditions in the script | Income from trade tariffs: +5% (factionwide) |
| Jewelsmith | Follower | 25% when a character gains a rank in a region with Gem Mineshaft or Gem Mine or Gemcutter's Workshop or Gemcutters' Guild Hall | Income from Gem Cutters and Obsidian Quarries: +6% (local region) |
| Miner | Follower | 15% when a character gains a rank in a region with Iron Mining Pit or Iron Mines or Iron Smelter or Iron Miners' Guild Hall | Income from Iron Mines, Gold Mines and Stone Quarries: +15% (local region) |
| Powdermaker | Follower | 8% when a character gains a rank with Cannons | Recruitment cost: -7% for Artillery units [U43] (local province) |
| Prospector | Follower | 5% after sacking a settlement | Income from sacking settlements: +9% |
| Reckoner | Follower | 10% after a won battle against The Empire or Bretonnia or Kislev or Grand Cathay | Character's aura leadership effect: +4 |
| Runebearer | Follower | 20% when a character gains a rank, more conditions in the script | Campaign movement range: +10% |
| Runesmith Apprentice | Follower | 20% when a character gains a rank, more conditions in the script | Hero recruitment cost: -10% for Runesmiths (local province) |
| Sapper | Follower | 5% after a won battle, more conditions in the script | Attrition: +10% when under siege (enemy armies in local region) |
| Shieldbreaker | Follower | 25% when a character gains a rank, more conditions in the script | Leadership: +4 during subterranean siege battles & Leadership: +4 during subterranean intercept battles (Lord's army) |
| Shipwright | Follower | 15% when a character gains a rank, more conditions in the script | Attrition: -60% casualties suffered from high seas, reef and storm attrition (Lord's army) |
| Slayer Ward | Follower | 10% when a character gains a rank with Slayers | Upkeep: -20% for Slayers, Giant Slayers, Slayer Pirates, Goblin Hewer and Doomseekers units [U16] (Lord's army) |

## Items from missions, events, technologies and scripts (31 to 35 of 35)

Source as named in the tables. A percentage is the base chance in `wh3_campaign_followers.lua`, which can hold more conditions than are written here.

| Item | Slot | Source | Effects |
|---|---|---|---|
| Stonemason | Follower | 15% when a character gains a rank, more conditions in the script | Income from Iron Mines, Gold Mines and Stone Quarries: +8% (local region) |
| Student | Follower | 3% when a character gains a rank, more conditions in the script | Research rate: +5 |
| Teller of Tales | Follower | 10% when a character gains a rank, more conditions in the script | Corruption: -2 & Control: +1 (local province) |
| Treasure Hunter | Follower | 5% after looting a settlement | Income from post-battle loot: +7% |
| Troll Slayer | Follower | 20% after a won battle with Trolls | Bonus vs Large: +14 |

## Items found at random

Only for Dwarfs and the races that share the item. Items that every race can find: `items_common.md`.

| Item | Slot | Effects |
|---|---|---|
| Red Axe of Karak Eight Peaks | Weapon | Enables magical attacks; Melee attack: +10; Weapon strength: +20%; Weapon strength: +20% when fighting against Greenskins |
| The Hammer of Karak Drazh | Weapon | Ability: "The Hammer of Karak Drazh"; Enables magical attacks; Melee attack: +5; Melee defence: +5 |
| Magnificent Armour of Borek Beetlebrow | Armour | Armour: +30; Melee defence: +4; Ward save: +10% |
| Seed of Rebirth | Talisman | Battle healing cap: +20%; Passive ability: "Seed of Rebirth"; Fire resistance: -10% |
| Fiery Ring of Thori | Enchanted item | Ability: "Fiery Ring of Thori"; Fire resistance: 30% |
| Silver Horn of Vengeance | Enchanted item | Ability: "Silver Horn of Vengeance"; Character's aura leadership effect: +4; Leadership aura size: +25% |
| Banner of Lost Holds | Banner | Passive ability: "Banner of Lost Holds" (assigned unit) |

## Items whose source is not in the tables read

They can come from a script, a building, a skill, a victory reward or not at all. Check in the game before you plan with them.

| Item | Slot | Effects |
|---|---|---|
| Axes of Kadrin | Weapon | Ability: "Axes of Kadrin"; Armour-piercing weapon damage: +50; Charge bonus: +15; Melee attack: +5 (only Garagrim Ironfist) |
| Rune of Fury | Rune | Passive ability: "Frenzy"; Melee attack: +5 |
| Rune of Might | Rune | Bonus vs Large: +15 |
| Rune of Parrying | Rune | Melee defence: +7 |
| Rune of Striking | Rune | Weapon strength: +20% |
| Kraggi, Assistant at the Forge | Follower | Miscast base chance: -15% (only Thorek Ironbrow) |
