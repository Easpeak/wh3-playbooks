# Skaven as an opponent, part 1

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 1 of 2: `enemies_skaven_1.md`, `enemies_skaven_2.md`.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 30% Assassin, Death Runners, Deathmaster Snikch, Eshin Sorcerer, Eshin Triads, Iksha's Triads (Eshin Triads), Master Assassin, Visktrin's Death Squad (Death Runners); 20% Gutter Runner Slingers, Gutter Runner Slingers (Poison), Gutter Runners, Gutter Runners (Poison), Morskittar's Hellion (Mutant Rat Ogre), Mutant Rat Ogre, Night Runners, Night Runners (Slings), Skreech Verminking, Verminlord Corruptor, Verminlord Deceiver, Verminlord Warbringer, Verminlord Warpseer; 15% Blightscab's Plaguepack (Plague Monk Censer Bearers), Cauldron of a Thousand Poxes, Lord Skrolk on cauldron of a thousand poxes, Plague Monk Censer Bearers, Plague Monks, Plague Priest on cauldron of a thousand poxes; 10% Throt the Unclean, Throt the Unclean on brood horror
- missile: 25% Grey Seer (Plague) on screaming bell, Grey Seer (Ruin) on screaming bell, Plague Priest on plague furnace; 15% Chieftain, Chieftain on rat ogre, Ghoritch, Grey Seer (Plague), Grey Seer (Ruin), Hell Pit Abomination, Ikit Claw, Ikit Claw on doom flayer, Ikit Claw on doom wheel, Lord Skrolk, Lord Skrolk on cauldron of a thousand poxes, Packmaster, Packmaster on brood horror, Plague Priest, Plague Priest on cauldron of a thousand poxes, Queek Headtaker, Thanquol, Thanquol on boneripper warpfire braziers, Thanquol on boneripper warpfire projectors, The Thing-Thing (Hell Pit Abomination), Throt the Unclean, Throt the Unclean on brood horror, Tretch Craventail, Warlock Engineer, Warlock Master, Warlock Master on doom flayer, Warlock Master on doom wheel, Warlord, Warlord on brood horror, Warlord on rat ogre
- spell: 25% Grey Seer (Plague) on screaming bell, Grey Seer (Ruin) on screaming bell, Plague Priest on plague furnace
- fire: 20% Clan Vulkn Tailslashers (Clanrats, Shields)
- ward: none
- Regeneration: Brood Horror, Hell Pit Abomination, Packmaster on brood horror, The Thing-Thing (Hell Pit Abomination), Throt the Unclean, Throt the Unclean on brood horror, Warlord on brood horror, Warpfire's Wheel (Doomwheel)
  The ability also makes its owner 20% weaker to fire, on top of the values above.

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Skavenslave Slingers, Skavenslave Spears, Skavenslaves
- tier 1: Clanrat Spears, Clanrats, Pusbags
- tier 2: Clanrat Spears (Shields), Clanrats (Shields), Night Runners, Night Runners (Slings), Warp-Grinders, Warpfire Throwers, Wolf Rats, Wolf Rats (Poison)
- tier 3: Gutter Runner Slingers, Gutter Runner Slingers (Poison), Gutter Runners, Gutter Runners (Poison), Plague Monks, Plagueclaw Catapults, Poisoned Wind Globadiers, Rat Ogres, Ratling Guns, Stormvermin (Halberds), Stormvermin (Swords & Shields)
- tier 4: Brood Horror, Death Globe Bombardiers, Death Runners, Doom-Flayers, Eshin Triads, Mutant Rat Ogre, Plague Monk Censer Bearers, Poisoned Wind Mortars, Stormfiends (Doom-flayer Gauntlets), Stormfiends (Grinderfists), Stormfiends (Windlaunchers), Warp Lightning Cannons, Warplock Jezzails
- tier 5: Cauldron of a Thousand Poxes, Doomwheel, Hell Pit Abomination, Stormfiends (Ratling Cannons), Stormfiends (Shock Gauntlets), Stormfiends (Warpfire Projectors), Warp-Doom Magma-Cannon

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Skavenslaves | melee infantry | 180 | 9000 | 0 | 0% | 35 | 42 | 12 | 10 | 5 | 14 + 4 | - | - | - | Expendable, Hide (forest), Scurry Away!, Strength in Numbers |
| Skavenslave Spears | melee infantry | 180 | 9000 | 0 | 0% | 35 | 42 | 9 | 16 | 3 | 12 + 4 | +6 large | - | - | Expendable, Hide (forest), Scurry Away!, Strength in Numbers |
| Pusbags | melee infantry | 180 | 7740 | 0 | 0% | 35 | 42 | 12 | 5 | 5 | 14 + 4 | - | - | - | Expendable, Hide (forest), Pestilent Perfection, Scurry Away!, Strength in Numbers, Unshakable Pathogen |
| Clanrats | melee infantry | 160 | 9600 | 25 | 0% | 45 | 42 | 24 | 18 | 10 | 20 + 6 | - | - | - | Hide (forest), Scurry Away!, Strength in Numbers |
| Clanrat Spears | melee infantry | 160 | 9600 | 25 | 0% | 45 | 42 | 18 | 24 | 6 | 18 + 5 | +9 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Scurry Away!, Strength in Numbers |
| Clanrats (Shields) | melee infantry | 160 | 9600 | 25 | 35% | 45 | 42 | 24 | 22 | 10 | 20 + 6 | - | - | - | Hide (forest), Scurry Away!, Strength in Numbers |
| Clanrat Spears (Shields) | melee infantry | 160 | 9600 | 25 | 35% | 45 | 42 | 18 | 28 | 6 | 18 + 5 | +9 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Scurry Away!, Strength in Numbers |
| Warp-Grinders | melee infantry | 24 | 4416 | 70 | 0% | 45 | 38 | 20 | 18 | 8 | 18 + 78 magical | - | - | - | Hide (forest), Siege Attacker, Vanguard Deployment, Wallbreaker, Scurry Away!, Seismic Snare, Strength in Numbers, Warp-Quake |
| Plague Monks | melee infantry | 120 | 9120 | 10 | 0% | 68 | 42 | 28 | 25 | 22 | 24 + 8 | +7 infantry | 15% physical | - | Hide (forest), Frenzy, Scurry Away!, Strength in Numbers |
| Eshin Triads | melee infantry | 72 | 5760 | 20 | 0% | 64 | 54 | 30 | 28 | 10 | 8 + 22 | +15 large | 30% physical | - | Charge Defence vs. Large, Charge Reflection, Stalk, Strider, Vanguard Deployment, Concealment Bombs, Scurry Away!, Strength in Numbers |
| Death Runners | melee infantry | 72 | 5760 | 20 | 0% | 68 | 54 | 32 | 28 | 22 | 8 + 22 | +10 infantry | 30% physical | - | Stalk, Strider, Vanguard Deployment, Concealment Bombs, Scurry Away!, Strength in Numbers |
| Stormvermin (Swords & Shields) | melee infantry | 160 | 9920 | 90 | 35% | 70 | 38 | 38 | 36 | 18 | 25 + 9 | - | - | - | Hide (forest), Scurry Away!, Strength in Numbers |
| Stormvermin (Halberds) | melee infantry | 160 | 9920 | 90 | 0% | 70 | 38 | 32 | 34 | 10 | 9 + 23 | +17 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Scurry Away!, Strength in Numbers |
| Plague Monk Censer Bearers | melee infantry | 120 | 9600 | 10 | 0% | 72 | 42 | 34 | 30 | 34 | 13 + 31 magical | - | 15% physical | - | Hide (forest), Frenzy, Scurry Away!, Strength in Numbers |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Skavenslave Slingers | missile infantry | 140 | 6720 | 0 | 0% | 33 | 42 | 6 | 7 | 4 | 14 + 4 | - | - | 120 m, 7 + 1, 9 per 10 s | Expendable, Hide (forest), Scurry Away!, Strength in Numbers |
| Night Runners | missile infantry | 120 | 6720 | 10 | 0% | 48 | 54 | 24 | 14 | 12 | 20 + 6 | - | 20% physical | 70 m, 10 + 2, 17 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Scurry Away!, Strength in Numbers |
| Night Runners (Slings) | missile infantry | 120 | 6720 | 10 | 0% | 48 | 54 | 24 | 14 | 10 | 20 + 6 | - | 20% physical | 140 m, 10 + 1, 14 per 10 s | Hide (forest), Vanguard Deployment, Scurry Away!, Strength in Numbers |
| Warpfire Throwers | missile infantry | 32 | 3936 | 70 | 0% | 50 | 38 | 16 | 16 | 2 | 14 + 4 | - | - | 80 m, 8 + 3, explosion 20 + 7, 117 per 10 s, magical, flaming; with Concentrated Flame: 100 m, 8 + 3, explosion 20 + 7, 138 per 10 s, +8 vs large, magical, flaming | Hide (forest), Scurry Away!, Strength in Numbers |
| Poisoned Wind Globadiers | missile infantry | 48 | 3648 | 100 | 0% | 58 | 38 | 18 | 16 | 6 | 20 + 6 | - | - | 85 m, 4 + 12, explosion 12 + 16, 37 per 10 s, magical | Hide (forest), Scurry Away!, Strength in Numbers |
| Gutter Runner Slingers | missile infantry | 120 | 6960 | 20 | 0% | 54 | 54 | 26 | 20 | 10 | 21 + 7 | - | 20% physical | 140 m, 12 + 2, 18 per 10 s | Stalk, Vanguard Deployment, Scurry Away!, Snare-Net, Strength in Numbers |
| Gutter Runners | missile infantry | 120 | 6960 | 20 | 0% | 54 | 54 | 26 | 20 | 14 | 21 + 7 | - | 20% physical | 70 m, 11 + 3, 20 per 10 s | Fire Whilst Moving, Stalk, Vanguard Deployment, Scurry Away!, Snare-Net, Strength in Numbers |
| Gutter Runner Slingers (Poison) | missile infantry | 120 | 6960 | 20 | 0% | 54 | 54 | 26 | 20 | 10 | 21 + 7 | - | 20% physical | 140 m, 12 + 2, 18 per 10 s | Stalk, Vanguard Deployment, Scurry Away!, Snare-Net, Strength in Numbers |
| Gutter Runners (Poison) | missile infantry | 120 | 6960 | 20 | 0% | 54 | 54 | 26 | 20 | 14 | 21 + 7 | - | 20% physical | 70 m, 11 + 3, 20 per 10 s | Fire Whilst Moving, Stalk, Vanguard Deployment, Scurry Away!, Snare-Net, Strength in Numbers |
| Ratling Guns | missile infantry | 32 | 3936 | 70 | 0% | 50 | 38 | 16 | 16 | 2 | 20 + 6 | - | - | 145 m, 2 + 6, 288 per 10 s | Hide (forest), Scurry Away!, Strength in Numbers |
| Death Globe Bombardiers | missile infantry | 48 | 3648 | 100 | 0% | 58 | 38 | 18 | 16 | 6 | 20 + 6 | - | - | 85 m, 6 + 16, explosion 9 + 33, 64 per 10 s, magical | Hide (forest), Scurry Away!, Strength in Numbers |
| Poisoned Wind Mortars | missile infantry | 12 | 3936 | 70 | 0% | 50 | 38 | 14 | 16 | 2 | 14 + 4 | - | - | 250 m, 8 + 46, explosion 12 + 16, 59 per 10 s, magical; with Pestilent Wind: 250 m, 8 + 46, explosion 12 + 16, 59 per 10 s, magical | Hide (forest), Scurry Away!, Strength in Numbers |
| Warplock Jezzails | missile infantry | 32 | 3936 | 70 | 55% | 50 | 42 | 16 | 16 | 2 | 20 + 6 | - | - | 275 m, 6 + 30, 30 per 10 s | Hide (forest), Scurry Away!, Strength in Numbers |
| Doom-Flayers | chariot | 8 | 6128 | 90 | 0% | 60 | 72 | 25 | 26 | 40 | 15 + 45 | +35 infantry | - | - | Causes Fear, Scurry Away!, The Best Defence |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wolf Rats | war beast | 80 | 6640 | 15 | 0% | 34 | 95 | 28 | 19 | 30 | 6 + 10 magical | - | - | - | Hide (forest), Moulder Monster, Strider, Vanguard Deployment, Scurry Away! |
| Wolf Rats (Poison) | war beast | 80 | 6640 | 15 | 0% | 34 | 95 | 28 | 19 | 30 | 24 + 2 | - | - | - | Hide (forest), Moulder Monster, Strider, Vanguard Deployment, Scurry Away! |
| Rat Ogres | monstrous infantry | 16 | 7728 | 30 | 0% | 56 | 60 | 26 | 26 | 46 | 20 + 55 | - | - | - | Causes Fear, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Scurry Away! |
| Stormfiends (Grinderfists) | monstrous infantry | 12 | 8772 | 90 | 0% | 65 | 50 | 38 | 31 | 45 | 25 + 80 magical | - | - | - | Causes Fear, Hide (forest), Moulder Monster, Siege Attacker, Vanguard Deployment, Wallbreaker, Frenzy, Scurry Away!, Seismic Snare |
| Stormfiends (Doom-flayer Gauntlets) | monstrous infantry | 12 | 8772 | 90 | 0% | 65 | 50 | 45 | 31 | 35 | 50 + 90 | +15 infantry | - | - | Causes Fear, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Scurry Away! |
| Stormfiends (Warpfire Projectors) | monstrous infantry | 12 | 8772 | 70 | 0% | 65 | 50 | 26 | 26 | 30 | 30 + 70 | - | - | 90 m, 8 + 3, explosion 40 + 14, 400 per 10 s, magical, flaming | Causes Fear, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Scurry Away! |
| Stormfiends (Ratling Cannons) | monstrous infantry | 12 | 8772 | 70 | 0% | 65 | 50 | 26 | 26 | 30 | 30 + 70 | - | - | 145 m, 2 + 6, 672 per 10 s | Causes Fear, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Scurry Away! |
| Stormfiends (Shock Gauntlets) | monstrous infantry | 12 | 8772 | 90 | 0% | 65 | 50 | 48 | 31 | 35 | 30 + 95 magical | - | - | - | Causes Fear, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Scurry Away! |
| Stormfiends (Windlaunchers) | monstrous infantry | 12 | 8772 | 70 | 0% | 65 | 50 | 26 | 26 | 30 | 30 + 70 | - | - | 200 m, 8 + 46, explosion 10 + 13, 110 per 10 s, magical | Causes Fear, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Scurry Away! |
| Brood Horror | monster | 1 | 6009 | 40 | 0% | 55 | 95 | 40 | 30 | 65 | 125 + 250 | - | - | - | Causes Fear, Causes Terror, Hide (forest), Moulder Monster, Siege Attacker, Frenzy, Regeneration, Scurry Away! |
| Mutant Rat Ogre | monster | 1 | 6508 | 30 | 0% | 60 | 70 | 52 | 38 | 60 | 100 + 320 magical | - | 20% physical | - | Causes Fear, Causes Terror, Moulder Monster, Siege Attacker, Frenzy, Scurry Away! |
| Cauldron of a Thousand Poxes | monster | 1 | 5408 | 60 | 0% | 72 | 33 | 25 | 35 | 10 | 150 + 50 | - | 15% physical | - | Causes Fear, Encourage, Immune to Psychology, Decadent Miasma, Frenzy, Irresistible Plague!, Pestilent Breath, Unholiest Relic |
| Hell Pit Abomination | monster | 1 | 12100 | 50 | 0% | 90 | 58 | 42 | 30 | 25 | 120 + 400 | +20 large | 15% missile | - | Causes Fear, Causes Terror, Moulder Monster, Siege Attacker, Regeneration, The Rats Emerge, Too Horrible to Die |
| Plagueclaw Catapults | warmachine | 56 | 5028 | 30 | 0% | 54 | 42 | 15 | 17 | 2 | 20 + 6 | - | - | 400 m, 45 + 105, explosion 35 + 70, 142 per 10 s, magical | Cannot Run, Siege Attacker |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Warp Lightning Cannons | warmachine | 56 | 4848 | 30 | 0% | 50 | 42 | 16 | 16 | 2 | 14 + 4 | - | - | 430 m, 80 + 260, explosion 5 + 20, 174 per 10 s, +70 vs large, magical | Cannot Run, Siege Attacker |
| Doomwheel | warmachine | 25 | 6420 | 100 | 0% | 65 | 72 | 26 | 37 | 50 | 150 + 250 | +30 infantry | - | 60 m, 20 + 45, explosion 0 + 20, 71 per 10 s, magical; with Double Shot: 60 m, 20 + 45, explosion 0 + 20, 142 per 10 s, magical | Causes Fear, Causes Terror |
| Warp-Doom Magma-Cannon | warmachine | 48 | 4844 | 30 | 0% | 60 | 42 | 16 | 16 | 2 | 14 + 4 | - | - | 450 m, 240 + 960, explosion 144 + 60, 669 per 10 s, magical | Cannot Run, Siege Attacker, Of Warp and Ruin |
