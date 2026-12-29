# Kislev as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 25% Elemental Bear, The Frozen Heart of Winter (Elemental Bear); 20% Incarnate Elemental of Beasts, Snow Leopard, The Mordheim Balewolves (The Things in the Woods), The Things in the Woods; 10% Hag Witch (Beasts), Hag Witch (Death), Hag Witch (Hag), Hag Witch (Shadows)
- missile: 25% Frost Wyrm, Ice Witch (Ice) on frost wyrm, Ice Witch (Tempest) on frost wyrm, Tzarina Katarin on frost wyrm; 15% Ataman, Boris Ursus, Boris Ursus on urskin, Boris Ursus on warhorse, Boyar, Boyar on war bear, Boyar on warhorse, Druzhina, Druzhina on warhorse, Frost Maiden (Ice), Frost Maiden (Ice) on war bear, Frost Maiden (Ice) on warhorse, Frost Maiden (Tempest), Frost Maiden (Tempest) on war bear, Frost Maiden (Tempest) on warhorse, Hag Witch (Beasts), Hag Witch (Death), Hag Witch (Hag), Hag Witch (Shadows), Ice Witch (Ice), Ice Witch (Ice) on war bear, Ice Witch (Ice) on warhorse, Ice Witch (Tempest), Ice Witch (Tempest) on war bear, Ice Witch (Tempest) on warhorse, Kostaltyn, Kostaltyn on war bear, Kostaltyn on warhorse, Mother Ostankya, Patriarch, Patriarch on war bear, Patriarch on warhorse, The Golden Knight Naryska Leysa, The Golden Knight Naryska Leysa on warhorse, Tzarina Katarin, Tzarina Katarin on sled, Tzarina Katarin on war bear, Tzarina Katarin on warhorse
- spell: 35% Ice Guard (Glaives), Ice Guard (Swords); 20% Incarnate Elemental of Beasts
- fire: 40% Dazh's Hearth-Blades (Tzar Guard, Great Weapons)
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Kislevite Warriors, Kossars, Kossovite Dervishes
- tier 1: Kossars (Spears), Spider Hatchlings (only Daughters of the Forest)
- tier 2: Akshina Ambushers, Armoured Kossars, Armoured Kossars (Great Weapons), Horse Archers, Snow Leopard
- tier 3: Feral Bears (only Daughters of the Forest), Feral Ice Bears (only Daughters of the Forest), Frost Wyrm, Light War Sleds, Streltsi, The Things in the Woods, Tzar Guard, Tzar Guard (Great Weapons), Winged Lancers
- tier 4: Gryphon Legion, Heavy War Sleds, Ice Guard (Glaives), Ice Guard (Swords), Little Grom, War Bear Riders
- tier 5: Elemental Bear, Incarnate Elemental of Beasts

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kislevite Warriors | melee infantry | 120 | 8400 | 30 | 0% | 60 | 33 | 23 | 36 | 8 | 8 + 17 | +15 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Woodsman, By Our Blood |
| Tzar Guard | melee infantry | 80 | 8800 | 90 | 55% | 75 | 30 | 36 | 50 | 18 | 30 + 12 | - | - | - | Hide (forest), By Our Blood |
| Tzar Guard (Great Weapons) | melee infantry | 80 | 8800 | 90 | 0% | 75 | 30 | 40 | 36 | 22 | 15 + 27 | +14 infantry | - | - | Hide (forest), By Our Blood |
| Kossars | missile infantry | 90 | 6390 | 15 | 0% | 60 | 33 | 28 | 26 | 12 | 21 + 7 | - | - | 140 m, 16 + 3, 17 per 10 s | Hide (forest), Woodsman, By Our Blood |
| Kossars (Spears) | missile infantry | 90 | 6390 | 15 | 0% | 60 | 33 | 20 | 30 | 4 | 20 + 5 | +15 large | - | 140 m, 16 + 3, 17 per 10 s | Charge Defence vs. Large, Charge Reflection, Hide (forest), Woodsman, By Our Blood |
| Armoured Kossars | missile infantry | 100 | 8200 | 80 | 55% | 65 | 30 | 32 | 40 | 12 | 23 + 9 | - | - | 90 m, 15 + 5, 18 per 10 s | Hide (forest), By Our Blood |
| Armoured Kossars (Great Weapons) | missile infantry | 100 | 8200 | 80 | 0% | 65 | 30 | 34 | 34 | 22 | 10 + 26 | - | - | 90 m, 15 + 5, 18 per 10 s | Hide (forest), By Our Blood |
| Akshina Ambushers | missile infantry | 90 | 6930 | 30 | 0% | 70 | 36 | 26 | 26 | 10 | 25 + 10 | - | - | 150 m, 18 + 10, 23 per 10 s | Hide (forest), Stalk, Vanguard Deployment, Woodsman, By Our Blood |
| Streltsi | missile infantry | 90 | 7470 | 70 | 0% | 70 | 30 | 32 | 26 | 16 | 9 + 25 | - | - | 145 m, 5 + 17, 17 per 10 s | Hide (forest), By Our Blood |
| Ice Guard (Swords) | missile infantry | 80 | 7040 | 50 | 0% | 75 | 36 | 42 | 36 | 16 | 22 + 10 magical | +9 infantry | 35% spell | 160 m, 18 + 6, 24 per 10 s, magical | Hide (forest), Immune to Psychology, By Our Blood |
| Ice Guard (Glaives) | missile infantry | 80 | 7040 | 50 | 0% | 75 | 36 | 32 | 40 | 10 | 8 + 20 magical | +17 large | 35% spell | 160 m, 18 + 6, 24 per 10 s, magical | Charge Defence vs. Large, Charge Reflection, Hide (forest), Immune to Psychology, By Our Blood |
| Kossovite Dervishes | melee cavalry | 60 | 5640 | 25 | 0% | 60 | 92 | 28 | 24 | 40 | 21 + 7 | - | - | - | Hide (forest), Vanguard Deployment, By Our Blood |
| Winged Lancers | melee cavalry | 60 | 6480 | 80 | 30% | 70 | 84 | 26 | 26 | 70 | 21 + 9 | - | - | - | Causes Fear, Glorious Charge, Hide (forest), By Our Blood |
| Gryphon Legion | melee cavalry | 60 | 6960 | 110 | 30% | 75 | 75 | 34 | 32 | 72 | 28 + 12 | - | - | - | Causes Fear, Glorious Charge, Hide (forest), By Our Blood |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Horse Archers | missile cavalry | 60 | 5460 | 25 | 0% | 60 | 92 | 26 | 24 | 30 | 21 + 7 | - | - | 140 m, 16 + 3, 17 per 10 s; with Falcon Fletched: 140 m, 16 + 3, 17 per 10 s, +8 vs infantry | Fire Whilst Moving, Hide (forest), Vanguard Deployment, By Our Blood |
| Light War Sleds | chariot | 20 | 6088 | 50 | 0% | 70 | 75 | 34 | 26 | 38 | 33 + 55 | +20 infantry | - | 130 m, 10 + 34, 34 per 10 s | Causes Fear, Fire Whilst Moving, By Our Blood |
| Heavy War Sleds | chariot | 20 | 6688 | 110 | 0% | 70 | 66 | 38 | 26 | 46 | 33 + 55 | +20 infantry | - | 130 m, 10 + 34, 34 per 10 s | Causes Fear, Fire Whilst Moving, By Our Blood |
| Little Grom | chariot | 2 | 5228 | 105 | 0% | 70 | 35 | 40 | 28 | 25 | 33 + 77 | +20 infantry | - | 420 m, 160 + 600, 543 per 10 s, +25 vs large; with Explosive: 420 m, 160 + 600, 543 per 10 s, +25 vs large; with Explosive: 420 m, 80 + 300, explosion 45 + 65, 350 per 10 s, flaming | Causes Fear, Siege Attacker, By Our Blood |
| Spider Hatchlings | war beast | 60 | 4380 | 45 | 0% | 50 | 76 | 22 | 20 | 19 | 18 + 5 | - | - | - | Expendable, Hide (forest), Strider |
| Feral Bears | war beast | 16 | 7328 | 15 | 0% | 60 | 75 | 50 | 40 | 26 | 38 + 35 | +30 large | - | - | Causes Fear, Hide (forest), Vanguard Deployment, Woodsman |
| Feral Ice Bears | war beast | 12 | 6696 | 15 | 0% | 60 | 75 | 57 | 40 | 32 | 42 + 35 | +35 large | - | - | Causes Fear, Hide (forest), Vanguard Deployment, Woodsman, The Chilling Aura |
| The Things in the Woods | monstrous cavalry | 24 | 6168 | 35 | 0% | 60 | 70 | 38 | 32 | 46 | 15 + 47 | +16 infantry | 20% physical | - | Causes Fear, Hide (forest), Vanguard Deployment, Woodsman |
| War Bear Riders | monstrous cavalry | 16 | 8256 | 100 | 0% | 70 | 75 | 46 | 34 | 44 | 33 + 77 | +23 large | - | - | Causes Fear, Hide (forest), By Our Blood |
| Snow Leopard | monster | 1 | 3180 | 20 | 0% | 60 | 100 | 50 | 38 | 55 | 85 + 205 | +20 large | 20% physical | - | Causes Fear, Hide (forest) |
| Frost Wyrm | monster | 1 | 7980 | 90 | 0% | 65 | 75 | 48 | 35 | 50 | 135 + 310 | +25 large | 25% missile | - | Causes Fear, Causes Terror, Siege Attacker |
| Elemental Bear | monster | 1 | 10988 | 90 | 0% | 90 | 48 | 50 | 34 | 25 | 150 + 450 magical | - | 25% physical | - | Causes Fear, Causes Terror, Elemental, Siege Attacker, Wallbreaker, Elemental Breath, Elemental Instability, Fade Away!, The Chilling Aura |
| Incarnate Elemental of Beasts | monster | 1 | 9008 | 50 | 0% | 80 | 60 | 62 | 30 | 64 | 250 + 400 magical | +10 infantry | 20% physical, 20% spell | - | Causes Fear, Causes Terror, Elemental, Hide (forest), Siege Attacker, Strider, Elemental Instability, Fade Away!, Howl of the Great Beast, Incarnate Flock of Doom |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Watchmen in the Night (Armoured Kossars) | melee infantry | 100 | 8200 | 80 | 0% | 75 | 30 | 41 | 40 | 26 | 36 + 12 | +5 infantry | - | - | Hide (forest), By Our Blood, Frenzy, Rabble-Rouse |
| Dazh's Hearth-Blades (Tzar Guard, Great Weapons) | melee infantry | 80 | 8800 | 90 | 0% | 85 | 30 | 50 | 45 | 22 | 15 + 27 flaming | +14 infantry | 40% fire | - | Hide (forest), By Our Blood, Dazh's Song of Winter Sunlight |
| Boydinov's Brawlers (Streltsi) | missile infantry | 90 | 7470 | 70 | 0% | 80 | 30 | 45 | 38 | 16 | 9 + 25 | - | - | 90 m, 5 + 13, 49 per 10 s | Hide (forest), By Our Blood |
| The Wolfhearts (Akshina Ambushers) | missile infantry | 90 | 6930 | 30 | 0% | 80 | 36 | 34 | 34 | 10 | 25 + 10 | - | - | 150 m, 20 + 12, 30 per 10 s | Hide (forest), Stalk, Vanguard Deployment, Woodsman, By Our Blood, Pack Trap |
| The Mordheim Balewolves (The Things in the Woods) | monstrous cavalry | 24 | 6552 | 35 | 0% | 70 | 70 | 48 | 41 | 56 | 15 + 47 | +16 infantry | 20% physical | - | Causes Fear, Hide (forest), Vanguard Deployment, Woodsman |
| Oath-Brothers of Tor (War Bear Riders) | monstrous cavalry | 16 | 8256 | 100 | 0% | 80 | 75 | 57 | 43 | 44 | 33 + 77 magical | +23 large | - | - | Causes Fear, Hide (forest), By Our Blood, Call of Tor |
| The Frozen Heart of Winter (Elemental Bear) | monster | 1 | 10988 | 90 | 0% | 100 | 48 | 61 | 43 | 25 | 150 + 450 magical | - | 25% physical | - | Causes Fear, Causes Terror, Elemental, Siege Attacker, Wallbreaker, Elemental Breath, Elemental Instability, Fade Away!, Heart of Winter, The Chilling Aura |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ataman | - | lord | 4068 | 95 | 55% | 70 | 34 | 40 | 60 | 30 | 250 + 130 | - | 15% missile | 90 m, 33 + 117, 167 per 10 s | Encourage, Hide (forest), By Our Blood |
| Boris Ursus | - | lord | 4672 | 85 | 0% | 80 | 34 | 50 | 55 | 40 | 130 + 300 magical | +25 large | 15% missile | - | Encourage, Hide (forest), Siege Attacker, By Our Blood, Fury of Ursun |
| Boris Ursus | warhorse | lord | 5080 | 115 | 0% | 80 | 78 | 50 | 55 | 65 | 130 + 300 magical | +25 large | 15% missile | - | Causes Fear, Encourage, Glorious Charge, Hide (forest), Siege Attacker, By Our Blood, Fury of Ursun |
| Boris Ursus | urskin | lord | 6380 | 115 | 0% | 80 | 82 | 50 | 55 | 65 | 150 + 340 magical | +25 large | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, By Our Blood, Fury of Ursun |
| Boyar | - | lord | 4068 | 85 | 0% | 70 | 34 | 55 | 45 | 45 | 290 + 140 | +15 infantry | 15% missile | - | Encourage, Hide (forest), By Our Blood |
| Boyar | warhorse | lord | 4680 | 115 | 0% | 70 | 78 | 55 | 45 | 65 | 290 + 140 | +15 infantry | 15% missile | - | Encourage, Hide (forest), By Our Blood |
| Boyar | war bear | lord | 5316 | 115 | 0% | 70 | 75 | 55 | 45 | 65 | 130 + 300 | +20 infantry | 15% missile | - | Causes Fear, Encourage, Hide (forest), By Our Blood |
| Druzhina | - | lord | 4268 | 65 | 0% | 70 | 34 | 50 | 40 | 30 | 110 + 335 | - | 15% missile | 180 m, 240 + 160, 500 per 10 s, +100 vs large | Encourage, Hide (forest), Woodsman, By Our Blood |
| Druzhina | warhorse | lord | 4676 | 95 | 0% | 70 | 78 | 50 | 40 | 45 | 110 + 335 | - | 15% missile | 180 m, 240 + 160, 500 per 10 s, +100 vs large | Encourage, Fire Whilst Moving, Hide (forest), Woodsman, By Our Blood |
| Ice Witch (Ice, Tempest) | - | lord | 3688 | 15 | 0% | 70 | 38 | 40 | 35 | 20 | 220 + 100 magical | - | 15% missile | - | Encourage, Hide (forest), By Our Blood |
| Ice Witch (Ice, Tempest) | frost wyrm | lord | 8138 | 90 | 0% | 70 | 75 | 48 | 35 | 50 | 135 + 310 | +25 large | 25% missile | - | Causes Fear, Causes Terror, Encourage, Siege Attacker, By Our Blood |
| Ice Witch (Ice, Tempest) | warhorse | lord | 4096 | 45 | 0% | 70 | 78 | 40 | 35 | 40 | 220 + 100 magical | - | 15% missile | - | Encourage, Hide (forest), By Our Blood |
| Ice Witch (Ice, Tempest) | war bear | lord | 4696 | 75 | 0% | 70 | 75 | 50 | 35 | 50 | 95 + 225 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), By Our Blood |
| Kostaltyn | - | lord | 5072 | 20 | 0% | 80 | 34 | 60 | 40 | 30 | 115 + 265 magical flaming | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, By Our Blood, Frenzy, The Courage of Sacrifice, Ursun's Roar, Ursun's Ward |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kostaltyn | warhorse | lord | 5716 | 50 | 0% | 80 | 78 | 60 | 40 | 50 | 115 + 265 magical flaming | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, By Our Blood, Frenzy, The Courage of Sacrifice, Ursun's Roar, Ursun's Ward |
| Kostaltyn | war bear | lord | 6116 | 75 | 0% | 80 | 75 | 60 | 40 | 60 | 140 + 320 magical flaming | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, By Our Blood, Frenzy, The Courage of Sacrifice, Ursun's Roar, Ursun's Ward |
| Mother Ostankya | - | lord | 5436 | 40 | 0% | 85 | 70 | 44 | 32 | 56 | 110 + 120 magical | +30 infantry | 15% missile | 120 m, 40 + 90, explosion 28 + 64, 555 per 10 s, magical | Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), Siege Attacker, By Our Blood, Fury of the Land, Gulyas |
| Tzarina Katarin | - | lord | 3888 | 15 | 0% | 80 | 46 | 50 | 45 | 20 | 260 + 140 magical | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, By Our Blood |
| Tzarina Katarin | frost wyrm | lord | 8362 | 90 | 0% | 80 | 75 | 48 | 35 | 50 | 135 + 310 | +25 large | 25% missile | - | Causes Fear, Causes Terror, Encourage, Siege Attacker, By Our Blood |
| Tzarina Katarin | sled | lord | 7356 | 110 | 0% | 80 | 84 | 50 | 25 | 80 | 130 + 320 magical | +30 infantry | 15% missile | 160 m, 25 + 75, explosion 0 + 30, 130 per 10 s, magical | Causes Fear, Encourage, Hide (forest), Siege Attacker, Strider, By Our Blood |
| Tzarina Katarin | warhorse | lord | 4296 | 45 | 0% | 80 | 78 | 50 | 45 | 40 | 260 + 140 magical | - | 15% missile | - | Encourage, Hide (forest), Siege Attacker, By Our Blood |
| Tzarina Katarin | war bear | lord | 5096 | 75 | 0% | 80 | 75 | 50 | 45 | 50 | 120 + 280 magical | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), Siege Attacker, By Our Blood |
| Frost Maiden (Ice, Tempest) | - | hero | 3420 | 15 | 0% | 60 | 46 | 35 | 30 | 15 | 200 + 85 magical | - | 15% missile | - | Encourage, Hide (forest), By Our Blood |
| Frost Maiden (Ice, Tempest) | warhorse | hero | 3828 | 45 | 0% | 60 | 78 | 35 | 30 | 35 | 200 + 85 magical | - | 15% missile | - | Encourage, Hide (forest), By Our Blood |
| Frost Maiden (Ice, Tempest) | war bear | hero | 4428 | 75 | 0% | 60 | 75 | 45 | 30 | 50 | 85 + 200 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), By Our Blood |
| Hag Witch (Beasts) | - | hero | 4640 | 30 | 0% | 75 | 70 | 36 | 28 | 62 | 140 + 160 magical | - | 10% physical, 15% missile | 100 m, 40 + 90, 325 per 10 s, magical | Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), By Our Blood, Koldunja's Spirit |
| Hag Witch (Death) | - | hero | 4640 | 30 | 0% | 75 | 70 | 36 | 28 | 62 | 140 + 160 magical | - | 10% physical, 15% missile | 100 m, 40 + 90, 325 per 10 s, magical | Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), By Our Blood, Znarkharja's Ward |
| Hag Witch (Hag) | - | hero | 4640 | 30 | 0% | 75 | 70 | 36 | 28 | 62 | 140 + 160 magical | - | 10% physical, 15% missile | 100 m, 40 + 90, 325 per 10 s, magical | Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), By Our Blood, Fury of the Land |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hag Witch (Shadows) | - | hero | 4640 | 30 | 0% | 75 | 70 | 36 | 28 | 62 | 140 + 160 magical | - | 10% physical, 15% missile | 100 m, 40 + 90, 325 per 10 s, magical | Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), By Our Blood, Vorozheja's Foresight |
| Patriarch | - | hero | 3420 | 20 | 0% | 70 | 34 | 35 | 30 | 20 | 240 + 120 | - | 15% missile | - | Encourage, Hide (forest), By Our Blood, The Courage of Sacrifice, Ursun's Roar |
| Patriarch | warhorse | hero | 3828 | 50 | 0% | 70 | 78 | 35 | 30 | 40 | 240 + 120 | - | 15% missile | - | Encourage, Hide (forest), By Our Blood, The Courage of Sacrifice, Ursun's Roar |
| Patriarch | war bear | hero | 4428 | 75 | 0% | 70 | 75 | 45 | 30 | 50 | 110 + 250 | - | 15% missile | - | Causes Fear, Encourage, Hide (forest), By Our Blood, The Courage of Sacrifice, Ursun's Roar |
| The Golden Knight Naryska Leysa | - | hero | 4668 | 100 | 55% | 80 | 30 | 55 | 55 | 40 | 290 + 150 magical | - | 15% missile | - | Encourage, Hide (forest), Immune to Psychology, Siege Attacker, By Our Blood |
| The Golden Knight Naryska Leysa | warhorse | hero | 5062 | 130 | 55% | 80 | 78 | 55 | 55 | 65 | 290 + 150 magical | - | 15% missile | - | Causes Fear, Encourage, Glorious Charge, Hide (forest), Immune to Psychology, Siege Attacker, By Our Blood |

## Units shared with other races

Their numbers are in the file of the other race.

- `units_dwarfs.md`: Ulrika Magdova
- `enemies_cathay.md`: Felix, Gotrek
- `enemies_wood_elves.md`: Cave Bats, Giant Spiders
