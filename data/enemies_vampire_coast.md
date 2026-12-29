# Vampire Coast as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 55% Cylostra Direfin, Damned Paladin, Damned Paladin on barded warhorse, Shadewraith Gunners (Deck Gunners), Syreens; 20% Aranessa Saltspite; 10% Cylostra Direfin on leviathon
- missile: 30% Mourngul Haunter, Mournguls, Night Terrors (Mournguls); 15% Aranessa Saltspite on promethean, Count Noctilus, Count Noctilus on necrofex, Gallows Giant (Necrofex Colossus), Gunnery Wight, Gunnery Wight on promethean, Luthor Harkon, Luthor Harkon on terrorgheist, Necrofex Colossus, Vampire Fleet Admiral (Pistol, Death), Vampire Fleet Admiral (Pistol, Death) on promethean, Vampire Fleet Admiral (Pistol, Deep), Vampire Fleet Admiral (Pistol, Deep) on promethean, Vampire Fleet Admiral (Pistol, Undeath), Vampire Fleet Admiral (Pistol, Undeath) on promethean, Vampire Fleet Admiral (Pistol, Vampires), Vampire Fleet Admiral (Pistol, Vampires) on promethean, Vampire Fleet Admiral (Polearms, Death), Vampire Fleet Admiral (Polearms, Death) on promethean, Vampire Fleet Admiral (Polearms, Deep), Vampire Fleet Admiral (Polearms, Deep) on promethean, Vampire Fleet Admiral (Polearms, Undeath), Vampire Fleet Admiral (Polearms, Undeath) on promethean, Vampire Fleet Admiral (Polearms, Vampires), Vampire Fleet Admiral (Polearms, Vampires) on promethean, Vampire Fleet Captain (Death), Vampire Fleet Captain (Death) on promethean, Vampire Fleet Captain (Deep), Vampire Fleet Captain (Deep) on promethean, Vampire Fleet Captain (Undeath), Vampire Fleet Captain (Undeath) on promethean, Vampire Fleet Captain (Vampires), Vampire Fleet Captain (Vampires) on promethean
- spell: 35% Night Terrors (Mournguls)
- fire: none
- ward: none
- Regeneration: Death Shriek Terrorgheist, Luthor Harkon on terrorgheist, The Lamprey's Revenge (Rotting Promethean Gunnery Mob)
  The ability also makes its owner 20% weaker to fire, on top of the values above.

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Fell Bats, Zombie Pirate Deckhand Mob, Zombie Pirate Gunnery Mob
- tier 1: Animated Hulks, Bloated Corpse, Mortars, Sartosa Free Company, Sartosa Militia, Scurvy Dogs, Zombie Pirate Deckhand Mob (Polearms), Zombie Pirate Gunnery Mob (Bombers), Zombie Pirate Gunnery Mob (Handgunners)
- tier 2: Carronades, Deck Droppers, Mournguls, Rotting Prometheans, Syreens, Zombie Pirate Gunnery Mob (Hand Cannons)
- tier 3: Deck Droppers (Bombers), Deck Droppers (Handgunners), Deck Gunners, Depth Guard, Rotting Prometheans (Gunnery Mob)
- tier 4: Death Shriek Terrorgheist, Depth Guard (Polearms), Necrofex Colossus, Rotting Leviathan

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Zombie Pirate Deckhand Mob | melee infantry | 160 | 12000 | 15 | 0% | 35 | 23 | 17 | 15 | 10 | 22 + 7 | - | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating |
| Zombie Pirate Deckhand Mob (Polearms) | melee infantry | 160 | 12000 | 15 | 0% | 35 | 23 | 14 | 20 | 3 | 8 + 19 | +13 large | - | - | Causes Fear, Charge Defence vs. Large, Charge Reflection, Hide (forest), Undead, Crumbling, Disintegrating |
| Sartosa Free Company | melee infantry | 120 | 7920 | 25 | 0% | 60 | 36 | 32 | 26 | 18 | 20 + 6 | +6 infantry | - | - | Hide (forest), Vanguard Deployment, Rowdy |
| Syreens | melee infantry | 60 | 6720 | 0 | 0% | 50 | 48 | 26 | 34 | 20 | 0 + 32 magical | - | 55% physical | - | Causes Fear, Causes Terror, Hide (forest), Strider, Undead, Crumbling, Disintegrating |
| Depth Guard | melee infantry | 60 | 7800 | 90 | 0% | 60 | 36 | 50 | 36 | 30 | 46 + 18 | +5 infantry | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Frenzy, The Hunger |
| Depth Guard (Polearms) | melee infantry | 60 | 7800 | 90 | 0% | 60 | 36 | 42 | 44 | 20 | 14 + 30 | +28 large | - | - | Causes Fear, Charge Defence vs. Large, Charge Reflection, Hide (forest), Undead, Crumbling, Disintegrating, Frenzy, The Hunger |
| Zombie Pirate Gunnery Mob | missile infantry | 120 | 7560 | 15 | 0% | 35 | 23 | 14 | 6 | 7 | 13 + 2 | - | - | 90 m, 12 + 2, 13 per 10 s | Causes Fear, Fire Whilst Moving, Hide (forest), Undead, Vanguard Deployment, Black Powder Aplenty, Crumbling, Disintegrating |
| Sartosa Militia | missile infantry | 120 | 7320 | 25 | 0% | 55 | 36 | 28 | 25 | 14 | 21 + 7 | - | - | 90 m, 12 + 2, 16 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Rowdy |
| Zombie Pirate Gunnery Mob (Bombers) | missile infantry | 120 | 7560 | 15 | 0% | 35 | 23 | 14 | 6 | 7 | 13 + 2 | - | - | 55 m, 1 + 0, explosion 12 + 3, 16 per 10 s, flaming, cannot aim at flying units | Causes Fear, Hide (forest), Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Zombie Pirate Gunnery Mob (Handgunners) | missile infantry | 120 | 7560 | 15 | 0% | 35 | 23 | 8 | 6 | 2 | 13 + 2 | - | - | 145 m, 8 + 20, 22 per 10 s | Causes Fear, Hide (forest), Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Zombie Pirate Gunnery Mob (Hand Cannons) | missile infantry | 120 | 7560 | 15 | 0% | 35 | 23 | 8 | 6 | 2 | 13 + 2 | - | - | 90 m, 4 + 12, 34 per 10 s | Causes Fear, Hide (forest), Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Deck Gunners | missile infantry | 36 | 3888 | 15 | 0% | 45 | 23 | 5 | 10 | 1 | 16 + 2 | - | - | 245 m, 8 + 39, 43 per 10 s | Causes Fear, Hide (forest), Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Fell Bats | war beast | 60 | 4200 | 0 | 0% | 30 | 110 flying | 19 | 44 | 6 | 20 + 6 | - | - | - | Can Fly, Causes Fear, Undead, Vanguard Deployment, Crumbling, Disintegrating |
| Deck Droppers | war beast | 24 | 4416 | 15 | 0% | 40 | 80 flying | 26 | 22 | 16 | 20 + 6 | - | - | 80 m, 24 + 6, 33 per 10 s | Can Fly, Causes Fear, Fire Whilst Moving, Undead, Black Powder Aplenty, Crumbling, Disintegrating |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Deck Droppers (Bombers) | war beast | 24 | 4416 | 15 | 0% | 40 | 80 flying | 26 | 22 | 16 | 20 + 6 | - | - | 60 m, 1 + 0, explosion 28 + 9, 27 per 10 s, flaming, cannot aim at flying units | Can Fly, Causes Fear, Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Scurvy Dogs | war beast | 80 | 6080 | 0 | 0% | 35 | 95 | 26 | 14 | 28 | 19 + 3 | - | - | - | Causes Fear, Hide (forest), Strider, Undead, Vanguard Deployment, Crumbling, Disintegrating |
| Deck Droppers (Handgunners) | war beast | 24 | 4416 | 15 | 0% | 40 | 80 flying | 26 | 22 | 16 | 20 + 6 | - | - | 130 m, 13 + 31, 34 per 10 s | Can Fly, Causes Fear, Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Animated Hulks | monstrous infantry | 16 | 9632 | 30 | 0% | 35 | 42 | 28 | 24 | 12 | 28 + 62 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Mournguls | monstrous infantry | 16 | 8960 | 30 | 0% | 50 | 54 | 36 | 26 | 28 | 30 + 70 | +20 infantry | 30% missile | - | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Stalk, Strider, Undead, Vanguard Deployment, Crumbling, Disintegrating, The Hunger |
| Rotting Prometheans | monstrous infantry | 12 | 7920 | 120 | 0% | 45 | 45 | 38 | 48 | 22 | 25 + 65 | - | - | - | Causes Fear, Charge Defence vs. Large, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Rotting Prometheans (Gunnery Mob) | monstrous infantry | 24 | 8112 | 120 | 0% | 45 | 45 | 38 | 48 | 22 | 25 + 65 | - | - | 90 m, 4 + 12, 34 per 10 s | Causes Fear, Charge Defence vs. Large, Hide (forest), Siege Attacker, Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Bloated Corpse | monster | 1 | 1608 | 0 | 0% | 100 | 38 | 75 | 40 | 34 | 150 + 300 | - | - | - | Causes Fear, Expendable, Hide (forest), Siege Attacker, Undead, Crumbling, Gaseous Demise, Noxious Disintegration |
| Necrofex Colossus | monster | 5 | 9507 | 75 | 0% | 50 | 45 | 42 | 34 | 20 | 125 + 350 | - | 15% missile | 330 m, 35 + 145, 600 per 10 s; 5 x rifle rider: 145 m, 8 + 20, 22 per 10 s | Causes Fear, Causes Terror, Fire Whilst Moving, Siege Attacker, Undead, Abandon Ship!, Black Powder Aplenty, Crumbling, Disintegrating |
| Death Shriek Terrorgheist | monster | 1 | 8289 | 80 | 0% | 45 | 90 flying | 41 | 47 | 40 | 145 + 385 | +25 large | - | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Undead, Crumbling, Death Shriek, Disintegrating, Regeneration |
| Rotting Leviathan | monster | 5 | 9894 | 150 | 0% | 55 | 50 | 52 | 42 | 24 | 120 + 360 | +15 infantry | - | 145 m, 8 + 20, 22 per 10 s | Causes Fear, Causes Terror, Expert Charge Defence, Immune to Flanking, Siege Attacker, Undead, Crumbling, Disintegrating |
| Mortars | warmachine | 44 | 4356 | 20 | 0% | 40 | 23 | 10 | 6 | 5 | 16 + 2 | - | - | 380 m, 100 + 30, explosion 60 + 16, 103 per 10 s | Cannot Run, Causes Fear, Siege Attacker, Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Carronades | warmachine | 44 | 4356 | 20 | 0% | 40 | 23 | 10 | 6 | 5 | 16 + 2 | - | - | 450 m, 88 + 352, 200 per 10 s; with Grapeshot: 450 m, 88 + 352, 200 per 10 s; with Grapeshot: 200 m, 20 + 90, 250 per 10 s | Cannot Run, Causes Fear, Siege Attacker, Undead, Black Powder Aplenty, Crumbling, Disintegrating |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Tide of Skjold (Zombie Pirate Deckhand Mob) | melee infantry | 160 | 12000 | 15 | 0% | 45 | 23 | 25 | 20 | 10 | 22 + 7 | - | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Frenzy, Rowdy |
| The Bloody Reaver Deck Guard (Depth Guard) | melee infantry | 60 | 7800 | 90 | 0% | 70 | 36 | 52 | 54 | 20 | 14 + 30 | +28 large | - | - | Causes Fear, Charge Reflection, Expert Charge Defence, Hide (forest), Undead, Crumbling, Disintegrating, Enrage, Frenzy, The Hunger |
| The Black Spot (Zombie Pirate Gunnery Mob, Handgunners) | missile infantry | 120 | 7560 | 15 | 0% | 45 | 23 | 20 | 14 | 2 | 8 + 19 | +13 large | - | 145 m, 8 + 20, 26 per 10 s | Causes Fear, Charge Defence vs. Large, Charge Reflection, Hide (forest), Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Shadewraith Gunners (Deck Gunners) | missile infantry | 36 | 3888 | 0 | 0% | 55 | 23 | 17 | 18 | 1 | 0 + 18 magical | - | 55% physical | 245 m, 6 + 30, 40 per 10 s, magical | Causes Fear, Causes Terror, Hide (forest), Strider, Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Salt Lord Scuttlers (Deck Droppers, Bombers) | war beast | 24 | 4416 | 15 | 0% | 50 | 80 flying | 34 | 29 | 16 | 20 + 6 | - | - | 60 m, 0 + 1, explosion 10 + 26, 32 per 10 s, flaming, cannot aim at flying units | Can Fly, Causes Fear, Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Night Terrors (Mournguls) | monstrous infantry | 16 | 8960 | 30 | 0% | 72 | 54 | 52 | 33 | 34 | 36 + 84 | +20 infantry | 30% missile, 35% spell | - | Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Stalk, Strider, Undead, Vanguard Deployment, Crumbling, Disintegrating, The Chilling Aura, The Hunger |
| The Lamprey's Revenge (Rotting Promethean Gunnery Mob) | monstrous infantry | 24 | 8112 | 120 | 0% | 55 | 45 | 48 | 59 | 22 | 25 + 65 | - | - | 90 m, 4 + 12, 42 per 10 s | Causes Fear, Expert Charge Defence, Hide (forest), Siege Attacker, Undead, Black Powder Aplenty, Crumbling, Disintegrating, Regeneration |
| Gallows Giant (Necrofex Colossus) | monster | 5 | 9507 | 75 | 0% | 60 | 45 | 52 | 43 | 20 | 125 + 350 flaming | +25 infantry | 15% missile | 110 m, 10 + 25, explosion 80 + 32, 896 per 10 s, flaming; 5 x rifle rider: 145 m, 8 + 20, 26 per 10 s | Causes Fear, Causes Terror, Siege Attacker, Undead, Abandon Ship!, Black Powder Aplenty, Crumbling, Disintegrating |
| Queen Bess | warmachine | 48 | 7392 | 30 | 0% | 40 | 23 | 14 | 9 | 5 | 22 + 7 | - | - | 450 m, 72 + 262, explosion 15 + 75, 236 per 10 s, flaming | Cannot Run, Causes Fear, Siege Attacker, Undead, Black Powder Aplenty, Crumbling, Disintegrating |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aranessa Saltspite | - | lord | 4288 | 20 | 0% | 75 | 44 | 60 | 60 | 35 | 130 + 300 | +35 large | 20% physical | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Immune to Psychology, Siege Attacker, Manann's Luck, Spearfisher's Net |
| Aranessa Saltspite | promethean | lord | 5216 | 120 | 0% | 75 | 45 | 50 | 60 | 35 | 130 + 300 | +35 large | 15% missile | - | Causes Fear, Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Immune to Psychology, Siege Attacker, Manann's Luck, Spearfisher's Net |
| Count Noctilus | - | lord | 4996 | 95 | 0% | 75 | 38 | 45 | 60 | 25 | 130 + 300 | +20 large | 15% missile | - | Causes Fear, Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, Wraith Storm |
| Count Noctilus | necrofex | lord | 9875 | 75 | 0% | 75 | 45 | 46 | 34 | 20 | 125 + 350 | - | 15% missile | 330 m, 35 + 145, 600 per 10 s | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Siege Attacker, Undead, Abandon Ship!, Black Powder Aplenty, Crumbling, Disintegrating, Wraith Storm |
| Cylostra Direfin | - | lord | 4532 | 0 | 0% | 60 | 40 | 44 | 35 | 30 | 0 + 300 magical | - | 55% physical | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Siege Attacker, Strider, Undead, Crumbling, Disintegrating, Song of Enthrallment |
| Cylostra Direfin | leviathon | lord | 9862 | 150 | 0% | 60 | 50 | 52 | 42 | 24 | 120 + 360 | +15 infantry | 10% physical | - | Causes Fear, Causes Terror, Encourage, Expert Charge Defence, Immune to Flanking, Siege Attacker, Undead, Crumbling, Disintegrating, Song of Enthrallment |
| Luthor Harkon | - | lord | 4208 | 90 | 0% | 80 | 40 | 70 | 50 | 20 | 310 + 170 | - | 15% missile | 90 m, 40 + 120, 400 per 10 s; with Explosive Bullets: 90 m, 40 + 120, explosion 12 + 5, 442 per 10 s | Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), Siege Attacker, Undead, Black Powder Aplenty, Crumbling, Disintegrating, Magical Void, Power Siphon |
| Luthor Harkon | terrorgheist | lord | 8497 | 80 | 0% | 80 | 90 flying | 45 | 47 | 40 | 145 + 385 | +25 large | 15% missile | 90 m, 40 + 120, 400 per 10 s | Can Fly, Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Siege Attacker, Undead, Black Powder Aplenty, Crumbling, Death Shriek, Disintegrating, Magical Void, Power Siphon, Regeneration |
| Vampire Fleet Admiral (Pistol, Death; Pistol, Deep; Pistol, Vampires) | - | lord | 4068 | 70 | 0% | 75 | 40 | 65 | 45 | 35 | 310 + 170 | - | 15% missile | 90 m, 30 + 120, 375 per 10 s; with Blunderbuss Shot: 90 m, 16 + 60, 760 per 10 s | Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Vampire Fleet Admiral (Pistol, Death; Pistol, Deep; Pistol, Vampires) | promethean | lord | 4980 | 120 | 0% | 75 | 45 | 55 | 50 | 35 | 120 + 280 | - | 15% missile | 90 m, 30 + 120, 375 per 10 s; with Blunderbuss Shot: 90 m, 16 + 60, 760 per 10 s | Causes Fear, Charge Defence vs. Large, Encourage, Fire Whilst Moving, Hide (forest), Siege Attacker, Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Vampire Fleet Admiral (Pistol, Undeath) | - | lord | 4068 | 70 | 0% | 75 | 40 | 65 | 45 | 35 | 310 + 170 | - | 15% missile | 90 m, 30 + 120, 375 per 10 s | Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Vampire Fleet Admiral (Pistol, Undeath) | promethean | lord | 4980 | 120 | 0% | 75 | 45 | 55 | 50 | 35 | 120 + 280 | - | 15% missile | 90 m, 30 + 120, 375 per 10 s | Causes Fear, Charge Defence vs. Large, Encourage, Fire Whilst Moving, Hide (forest), Siege Attacker, Undead, Black Powder Aplenty, Crumbling, Disintegrating |
| Vampire Fleet Admiral (Polearms, Death; Polearms, Deep; Polearms, Undeath; Polearms, Vampires) | - | lord | 4068 | 70 | 0% | 75 | 38 | 45 | 60 | 25 | 120 + 280 | +25 large | 15% missile | - | Causes Fear, Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Vampire Fleet Admiral (Polearms, Death; Polearms, Deep; Polearms, Vampires) | promethean | lord | 4980 | 120 | 0% | 75 | 45 | 35 | 60 | 25 | 120 + 280 | +25 large | 15% missile | 90 m, 30 + 120, 375 per 10 s | Causes Fear, Charge Defence vs. Large, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vampire Fleet Admiral (Polearms, Undeath) | promethean | lord | 4980 | 120 | 0% | 75 | 45 | 35 | 60 | 25 | 120 + 280 | +25 large | 15% missile | - | Causes Fear, Charge Defence vs. Large, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Damned Paladin | - | hero | 4242 | 0 | 35% | 45 | 34 | 45 | 40 | 40 | 0 + 390 magical | +20 large | 55% physical | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Knight, Strider, Undead, Crumbling, Disintegrating |
| Damned Paladin | barded warhorse | hero | 4774 | 0 | 35% | 45 | 75 | 45 | 40 | 70 | 0 + 390 magical | +20 large | 55% physical | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Strider, Undead, Crumbling, Disintegrating |
| Gunnery Wight | - | hero | 3972 | 30 | 0% | 60 | 40 | 34 | 38 | 15 | 260 + 140 | - | 15% missile | 180 m, 60 + 180, 300 per 10 s; with Blunderbuss Shot: 180 m, 30 + 90, 600 per 10 s | Causes Fear, Encourage, Hide (forest), Undead, Black Powder Aplenty, Crumbling, Disintegrating, More Powder! |
| Gunnery Wight | promethean | hero | 4980 | 120 | 0% | 60 | 45 | 38 | 46 | 30 | 105 + 245 | - | 15% missile | 180 m, 60 + 180, 300 per 10 s; 1 x master engineer rifle: 180 m, 60 + 180, 300 per 10 s; with Blunderbuss Shot: 180 m, 30 + 90, 600 per 10 s | Causes Fear, Charge Defence vs. Large, Encourage, Hide (forest), Siege Attacker, Undead, Black Powder Aplenty, Crumbling, Disintegrating, More Powder! |
| Mourngul Haunter | - | hero | 6568 | 40 | 0% | 60 | 54 | 48 | 38 | 40 | 140 + 280 | +25 infantry | 30% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Siege Attacker, Stalk, Strider, Undead, Vanguard Deployment, Crumbling, Disintegrating, The Chilling Aura, The Hunger |
| Vampire Fleet Captain (Death, Deep, Undeath, Vampires) | - | hero | 3572 | 30 | 0% | 60 | 38 | 60 | 40 | 35 | 300 + 130 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Vampire Fleet Captain (Death, Deep, Undeath, Vampires) | promethean | hero | 4580 | 120 | 0% | 60 | 45 | 50 | 48 | 35 | 115 + 265 | - | 15% missile | - | Causes Fear, Charge Defence vs. Large, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
