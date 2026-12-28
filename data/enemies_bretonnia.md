# Bretonnia as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 55% The Green Knight
- missile: 15% 41 entries, see the tables
- spell: 60% Fay Enchantress on unicorn; 40% Damsel (Beasts) on unicorn, Damsel (Heavens) on unicorn, Damsel (Life) on unicorn; 25% Fay Enchantress
- fire: 20% The Companions of Quenelles (Questing Knights)
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- tier 1: Men-at-Arms, Mounted Yeomen, Mounted Yeomen Archers, Peasant Bowmen, Peasant Mob, Spearmen-at-Arms
- tier 2: Field Trebuchets, Knights Errant, Men-at-Arms (Shields), Peasant Bowmen (Fire Arrows), Peasant Bowmen (Pox Arrows), Spearmen-at-Arms (Shields)
- tier 3: Battle Pilgrims, Grail Reliquae, Knights of the Realm, Men-at-Arms (Polearms), Questing Knights
- tier 4: Foot Squires, Grail Knights, Pegasus Knights
- tier 5: Blessed Field Trebuchets, Grail Guardians, Royal Hippogryph Knights, Royal Pegasus Knights

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Peasant Mob | melee infantry | 160 | 8640 | 15 | 0% | 36 | 33 | 18 | 10 | 8 | 12 + 4 | - | - | - | Hide (forest), Peasant, The Peasant's Duty |
| Men-at-Arms | melee infantry | 120 | 7800 | 30 | 0% | 45 | 30 | 27 | 26 | 10 | 20 + 6 | - | - | - | Hide (forest), Peasant, The Peasant's Duty |
| Spearmen-at-Arms | melee infantry | 120 | 7800 | 30 | 0% | 45 | 30 | 18 | 30 | 4 | 17 + 5 | +15 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Peasant, The Peasant's Duty |
| Men-at-Arms (Shields) | melee infantry | 120 | 7800 | 30 | 55% | 45 | 30 | 27 | 34 | 10 | 20 + 6 | - | - | - | Hide (forest), Peasant, The Peasant's Duty |
| Spearmen-at-Arms (Shields) | melee infantry | 120 | 7800 | 30 | 55% | 45 | 30 | 20 | 38 | 4 | 17 + 5 | +15 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Peasant, The Peasant's Duty |
| Grail Reliquae | melee infantry | 1 | 3474 | 40 | 0% | 75 | 40 | 24 | 28 | 12 | 30 + 15 | - | - | - | Hide (forest), Peasant, Frenzy, Icon of Devotion, The Blessing of the Lady, The Peasant's Duty |
| Men-at-Arms (Polearms) | melee infantry | 120 | 7920 | 30 | 0% | 50 | 30 | 22 | 40 | 6 | 7 + 18 | +18 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Peasant, The Peasant's Duty |
| Battle Pilgrims | melee infantry | 120 | 8280 | 30 | 55% | 75 | 30 | 32 | 33 | 18 | 25 + 6 | - | - | - | Hide (forest), Peasant, Frenzy, The Peasant's Duty |
| Foot Squires | melee infantry | 120 | 8280 | 70 | 0% | 70 | 28 | 28 | 26 | 18 | 9 + 26 | +12 infantry | - | - | Hide (forest), Peasant, The Peasant's Duty |
| Peasant Bowmen | missile infantry | 90 | 4860 | 15 | 0% | 36 | 33 | 10 | 14 | 3 | 19 + 3 | - | - | 160 m, 16 + 3, 17 per 10 s | Hide (forest), Peasant, The Peasant's Duty |
| Peasant Bowmen (Fire Arrows) | missile infantry | 90 | 4860 | 15 | 0% | 36 | 33 | 10 | 14 | 3 | 19 + 3 | - | - | 160 m, 21 + 2, 21 per 10 s, flaming | Hide (forest), Peasant, The Peasant's Duty |
| Peasant Bowmen (Pox Arrows) | missile infantry | 90 | 4860 | 15 | 0% | 36 | 33 | 10 | 14 | 3 | 19 + 3 | - | - | 160 m, 16 + 3, 17 per 10 s | Hide (forest), Peasant, The Peasant's Duty |
| Mounted Yeomen | melee cavalry | 60 | 5520 | 30 | 35% | 50 | 92 | 26 | 26 | 36 | 21 + 7 | - | - | - | Hide (forest), Peasant, Vanguard Deployment, The Peasant's Duty |
| Knights Errant | melee cavalry | 60 | 6180 | 80 | 35% | 60 | 84 | 28 | 28 | 55 | 21 + 9 | - | - | - | Hide (forest), Knight, Impetuous, Lance |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Knights of the Realm | melee cavalry | 60 | 6720 | 100 | 35% | 75 | 84 | 32 | 28 | 65 | 30 + 10 | +12 large | - | - | Hide (forest), Knight, Lance |
| Questing Knights | melee cavalry | 60 | 6960 | 90 | 0% | 75 | 84 | 40 | 39 | 40 | 14 + 38 | - | - | - | Hide (forest), Immune to Psychology, Knight, Lance |
| Grail Knights | melee cavalry | 48 | 7296 | 120 | 35% | 80 | 84 | 38 | 34 | 75 | 18 + 28 magical | +18 large | - | - | Hide (forest), Immune to Psychology, Knight, Perfect Vigour, Lance, The Blessing of the Lady |
| Grail Guardians | melee cavalry | 32 | 8064 | 120 | 35% | 85 | 84 | 42 | 58 | 50 | 24 + 36 magical | - | - | - | Hide (forest), Immune to Psychology, Knight, Perfect Vigour, Lance, The Blessing of the Lady |
| Mounted Yeomen Archers | missile cavalry | 60 | 4980 | 30 | 0% | 45 | 92 | 18 | 16 | 15 | 19 + 3 | - | - | 125 m, 16 + 3, 17 per 10 s | Fire Whilst Moving, Hide (forest), Peasant, Vanguard Deployment, The Peasant's Duty |
| Pegasus Knights | monstrous cavalry | 24 | 6264 | 80 | 35% | 75 | 105 flying | 36 | 32 | 75 | 42 + 14 | +15 large | - | - | Can Fly, Knight, Vanguard Deployment |
| Royal Pegasus Knights | monstrous cavalry | 24 | 6744 | 80 | 35% | 80 | 105 flying | 42 | 36 | 75 | 42 + 19 magical | +15 large | - | - | Can Fly, Immune to Psychology, Knight, Perfect Vigour, Vanguard Deployment, The Blessing of the Lady |
| Royal Hippogryph Knights | monstrous cavalry | 12 | 8112 | 90 | 0% | 80 | 90 flying | 46 | 36 | 50 | 35 + 100 magical | - | - | - | Can Fly, Causes Fear, Causes Terror, Knight, Perfect Vigour, Siege Attacker, The Blessing of the Lady |
| Field Trebuchets | warmachine | 44 | 4512 | 15 | 0% | 40 | 30 | 10 | 6 | 5 | 22 + 8 | - | - | 440 m, 40 + 145, explosion 50 + 70, 152 per 10 s | Cannot Run, Peasant, Siege Attacker, The Peasant's Duty |
| Blessed Field Trebuchets | warmachine | 44 | 4512 | 15 | 0% | 40 | 30 | 10 | 6 | 5 | 22 + 8 | - | - | 440 m, 70 + 270, explosion 60 + 16, 208 per 10 s, magical | Cannot Run, Peasant, Siege Attacker, The Peasant's Duty |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Holy Wardens of La Maisontaal (Battle Pilgrims) | melee infantry | 120 | 8280 | 30 | 0% | 85 | 30 | 41 | 33 | 22 | 36 + 8 magical flaming | +5 infantry | - | - | Hide (forest), Immune to Contact Effects, Peasant, Frenzy, The Peasant's Duty |
| Beastslayers of Bastonne (Foot Squires) | melee infantry | 120 | 8280 | 80 | 0% | 80 | 28 | 31 | 52 | 8 | 8 + 28 | +22 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Peasant, The Peasant's Duty |
| Defenders of the Fleur-de-lis (Knights Errant) | melee cavalry | 60 | 6180 | 80 | 55% | 70 | 84 | 36 | 36 | 55 | 21 + 9 | - | - | - | Hide (forest), Knight, Frenzy, Impetuous, Lance |
| Knights of the Lionhearted (Knights of the Realm) | melee cavalry | 60 | 6720 | 100 | 35% | 85 | 84 | 41 | 36 | 65 | 30 + 10 magical | +12 large | - | - | Causes Fear, Encourage, Hide (forest), Knight, Lance |
| The Companions of Quenelles (Questing Knights) | melee cavalry | 60 | 6960 | 90 | 0% | 85 | 84 | 50 | 49 | 40 | 14 + 38 | +10 large | 20% fire | - | Hide (forest), Immune to Psychology, Knight, Lance |
| Wardens of Montfort (Mounted Yeomen Archers) | missile cavalry | 60 | 4980 | 30 | 0% | 55 | 92 | 24 | 22 | 25 | 19 + 3 | - | - | 125 m, 16 + 3, 21 per 10 s | Fire Whilst Moving, Hide (forest), Peasant, Vanguard Deployment, The Peasant's Duty |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Alberic de Bordeleaux | - | lord | 4168 | 90 | 35% | 75 | 34 | 57 | 40 | 60 | 290 + 150 | +30 large | 15% missile | - | Encourage, Hide (forest), Knight, Siege Attacker, Heroic Killing Blow, Spirit of the Tempest |
| Alberic de Bordeleaux | barded warhorse | lord | 4792 | 110 | 35% | 75 | 84 | 57 | 40 | 85 | 290 + 150 | +30 large | 15% missile | - | Encourage, Hide (forest), Knight, Siege Attacker, Heroic Killing Blow, Spirit of the Tempest |
| Alberic de Bordeleaux | royal pegasus | lord | 5216 | 90 | 35% | 75 | 105 flying | 57 | 40 | 90 | 290 + 150 | +30 large | 15% missile | - | Can Fly, Encourage, Knight, Siege Attacker, Heroic Killing Blow, Spirit of the Tempest |
| Alberic de Bordeleaux | hippogryph | lord | 6604 | 90 | 0% | 75 | 100 flying | 52 | 35 | 75 | 155 + 300 | +30 large | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Knight, Siege Attacker, Heroic Killing Blow, Spirit of the Tempest |
| Fay Enchantress | - | lord | 3688 | 15 | 0% | 70 | 34 | 38 | 34 | 30 | 200 + 100 magical | - | 15% missile, 25% spell | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Favour of the Fay, Mist of the Lady, The Blessing of the Lady |
| Fay Enchantress | unicorn | lord | 4576 | 15 | 0% | 70 | 95 | 46 | 34 | 74 | 200 + 100 magical | - | 15% missile, 60% spell | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Favour of the Fay, Mist of the Lady, The Blessing of the Lady |
| King Louen Leoncoeur | - | lord | 4288 | 90 | 35% | 80 | 34 | 60 | 50 | 45 | 300 + 150 magical | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Knight, Siege Attacker, The Blessing of the Lady, The Lion's Shield |
| King Louen Leoncoeur | beaquis | lord | 6640 | 90 | 0% | 80 | 100 flying | 60 | 50 | 75 | 170 + 310 magical | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Knight, Siege Attacker, The Blessing of the Lady, The Lion's Shield |
| King Louen Leoncoeur | barded warhorse | lord | 4900 | 110 | 35% | 80 | 84 | 60 | 50 | 75 | 300 + 150 magical | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Knight, Siege Attacker, The Blessing of the Lady, The Lion's Shield |
| King Louen Leoncoeur | royal pegasus | lord | 5216 | 90 | 35% | 80 | 105 flying | 60 | 50 | 85 | 300 + 150 magical | - | 15% missile | - | Can Fly, Encourage, Immune to Psychology, Knight, Siege Attacker, The Blessing of the Lady, The Lion's Shield |
| King Louen Leoncoeur | hippogryph | lord | 6404 | 90 | 0% | 80 | 100 flying | 52 | 35 | 75 | 150 + 290 magical | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Knight, Siege Attacker, The Blessing of the Lady, The Lion's Shield |
| Lord | - | lord | 4068 | 90 | 35% | 75 | 34 | 54 | 48 | 40 | 290 + 140 | - | 15% missile | - | Encourage, Hide (forest), Knight |
| Lord | hippogryph | lord | 6304 | 90 | 0% | 75 | 100 flying | 52 | 35 | 75 | 150 + 290 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Knight, Siege Attacker |
| Lord | royal pegasus | lord | 4980 | 90 | 35% | 75 | 105 flying | 54 | 48 | 85 | 290 + 140 | - | 15% missile | - | Can Fly, Encourage, Knight |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lord | barded warhorse | lord | 4680 | 110 | 35% | 75 | 84 | 54 | 48 | 75 | 290 + 140 | - | 15% missile | - | Encourage, Hide (forest), Knight |
| Prophetess (Beasts, Heavens, Life) | - | lord | 3688 | 15 | 0% | 65 | 34 | 34 | 30 | 30 | 200 + 85 | - | 15% missile | - | Encourage, Hide (forest) |
| Prophetess (Beasts, Heavens, Life) | barded warhorse | lord | 4168 | 40 | 0% | 65 | 84 | 34 | 30 | 50 | 200 + 85 | - | 15% missile | - | Encourage, Hide (forest) |
| Prophetess (Beasts, Heavens, Life) | royal pegasus | lord | 4464 | 15 | 0% | 65 | 105 flying | 34 | 30 | 60 | 200 + 85 | - | 15% missile | - | Can Fly, Encourage |
| Repanse de Lyonesse | - | lord | 4168 | 90 | 0% | 75 | 34 | 45 | 57 | 40 | 150 + 290 | +20 infantry | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Knight, Siege Attacker |
| Repanse de Lyonesse | barded warhorse | lord | 4816 | 110 | 0% | 75 | 84 | 45 | 57 | 65 | 150 + 290 | +20 infantry | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Knight, Siege Attacker |
| Damsel (Beasts, Heavens, Life) | - | hero | 3420 | 15 | 0% | 55 | 40 | 34 | 22 | 15 | 200 + 85 | - | 15% missile | - | Encourage, Hide (forest) |
| Damsel (Beasts, Heavens, Life) | barded warhorse | hero | 3848 | 40 | 0% | 55 | 84 | 34 | 22 | 35 | 200 + 85 | - | 15% missile | - | Encourage, Hide (forest) |
| Damsel (Beasts, Heavens, Life) | unicorn | hero | 4404 | 15 | 0% | 55 | 95 | 40 | 26 | 50 | 200 + 85 | - | 15% missile, 40% spell | - | Encourage, Hide (forest) |
| Henri le Massif | - | hero | 3788 | 85 | 35% | 80 | 36 | 45 | 45 | 40 | 135 + 255 | +20 large | 15% missile | - | Encourage, Hide (forest), Knight, Guardian |
| Henri le Massif | hippogryph | hero | 6164 | 90 | 0% | 80 | 100 flying | 45 | 35 | 75 | 140 + 270 | +20 large | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Knight, Siege Attacker, Guardian |
| Henri le Massif | barded warhorse | hero | 4476 | 105 | 35% | 80 | 84 | 45 | 45 | 70 | 135 + 255 | +20 large | 15% missile | - | Encourage, Hide (forest), Knight, Guardian |
| Paladin | - | hero | 3688 | 85 | 35% | 65 | 34 | 45 | 40 | 40 | 255 + 135 | +20 large | 15% missile | - | Encourage, Hide (forest), Knight, Guardian |
| Paladin | royal pegasus | hero | 4464 | 85 | 35% | 65 | 105 flying | 45 | 40 | 85 | 255 + 135 | +20 large | 15% missile | - | Can Fly, Encourage, Knight, Guardian |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Paladin | barded warhorse | hero | 4176 | 105 | 35% | 65 | 84 | 45 | 40 | 70 | 255 + 135 | +20 large | 15% missile | - | Encourage, Hide (forest), Knight, Guardian |
| The Green Knight | - | hero | 5274 | 0 | 35% | 100 | 84 | 60 | 50 | 85 | 0 + 430 magical | - | 55% physical | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Knight, Perfect Vigour, Strider, Unbreakable, Vanguard Deployment, Dolorous Blade, Sacred Guardian, The Blessing of the Lady |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_cathay.md`: Felix, Gotrek
