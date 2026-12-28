# Grand Cathay as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 20% Bhashiva, the White Tiger, Empress Crowmen (Onyx Crowmen), Onyx Crowmen, Tiger Warrior Stalkers
- missile: 25% The Green Guardian (Terracotta Sentinel); 15% 41 entries, see the tables
- spell: 50% Jet Lion; 35% Gotrek, The Dune Dragons (Celestial Dragon Guard); 25% Miao Ying, the Storm Dragon, Yuan Bo, the Jade Dragon, Zhao Ming, the Iron Dragon
- fire: 40% Astromancer on great moon bird, Great Moon Bird
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Peasant Archers, Peasant Long Spearmen, Terracotta Sentinel
- tier 1: Jade Warriors, Peasant Horsemen
- tier 2: Iron Hail Gunners, Jade Warrior Crossbows, Nan-Gau Grenadiers, Onyx Crowmen, Tiger Warriors
- tier 3: Celestial Lion, Crane Gunners, Grand Cannons, Jade Lancers, Jade Lion, Jade Warrior Crossbows (Shields), Jade Warriors (Halberds), Jet Lion, Sky Lantern, Tiger Warrior Stalkers, Zhangu War Drum
- tier 4: Celestial Dragon Guard, Fire Rain Rocket Battery, Great Longma Riders, Great Moon Bird, Iron Claw Tiger Warriors, Wu Xing War Compass
- tier 5: Celestial Dragon Crossbows, Sky-junk

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Peasant Long Spearmen | melee infantry | 160 | 8960 | 15 | 0% | 55 | 30 | 20 | 24 | 3 | 19 + 6 | +17 large | - | - | Charge Reflection, Expendable, Expert Charge Defence, Formation Attack, Hide (forest), Yang, Battle Harmony: Yang |
| Jade Warriors | melee infantry | 120 | 8280 | 70 | 35% | 64 | 28 | 24 | 34 | 12 | 21 + 7 | - | - | - | Formation Attack, Hide (forest), Yang, Battle Harmony: Yang, Defensive Stance |
| Jade Warriors (Halberds) | melee infantry | 120 | 8280 | 70 | 0% | 64 | 28 | 22 | 38 | 8 | 8 + 20 | +16 large | - | - | Charge Defence vs. Large, Charge Reflection, Formation Attack, Hide (forest), Yang, Battle Harmony: Yang, Defensive Stance |
| Tiger Warriors | melee infantry | 80 | 8000 | 30 | 0% | 70 | 44 | 42 | 34 | 35 | 40 + 14 | +5 infantry | - | - | Hide (forest), Tiger Warrior, Woodsman, Ferocious Ambush |
| Celestial Dragon Guard | melee infantry | 100 | 8800 | 95 | 35% | 72 | 28 | 34 | 43 | 10 | 11 + 25 | +20 large | - | - | Charge Reflection, Expert Charge Defence, Formation Attack, Hide (forest), Yang, Battle Harmony: Yang |
| Iron Claw Tiger Warriors | melee infantry | 80 | 8800 | 60 | 0% | 75 | 44 | 40 | 46 | 35 | 12 + 38 | +20 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Tiger Warrior, Woodsman, Ferocious Ambush |
| Peasant Archers | missile infantry | 120 | 6480 | 15 | 0% | 45 | 33 | 10 | 13 | 3 | 21 + 3 | - | - | 140 m, 14 + 1, 14 per 10 s | Expendable, Hide (forest), Yin, Battle Harmony: Yin |
| Iron Hail Gunners | missile infantry | 90 | 6210 | 30 | 0% | 50 | 33 | 16 | 16 | 4 | 21 + 3 | - | - | 90 m, 3 + 11, 32 per 10 s | Hide (forest), Yin, Battle Harmony: Yin |
| Nan-Gau Grenadiers | missile infantry | 90 | 6210 | 40 | 0% | 50 | 33 | 24 | 24 | 12 | 21 + 7 | - | - | 55 m, 1 + 0, explosion 12 + 3, 16 per 10 s, flaming, cannot aim at flying units | Hide (forest), Yin, Battle Harmony: Yin, Heaven's Flash |
| Jade Warrior Crossbows | missile infantry | 90 | 6210 | 70 | 0% | 54 | 30 | 16 | 16 | 6 | 21 + 3 | - | - | 160 m, 18 + 6, 18 per 10 s | Hide (forest), Yin, Battle Harmony: Yin, Defensive Stance |
| Jade Warrior Crossbows (Shields) | missile infantry | 90 | 6210 | 70 | 35% | 54 | 30 | 16 | 24 | 6 | 21 + 3 | - | - | 160 m, 18 + 6, 18 per 10 s | Hide (forest), Yin, Battle Harmony: Yin, Defensive Stance |
| Crane Gunners | missile infantry | 32 | 4320 | 30 | 65% | 50 | 30 | 12 | 18 | 2 | 21 + 3 | - | - | 275 m, 6 + 35, 34 per 10 s | Hide (forest), Yin, Battle Harmony: Yin |
| Celestial Dragon Crossbows | missile infantry | 80 | 7040 | 95 | 35% | 62 | 28 | 26 | 32 | 8 | 24 + 9 | - | - | 160 m, 5 + 12, 26 per 10 s | Hide (forest), Yin, Battle Harmony: Yin |
| Tiger Warrior Stalkers | missile infantry | 60 | 6000 | 15 | 0% | 70 | 52 | 42 | 40 | 35 | 15 + 25 | - | 20% physical | 70 m, 12 + 14, 32 per 10 s | Fire Whilst Moving, Stalk, Tiger Warrior, Vanguard Deployment, Woodsman, Ferocious Ambush |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Peasant Horsemen | melee cavalry | 60 | 5520 | 15 | 0% | 55 | 90 | 26 | 26 | 36 | 21 + 7 | - | - | - | Expendable, Hide (forest), Vanguard Deployment, Yang, Battle Harmony: Yang |
| Jade Lancers | melee cavalry | 60 | 6480 | 100 | 30% | 64 | 78 | 26 | 28 | 55 | 21 + 9 | - | - | - | Hide (forest), Yang, Battle Harmony: Yang |
| Wu Xing War Compass | chariot | 1 | 6240 | 80 | 0% | 75 | 30 | 30 | 20 | 20 | 110 + 50 | - | 15% missile | - | Mastery of Elemental Winds, Yang, Battle Harmony: Yang, Celestial Comet, Celestial Lightning, Nexus of Elemental Winds |
| Zhangu War Drum | chariot | 2 | 6232 | 80 | 0% | 75 | 30 | 30 | 20 | 20 | 110 + 50 | - | 15% missile | - | Encourage, Unbreakable, Yang, Yin, Bastion of the Great Cities, Battle Harmony: Yang, Battle Harmony: Yin, Disdain of the Dragon Emperor, Icon of the Great Cities |
| Jade Lion | war beast | 1 | 5808 | 90 | 0% | 65 | 75 | 55 | 40 | 40 | 145 + 275 magical | - | 15% missile | - | Causes Fear, Construct, Hide (forest), Mastery of Elemental Winds, Strider, Yang, Battle Harmony: Yang, Crumbling, Disintegrating, Jade Conduit, Jade Lion's Breath |
| Jet Lion | war beast | 1 | 5808 | 90 | 0% | 65 | 75 | 40 | 60 | 40 | 145 + 275 | - | 15% missile, 50% spell | - | Causes Fear, Construct, Hide (forest), Strider, Yin, Battle Harmony: Yin, Crumbling, Disintegrating, Guardian Shield, Missile Mirror |
| Onyx Crowmen | monstrous infantry | 60 | 5220 | 15 | 0% | 50 | 90 flying | 30 | 32 | 20 | 30 + 15 magical | - | 20% physical | - | Can Fly, Causes Fear, Elemental, Vanguard Deployment, Yin, Battle Harmony: Yin, Elemental Instability, Eyes of the Empress, Fade Away! |
| Great Longma Riders | monstrous cavalry | 24 | 6264 | 110 | 30% | 72 | 105 flying | 36 | 34 | 75 | 45 + 20 | - | - | - | Can Fly, Causes Fear, Yang, Battle Harmony: Yang |
| Celestial Lion | monster | 1 | 6176 | 80 | 0% | 65 | 85 flying | 42 | 36 | 65 | 180 + 270 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Yang, Battle Harmony: Yang, Fearsome Roar, Wounded Pride |
| Great Moon Bird | monster | 1 | 7298 | 40 | 0% | 70 | 120 flying | 44 | 50 | 46 | 360 + 200 magical flaming | - | 15% missile, 40% fire | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Yin, Battle Harmony: Yin, Moon Flare |
| Terracotta Sentinel | monster | 1 | 12620 | 100 | 0% | 85 | 48 | 65 | 30 | 40 | 160 + 470 magical | - | 15% missile | - | Causes Fear, Causes Terror, Construct, Encourage, Siege Attacker, Yang, Battle Harmony: Yang, Crumbling, Disintegrating |
| Grand Cannons | warmachine | 44 | 4756 | 20 | 0% | 50 | 30 | 10 | 6 | 5 | 21 + 3 | - | - | 450 m, 88 + 352, 200 per 10 s, flaming; with Shrapnel: 450 m, 88 + 352, 200 per 10 s, flaming; with Shrapnel: 450 m, 175 + 500, explosion 9 + 33, 326 per 10 s | Siege Attacker, Yin, Battle Harmony: Yin |
| Sky Lantern | warmachine | 5 | 6048 | 30 | 0% | 70 | 60 flying | 8 | 8 | 1 | 20 + 6 | - | - | 275 m, 22 + 108, 108 per 10 s | Always Flying, Fire Whilst Moving, Yin, Battle Harmony: Yin, Eye of the Dragon |
| Fire Rain Rocket Battery | warmachine | 44 | 4556 | 20 | 0% | 50 | 30 | 10 | 6 | 5 | 21 + 3 | - | - | 400 m, 63 + 27, explosion 49 + 21, 560 per 10 s, flaming | Siege Attacker, Yin, Battle Harmony: Yin |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sky-junk | warmachine | 5 | 10048 | 80 | 0% | 80 | 30 flying | 8 | 8 | 1 | 20 + 6 | - | - | 360 m, 63 + 27, explosion 49 + 21, 560 per 10 s, flaming; 4 x junk crane gun bullet: 275 m, 22 + 108, 108 per 10 s | Always Flying, Siege Attacker, Yin, Battle Harmony: Yin, Eye of the Dragon, Sky-Junk Bomb |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The Dune Dragons (Celestial Dragon Guard) | melee infantry | 100 | 8800 | 95 | 35% | 82 | 28 | 43 | 53 | 10 | 11 + 25 magical | +20 large | 35% spell | - | Charge Reflection, Encourage, Expert Charge Defence, Formation Attack, Hide (forest), Immune to Psychology, Yang, Battle Harmony: Yang |
| Bandits of the Silver Road (Peasant Archers) | missile infantry | 120 | 6480 | 15 | 35% | 55 | 33 | 27 | 31 | 12 | 21 + 3 | - | - | 140 m, 14 + 1, 17 per 10 s, flaming | Expendable, Hide (forest), Vanguard Deployment, Woodsman, Yin, Battle Harmony: Yin |
| The Grace of Quai Yin (Celestial Dragon Crossbows) | missile infantry | 80 | 7040 | 95 | 0% | 72 | 30 | 34 | 41 | 8 | 24 + 9 | - | - | 180 m, 5 + 14, 36 per 10 s, magical, flaming | Hide (forest), Yin, Battle Harmony: Yin, Mark of Yin |
| The Jade War Drum (Zhangu War Drum) | chariot | 2 | 6232 | 95 | 0% | 75 | 30 | 38 | 27 | 20 | 110 + 50 | - | 15% missile | - | Encourage, Mastery of Elemental Winds, Unbreakable, Yang, Yin, Bastion of the Great Cities, Battle Harmony: Yang, Battle Harmony: Yin, Disdain of the Dragon Emperor, Fury of the Falling Blade, Icon of the Great Cities |
| Empress Crowmen (Onyx Crowmen) | monstrous infantry | 60 | 5220 | 15 | 0% | 60 | 90 flying | 38 | 41 | 40 | 30 + 15 magical | - | 20% physical | - | Can Fly, Causes Fear, Elemental, Vanguard Deployment, Yin, Battle Harmony: Yin, Elemental Instability, Eyes of the Empress, Fade Away!, Nan-Gau Grenades |
| Righteous Lances of Wei-Jin (Great Longma Riders) | monstrous cavalry | 24 | 6264 | 110 | 30% | 82 | 105 flying | 45 | 43 | 75 | 20 + 45 | - | - | - | Can Fly, Causes Fear, Immune to Psychology, Yang, Battle Harmony: Yang, Guardian |
| The Green Guardian (Terracotta Sentinel) | monster | 1 | 12620 | 100 | 0% | 95 | 48 | 78 | 38 | 40 | 160 + 470 magical | - | 25% missile | - | Causes Fear, Causes Terror, Construct, Encourage, Siege Attacker, Yang, Battle Harmony: Yang, Crumbling, Disintegrating, Redirecting Aura |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bhashiva, the White Tiger | - | lord | 5248 | 60 | 0% | 80 | 52 | 65 | 50 | 50 | 180 + 320 magical flaming | +20 infantry | 20% physical | - | Devastating Flanker, Encourage, Siege Attacker, Stalk, Strider, Tiger Warrior, Vanguard Deployment, Woodsman, Ferocious Ambush, Hidden Huntress, Master of the Hunt |
| Celestial General | - | lord | 4868 | 100 | 0% | 80 | 38 | 60 | 40 | 30 | 130 + 290 magical | - | 15% missile | - | Encourage, Hide (forest), Lord of Grand Cathay |
| Celestial General | warhorse | lord | 5488 | 110 | 0% | 80 | 78 | 60 | 45 | 50 | 130 + 290 magical | - | 15% missile | - | Encourage, Hide (forest), Lord of Grand Cathay |
| Celestial General | celestial lion | lord | 6584 | 80 | 0% | 80 | 85 flying | 50 | 36 | 65 | 190 + 280 magical | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker, Fearsome Roar, Lord of Grand Cathay, Wounded Pride |
| Celestial General | jade longma | lord | 6088 | 110 | 0% | 80 | 105 flying | 60 | 45 | 70 | 140 + 310 magical | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Lord of Grand Cathay |
| Dragon-blooded Shugengan Lord (Yang, Yin) | - | lord | 4368 | 30 | 0% | 70 | 38 | 55 | 40 | 30 | 280 + 120 magical | - | 15% missile | - | Encourage, Hide (forest), Mastery of Elemental Winds |
| Dragon-blooded Shugengan Lord (Yang, Yin) | warhorse | lord | 4980 | 70 | 0% | 70 | 78 | 55 | 40 | 50 | 280 + 120 magical | - | 15% missile | - | Encourage, Hide (forest), Mastery of Elemental Winds |
| Dragon-blooded Shugengan Lord (Yang, Yin) | jade longma | lord | 5580 | 70 | 0% | 70 | 105 flying | 55 | 40 | 70 | 310 + 130 magical | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Mastery of Elemental Winds |
| Lord Magistrate | - | lord | 4568 | 40 | 0% | 70 | 34 | 45 | 45 | 25 | 250 + 125 | - | 15% missile | - | Encourage, Hide (forest) |
| Lord Magistrate | warhorse | lord | 5180 | 80 | 0% | 70 | 78 | 45 | 45 | 45 | 250 + 125 | - | 15% missile | - | Encourage, Hide (forest) |
| Lord Magistrate | sky lantern | lord | 7048 | 30 | 0% | 70 | 60 flying | 20 | 20 | 1 | 20 + 6 | - | 15% missile | 275 m, 22 + 108, 108 per 10 s; with Whistling Rounds: 275 m, 22 + 108, 217 per 10 s | Always Flying, Encourage, Fire Whilst Moving, Eye of the Dragon |
| Miao Ying, the Storm Dragon | - | lord | 8424 | 70 | 0% | 90 | 46 | 65 | 55 | 50 | 290 + 140 magical | - | 15% missile, 25% spell | - | Encourage, Hide (forest), Mastery of Elemental Winds, Siege Attacker, Disdain of the Dragons, Transformation of the Dragon, Wrath of the Storm |
| Tiger Warrior Sawai | - | lord | 5076 | 40 | 0% | 75 | 44 | 50 | 55 | 45 | 170 + 280 | +30 large | 15% missile | - | Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Tiger Warrior, Woodsman, Ferocious Ambush, Guiding Strike |
| Yuan Bo, the Jade Dragon | - | lord | 8424 | 120 | 0% | 90 | 46 | 65 | 45 | 40 | 150 + 310 magical | +14 infantry | 15% missile, 25% spell | - | Encourage, Hide (forest), Mastery of Elemental Winds, Siege Attacker, The Emperor's Executioner, Transformation of the Dragon |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Zhao Ming, the Iron Dragon | - | lord | 8424 | 70 | 0% | 90 | 46 | 55 | 60 | 35 | 290 + 140 magical | - | 15% missile, 25% spell | - | Encourage, Hide (forest), Mastery of Elemental Winds, Siege Attacker, Transformation of the Dragon |
| Alchemist | - | hero | 3420 | 15 | 0% | 60 | 34 | 35 | 30 | 15 | 210 + 90 magical | - | 15% missile | - | Encourage, Hide (forest), Mastery of Elemental Winds |
| Alchemist | warhorse | hero | 3848 | 50 | 0% | 60 | 78 | 35 | 30 | 35 | 210 + 90 magical | - | 15% missile | - | Encourage, Hide (forest), Mastery of Elemental Winds |
| Alchemist | sky lantern | hero | 6548 | 30 | 0% | 60 | 60 flying | 20 | 20 | 1 | 20 + 6 | - | 15% missile | 275 m, 22 + 108, 108 per 10 s | Always Flying, Encourage, Fire Whilst Moving, Mastery of Elemental Winds, Eye of the Dragon |
| Astromancer | - | hero | 3420 | 15 | 0% | 60 | 34 | 40 | 25 | 10 | 210 + 90 magical | - | 15% missile | - | Encourage, Hide (forest), Mastery of Elemental Winds |
| Astromancer | great moon bird | hero | 7306 | 40 | 0% | 60 | 120 flying | 44 | 50 | 46 | 360 + 200 magical flaming | - | 15% missile, 40% fire | - | Can Fly, Causes Fear, Causes Terror, Encourage, Mastery of Elemental Winds, Siege Attacker, Moon Flare |
| Astromancer | warhorse | hero | 3848 | 50 | 0% | 60 | 78 | 40 | 25 | 30 | 210 + 90 magical | - | 15% missile | - | Encourage, Hide (forest), Mastery of Elemental Winds |
| Astromancer | wu xing war compass | hero | 6656 | 80 | 0% | 60 | 30 | 30 | 20 | 20 | 210 + 90 magical | - | 15% missile | - | Encourage, Mastery of Elemental Winds, Celestial Comet, Celestial Lightning, Nexus of Elemental Winds |
| Clawspeaker (Beasts, Life, Shadows) | - | hero | 4548 | 20 | 0% | 65 | 44 | 42 | 40 | 40 | 225 + 100 magical | - | 15% missile | - | Encourage, Hide (forest), Tiger Warrior, Woodsman, Ferocious Ambush |
| Felix | - | hero | 4168 | 70 | 0% | 70 | 34 | 50 | 55 | 35 | 115 + 265 | +20 infantry | 15% missile | - | Encourage, Hide (forest) |
| Gate Master | - | hero | 4128 | 95 | 55% | 70 | 34 | 46 | 50 | 25 | 250 + 125 | - | 15% missile | 160 m, 55 + 125, 300 per 10 s | Encourage, Expert Charge Defence, Hide (forest) |
| Gate Master | warhorse | hero | 4536 | 115 | 55% | 70 | 78 | 46 | 50 | 55 | 250 + 125 | - | 15% missile | 160 m, 55 + 125, 300 per 10 s | Encourage, Fire Whilst Moving, Hide (forest) |
| Gotrek | - | hero | 5902 | 0 | 0% | 100 | 42 | 70 | 50 | 65 | 120 + 350 magical | +35 large | 15% missile, 35% spell | - | Charge Defence vs. Large, Encourage, Hide (forest), Slayer, Unbreakable, Heroic Fortitude |
| Saytang the Watcher | - | hero | 12620 | 100 | 0% | 90 | 48 | 42 | 28 | 20 | 125 + 425 magical | - | 15% missile | 350 m, 100 + 425, explosion 30 + 10, 514 per 10 s, +200 vs large, magical | Causes Fear, Causes Terror, Construct, Encourage, Siege Attacker, Crumbling, Disintegrating, Master of the Stone Legions |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Taoyan the Merciless | - | hero | 4588 | 90 | 0% | 80 | 34 | 50 | 60 | 30 | 160 + 260 magical | +25 large | 15% missile | - | Causes Fear, Charge Reflection, Encourage, Expert Charge Defence, Hide (forest), Immune to Psychology, Will of the Dragons |
