# Vampire Counts as an opponent, part 1

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.
Part 1 of 2: `enemies_vampire_counts_1.md`, `enemies_vampire_counts_2.md`.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 55% Banshee, Cairn Wraiths, Hexwraiths, Spirit Host, The Chillgheists (Hexwraiths); 20% Coven Throne, Lahmian Handmaidens (Death), Lahmian Handmaidens (Shadows), Lahmian Vampire, Lahmian Vampire Lord, Lahmian Vampire Lord on barded nightmare, Lahmian Vampire Lord on coven throne, Lahmian Vampire Lord on hellsteed, Lahmian Vampire on barded nightmare, Lahmian Vampire on hellsteed, Neferata, Neferata on barded nightmare, Neferata on coven throne, Neferata on hellsteed, Neferata on zombie dragon, The Tithe (Zombies)
- missile: 25% Blood Dragon Vampire Lord on zombie dragon, Lahmian Vampire Lord on zombie dragon, Mannfred von Carstein on zombie dragon, Necrarch Vampire Lord on zombie dragon, Neferata on zombie dragon, The Red Duke on zombie dragon, Vampire Lord on zombie dragon, Von Carstein Vampire Lord on zombie dragon, Zombie Dragon; 15% 68 entries, see the tables
- spell: 25% The Claw of Nagash (Mortis Engine); 20% Krell
- fire: none
- ward: none
- Regeneration: Corpse Cart, Corpse Cart (Balefire), Corpse Cart (Unholy Lodestone), Crypt Horrors, Helman Ghorst, Helman Ghorst on corpse cart, Master Necromancer (Undeath) on corpse cart, Master Necromancer (Undeath) on corpse cart with balefire, Master Necromancer (Undeath) on corpse cart with lodestone, Master Necromancer (Vampires) on corpse cart, Master Necromancer (Vampires) on corpse cart with balefire, Master Necromancer (Vampires) on corpse cart with lodestone, Mortis Engine, Necromancer (Undeath) on corpse cart, Necromancer (Undeath) on corpse cart with balefire, Necromancer (Undeath) on corpse cart with lodestone, Necromancer (Vampires) on corpse cart, Necromancer (Vampires) on corpse cart with balefire, Necromancer (Vampires) on corpse cart with lodestone, Strigoi Ghoul King, Strigoi Ghoul King on terrorgheist, Strigoi Vampire Lord, Strigoi Vampire Lord on terrorgheist, Terrorgheist, The Claw of Nagash (Mortis Engine), The Sternsmen (Grave Guard), Verek's Reavers (Black Knights, Lances & Barding)
  The ability also makes its owner 20% weaker to fire, on top of the values above.

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- tier 1: Crypt Ghouls, Dire Wolves
- tier 2: Cairn Wraiths, Corpse Cart (Balefire), Corpse Cart (Unholy Lodestone), Grave Guard, Grave Guard (Great Weapons), Grave Guard (Halberds)
- tier 3: Black Coach, Black Knights, Black Knights (Lances & Barding), Crypt Horrors, Lahmian Handmaidens (Death), Lahmian Handmaidens (Shadows), Vargheists, Zombie Dragon
- tier 4: Coven Throne, Drakenhof Templars, Hexwraiths, Mortis Engine, Varghulf
- tier 5: Blood Knights, Blood Knights (Lances), Terrorgheist
- no ordinary building: landmark, ship, mechanic, script or battle only: Corpse Cart, Fell Bats, Skeleton Spearmen, Skeleton Warriors, Spirit Host, Sylvanian Crossbowmen, Sylvanian Handgunners, Zombies

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Zombies | melee infantry | 160 | 12320 | 0 | 0% | 35 | 23 | 5 | 6 | 3 | 16 + 2 | - | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating |
| Skeleton Warriors | melee infantry | 160 | 9760 | 20 | 35% | 35 | 31 | 18 | 22 | 6 | 20 + 6 | - | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating |
| Skeleton Spearmen | melee infantry | 160 | 9760 | 20 | 35% | 35 | 31 | 14 | 30 | 4 | 18 + 6 | +14 large | - | - | Causes Fear, Charge Defence vs. Large, Charge Reflection, Hide (forest), Undead, Crumbling, Disintegrating |
| Spirit Host | melee infantry | 200 | 9200 | 0 | 0% | 45 | 48 | 20 | 8 | 10 | 0 + 18 magical | - | 55% physical | - | Causes Fear, Causes Terror, Hide (forest), Strider, Undead, Crumbling, Disintegrating |
| Crypt Ghouls | melee infantry | 120 | 9000 | 30 | 0% | 54 | 38 | 32 | 25 | 16 | 32 + 8 | - | - | - | Causes Fear, Hide (forest), Stalk, Undead, Vanguard Deployment, Crumbling, Disintegrating |
| Cairn Wraiths | melee infantry | 60 | 6720 | 0 | 0% | 50 | 48 | 34 | 30 | 30 | 0 + 44 magical | - | 55% physical | - | Causes Fear, Causes Terror, Hide (forest), Strider, Undead, Crumbling, Disintegrating |
| Grave Guard | melee infantry | 120 | 9840 | 90 | 55% | 50 | 27 | 26 | 36 | 8 | 28 + 12 | +8 infantry | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating |
| Grave Guard (Halberds) | melee infantry | 120 | 9840 | 90 | 0% | 50 | 27 | 22 | 36 | 4 | 10 + 26 | +19 large | - | - | Causes Fear, Charge Defence vs. Large, Charge Reflection, Hide (forest), Undead, Crumbling, Disintegrating |
| Grave Guard (Great Weapons) | melee infantry | 120 | 9840 | 90 | 0% | 50 | 27 | 26 | 26 | 12 | 13 + 29 | +13 infantry | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating |
| Lahmian Handmaidens (Death) | melee infantry | 32 | 6656 | 50 | 0% | 65 | 46 | 48 | 56 | 25 | 50 + 25 magical | - | 20% physical | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Soulblight, The Hunger |
| Lahmian Handmaidens (Shadows) | melee infantry | 32 | 6656 | 50 | 0% | 65 | 46 | 48 | 48 | 30 | 50 + 25 | +15 infantry | 20% physical | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Okkam's Mindrazor, The Hunger |
| Sylvanian Crossbowmen | missile infantry | 90 | 6210 | 20 | 0% | 50 | 33 | 14 | 17 | 4 | 21 + 3 | - | - | 160 m, 18 + 6, 18 per 10 s | Hide (forest) |
| Sylvanian Handgunners | missile infantry | 90 | 6750 | 20 | 0% | 50 | 33 | 16 | 17 | 4 | 21 + 3 | - | - | 145 m, 5 + 17, 17 per 10 s | Hide (forest) |
| Black Knights | melee cavalry | 60 | 7080 | 80 | 30% | 50 | 78 | 30 | 36 | 34 | 30 + 12 | +12 infantry | - | - | Causes Fear, Hide (forest), Strider, Undead, Crumbling, Disintegrating |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Black Knights (Lances & Barding) | melee cavalry | 60 | 7080 | 110 | 30% | 50 | 72 | 30 | 28 | 75 | 30 + 12 | - | - | - | Causes Fear, Hide (forest), Strider, Undead, Crumbling, Disintegrating |
| Drakenhof Templars | melee cavalry | 32 | 7168 | 110 | 35% | 70 | 70 | 38 | 48 | 58 | 30 + 26 | +10 large | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Drakenhof Banner, The Hunger |
| Hexwraiths | melee cavalry | 60 | 7440 | 0 | 0% | 50 | 94 | 34 | 32 | 55 | 0 + 42 magical flaming | - | 55% physical | - | Causes Fear, Causes Terror, Hide (forest), Strider, Undead, Vanguard Deployment, Crumbling, Disintegrating |
| Blood Knights | melee cavalry | 60 | 7200 | 110 | 30% | 65 | 70 | 36 | 54 | 48 | 35 + 19 | +16 infantry | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Frenzy, The Flag of Blood Keep, The Hunger |
| Blood Knights (Lances) | melee cavalry | 60 | 7200 | 110 | 30% | 65 | 70 | 32 | 42 | 72 | 32 + 17 | +22 large | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Frenzy, The Flag of Blood Keep, The Hunger |
| Corpse Cart | chariot | 1 | 4940 | 45 | 0% | 55 | 23 | 10 | 22 | 8 | 20 + 6 | - | 15% missile | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Regeneration, Vigour Mortis |
| Corpse Cart (Balefire) | chariot | 1 | 4940 | 45 | 0% | 55 | 23 | 10 | 22 | 8 | 20 + 6 | - | 15% missile | - | Causes Fear, Hide (forest), Undead, Balefire, Crumbling, Disintegrating, Regeneration, Vigour Mortis |
| Corpse Cart (Unholy Lodestone) | chariot | 1 | 4940 | 45 | 0% | 55 | 23 | 10 | 22 | 8 | 20 + 6 | - | 15% missile | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Regeneration, Unholy Lodestone, Vigour Mortis |
| Black Coach | chariot | 1 | 5980 | 60 | 0% | 50 | 78 | 29 | 25 | 80 | 80 + 200 magical flaming | +20 infantry | - | - | Causes Fear, Causes Terror, Strider, Undead, Black Nimbus, Black Scythes, Crumbling, Disintegrating, Unholy Vigour |
| Coven Throne | chariot | 17 | 7228 | 40 | 0% | 65 | 48 | 38 | 38 | 35 | 80 + 200 magical | +20 infantry | 20% physical | - | Causes Fear, Strider, Undead, Battle of Wills, Blood Omens, Crumbling, Disintegrating, Scrying Pool, The Hunger |
| Mortis Engine | chariot | 18 | 7236 | 40 | 0% | 60 | 48 | 30 | 13 | 12 | 50 + 70 magical | +15 infantry | - | - | Causes Fear, Causes Terror, Strider, Undead, Blasphemous Tome, Crumbling, Disintegrating, Regeneration, The Reliquary Binding, The Reliquary Corruption |
| Fell Bats | war beast | 60 | 4200 | 0 | 0% | 30 | 110 flying | 19 | 44 | 6 | 20 + 6 | - | - | - | Can Fly, Causes Fear, Undead, Vanguard Deployment, Crumbling, Disintegrating |
| Dire Wolves | war beast | 80 | 6080 | 0 | 0% | 35 | 95 | 26 | 14 | 28 | 19 + 3 | - | - | - | Causes Fear, Hide (forest), Strider, Undead, Vanguard Deployment, Crumbling, Disintegrating |
| Crypt Horrors | monstrous infantry | 16 | 9952 | 30 | 0% | 50 | 50 | 39 | 28 | 30 | 18 + 52 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, Regeneration |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vargheists | monstrous infantry | 16 | 6320 | 10 | 0% | 62 | 92 flying | 40 | 25 | 26 | 30 + 70 | - | - | - | Can Fly, Causes Fear, Undead, Crumbling, Disintegrating, Frenzy, The Hunger |
| Varghulf | monster | 1 | 8248 | 40 | 0% | 45 | 80 | 50 | 42 | 50 | 105 + 205 | - | - | - | Causes Fear, Causes Terror, Immune to Flanking, Siege Attacker, Undead, Crumbling, Disintegrating, The Hunger |
| Terrorgheist | monster | 1 | 8289 | 80 | 0% | 45 | 90 flying | 41 | 47 | 40 | 145 + 385 | +25 large | - | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Undead, Crumbling, Death Shriek, Disintegrating, Regeneration |
| Zombie Dragon | monster | 1 | 8236 | 90 | 0% | 60 | 90 flying | 46 | 50 | 40 | 135 + 405 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Undead, Crumbling, Disintegrating, Pestilential Breath, Swarm of Flies |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Tithe (Zombies) | melee infantry | 200 | 15400 | 15 | 0% | 45 | 25 | 8 | 9 | 3 | 16 + 2 | - | 20% physical | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating |
| The Konigstein Stalkers (Skeleton Warriors) | melee infantry | 160 | 9760 | 80 | 35% | 45 | 31 | 24 | 29 | 6 | 20 + 6 | - | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating |
| The Feasters in the Dusk (Crypt Ghouls) | melee infantry | 120 | 9000 | 30 | 0% | 64 | 42 | 41 | 32 | 16 | 32 + 8 | - | - | - | Causes Fear, Hide (forest), Stalk, Undead, Vanguard Deployment, Crumbling, Disintegrating, Frenzy |
| The Sternsmen (Grave Guard) | melee infantry | 120 | 9840 | 90 | 55% | 60 | 27 | 34 | 45 | 8 | 28 + 12 | +8 infantry | - | - | Causes Fear, Expert Charge Defence, Hide (forest), Undead, Crumbling, Disintegrating, Regeneration |
| Verek's Reavers (Black Knights, Lances & Barding) | melee cavalry | 60 | 7080 | 110 | 30% | 60 | 72 | 38 | 36 | 75 | 30 + 12 | - | - | - | Causes Fear, Hide (forest), Strider, Undead, Crumbling, Disintegrating, Regeneration |
| The Chillgheists (Hexwraiths) | melee cavalry | 60 | 7440 | 0 | 0% | 60 | 94 | 43 | 40 | 55 | 0 + 42 magical | - | 55% physical | - | Causes Fear, Causes Terror, Hide (forest), Strider, Undead, Vanguard Deployment, Crumbling, Disintegrating, The Chilling Aura |
| The Claw of Nagash (Mortis Engine) | chariot | 18 | 7236 | 40 | 0% | 70 | 48 | 38 | 18 | 12 | 50 + 70 magical | +15 infantry | 25% spell | - | Causes Fear, Causes Terror, Strider, Undead, Blasphemous Tome, Crumbling, Disintegrating, Regeneration, The Chilling Aura, The Reliquary Binding, The Reliquary Corruption |
| The Direpack (Dire Wolves) | war beast | 80 | 6080 | 0 | 0% | 45 | 95 | 34 | 19 | 28 | 19 + 3 | +14 large | - | - | Causes Fear, Hide (forest), Strider, Undead, Vanguard Deployment, Crumbling, Disintegrating |
| The Devils of Swartzhafen (Vargheists) | monstrous infantry | 16 | 6320 | 10 | 0% | 72 | 92 flying | 50 | 32 | 26 | 30 + 70 | - | - | - | Can Fly, Causes Fear, Causes Terror, Undead, Vanguard Deployment, Crumbling, Disintegrating, Frenzy, The Hunger |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Blood Dragon Vampire Lord | - | lord | 4068 | 90 | 0% | 80 | 38 | 70 | 40 | 35 | 310 + 170 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Frenzy |
| Blood Dragon Vampire Lord | barded nightmare | lord | 4680 | 110 | 0% | 80 | 78 | 70 | 40 | 60 | 310 + 170 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Frenzy |
| Blood Dragon Vampire Lord | hellsteed | lord | 4680 | 90 | 0% | 80 | 105 flying | 70 | 40 | 60 | 310 + 170 | +20 infantry | 15% missile | - | Can Fly, Causes Fear, Encourage, Undead, Crumbling, Disintegrating, Frenzy |
| Blood Dragon Vampire Lord | zombie dragon | lord | 8244 | 90 | 0% | 80 | 90 flying | 52 | 44 | 40 | 135 + 405 | - | 25% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Frenzy, Pestilential Breath, Swarm of Flies |
| Heinrich Kemmler | - | lord | 3808 | 15 | 0% | 75 | 34 | 38 | 45 | 25 | 220 + 120 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Heinrich Kemmler | barded nightmare | lord | 4680 | 35 | 0% | 75 | 78 | 38 | 45 | 40 | 220 + 120 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating |
| Helman Ghorst | - | lord | 4608 | 15 | 0% | 70 | 34 | 30 | 44 | 13 | 220 + 120 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, Regeneration |
| Helman Ghorst | corpse cart | lord | 5908 | 45 | 0% | 70 | 23 | 30 | 44 | 13 | 220 + 120 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, Regeneration, The Reliquary Corruption, Unholy Lodestone, Vigour Mortis |
| Isabella von Carstein | - | lord | 4208 | 90 | 0% | 80 | 40 | 50 | 65 | 25 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, Master of Beguilement |
| Isabella von Carstein | hellsteed | lord | 4860 | 90 | 0% | 80 | 105 flying | 50 | 65 | 50 | 310 + 170 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Master of Beguilement |
| Isabella von Carstein | barded nightmare | lord | 4860 | 110 | 0% | 80 | 78 | 50 | 65 | 50 | 310 + 170 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, Master of Beguilement |
| Lahmian Vampire Lord | - | lord | 4068 | 70 | 0% | 80 | 46 | 65 | 50 | 35 | 300 + 180 | - | 20% physical | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Lahmian Vampire Lord | barded nightmare | lord | 4676 | 110 | 0% | 80 | 78 | 65 | 50 | 50 | 310 + 170 | - | 20% physical | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Lahmian Vampire Lord | hellsteed | lord | 4676 | 90 | 0% | 80 | 105 flying | 65 | 50 | 50 | 310 + 170 | - | 20% physical | - | Can Fly, Causes Fear, Encourage, Undead, Crumbling, Disintegrating |
