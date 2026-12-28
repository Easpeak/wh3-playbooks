# Skaven as an opponent, part 2

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 2 of 2: `enemies_skaven_1.md`, `enemies_skaven_2.md`.

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Clan Vulkn Tailslashers (Clanrats, Shields) | melee infantry | 160 | 9600 | 25 | 35% | 55 | 42 | 31 | 29 | 10 | 25 + 9 flaming | - | 20% fire | - | Hide (forest), Scurry Away!, Strength in Numbers |
| Iksha's Triads (Eshin Triads) | melee infantry | 72 | 5760 | 20 | 0% | 74 | 54 | 38 | 36 | 10 | 8 + 22 | +15 large | 30% physical | - | Charge Defence vs. Large, Charge Reflection, Stalk, Strider, Vanguard Deployment, Concealment Bombs, Doppelgang, Scurry Away!, Strength in Numbers |
| Visktrin's Death Squad (Death Runners) | melee infantry | 72 | 5760 | 20 | 0% | 78 | 54 | 41 | 36 | 22 | 8 + 22 | +10 infantry | 30% physical | - | Stalk, Strider, Vanguard Deployment, Concealment Bombs, Duck & Weave, Scurry Away!, Strength in Numbers |
| Blightscab's Plaguepack (Plague Monk Censer Bearers) | melee infantry | 120 | 9600 | 10 | 0% | 82 | 42 | 43 | 38 | 34 | 13 + 31 magical | - | 15% physical | - | Hide (forest), Frenzy, Rabble-Rouse, Scurry Away!, Strength in Numbers |
| Council Guard (Stormvermin, Halberds) | melee infantry | 160 | 9920 | 90 | 0% | 100 | 38 | 41 | 43 | 10 | 9 + 23 | +17 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Unbreakable, Guardian, Scurry Away!, Strength in Numbers |
| Deathvermin (Stormvermin, Halberds & Shields) | melee infantry | 160 | 9920 | 90 | 55% | 80 | 38 | 41 | 45 | 10 | 9 + 20 | +10 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Frenzy, Power Grab, Scurry Away!, Strength in Numbers |
| The Doombringers (Warpfire Throwers) | missile infantry | 48 | 5904 | 70 | 0% | 50 | 38 | 32 | 34 | 2 | 14 + 4 | - | - | 80 m, 8 + 3, explosion 20 + 7, 143 per 10 s, magical, flaming; with Concentrated Flame: 100 m, 8 + 3, explosion 20 + 7, 169 per 10 s, +8 vs large, magical, flaming | Charge Defence vs. Large, Hide (forest), Unbreakable, Scurry Away!, Strength in Numbers |
| Teeth-Breakers (Ratling Guns) | missile infantry | 32 | 3936 | 70 | 0% | 60 | 38 | 22 | 22 | 2 | 20 + 6 | - | - | 145 m, 2 + 6, 351 per 10 s, magical | Hide (forest), Concealment Bombs, Scurry Away!, Strength in Numbers |
| Death Dealers (Ratling Guns) | missile infantry | 32 | 3936 | 70 | 0% | 60 | 38 | 22 | 22 | 2 | 20 + 6 | - | - | 175 m, 2 + 7, 395 per 10 s | Hide (forest), Scurry Away!, Strength in Numbers |
| Natty Buboe's Sharpshooters (Warplock Jezzails) | missile infantry | 32 | 3936 | 70 | 55% | 60 | 42 | 22 | 22 | 2 | 20 + 6 | - | - | 275 m, 6 + 30, 37 per 10 s | Hide (forest), Snipe, Stalk, Scurry Away!, Strength in Numbers |
| Eye-Takers (Warplock Jezzails) | missile infantry | 32 | 3936 | 70 | 55% | 60 | 42 | 22 | 22 | 2 | 20 + 6 | - | - | 275 m, 6 + 30, 37 per 10 s | Hide (forest), Hawkish Precision, Scurry Away!, Strength in Numbers |
| The Avalanche Mortars (Death Globe Mortars) | missile infantry | 12 | 3936 | 70 | 0% | 60 | 38 | 19 | 22 | 2 | 14 + 4 | - | - | 250 m, 40 + 80, explosion 94 + 220, 378 per 10 s, magical; with Pestilent Wind: 250 m, 40 + 80, explosion 94 + 220, 378 per 10 s, magical | Hide (forest), Scurry Away!, Strength in Numbers |
| Blackhole Flayers (Doom-Flayers) | chariot | 8 | 6128 | 90 | 0% | 70 | 72 | 32 | 34 | 40 | 15 + 45 | +35 infantry | - | - | Causes Fear, Brass Orb, Scurry Away!, The Best Defence |
| Dwarf-Thing Menace (Doom-Flayers) | chariot | 8 | 6128 | 90 | 0% | 70 | 72 | 32 | 34 | 40 | 15 + 45 | +35 infantry | - | - | Causes Fear, Scurry Away!, The Best Defence |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pit Fighters of Hell's Deep (Rat Ogres) | monstrous infantry | 16 | 7728 | 30 | 0% | 66 | 60 | 34 | 34 | 46 | 20 + 55 | - | - | - | Causes Fear, Hide (forest), Immune to Psychology, Moulder Monster, Siege Attacker, Berserk, Frenzy, Scurry Away! |
| Scratterfire Team (Stormfiends, Ratling Cannons) | monstrous infantry | 12 | 8772 | 70 | 0% | 75 | 60 | 34 | 34 | 30 | 30 + 70 | - | - | 145 m, 2 + 6, 840 per 10 s, magical | Causes Fear, Hide (forest), Moulder Monster, Siege Attacker, Doom of Many, Frenzy, Scurry Away! |
| Morskittar's Hellion (Mutant Rat Ogre) | monster | 1 | 6508 | 30 | 0% | 70 | 70 | 63 | 48 | 60 | 100 + 320 magical | - | 20% physical | - | Causes Fear, Causes Terror, Moulder Monster, Siege Attacker, Frenzy, Scurry Away!, Warp Discharge |
| The Thing-Thing (Hell Pit Abomination) | monster | 1 | 12100 | 50 | 0% | 100 | 58 | 52 | 38 | 25 | 120 + 400 | +20 large | 15% missile | - | Causes Fear, Causes Terror, Moulder Monster, Siege Attacker, Fluid Injection!, Regeneration, The Rats Emerge, Too Horrible to Die |
| Ikit's Zzzzap-Zzzzap! (Warp Lightning Cannons) | warmachine | 56 | 4848 | 30 | 0% | 60 | 42 | 22 | 22 | 2 | 14 + 4 | - | - | 430 m, 80 + 260, explosion 5 + 20, 212 per 10 s, +70 vs large, magical | Cannot Run, Siege Attacker |
| Virulent Batteries (Plagueclaw Catapults) | warmachine | 56 | 5028 | 30 | 0% | 64 | 42 | 20 | 23 | 2 | 20 + 6 | - | - | 400 m, 30 + 60, explosion 35 + 70, 130 per 10 s, magical | Cannot Run, Siege Attacker |
| Warpfire's Wheel (Doomwheel) | warmachine | 25 | 7488 | 100 | 0% | 75 | 72 | 34 | 46 | 50 | 150 + 250 | +30 infantry | - | 60 m, 20 + 45, explosion 0 + 20, 86 per 10 s, magical | Causes Fear, Causes Terror, Regeneration |
| Wheelz of Dooom (Doomwheel) | warmachine | 25 | 6420 | 100 | 0% | 75 | 72 | 34 | 46 | 50 | 150 + 250 | +30 infantry | - | 60 m, 20 + 45, explosion 0 + 20, 173 per 10 s, magical | Causes Fear, Causes Terror |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deathmaster Snikch | - | lord | 3920 | 30 | 0% | 70 | 54 | 70 | 50 | 60 | 160 + 300 | - | 30% physical | - | Encourage, Siege Attacker, Stalk, Strider, Vanguard Deployment, Scurry Away! |
| Grey Seer (Plague, Ruin) | - | lord | 3688 | 20 | 0% | 55 | 42 | 30 | 34 | 15 | 217 + 93 | - | 15% missile | - | Encourage, Hide (forest), Scurry Away! |
| Grey Seer (Plague, Ruin) | screaming bell | lord | 6276 | 100 | 0% | 85 | 44 | 30 | 34 | 15 | 60 + 140 | +20 infantry | 25% missile, 25% spell | - | Causes Fear, Encourage, Siege Attacker, Scorch, Scurry Away!, Unholy Clamour, Wall of Unholy Sound |
| Ikit Claw | - | lord | 4288 | 110 | 0% | 65 | 40 | 45 | 56 | 30 | 120 + 250 magical flaming | +22 large | 15% missile | 80 m, 48 + 16, explosion 150 + 66, 933 per 10 s, magical, flaming; with Concentrated Flame: 100 m, 48 + 20, explosion 150 + 66, 947 per 10 s, +50 vs large, magical, flaming | Encourage, Hide (forest), Siege Attacker, Scurry Away! |
| Ikit Claw | doom flayer | lord | 5296 | 110 | 0% | 65 | 72 | 40 | 36 | 55 | 95 + 175 | +35 infantry | 15% missile | - | Encourage, Siege Attacker, Scurry Away!, The Best Defence |
| Ikit Claw | doom wheel | lord | 6528 | 110 | 0% | 65 | 72 | 28 | 36 | 50 | 160 + 265 | +30 infantry | 15% missile | 60 m, 20 + 45, explosion 0 + 20, 212 per 10 s, magical; with Double Shot: 60 m, 20 + 45, explosion 0 + 20, 283 per 10 s, magical | Causes Fear, Causes Terror, Encourage, Siege Attacker, Scurry Away! |
| Lord Skrolk | - | lord | 4672 | 30 | 0% | 65 | 42 | 54 | 45 | 30 | 280 + 120 magical | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Frenzy, Scurry Away! |
| Lord Skrolk | cauldron of a thousand poxes | lord | 6876 | 60 | 0% | 72 | 33 | 25 | 35 | 10 | 150 + 50 | - | 15% physical, 15% missile | - | Causes Fear, Encourage, Immune to Psychology, Siege Attacker, Decadent Miasma, Frenzy, Irresistible Plague!, Pestilent Breath, Scurry Away!, Unholiest Relic |
| Master Assassin | - | lord | 3688 | 30 | 0% | 65 | 54 | 60 | 45 | 60 | 150 + 230 | +20 infantry | 30% physical | 125 m, 50 + 25, 375 per 10 s, +20 vs infantry | Encourage, Fire Whilst Moving, Stalk, Strider, Vanguard Deployment, Scurry Away! |
| Queek Headtaker | - | lord | 4672 | 110 | 0% | 70 | 40 | 66 | 46 | 50 | 80 + 340 | +35 infantry | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Scurry Away! |
| Thanquol | - | lord | 4220 | 20 | 0% | 65 | 42 | 34 | 38 | 15 | 250 + 120 | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Scurry Away! |
| Thanquol | boneripper warpfire braziers | lord | 7808 | 90 | 0% | 65 | 65 | 60 | 40 | 60 | 170 + 380 magical flaming | - | 15% missile | - | Causes Fear, Causes Terror, Encourage, Moulder Monster, Siege Attacker, Frenzy, Scurry Away! |
| Thanquol | boneripper warpfire projectors | lord | 7808 | 70 | 0% | 65 | 65 | 45 | 40 | 60 | 192 + 288 | - | 15% missile | 90 m, 12 + 32, explosion 80 + 35, 2544 per 10 s, magical, flaming | Causes Fear, Causes Terror, Encourage, Moulder Monster, Siege Attacker, Frenzy, Scurry Away! |
| Throt the Unclean | - | lord | 5107 | 45 | 0% | 60 | 40 | 50 | 55 | 25 | 110 + 260 | +25 large | 10% physical, 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Regeneration, Scurry Away! |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Throt the Unclean | brood horror | lord | 6617 | 45 | 0% | 60 | 95 | 50 | 45 | 65 | 135 + 275 | - | 10% physical, 15% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Regeneration, Scurry Away! |
| Tretch Craventail | - | lord | 4288 | 90 | 0% | 65 | 42 | 40 | 70 | 40 | 280 + 120 | +25 large | 15% missile | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Siege Attacker, Vanguard Deployment, "Stay Here, I'll Get Help!", Scurry Away! |
| Verminlord Corruptor | - | lord | 8188 | 30 | 0% | 75 | 70 | 55 | 50 | 65 | 220 + 350 magical | +25 infantry | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability, Protection of the Horned Rat, Scurry Away! |
| Verminlord Deceiver | - | lord | 8188 | 30 | 0% | 75 | 80 | 60 | 50 | 50 | 200 + 400 magical | - | 20% physical | 125 m, 100 + 240, 567 per 10 s, magical | Causes Fear, Causes Terror, Daemonic, Encourage, Fire Whilst Moving, Hide (forest), Siege Attacker, Vanguard Deployment, Banished!, Daemonic Instability, Protection of the Horned Rat, Scurry Away! |
| Verminlord Warbringer | - | lord | 8848 | 50 | 0% | 75 | 70 | 55 | 55 | 70 | 240 + 360 magical | +25 large | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability, Protection of the Horned Rat, Scurry Away! |
| Verminlord Warpseer | - | lord | 8188 | 30 | 0% | 75 | 70 | 50 | 50 | 50 | 200 + 300 magical | +15 large | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability, Protection of the Horned Rat, Scurry Away! |
| Warlock Master | - | lord | 3920 | 90 | 0% | 60 | 42 | 40 | 52 | 18 | 105 + 245 magical | +25 infantry | 15% missile | - | Encourage, Hide (forest), Scurry Away! |
| Warlock Master | doom flayer | lord | 4928 | 100 | 0% | 60 | 72 | 35 | 32 | 55 | 95 + 175 | +35 infantry | 15% missile | - | Encourage, Scurry Away!, The Best Defence |
| Warlock Master | doom wheel | lord | 6420 | 100 | 0% | 60 | 72 | 26 | 37 | 50 | 150 + 250 | +30 infantry | 15% missile | 60 m, 20 + 45, explosion 0 + 20, 71 per 10 s, magical; with Double Shot: 60 m, 20 + 45, explosion 0 + 20, 142 per 10 s, magical | Causes Fear, Causes Terror, Encourage, Scurry Away! |
| Warlord | - | lord | 4068 | 90 | 35% | 60 | 40 | 50 | 55 | 35 | 280 + 120 | - | 15% missile | - | Encourage, Hide (forest), Scurry Away! |
| Warlord | brood horror | lord | 6024 | 60 | 0% | 60 | 95 | 50 | 40 | 65 | 125 + 250 | - | 15% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Regeneration, Scurry Away! |
| Warlord | rat ogre | lord | 6384 | 70 | 0% | 60 | 60 | 50 | 55 | 55 | 140 + 320 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Scurry Away! |
| Assassin | - | hero | 3572 | 20 | 0% | 60 | 54 | 60 | 35 | 40 | 225 + 150 | - | 30% physical | - | Encourage, Stalk, Strider, Vanguard Deployment, Scurry Away! |
| Chieftain | - | hero | 3783 | 90 | 0% | 50 | 40 | 40 | 45 | 15 | 100 + 260 | +25 large | 15% missile | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Guardian, Scurry Away! |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chieftain | rat ogre | hero | 6099 | 70 | 0% | 60 | 60 | 50 | 40 | 50 | 120 + 290 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Guardian, Scurry Away! |
| Eshin Sorcerer | - | hero | 3600 | 20 | 0% | 50 | 42 | 35 | 40 | 15 | 217 + 93 | - | 30% physical | - | Encourage, Stalk, Strider, Vanguard Deployment, Scurry Away! |
| Ghoritch | - | hero | 7708 | 70 | 0% | 70 | 70 | 60 | 30 | 70 | 155 + 365 | +30 infantry | 15% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Immune to Psychology, Moulder Monster, Siege Attacker, Frenzy, Scurry Away! |
| Packmaster | - | hero | 3572 | 20 | 0% | 50 | 42 | 35 | 40 | 20 | 240 + 120 | +20 large | 15% missile | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Scurry Away! |
| Packmaster | brood horror | hero | 6011 | 40 | 0% | 55 | 95 | 40 | 30 | 65 | 125 + 250 | - | 15% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Regeneration, Scurry Away! |
| Plague Priest | - | hero | 3840 | 20 | 0% | 60 | 42 | 40 | 32 | 20 | 84 + 196 magical | - | 15% missile | - | Encourage, Hide (forest), Frenzy, Scurry Away! |
| Plague Priest | plague furnace | hero | 5876 | 90 | 0% | 85 | 42 | 30 | 26 | 20 | 60 + 140 magical | +20 infantry | 25% missile, 25% spell | - | Encourage, Siege Attacker, Billowing Death, Frenzy, Pestilent Breath, Scurry Away! |
| Plague Priest | cauldron of a thousand poxes | hero | 5876 | 60 | 0% | 72 | 33 | 25 | 35 | 10 | 150 + 50 | - | 15% physical, 15% missile | - | Causes Fear, Encourage, Immune to Psychology, Siege Attacker, Decadent Miasma, Frenzy, Irresistible Plague!, Pestilent Breath, Scurry Away!, Unholiest Relic |
| Skreech Verminking | - | hero | 8848 | 55 | 0% | 85 | 70 | 62 | 57 | 70 | 200 + 400 magical | +25 large | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability, Protection of the Horned Rat, Scurry Away! |
| Warlock Engineer | - | hero | 3420 | 45 | 0% | 50 | 42 | 25 | 32 | 10 | 84 + 196 | - | 15% missile | - | Encourage, Hide (forest), Scurry Away! |
