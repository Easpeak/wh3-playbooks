# Greenskins as an opponent, part 2

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 2 of 2: `enemies_greenskins_1.md`, `enemies_greenskins_2.md`.


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Giant | monster | 1 | 12620 | 50 | 0% | 100 | 39 | 65 | 30 | 40 | 200 + 500 | - | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker |
| Feral Hydra | monster | 1 | 10400 | 60 | 0% | 65 | 46 | 52 | 32 | 45 | 140 + 300 | - | 35% missile | - | Causes Fear, Causes Terror, Siege Attacker, Another Takes its Place, Feral Rage I, Feral Rage II, Fiery Breath, Regeneration |
| Arachnarok Spider | monster | 8 | 10029 | 120 | 0% | 65 | 57 | 58 | 30 | 40 | 140 + 360 | +20 large | - | 100 m, 40 + 8, 80 per 10 s | Causes Fear, Causes Terror, Siege Attacker, Strider |
| Lava Arachnarok Spider | monster | 8 | 10029 | 120 | 0% | 75 | 57 | 70 | 38 | 40 | 140 + 360 flaming | +20 large | 40% fire | 100 m, 8 + 40, 80 per 10 s, flaming | Causes Fear, Causes Terror, Siege Attacker, Strider, Arachneruption, Thermal Thorax |
| Arachnarok Spider (Flinger) | monster | 4 | 9997 | 120 | 0% | 65 | 57 | 58 | 30 | 40 | 140 + 360 | +20 large | - | 400 m, 90 + 325, explosion 30 + 65, 283 per 10 s; 4 x arachnarok flinger rider bow: 100 m, 40 + 8, 80 per 10 s | Causes Fear, Causes Terror, Siege Attacker, Strider |
| Rogue Idol | monster | 1 | 16000 | 150 | 0% | 75 | 31 | 60 | 24 | 30 | 150 + 450 | +25 infantry | 15% missile | - | Causes Fear, Causes Terror, Construct, Siege Attacker, Crumbling, Disintegrating, Rubble & Ruin I, Rubble & Ruin II, Rubble & Ruin III, Spirit of Gork (or Mork) |
| Goblin Bolt Throwa | warmachine | 56 | 5328 | 15 | 0% | 45 | 33 | 10 | 6 | 5 | 21 + 3 | - | - | 320 m, 30 + 70, 83 per 10 s, +50 vs large | Cannot Run, Expendable, Hide (forest), Siege Attacker |
| Goblin Rock Lobbers | warmachine | 44 | 4212 | 15 | 0% | 40 | 33 | 10 | 6 | 5 | 21 + 3 | - | - | 400 m, 35 + 135, explosion 30 + 65, 147 per 10 s | Cannot Run, Expendable, Siege Attacker |
| Doom Diver Catapults | warmachine | 44 | 4212 | 15 | 0% | 40 | 33 | 10 | 6 | 5 | 21 + 3 | - | - | 400 m, 70 + 170, explosion 40 + 15, 164 per 10 s | Cannot Run, Siege Attacker |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Da Warlord's Boyz (Night Goblins) | melee infantry | 160 | 8960 | 15 | 35% | 54 | 35 | 34 | 31 | 14 | 21 + 6 | - | - | - | Immune to Psychology, Stalk, Vanguard Deployment |
| Da Eight Peak Loonies (Night Goblins, Fanatics) | melee infantry | 160 | 8960 | 15 | 35% | 100 | 35 | 34 | 31 | 14 | 20 + 7 | - | - | - | Stalk, Unbreakable, Vanguard Deployment, The Loons of Eight Peaks |
| Krimson Killerz (Black Orcs) | melee infantry | 80 | 10800 | 110 | 0% | 82 | 29 | 43 | 46 | 42 | 51 + 21 | +8 infantry | - | - | Hide (forest), Immune to Psychology, Immovable Bulwark, Unstoppable Choppas |
| Da Rusty Arrers (Night Goblin Archers) | missile infantry | 120 | 6480 | 15 | 0% | 50 | 35 | 20 | 27 | 9 | 20 + 7 | - | - | 115 m, 11 + 1, 18 per 10 s; with Hollow Bone: 115 m, 10 + 1, 17 per 10 s, +6 vs large | Stalk, Vanguard Deployment |
| Ruglud's Armoured Orcs | missile infantry | 90 | 7380 | 70 | 35% | 70 | 31 | 36 | 32 | 20 | 26 + 8 | - | - | 160 m, 18 + 6, 22 per 10 s | Hide (forest) |
| Moon-howlers (Goblin Wolf Riders) | melee cavalry | 80 | 4720 | 25 | 30% | 54 | 92 | 29 | 29 | 23 | 19 + 5 | - | - | - | Causes Fear, Expendable, Hide (forest), Vanguard Deployment |
| Durkit's Squigs (Night Goblin Squig Hoppers) | melee cavalry | 60 | 6060 | 25 | 0% | 70 | 82 | 36 | 28 | 35 | 10 + 22 | +10 infantry | 25% missile | - | Hide (forest), Immune to Psychology, Squig, Vanguard Deployment |
| Broken Tusks Mob (Orc Boar Boy Big 'Uns) | melee cavalry | 60 | 7920 | 100 | 0% | 78 | 70 | 30 | 35 | 50 | 9 + 23 | +12 large | - | - | Encourage, Hide (forest) |
| Mogrubb's Mangy Marauders (Goblin Wolf Archers) | missile cavalry | 80 | 4560 | 25 | 0% | 48 | 92 | 20 | 19 | 18 | 21 + 3 | - | - | 100 m, 1 + 10, 17 per 10 s | Expendable, Fire Whilst Moving, Hide (forest), Immune to Psychology, Vanguard Deployment |
| Deff Creepers (Forest Goblin Spider Rider Archers) | missile cavalry | 60 | 5100 | 45 | 0% | 54 | 78 | 20 | 29 | 14 | 20 + 6 | - | - | 100 m, 9 + 2, 17 per 10 s | Fire Whilst Moving, Hide (forest), Stalk, Strider, Vanguard Deployment, Regeneration |
| Teef Robbers (Goblin Wolf Chariots) | chariot | 36 | 6816 | 45 | 0% | 55 | 110 | 22 | 27 | 38 | 18 + 6 | +12 infantry | - | 115 m, 26 + 4, 61 per 10 s | Fire Whilst Moving, Hide (forest), Strider, Vanguard Deployment |
| Logey Bogey's Spore 'Splodaz (Snotling Pump Wagons) | chariot | 24 | 5088 | 50 | 0% | 60 | 60 | 27 | 29 | 30 | 10 + 15 | +15 infantry | - | 55 m, 1 + 0, explosion 10 + 5, 33 per 10 s, cannot aim at flying units | Expendable, Hide (forest), Giant Explodin' Spores, Pump Harder Ladz! |
| Da Swamp Fings (River Trolls) | monstrous infantry | 16 | 7904 | 40 | 0% | 55 | 54 | 43 | 50 | 30 | 35 + 70 | - | - | - | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Overwhelming Odour, Regeneration |
| Da Acid Burpa (Colossal Squig) | monster | 1 | 8654 | 60 | 0% | 75 | 90 | 64 | 36 | 75 | 120 + 340 | +20 infantry | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Squig, Acid Burps, Blow Apart, Feral Rage I, Feral Rage II |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Arachnarok Queen (Arachnarok Spider) | monster | 8 | 10029 | 120 | 0% | 75 | 57 | 70 | 38 | 40 | 140 + 360 | +20 large | - | 100 m, 40 + 8, 98 per 10 s | Causes Fear, Causes Terror, Siege Attacker, Strider, Maternal Instinct |
| Da Big Un (Rogue Idol) | monster | 1 | 16000 | 150 | 0% | 85 | 31 | 73 | 31 | 30 | 150 + 450 magical | +25 infantry | 15% missile | 400 m, 90 + 360, explosion 60 + 100, 496 per 10 s, magical | Causes Fear, Causes Terror, Construct, Siege Attacker, Crumbling, Disintegrating, Rock Bottom, Rubble & Ruin I, Rubble & Ruin II, Rubble & Ruin III, Spirit of Gork (or Mork) |
| Hammer of Gork (Goblin Rock Lobbers) | warmachine | 44 | 4212 | 15 | 0% | 50 | 33 | 14 | 9 | 5 | 21 + 3 | - | - | 400 m, 35 + 135, explosion 30 + 65, 180 per 10 s | Cannot Run, Siege Attacker |
| Snagla's Deff Throwa (Goblin Bolt Throwa) | warmachine | 56 | 5328 | 15 | 0% | 55 | 33 | 14 | 9 | 5 | 21 + 3 | - | - | 320 m, 30 + 70, 100 per 10 s, +50 vs large | Cannot Run, Expendable, Hide (forest), Siege Attacker, Snipe, Vanguard Deployment |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Azhag the Slaughterer | - | lord | 5221 | 70 | 0% | 72 | 36 | 60 | 36 | 50 | 125 + 295 | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker |
| Azhag the Slaughterer | skullmuncha | lord | 7008 | 70 | 0% | 72 | 110 flying | 50 | 32 | 80 | 175 + 305 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker |
| Goblin Great Shaman | - | lord | 3651 | 25 | 0% | 55 | 33 | 24 | 26 | 20 | 200 + 80 | - | 15% missile | - | Encourage, Hide (forest) |
| Goblin Great Shaman | arachnarok spider | lord | 10029 | 120 | 0% | 65 | 57 | 58 | 30 | 40 | 140 + 360 | +20 large | 15% missile | 100 m, 40 + 8, 80 per 10 s | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Siege Attacker, Strider |
| Goblin Great Shaman | giant wolf | lord | 4035 | 25 | 0% | 55 | 92 | 24 | 26 | 50 | 200 + 80 | - | 15% missile | - | Encourage, Hide (forest), Vanguard Deployment |
| Goblin Great Shaman | wolf chariot | lord | 4246 | 45 | 0% | 55 | 90 | 14 | 10 | 70 | 180 + 70 | +30 infantry | 15% missile | - | Encourage, Hide (forest) |
| Gorbad Ironclaw | - | lord | 5648 | 100 | 0% | 80 | 36 | 65 | 50 | 60 | 100 + 380 | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Orcs are da Best! |
| Gorbad Ironclaw | war boar | lord | 6256 | 100 | 0% | 80 | 70 | 65 | 50 | 80 | 100 + 380 | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Orcs are da Best! |
| Grimgor Ironhide | - | lord | 7123 | 120 | 0% | 75 | 38 | 70 | 45 | 70 | 150 + 350 | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Siege Attacker |
| Grom the Paunch | - | lord | 5764 | 100 | 0% | 70 | 84 | 40 | 30 | 90 | 150 + 320 | +30 infantry | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Regeneration |
| Night Goblin Warboss | - | lord | 3869 | 25 | 35% | 60 | 35 | 45 | 53 | 35 | 260 + 140 | - | 15% missile | - | Encourage, Hide (forest), Stalk, Vanguard Deployment |
| Night Goblin Warboss | great cave squig | lord | 4620 | 55 | 35% | 60 | 82 | 50 | 53 | 65 | 140 + 260 | +20 infantry | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Vanguard Deployment |
| Orc Warboss | - | lord | 4376 | 70 | 55% | 70 | 36 | 58 | 46 | 60 | 120 + 280 | - | 15% missile | - | Encourage, Hide (forest) |
| Orc Warboss | wyvern | lord | 6648 | 70 | 0% | 70 | 110 flying | 45 | 32 | 80 | 150 + 300 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Orc Warboss | war boar | lord | 5006 | 70 | 55% | 70 | 70 | 58 | 46 | 80 | 120 + 280 | - | 15% missile | - | Encourage, Hide (forest) |
| Orc Warboss | war boar chariot | lord | 5244 | 80 | 55% | 70 | 70 | 42 | 26 | 80 | 140 + 230 | +30 infantry | 15% missile | - | Encourage, Hide (forest) |
| Savage Orc Great Shaman | - | lord | 4186 | 0 | 0% | 70 | 37 | 42 | 25 | 55 | 235 + 115 | - | 25% physical | - | Encourage, Hide (forest), Frenzy, Savage Charms |
| Savage Orc Great Shaman | war boar | lord | 4796 | 25 | 0% | 70 | 70 | 42 | 25 | 80 | 235 + 115 | - | 25% physical | - | Encourage, Hide (forest), Frenzy, Savage Charms |
| Savage Orc Great Shaman | wyvern | lord | 6648 | 60 | 0% | 70 | 110 flying | 45 | 32 | 80 | 150 + 300 | - | 25% physical | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Savage Charms |
| Skarsnik | - | lord | 6601 | 50 | 0% | 75 | 35 | 48 | 55 | 52 | 110 + 300 | +30 large | 15% missile | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Siege Attacker, Vanguard Deployment, Tricksy Traps |
| Wurrzag | - | lord | 4903 | 30 | 0% | 65 | 36 | 43 | 25 | 55 | 245 + 95 | - | 25% physical | - | Encourage, Hide (forest), Siege Attacker, 'Effagee' of da Git, Frenzy, Warpaint of Wurrzag, Wurrzag's Revenge |
| Wurrzag | war boar | lord | 5556 | 55 | 0% | 65 | 70 | 43 | 25 | 80 | 245 + 95 | - | 25% physical | - | Encourage, Hide (forest), Siege Attacker, 'Effagee' of da Git, Frenzy, Warpaint of Wurrzag, Wurrzag's Revenge |
| Black Orc Big Boss | - | hero | 4178 | 110 | 55% | 72 | 33 | 55 | 55 | 45 | 120 + 270 | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Rabble-Rouse |
| Black Orc Big Boss | war boar | hero | 4681 | 110 | 55% | 72 | 70 | 55 | 55 | 65 | 120 + 270 | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Rabble-Rouse |
| Giant River Troll Hag | - | hero | 5619 | 50 | 0% | 55 | 54 | 25 | 32 | 24 | 135 + 225 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Overwhelming Odour, Regeneration, Swamp Breath |
| Goblin Big Boss | - | hero | 3485 | 35 | 35% | 55 | 35 | 50 | 45 | 30 | 250 + 125 | - | 15% missile | - | Encourage, Hide (forest) |
| Goblin Big Boss | giant wolf | hero | 3936 | 35 | 35% | 55 | 92 | 50 | 45 | 40 | 250 + 125 | - | 15% missile | - | Encourage, Hide (forest) |
| Goblin Big Boss | giant spider | hero | 4095 | 45 | 35% | 55 | 78 | 48 | 44 | 40 | 250 + 125 | - | 15% missile | - | Encourage, Hide (forest), Strider |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Goblin Big Boss | wolf chariot | hero | 4373 | 45 | 35% | 55 | 90 | 30 | 20 | 80 | 180 + 70 | +30 infantry | 15% missile | - | Encourage, Hide (forest) |
| Night Goblin Big Boss | - | hero | 3485 | 25 | 0% | 45 | 35 | 35 | 45 | 15 | 200 + 140 | - | 15% missile | - | Encourage, Hide (forest), Stalk, Vanguard Deployment, Squig Thinkin' |
| Night Goblin Big Boss | great cave squig | hero | 4252 | 55 | 0% | 45 | 82 | 40 | 45 | 35 | 140 + 200 | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Vanguard Deployment, Squig Thinkin' |
| Night Goblin Shaman | - | hero | 3386 | 15 | 0% | 50 | 35 | 24 | 26 | 20 | 200 + 80 | - | 15% missile | - | Encourage, Stalk, Vanguard Deployment |
| Orc Shaman | - | hero | 3869 | 30 | 0% | 55 | 33 | 38 | 20 | 40 | 215 + 95 | - | 15% missile | - | Encourage, Hide (forest) |
| Orc Shaman | war boar | hero | 4420 | 55 | 0% | 55 | 70 | 38 | 20 | 70 | 215 + 95 | - | 15% missile | - | Encourage, Hide (forest) |
| Snagla Grobspit | - | hero | 4508 | 55 | 35% | 60 | 78 | 52 | 54 | 40 | 280 + 140 | - | 15% missile | - | Causes Fear, Devastating Flanker, Encourage, Hide (forest), Stalk, Strider, Vanguard Deployment |
