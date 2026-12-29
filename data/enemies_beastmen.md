# Beastmen as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 20% Incarnate Elemental of Beasts, Preyton, Scourge of Arden (Preyton); 10% Bane of Wittengast (Giant Spined Chaos Beast); 5% Slaangors
- missile: 75% Morghur the Shadowgave; 45% Preyton, Scourge of Arden (Preyton); 25% Basilisk, Cockatrice, Pestigors; 15% 47 entries, see the tables
- spell: 35% Khorngors, The Bloodbrute Behemoth (Ghorgon); 25% Cygor, Morghur the Shadowgave, The Eye of Morrslieb (Cygor); 20% Incarnate Elemental of Beasts
- fire: none
- ward: none
- Regeneration: Bane of Wittengast (Giant Spined Chaos Beast), Butchers of Kalkengard (Minotaurs, Shields), Giant Spined Chaos Beast, Morghur the Shadowgave
  The ability also makes its owner 20% weaker to fire, on top of the values above.

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Centigors, Chaos Spawn, Cygor, Feral Manticore, Giant, Gor Herd, Harpies, Minotaurs, Tuskgor Chariots, Ungor Herd, Ungor Spearmen Herd (Shields)
- no ordinary building: landmark, ship, mechanic, script or battle only: Basilisk, Bestigor Herd, Centigors (Great Weapons), Centigors (Throwing Axes), Centigors of Tzeentch, Chaos Warhounds, Chaos Warhounds (Poison), Chimera, Cockatrice, Ghorgon, Giant Spined Chaos Beast, Gor Herd (Shields), Incarnate Elemental of Beasts, Jabberslythe, Khorngors, Minotaurs (Great Weapons), Minotaurs (Shields), Pestigors, Preyton, Razorgor Chariots, Razorgor Herd, Slaangors, Tzaangors, Ungor Raiders, Ungor Spearmen Herd

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bestigor Herd | melee infantry | 100 | 10000 | 95 | 0% | 70 | 38 | 35 | 30 | 36 | 12 + 32 | - | - | - | Hide (forest), Woodsman, Primal Fury |
| Gor Herd | melee infantry | 120 | 9600 | 15 | 0% | 62 | 38 | 36 | 25 | 30 | 30 + 10 | +5 infantry | - | - | Hide (forest), Vanguard Deployment, Woodsman, Primal Fury |
| Gor Herd (Shields) | melee infantry | 120 | 9600 | 15 | 35% | 62 | 38 | 26 | 35 | 26 | 21 + 9 | - | - | - | Hide (forest), Vanguard Deployment, Woodsman, Primal Fury |
| Khorngors | melee infantry | 120 | 9600 | 60 | 0% | 62 | 38 | 18 | 26 | 16 | 8 + 20 | +18 large | 35% spell | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Mark of Khorne, Vanguard Deployment, Woodsman, Frenzy, Fury of the Skull Throne, Primal Fury |
| Pestigors | melee infantry | 120 | 10560 | 25 | 0% | 62 | 38 | 24 | 25 | 28 | 12 + 20 | - | 25% missile | - | Hide (forest), Mark of Nurgle, Vanguard Deployment, Woodsman, Primal Fury, Tears of Nurgle |
| Slaangors | melee infantry | 120 | 9000 | 30 | 0% | 62 | 50 | 34 | 26 | 26 | 28 + 8 | +8 infantry | 5% physical | - | Hide (forest), Immune to Psychology, Mark of Slaanesh, Strider, Vanguard Deployment, Woodsman, Pleasure Through Pain, Primal Fury |
| Tzaangors | melee infantry | 120 | 9600 | 50 | 55% | 62 | 38 | 26 | 38 | 26 | 21 + 9 magical | - | - | - | Hide (forest), Mark of Tzeentch, Vanguard Deployment, Woodsman, Arcane Charge, Primal Fury |
| Ungor Herd | melee infantry | 160 | 8960 | 15 | 35% | 54 | 36 | 22 | 24 | 15 | 20 + 7 | - | - | - | Expendable, Stalk, Vanguard Deployment, Woodsman, Primal Fury |
| Ungor Spearmen Herd | melee infantry | 160 | 8960 | 15 | 0% | 54 | 36 | 20 | 22 | 6 | 17 + 5 | +12 large | - | - | Charge Defence vs. Large, Charge Reflection, Expendable, Stalk, Vanguard Deployment, Woodsman, Primal Fury |
| Ungor Spearmen Herd (Shields) | melee infantry | 160 | 8960 | 15 | 35% | 54 | 36 | 20 | 30 | 6 | 17 + 5 | +12 large | - | - | Charge Defence vs. Large, Charge Reflection, Expendable, Stalk, Vanguard Deployment, Woodsman, Primal Fury |
| Cygor | missile infantry | 1 | 9800 | 50 | 0% | 75 | 39 | 44 | 25 | 28 | 135 + 335 | - | 25% spell | 400 m, 90 + 360, explosion 60 + 100, 407 per 10 s | Causes Fear, Causes Terror, Siege Attacker, Woodsman, Soul Eater |
| Ungor Raiders | missile infantry | 120 | 6360 | 15 | 0% | 45 | 36 | 20 | 18 | 6 | 20 + 6 | - | - | 115 m, 12 + 1, 14 per 10 s | Expendable, Stalk, Vanguard Deployment, Woodsman, Primal Fury |
| Centigors | melee cavalry | 60 | 6720 | 35 | 30% | 60 | 84 | 24 | 28 | 42 | 25 + 7 | - | - | - | Hide (forest), Vanguard Deployment, Woodsman, Primal Fury, Rowdy |
| Centigors (Great Weapons) | melee cavalry | 60 | 6720 | 35 | 0% | 60 | 84 | 22 | 22 | 42 | 7 + 27 | - | - | - | Hide (forest), Vanguard Deployment, Woodsman, Primal Fury, Rowdy |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Centigors (Throwing Axes) | melee cavalry | 60 | 5880 | 35 | 0% | 60 | 84 | 22 | 20 | 30 | 25 + 7 | - | - | 70 m, 6 + 22, 28 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Woodsman, Primal Fury, Rowdy |
| Centigors of Tzeentch | melee cavalry | 60 | 6720 | 35 | 0% | 60 | 84 | 22 | 22 | 42 | 7 + 27 magical | - | - | - | Hide (forest), Mark of Tzeentch, Vanguard Deployment, Woodsman, Arcane Charge, Primal Fury, Rowdy |
| Razorgor Chariots | chariot | 8 | 6144 | 100 | 0% | 70 | 70 | 34 | 30 | 80 | 26 + 44 | +25 infantry | - | - | Causes Fear, Hide (forest), Woodsman, Primal Fury |
| Tuskgor Chariots | chariot | 8 | 5736 | 80 | 0% | 60 | 70 | 28 | 24 | 64 | 10 + 32 | +18 infantry | - | - | Hide (forest), Vanguard Deployment, Woodsman, Primal Fury |
| Chaos Warhounds | war beast | 80 | 6080 | 15 | 0% | 38 | 95 | 26 | 17 | 20 | 19 + 3 | - | 15% missile | - | Hide (forest), Strider, Vanguard Deployment |
| Chaos Warhounds (Poison) | war beast | 80 | 6080 | 15 | 0% | 38 | 95 | 26 | 17 | 20 | 19 + 3 | - | 15% missile | - | Hide (forest), Strider, Vanguard Deployment |
| Chaos Spawn | monstrous infantry | 16 | 8768 | 10 | 0% | 100 | 42 | 36 | 28 | 35 | 102 + 48 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Unbreakable, Woodsman |
| Harpies | monstrous infantry | 60 | 5220 | 15 | 0% | 52 | 82 flying | 22 | 38 | 20 | 32 + 12 | - | - | - | Can Fly, Vanguard Deployment |
| Minotaurs | monstrous infantry | 16 | 8704 | 35 | 0% | 75 | 62 | 34 | 32 | 34 | 33 + 77 | +18 infantry | - | - | Causes Fear, Hide (forest), Siege Attacker, Woodsman, Bloodgreed |
| Minotaurs (Great Weapons) | monstrous infantry | 16 | 8704 | 35 | 0% | 75 | 62 | 34 | 32 | 40 | 33 + 77 | +25 large | - | - | Causes Fear, Hide (forest), Siege Attacker, Woodsman, Bloodgreed |
| Minotaurs (Shields) | monstrous infantry | 16 | 8704 | 45 | 55% | 75 | 62 | 34 | 45 | 32 | 33 + 77 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Woodsman, Bloodgreed |
| Razorgor Herd | monstrous cavalry | 32 | 6176 | 45 | 0% | 55 | 70 | 24 | 18 | 46 | 16 + 36 | - | - | - | Causes Fear, Hide (forest), Strider, Feral Rage I, Feral Rage II |
| Basilisk | monster | 1 | 7800 | 70 | 0% | 65 | 82 | 42 | 44 | 38 | 160 + 320 | - | 25% missile | - | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Strider, Aura of Vitriol, Maleficient Gaze |
| Chimera | monster | 1 | 6390 | 80 | 0% | 60 | 85 flying | 52 | 38 | 45 | 240 + 280 magical flaming | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Immune to Flanking, Siege Attacker, Flaming Breath |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cockatrice | monster | 1 | 6120 | 35 | 0% | 60 | 90 flying | 46 | 38 | 40 | 125 + 295 magical | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Petrifying Gaze |
| Feral Manticore | monster | 1 | 5103 | 45 | 0% | 56 | 85 flying | 40 | 34 | 50 | 290 + 155 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Feral Rage I, Feral Rage II |
| Ghorgon | monster | 1 | 10888 | 50 | 0% | 80 | 64 | 57 | 34 | 46 | 100 + 420 | +30 large | - | - | Causes Fear, Causes Terror, Siege Attacker, Woodsman, Bloodgreed, Strength from Flesh |
| Giant | monster | 1 | 12620 | 50 | 0% | 100 | 39 | 65 | 30 | 40 | 200 + 500 | - | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker, Woodsman |
| Giant Spined Chaos Beast | monster | 1 | 6780 | 60 | 0% | 70 | 75 | 49 | 27 | 56 | 150 + 290 | - | 15% missile | - | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Strider, Frenzy, Regeneration, Spiky |
| Incarnate Elemental of Beasts | monster | 1 | 9008 | 50 | 0% | 80 | 60 | 62 | 30 | 64 | 250 + 400 magical | +10 infantry | 20% physical, 20% spell | - | Causes Fear, Causes Terror, Elemental, Hide (forest), Siege Attacker, Strider, Elemental Instability, Fade Away!, Howl of the Great Beast, Incarnate Flock of Doom |
| Jabberslythe | monster | 1 | 9220 | 60 | 0% | 75 | 65 | 36 | 42 | 30 | 135 + 315 magical | +25 infantry | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Woodsman, Aura of Madness, Spurting Bile-Blood |
| Preyton | monster | 1 | 7289 | 60 | 0% | 70 | 90 flying | 50 | 28 | 40 | 120 + 365 | +20 large | 20% physical, 45% missile | - | Can Fly, Causes Fear, Causes Terror, Devastating Flanker, Siege Attacker, All-Consuming Hatred, Endless Malice, Frenzy |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Black-Horn's Ravagers (Gor Herd, Shields) | melee infantry | 120 | 9600 | 35 | 35% | 72 | 38 | 34 | 44 | 26 | 21 + 9 | - | - | - | Hide (forest), Stalk, Vanguard Deployment, Woodsman, Primal Fury, Rowdy |
| Destroyers of the Drakwald (Ungor Spearmen Herd, Shields) | melee infantry | 160 | 8960 | 15 | 35% | 64 | 36 | 27 | 47 | 6 | 17 + 5 | +12 large | - | - | Charge Defence vs. Large, Charge Reflection, Expendable, Stalk, Vanguard Deployment, Woodsman, Primal Fury |
| Khorrok's Manrippers (Bestigor Herd) | melee infantry | 100 | 10000 | 95 | 0% | 80 | 38 | 44 | 42 | 26 | 12 + 30 | +20 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Woodsman, Primal Fury |
| The Eye of Morrslieb (Cygor) | missile infantry | 1 | 9800 | 50 | 0% | 85 | 39 | 54 | 32 | 28 | 135 + 335 magical | - | 25% spell | 400 m, 90 + 360, explosion 60 + 100, 496 per 10 s, magical | Causes Fear, Causes Terror, Siege Attacker, Woodsman, Soul Eater, Warp Gaze |
| Groghooves of Wolf's Run (Centigors, Throwing Axes) | melee cavalry | 60 | 5880 | 35 | 0% | 70 | 84 | 29 | 27 | 30 | 25 + 7 | - | - | 70 m, 6 + 22, 34 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Woodsman, Drunken Bravado, Primal Fury |
| Sons of Ghorros (Centigors, Great Weapons) | melee cavalry | 60 | 6720 | 70 | 0% | 70 | 84 | 29 | 29 | 42 | 7 + 27 magical | - | - | - | Hide (forest), Vanguard Deployment, Woodsman, Guardian, Primal Fury, Rowdy |
| Butchers of Kalkengard (Minotaurs, Shields) | monstrous infantry | 16 | 8704 | 45 | 55% | 85 | 62 | 43 | 56 | 32 | 33 + 77 | - | - | - | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Woodsman, Bloodgreed, Regeneration |
| Bane of Wittengast (Giant Spined Chaos Beast) | monster | 1 | 6780 | 60 | 0% | 80 | 75 | 60 | 35 | 56 | 150 + 290 | - | 10% physical, 15% missile | - | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Strider, Frenzy, Regeneration, Spiky, Warp-Fueled Rampage |
| Bloodshriek Chimera (Chimera) | monster | 1 | 6390 | 80 | 0% | 70 | 85 flying | 64 | 48 | 45 | 240 + 280 magical flaming | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Immune to Flanking, Siege Attacker, Flaming Breath, Perfect Predator |
| Scourge of Arden (Preyton) | monster | 1 | 7289 | 60 | 0% | 80 | 90 flying | 61 | 36 | 40 | 145 + 385 | +25 large | 20% physical, 45% missile | - | Can Fly, Causes Fear, Causes Terror, Devastating Flanker, Hide (forest), Siege Attacker, Strider, Vanguard Deployment, All-Consuming Hatred, Endless Malice, Frenzy |
| The Bloodbrute Behemoth (Ghorgon) | monster | 1 | 10888 | 70 | 0% | 90 | 64 | 69 | 38 | 46 | 100 + 420 | +30 large | 35% spell | - | Causes Fear, Causes Terror, Mark of Khorne, Siege Attacker, Woodsman, Bloodgreed, Frenzy, Strength from Flesh |
| The Vorbergland Broodmother (Jabberslythe) | monster | 1 | 9220 | 60 | 0% | 85 | 65 | 45 | 52 | 30 | 135 + 315 magical | +25 infantry | 15% missile | - | Causes Fear, Causes Terror, Siege Attacker, Woodsman, Aura of Madness, Searing Bile-Blood |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Beastlord | - | lord | 4656 | 70 | 0% | 70 | 38 | 60 | 40 | 60 | 310 + 160 | - | 15% missile | - | Encourage, Hide (forest), Woodsman, Primal Fury |
| Beastlord | tuskgor chariot | lord | 5556 | 80 | 0% | 70 | 70 | 32 | 26 | 74 | 120 + 250 | +20 infantry | 15% missile | - | Encourage, Hide (forest), Vanguard Deployment, Woodsman, Primal Fury |
| Beastlord | razorgor chariot | lord | 5748 | 100 | 0% | 70 | 70 | 38 | 32 | 90 | 120 + 280 | +25 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Woodsman, Primal Fury |
| Doombull | - | lord | 6668 | 100 | 0% | 80 | 64 | 47 | 38 | 45 | 120 + 340 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Woodsman, Bloodgreed, Slaughterer's Call |
| Great Bray-Shaman (Beasts, Death, Shadows, Wild) | - | lord | 4568 | 15 | 0% | 65 | 38 | 30 | 28 | 38 | 215 + 95 | - | 15% missile | - | Encourage, Hide (forest), Woodsman, Primal Fury |
| Great Bray-Shaman (Beasts, Death, Shadows, Wild) | razorgor chariot | lord | 5064 | 100 | 0% | 65 | 70 | 34 | 30 | 80 | 100 + 210 | +25 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Woodsman, Primal Fury |
| Great Bray-Shaman (Beasts, Death, Shadows, Wild) | tuskgor chariot | lord | 4872 | 80 | 0% | 65 | 70 | 28 | 24 | 64 | 100 + 180 | +20 infantry | 15% missile | - | Encourage, Hide (forest), Vanguard Deployment, Woodsman, Primal Fury |
| Khazrak the One-Eye | - | lord | 4972 | 100 | 0% | 75 | 42 | 60 | 52 | 70 | 320 + 170 | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Vanguard Deployment, Woodsman, Primal Fury |
| Khazrak the One-Eye | tuskgor chariot | lord | 5788 | 100 | 0% | 75 | 70 | 34 | 28 | 84 | 120 + 270 | +25 infantry | 15% missile | - | Encourage, Hide (forest), Siege Attacker, Vanguard Deployment, Woodsman, Primal Fury |
| Khazrak the One-Eye | razorgor chariot | lord | 5980 | 100 | 0% | 75 | 70 | 40 | 34 | 100 | 120 + 300 | +30 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Vanguard Deployment, Woodsman, Primal Fury |
| Malagor the Dark Omen | - | lord | 4972 | 15 | 0% | 65 | 110 flying | 50 | 45 | 50 | 265 + 135 | - | 15% missile | - | Can Fly, Encourage, Siege Attacker, Woodsman, Primal Fury, Something Wicked This Way Comes, Unholy Power |
| Morghur the Shadowgave | - | lord | 6092 | 15 | 0% | 75 | 39 | 55 | 45 | 56 | 300 + 100 | - | 75% missile, 25% spell | - | Encourage, Hide (forest), Immune to Psychology, Siege Attacker, Woodsman, Regeneration, Spirit-Essence of Chaos |
| Taurox the Brass Bull | - | lord | 7368 | 130 | 0% | 80 | 64 | 53 | 47 | 54 | 125 + 375 flaming | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Woodsman, Bloodgreed, Slaughterer's Call |
| Bray-Shaman (Beasts, Death, Shadows, Wild) | - | hero | 4168 | 15 | 0% | 55 | 38 | 30 | 28 | 38 | 215 + 95 | - | 15% missile | - | Encourage, Hide (forest), Woodsman, Primal Fury |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bray-Shaman (Beasts, Death, Shadows, Wild) | tuskgor chariot | hero | 4472 | 80 | 0% | 55 | 70 | 28 | 24 | 64 | 100 + 180 | +20 infantry | 15% missile | - | Encourage, Hide (forest), Vanguard Deployment, Woodsman, Primal Fury |
| Bray-Shaman (Beasts, Death, Shadows, Wild) | razorgor chariot | hero | 4664 | 100 | 0% | 55 | 70 | 34 | 30 | 80 | 100 + 210 | +25 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Woodsman, Primal Fury |
| Gorebull | - | hero | 5868 | 100 | 0% | 75 | 64 | 34 | 32 | 46 | 140 + 320 | +30 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Woodsman, Bloodgreed, Slaughterer's Call |
| Wargor | - | hero | 4056 | 80 | 55% | 65 | 38 | 50 | 40 | 50 | 220 + 180 | +20 infantry | 15% missile | - | Encourage, Hide (forest), Woodsman, Primal Fury |
| Wargor | razorgor chariot | hero | 5148 | 100 | 0% | 65 | 70 | 38 | 32 | 90 | 120 + 280 | +25 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Woodsman, Primal Fury |
| Wargor | tuskgor chariot | hero | 4956 | 80 | 0% | 65 | 70 | 32 | 26 | 74 | 120 + 250 | +20 infantry | 15% missile | - | Encourage, Hide (forest), Vanguard Deployment, Woodsman, Primal Fury |
