# Undead Legions as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 20% Nagash, Neferata, Neferata on barded nightmare, Neferata on coven throne, Neferata on dread abyssal, Neferata on hellsteed, Neferata on zombie dragon
- missile: 25% Arkhan the Black on dread abyssal, Mannfred von Carstein on dread abyssal, Mannfred von Carstein on zombie dragon, Neferata on zombie dragon, Vampire Lord on zombie dragon; 20% Nagash, Neferata on dread abyssal; 15% Arkhan the Black, Arkhan the Black on skeletal steed, Arkhan the Black on skeleton chariot, Mannfred von Carstein, Mannfred von Carstein on barded nightmare, Mannfred von Carstein on hellsteed, Vampire Lord, Vampire Lord on barded nightmare, Vampire Lord on hellsteed
- spell: none
- fire: -15% Arkhan the Black, Arkhan the Black on skeletal steed, Arkhan the Black on skeleton chariot
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- tier 4: Morghast Archai, Morghast Harbingers

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Morghast Harbingers | monstrous infantry | 12 | 9096 | 80 | 0% | 60 | 80 flying | 45 | 35 | 45 | 36 + 84 | +30 infantry | - | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating |
| Morghast Archai | monstrous infantry | 12 | 9096 | 100 | 0% | 60 | 80 flying | 40 | 45 | 40 | 36 + 84 | +30 large | - | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sepulchrex (Ushabti) | monstrous infantry | 16 | 8128 | 90 | 0% | 60 | 54 | 30 | 44 | 18 | 22 + 57 magical | +15 infantry | - | - | Causes Fear, Construct, Hide (forest), Crumbling, Disintegrating, Humiliation of the Gods |
| The Silent Legion (Morghast Archai) | monstrous infantry | 12 | 9096 | 100 | 0% | 70 | 80 flying | 50 | 56 | 40 | 36 + 84 | +30 large | - | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Stalk, Undead, Crumbling, Disintegrating |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arkhan the Black | - | lord | 4840 | 90 | 0% | 75 | 31 | 40 | 50 | 12 | 290 + 160 | - | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, My Will Be Done, The Liber Mortis |
| Arkhan the Black | skeletal steed | lord | 5248 | 90 | 0% | 75 | 76 | 40 | 50 | 32 | 290 + 160 | - | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, My Will Be Done, The Liber Mortis |
| Arkhan the Black | skeleton chariot | lord | 5684 | 110 | 0% | 75 | 84 | 30 | 36 | 75 | 260 + 140 | +28 infantry | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Strider, Undead, Crumbling, Disintegrating, My Will Be Done, The Liber Mortis |
| Arkhan the Black | dread abyssal | lord | 6544 | 90 | 0% | 80 | 90 flying | 50 | 50 | 50 | 160 + 400 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Feaster of Souls, My Will Be Done, The Liber Mortis |
| Mannfred von Carstein | - | lord | 4208 | 90 | 0% | 80 | 40 | 70 | 50 | 25 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Mannfred von Carstein | dread abyssal | lord | 7016 | 90 | 0% | 80 | 90 flying | 60 | 50 | 50 | 160 + 400 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Feaster of Souls |
| Mannfred von Carstein | hellsteed | lord | 4860 | 90 | 0% | 80 | 105 flying | 70 | 50 | 50 | 310 + 170 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating |
| Mannfred von Carstein | zombie dragon | lord | 8244 | 90 | 0% | 80 | 90 flying | 52 | 50 | 40 | 135 + 405 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Pestilential Breath, Swarm of Flies |
| Vampire Lord | zombie dragon | lord | 8244 | 90 | 0% | 80 | 90 flying | 52 | 50 | 40 | 135 + 405 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Pestilential Breath, Swarm of Flies |
| Mannfred von Carstein | barded nightmare | lord | 4860 | 110 | 0% | 80 | 78 | 70 | 50 | 50 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Nagash | - | lord | 9408 | 100 | 0% | 85 | 92 flying | 60 | 46 | 30 | 200 + 320 magical | - | 20% physical, 20% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Neferata | - | lord | 4768 | 70 | 0% | 80 | 50 | 70 | 60 | 35 | 290 + 190 | - | 20% physical | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Neferata | barded nightmare | lord | 5280 | 90 | 0% | 80 | 78 | 70 | 60 | 50 | 290 + 190 | - | 20% physical | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Neferata | coven throne | lord | 7228 | 40 | 0% | 80 | 48 | 38 | 38 | 35 | 80 + 200 magical | +20 infantry | 20% physical | - | Causes Fear, Encourage, Siege Attacker, Strider, Undead, Battle of Wills, Blood Omens, Crumbling, Disintegrating, Scrying Pool |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Neferata | dread abyssal | lord | 6544 | 90 | 0% | 80 | 90 flying | 65 | 55 | 50 | 160 + 400 | - | 20% physical, 20% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Feaster of Souls |
| Neferata | hellsteed | lord | 5280 | 70 | 0% | 80 | 105 flying | 70 | 60 | 50 | 290 + 190 | - | 20% physical | - | Can Fly, Causes Fear, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating |
| Neferata | zombie dragon | lord | 8244 | 90 | 0% | 80 | 90 flying | 52 | 54 | 40 | 135 + 405 | - | 20% physical, 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Pestilential Breath, Swarm of Flies |
| Vampire Lord | - | lord | 4068 | 90 | 35% | 80 | 38 | 70 | 50 | 25 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Vampire Lord | barded nightmare | lord | 4680 | 110 | 35% | 80 | 78 | 70 | 50 | 50 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Vampire Lord | hellsteed | lord | 4680 | 90 | 35% | 80 | 105 flying | 70 | 50 | 50 | 310 + 170 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Undead, Crumbling, Disintegrating |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_tomb_kings.md`: Blessed Legion of Phakth (Skeleton Archers), Bone Giant, Carrion, Casket of Souls, Chosen of the Gods (Ushabti, Great Bows), Eyes of the Desert (Sepulchral Stalkers), Hierotitan, Icon of Usirian (Khemric Titan), Khemrian Warsphinx, Khemric Titan, King Nekhesh's Scorpion Legion (Skeleton Spearmen), Liche High Priest (Death), Liche High Priest (Light), Liche High Priest (Nehekhara), Liche High Priest (Shadows), Liche High Priest (Undeath), Liche Priest (Death), Liche Priest (Light), Liche Priest (Nehekhara), Liche Priest (Shadows), Liche Priest (Undeath), Necropolis Knights, Necropolis Knights (Halberds), Necrosphinx, Necrotect, Nehekharan Horsemen, Nehekharan Warriors, Screaming Skull Catapults, Sepulchral Stalkers, Skeleton Archer Chariots, Skeleton Archers, Skeleton Chariots, Skeleton Horse Archers, Skeleton Horsemen, Skeleton Spearmen, Skeleton Warriors, The Khepra Guard (Tomb Guard), The Sphinx of Usekph (Necrosphinx), Tomb Guard, Tomb Guard (Halberds), Tomb Herald, Tomb King, Tomb Prince, Tomb Scorpion, Ushabti, Ushabti (Great Bows)
- `enemies_vampire_coast.md`: Animated Hulks, Bloated Corpse, Carronades, Deck Droppers, Deck Droppers (Bombers), Deck Droppers (Handgunners), Deck Gunners, Depth Guard, Depth Guard (Polearms), Gallows Giant (Necrofex Colossus), Gunnery Wight, Luthor Harkon, Mortars, Mourngul Haunter, Mournguls, Necrofex Colossus, Night Terrors (Mournguls), Queen Bess, Rotting Leviathan, Rotting Prometheans, Rotting Prometheans (Gunnery Mob), Salt Lord Scuttlers (Deck Droppers, Bombers), Shadewraith Gunners (Deck Gunners), Syreens, The Black Spot (Zombie Pirate Gunnery Mob, Handgunners), The Bloody Reaver Deck Guard (Depth Guard), The Lamprey's Revenge (Rotting Promethean Gunnery Mob), The Tide of Skjold (Zombie Pirate Deckhand Mob), Vampire Fleet Admiral (Pistol, Death), Vampire Fleet Admiral (Pistol, Deep), Vampire Fleet Admiral (Pistol, Undeath), Vampire Fleet Admiral (Pistol, Vampires), Vampire Fleet Admiral (Polearms, Death), Vampire Fleet Admiral (Polearms, Deep), Vampire Fleet Admiral (Polearms, Undeath), Vampire Fleet Admiral (Polearms, Vampires), Vampire Fleet Captain (Death), Vampire Fleet Captain (Deep), Vampire Fleet Captain (Undeath), Vampire Fleet Captain (Vampires), Zombie Pirate Deckhand Mob, Zombie Pirate Deckhand Mob (Polearms), Zombie Pirate Gunnery Mob, Zombie Pirate Gunnery Mob (Bombers), Zombie Pirate Gunnery Mob (Hand Cannons), Zombie Pirate Gunnery Mob (Handgunners)
- `enemies_vampire_counts_1.md` and `enemies_vampire_counts_2.md`: Banshee, Black Coach, Black Knights, Black Knights (Lances & Barding), Blood Knights, Blood Knights (Lances), Cairn Wraiths, Corpse Cart, Corpse Cart (Balefire), Corpse Cart (Unholy Lodestone), Coven Throne, Crypt Ghouls, Crypt Horrors, Dieter Helsnicht, Dire Wolves, Drakenhof Templars, Fell Bats, Grave Guard, Grave Guard (Great Weapons), Grave Guard (Halberds), Hexwraiths, Krell, Lahmian Handmaidens (Death), Lahmian Handmaidens (Shadows), Lahmian Vampire, Master Necromancer (Undeath), Master Necromancer (Vampires), Mortis Engine, Necromancer (Undeath), Necromancer (Vampires), Skeleton Spearmen, Skeleton Warriors, Spirit Host, Terrorgheist, The Chillgheists (Hexwraiths), The Claw of Nagash (Mortis Engine), The Devils of Swartzhafen (Vargheists), The Direpack (Dire Wolves), The Feasters in the Dusk (Crypt Ghouls), The Konigstein Stalkers (Skeleton Warriors), The Sternsmen (Grave Guard), The Tithe (Zombies), Vampire (Death), Vampire (Shadows), Vargheists, Varghulf, Verek's Reavers (Black Knights, Lances & Barding), Vlad von Carstein, Walach Harkon, Wight King, Zombie Dragon, Zombies
