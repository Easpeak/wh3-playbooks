# Tomb Kings as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 55% Cairn Wraiths, Hexwraiths, Spirit Host, Usirian's Legion of the Netherworld (Nehekharan Warriors); 10% Crypt Ghouls, Dire Wolves
- missile: 25% Eyes of the Desert (Sepulchral Stalkers); 15% 48 entries, see the tables
- spell: 20% Tomb Scorpion; 15% Hexwraiths
- fire: 20% Icon of Usirian (Khemric Titan), The Sphinx of Usekph (Necrosphinx); -15% Arkhan the Black, Arkhan the Black on skeletal steed, Arkhan the Black on skeleton chariot, High Queen Khalida, High Queen Khalida on necroserpent, High Queen Khalida on skeleton chariot, Necrotect, Necrotect on skeleton chariot, Settra the Imperishable, Settra the Imperishable on chariot of the gods, Settra the Imperishable on skeletal steed, Settra the Imperishable on warsphinx, Tomb Herald, Tomb Herald on skeletal steed, Tomb Herald on skeleton chariot, Tomb King, Tomb King on skeletal steed, Tomb King on skeleton chariot, Tomb King on warsphinx, Tomb Prince, Tomb Prince on skeletal steed, Tomb Prince on skeleton chariot
- ward: 8% Hexwraiths
- Regeneration: Crypt Horrors, The Khepra Guard (Tomb Guard)
  The ability also makes its owner 20% weaker to fire, on top of the values above.

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Skeleton Spearmen, Skeleton Warriors
- tier 1: Carrion, Dire Wolves (only Followers of Nagash), Fell Bats (only Followers of Nagash), Nehekharan Warriors, Skeleton Archers, Skeleton Chariots, Skeleton Horse Archers, Skeleton Horsemen, Spirit Host (only Followers of Nagash)
- tier 2: Cairn Wraiths (only Followers of Nagash), Crypt Ghouls (only Followers of Nagash), Nehekharan Horsemen, Skeleton Archer Chariots, Tomb Guard, Tomb Scorpion, Ushabti
- tier 3: Crypt Horrors (only Followers of Nagash), Hexwraiths (only Followers of Nagash), Necropolis Knights, Screaming Skull Catapults, Sepulchral Stalkers, Tomb Guard (Halberds), Ushabti (Great Bows)
- tier 4: Bone Giant, Hierotitan, Khemrian Warsphinx, Morghast Archai (only Followers of Nagash), Morghast Harbingers (only Followers of Nagash), Necropolis Knights (Halberds), Necrosphinx
- tier 5: Khemric Titan
- no ordinary building: landmark, ship, mechanic, script or battle only: Casket of Souls

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cairn Wraiths | melee infantry | 60 | 6720 | 0 | 0% | 50 | 48 | 42 | 34 | 40 | 0 + 44 magical | - | 55% physical | - | Causes Fear, Causes Terror, Hide (forest), Strider, Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Crypt Ghouls | melee infantry | 120 | 9000 | 30 | 0% | 54 | 40 | 40 | 38 | 16 | 40 + 10 | - | 10% physical | - | Causes Fear, Hide (forest), Stalk, Undead, Vanguard Deployment, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Nehekharan Warriors | melee infantry | 120 | 9120 | 45 | 0% | 45 | 28 | 32 | 22 | 15 | 26 + 7 | +7 infantry | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Skeleton Spearmen | melee infantry | 160 | 9760 | 20 | 55% | 35 | 28 | 14 | 30 | 3 | 18 + 6 | +14 large | - | - | Causes Fear, Charge Defence vs. Large, Charge Reflection, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Skeleton Warriors | melee infantry | 160 | 9760 | 20 | 55% | 35 | 28 | 18 | 22 | 5 | 20 + 6 | - | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Spirit Host | melee infantry | 200 | 9200 | 0 | 0% | 45 | 48 | 20 | 10 | 12 | 0 + 18 magical flaming | - | 55% physical | - | Causes Fear, Causes Terror, Hide (forest), Strider, Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Tomb Guard | melee infantry | 120 | 9840 | 55 | 55% | 65 | 28 | 32 | 41 | 8 | 33 + 9 | - | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Tomb Guard (Halberds) | melee infantry | 120 | 9840 | 55 | 55% | 65 | 28 | 25 | 47 | 5 | 9 + 20 | +19 large | - | - | Causes Fear, Charge Defence vs. Large, Charge Reflection, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Skeleton Archers | missile infantry | 120 | 6840 | 20 | 0% | 35 | 31 | 10 | 14 | 3 | 17 + 3 | - | - | 140 m, 10 + 1, 14 per 10 s | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Hexwraiths | melee cavalry | 60 | 7440 | 0 | 0% | 50 | 94 | 36 | 34 | 61 | 0 + 53 magical flaming | - | 55% physical, 15% spell, 8% ward | - | Causes Fear, Causes Terror, Hide (forest), Strider, Undead, Vanguard Deployment, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Nehekharan Horsemen | melee cavalry | 60 | 6840 | 50 | 30% | 50 | 78 | 28 | 34 | 26 | 28 + 10 | - | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Skeleton Horsemen | melee cavalry | 60 | 5340 | 30 | 30% | 45 | 76 | 24 | 26 | 34 | 21 + 7 | - | - | - | Causes Fear, Hide (forest), Undead, Vanguard Deployment, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Skeleton Horse Archers | missile cavalry | 60 | 5160 | 30 | 0% | 45 | 76 | 20 | 22 | 25 | 17 + 3 | - | - | 140 m, 14 + 3, 15 per 10 s | Causes Fear, Fire Whilst Moving, Hide (forest), Undead, Vanguard Deployment, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Casket of Souls | chariot | 1 | 3968 | 80 | 0% | 60 | 26 | 20 | 14 | 8 | 20 + 6 | - | 15% missile | 440 m, 40 + 90, explosion 28 + 64, 863 per 10 s, magical | Causes Fear, Siege Attacker, Undead, Covenant of Power, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Skeleton Archer Chariots | chariot | 24 | 7032 | 80 | 0% | 55 | 74 | 22 | 24 | 58 | 24 + 10 | +12 infantry | - | 140 m, 29 + 16, 75 per 10 s | Causes Fear, Fire Whilst Moving, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Skeleton Chariots | chariot | 24 | 7032 | 80 | 0% | 55 | 74 | 22 | 24 | 58 | 24 + 10 | +12 infantry | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Carrion | war beast | 24 | 5040 | 20 | 0% | 35 | 100 flying | 26 | 46 | 12 | 35 + 12 | - | - | - | Can Fly, Causes Fear, Undead, Vanguard Deployment, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Dire Wolves | war beast | 80 | 6080 | 0 | 0% | 40 | 116 | 31 | 14 | 40 | 22 + 4 | - | 10% physical | - | Causes Fear, Hide (forest), Strider, Undead, Vanguard Deployment, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Fell Bats | war beast | 60 | 4200 | 20 | 0% | 30 | 123 flying | 19 | 49 | 30 | 20 + 7 | - | 15% missile | - | Can Fly, Causes Fear, Undead, Vanguard Deployment, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Crypt Horrors | monstrous infantry | 20 | 12440 | 30 | 0% | 50 | 50 | 39 | 28 | 30 | 18 + 52 | - | - | - | Causes Fear, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III, Regeneration |
| Morghast Archai | monstrous infantry | 12 | 9096 | 100 | 0% | 60 | 80 flying | 40 | 45 | 40 | 36 + 84 | +30 large | - | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Frenzy, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Morghast Harbingers | monstrous infantry | 12 | 9096 | 80 | 0% | 60 | 80 flying | 45 | 35 | 45 | 36 + 84 | +30 infantry | - | - | Can Fly, Causes Fear, Causes Terror, Encourage, Immune to Flanking, Siege Attacker, Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Necropolis Knights | monstrous cavalry | 24 | 7464 | 110 | 30% | 60 | 66 | 40 | 43 | 52 | 25 + 42 | - | - | - | Causes Fear, Construct, Hide (forest), Crumbling, Disintegrating |
| Necropolis Knights (Halberds) | monstrous cavalry | 24 | 7464 | 110 | 0% | 60 | 66 | 32 | 37 | 40 | 19 + 36 | +32 large | - | - | Causes Fear, Construct, Hide (forest), Crumbling, Disintegrating |
| Sepulchral Stalkers | monstrous infantry | 16 | 7040 | 80 | 0% | 50 | 50 | 22 | 30 | 10 | 23 + 52 magical | +18 large | - | 80 m, 26 + 104, 130 per 10 s, magical | Causes Fear, Charge Defence vs. Large, Charge Reflection, Construct, Hide (forest), Stalk, Vanguard Deployment, Crumbling, Disintegrating |
| Ushabti | monstrous infantry | 16 | 8128 | 90 | 0% | 50 | 54 | 23 | 35 | 18 | 22 + 57 | +12 infantry | - | - | Causes Fear, Construct, Hide (forest), Crumbling, Disintegrating |
| Ushabti (Great Bows) | monstrous infantry | 12 | 6096 | 90 | 0% | 40 | 54 | 23 | 35 | 18 | 18 + 47 | - | - | 255 m, 18 + 104, 111 per 10 s | Causes Fear, Construct, Hide (forest), Crumbling, Disintegrating |
| Bone Giant | monster | 1 | 12620 | 80 | 0% | 55 | 32 | 30 | 28 | 20 | 100 + 300 | - | - | 350 m, 90 + 360, explosion 102 + 66, 562 per 10 s, +200 vs large, magical | Causes Fear, Causes Terror, Construct, Siege Attacker, Crumbling, Disintegrating |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hierotitan | monster | 1 | 12620 | 100 | 0% | 60 | 32 | 56 | 45 | 20 | 140 + 430 magical flaming | - | - | - | Causes Fear, Causes Terror, Construct, Siege Attacker, Crumbling, Disintegrating, Shem's Burning Gaze, Spirit Conduit, Spirit Leech |
| Khemrian Warsphinx | monster | 4 | 9652 | 95 | 0% | 60 | 68 | 38 | 38 | 64 | 140 + 340 | +15 infantry | - | 115 m, 60 + 27, 145 per 10 s | Causes Fear, Causes Terror, Construct, Siege Attacker, Crumbling, Disintegrating |
| Khemric Titan | monster | 1 | 15000 | 120 | 0% | 60 | 68 | 58 | 40 | 35 | 200 + 400 | - | - | - | Causes Fear, Causes Terror, Construct, Siege Attacker, Crumbling, Curse of the Fallen, Disintegrating, Flesh-eating Scarabs, The Gaze of Dust, Wrath of the Sands |
| Necrosphinx | monster | 1 | 8960 | 100 | 0% | 60 | 68 | 48 | 40 | 52 | 180 + 460 | +35 large | - | - | Causes Fear, Causes Terror, Construct, Siege Attacker, Crumbling, Disintegrating |
| Tomb Scorpion | monster | 1 | 6020 | 90 | 0% | 55 | 50 | 35 | 33 | 45 | 120 + 300 | +15 infantry | 20% spell | - | Causes Fear, Causes Terror, Construct, Hide (forest), Siege Attacker, Vanguard Deployment, Crumbling, Disintegrating |
| Screaming Skull Catapults | warmachine | 44 | 4356 | 20 | 0% | 40 | 28 | 10 | 6 | 5 | 17 + 3 | - | - | 380 m, 30 + 120, explosion 30 + 65, 153 per 10 s, magical | Cannot Run, Causes Fear, Siege Attacker, Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| King Nekhesh's Scorpion Legion (Skeleton Spearmen) | melee infantry | 160 | 9760 | 45 | 55% | 45 | 28 | 19 | 42 | 3 | 19 + 5 | +14 large | - | - | Causes Fear, Charge Reflection, Expert Charge Defence, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| The Khepra Guard (Tomb Guard) | melee infantry | 120 | 9840 | 70 | 0% | 75 | 28 | 41 | 51 | 15 | 33 + 9 magical | +9 infantry | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III, Regeneration |
| Usirian's Legion of the Netherworld (Nehekharan Warriors) | melee infantry | 120 | 8760 | 0 | 0% | 55 | 35 | 48 | 32 | 15 | 0 + 42 magical | +9 infantry | 55% physical | - | Causes Fear, Causes Terror, Hide (forest), Strider, Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Blessed Legion of Phakth (Skeleton Archers) | missile infantry | 120 | 6840 | 30 | 0% | 45 | 31 | 14 | 19 | 3 | 17 + 3 | - | - | 160 m, 10 + 1, 17 per 10 s | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Storm Riders of Khsar (Nehekharan Horsemen) | melee cavalry | 60 | 9780 | 80 | 30% | 65 | 85 | 43 | 52 | 50 | 28 + 10 | - | - | - | Causes Fear, Hide (forest), Undead, Crumbling, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| The Flock of Djaf (Carrion) | war beast | 10 | 5400 | 45 | 0% | 50 | 120 flying | 38 | 46 | 22 | 17 + 52 magical flaming | - | - | - | Can Fly, Causes Fear, Undead, Vanguard Deployment, Crumbling, Death from Above, Disintegrating, Realm of Souls I, Realm of Souls II, Realm of Souls III |
| Chosen of the Gods (Ushabti, Great Bows) | monstrous infantry | 12 | 6096 | 90 | 0% | 50 | 54 | 30 | 44 | 18 | 18 + 47 | - | - | 255 m, 4 + 16, explosion 52 + 26, 109 per 10 s | Causes Fear, Construct, Hide (forest), Crumbling, Disintegrating |
| Eyes of the Desert (Sepulchral Stalkers) | monstrous infantry | 16 | 7040 | 80 | 0% | 60 | 50 | 29 | 38 | 10 | 23 + 52 magical | +18 large | 25% missile | 80 m, 26 + 104, 159 per 10 s, magical | Causes Fear, Charge Defence vs. Large, Charge Reflection, Construct, Hide (forest), Stalk, Vanguard Deployment, Crumbling, Disintegrating |
| Venom Knights of Asaph (Necropolis Knights) | monstrous cavalry | 24 | 10560 | 110 | 30% | 75 | 76 | 55 | 56 | 74 | 25 + 42 | - | - | - | Causes Fear, Construct, Hide (forest), Crumbling, Disintegrating |
| Icon of Usirian (Khemric Titan) | monster | 1 | 15000 | 120 | 0% | 70 | 68 | 70 | 50 | 35 | 200 + 400 flaming | - | 20% fire | - | Causes Fear, Causes Terror, Construct, Siege Attacker, Crumbling, Curse of the Fallen, Disintegrating, Soul-slaying Hunger, The Gaze of Dust, Wrath of the Sands |
| The Sphinx of Usekph (Necrosphinx) | monster | 1 | 9780 | 100 | 0% | 70 | 68 | 59 | 50 | 52 | 180 + 460 magical flaming | +35 large | 20% fire | - | Causes Fear, Causes Terror, Construct, Siege Attacker, Crumbling, Disintegrating |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arkhan the Black | - | lord | 4840 | 90 | 0% | 75 | 31 | 40 | 50 | 12 | 290 + 160 | - | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, My Will Be Done, The Liber Mortis |
| Arkhan the Black | skeletal steed | lord | 5248 | 90 | 0% | 75 | 76 | 40 | 50 | 32 | 290 + 160 | - | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, My Will Be Done, The Liber Mortis |
| Arkhan the Black | skeleton chariot | lord | 5684 | 110 | 0% | 75 | 84 | 30 | 36 | 75 | 260 + 140 | +28 infantry | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Strider, Undead, Crumbling, Disintegrating, My Will Be Done, The Liber Mortis |
| Grand Hierophant Khatep | - | lord | 3888 | 40 | 0% | 75 | 31 | 28 | 38 | 10 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, My Will Be Done, Sandstorm |
| Grand Hierophant Khatep | skeletal steed | lord | 4384 | 40 | 0% | 75 | 76 | 28 | 38 | 30 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, My Will Be Done, Sandstorm |
| Grand Hierophant Khatep | skeleton chariot | lord | 5048 | 80 | 0% | 75 | 74 | 28 | 24 | 75 | 260 + 140 | +28 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, My Will Be Done, Sandstorm |
| Grand Hierophant Khatep | casket of souls | lord | 4816 | 80 | 0% | 75 | 26 | 28 | 20 | 8 | 230 + 120 | - | 15% missile | 440 m, 40 + 90, explosion 28 + 64, 863 per 10 s, magical | Causes Fear, Encourage, Siege Attacker, Undead, Covenant of Power, Crumbling, Disintegrating, My Will Be Done, Sandstorm |
| High Queen Khalida | - | lord | 5323 | 55 | 0% | 80 | 46 | 65 | 60 | 70 | 270 + 180 | - | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Immune to Contact Effects, Siege Attacker, Undead, Crumbling, Disintegrating, My Will Be Done, Venom Wave |
| High Queen Khalida | necroserpent | lord | 5943 | 110 | 0% | 80 | 66 | 65 | 60 | 70 | 135 + 315 | - | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Immune to Contact Effects, Siege Attacker, Undead, Crumbling, Disintegrating, My Will Be Done, Venom Wave |
| High Queen Khalida | skeleton chariot | lord | 6195 | 80 | 0% | 80 | 74 | 35 | 26 | 90 | 260 + 140 | +28 infantry | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Immune to Contact Effects, Siege Attacker, Undead, Crumbling, Disintegrating, My Will Be Done, Venom Wave |
| Liche High Priest (Death, Light, Nehekhara, Shadows, Undeath) | - | lord | 3888 | 40 | 0% | 75 | 31 | 32 | 38 | 10 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, My Will Be Done |
| Liche High Priest (Death, Light, Nehekhara, Shadows, Undeath) | skeletal steed | lord | 4384 | 40 | 0% | 75 | 76 | 32 | 38 | 30 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, My Will Be Done |
| Settra the Imperishable | - | lord | 5196 | 80 | 0% | 85 | 31 | 60 | 55 | 20 | 140 + 330 | +20 large | 15% missile, -15% fire | - | Causes Fear, Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, Wrath of Ptra |
| Settra the Imperishable | skeletal steed | lord | 5604 | 80 | 0% | 85 | 76 | 60 | 55 | 40 | 140 + 330 | +20 large | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, Undead, Crumbling, Disintegrating, Wrath of Ptra |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Settra the Imperishable | chariot of the gods | lord | 7452 | 110 | 0% | 85 | 84 | 45 | 30 | 100 | 150 + 350 magical flaming | +30 infantry | 15% missile, -15% fire | - | Causes Fear, Causes Terror, Encourage, Glorious Charge, Siege Attacker, Undead, Crumbling, Disintegrating, Wrath of Ptra |
| Settra the Imperishable | warsphinx | lord | 10016 | 95 | 0% | 85 | 68 | 40 | 38 | 64 | 145 + 345 | +15 infantry | 15% missile, -15% fire | - | Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, Wrath of Ptra |
| Tomb King | - | lord | 4840 | 80 | 55% | 80 | 31 | 50 | 60 | 20 | 290 + 160 | - | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, My Will Be Done |
| Tomb King | skeletal steed | lord | 5248 | 80 | 35% | 80 | 76 | 50 | 60 | 40 | 290 + 160 | - | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, My Will Be Done |
| Tomb King | skeleton chariot | lord | 5836 | 80 | 35% | 80 | 74 | 34 | 26 | 80 | 260 + 140 | +28 infantry | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, My Will Be Done |
| Tomb King | warsphinx | lord | 9816 | 95 | 0% | 80 | 68 | 38 | 38 | 64 | 145 + 345 | +15 infantry | 15% missile, -15% fire | - | Causes Fear, Causes Terror, Encourage, Siege Attacker, Undead, Crumbling, Disintegrating, My Will Be Done |
| Liche Priest (Death, Light, Nehekhara, Shadows, Undeath) | - | hero | 3520 | 30 | 0% | 60 | 31 | 25 | 30 | 10 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Curse of Khsar, Disintegrating |
| Liche Priest (Death, Light, Nehekhara, Shadows, Undeath) | skeletal steed | hero | 3948 | 30 | 0% | 60 | 76 | 25 | 30 | 30 | 210 + 90 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Curse of Khsar, Disintegrating |
| Necrotect | - | hero | 3788 | 55 | 0% | 65 | 31 | 45 | 30 | 20 | 240 + 120 | +20 infantry | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Necrotect | skeleton chariot | hero | 4848 | 80 | 0% | 65 | 74 | 28 | 24 | 75 | 260 + 140 | +28 infantry | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating |
| Tomb Herald | - | hero | 3968 | 55 | 0% | 65 | 31 | 45 | 40 | 15 | 240 + 160 | - | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Guardian |
| Tomb Herald | skeletal steed | hero | 4448 | 55 | 0% | 65 | 76 | 45 | 40 | 45 | 240 + 160 | - | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Guardian |
| Tomb Herald | skeleton chariot | hero | 4936 | 80 | 0% | 65 | 74 | 30 | 24 | 80 | 260 + 140 | +28 infantry | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Disintegrating, Guardian |
| Tomb Prince | - | hero | 4268 | 70 | 55% | 70 | 31 | 38 | 48 | 15 | 110 + 260 | +25 large | 15% missile, -15% fire | - | Causes Fear, Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Undead, Crumbling, Curse of Djaf, Disintegrating, Hold the Line! |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tomb Prince | skeletal steed | hero | 4676 | 70 | 35% | 70 | 76 | 38 | 48 | 35 | 110 + 260 | +25 large | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Curse of Djaf, Disintegrating, Hold the Line! |
| Tomb Prince | skeleton chariot | hero | 5248 | 80 | 0% | 70 | 74 | 30 | 24 | 80 | 260 + 140 | +28 infantry | 15% missile, -15% fire | - | Causes Fear, Encourage, Hide (forest), Undead, Crumbling, Curse of Djaf, Disintegrating, Hold the Line! |
