# Wood Elves as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 55% Lost Sylvan Knights (Great Stag Knights); 40% Sisters of the Thorn; 20% Ancient Treeman, Ariel, Bladesingers, Branchwraith, Ceithin-Har, Coeddil, Dryads, Drycha, Durthu, Firebark Elders (Tree Kin), Forest Dragon, Glade Captain on great stag, Glade Lord on great stag, Glade Lord on zombie dragon, Great Stag Knights, Loec's Tricksters (Wardancers, Asrai Spears), Malevolent Ancient Treeman (Beasts), Malevolent Ancient Treeman (Life), Malevolent Ancient Treeman (Shadows), Malevolent Branchwraith (Beasts), Malevolent Branchwraith (Life), Malevolent Branchwraith (Shadows), Malevolent Dryads, Malevolent Tree Kin, Malevolent Treeman, Orion, Sisters of Twilight on forest dragon, Tree Kin, Treeman, Wardancers, Wardancers (Asrai Spears), Wild Hunters of Kurnous (Wild Riders, Shields), Wild Riders, Wild Riders (Shields), Wraiths of the Frozen Heart (Dryads)
- missile: 25% Ceithin-Har, Enigmas of Ghyran (Zoats), Forest Dragon, Glade Lord on zombie dragon, Sisters of Twilight on forest dragon, Zoats; 15% 61 entries, see the tables
- spell: 40% Spellsinger (Beasts) on unicorn, Spellsinger (Life) on unicorn, Spellsinger (Shadows) on unicorn, Spellweaver (Beasts) on unicorn, Spellweaver (Dark) on unicorn, Spellweaver (High) on unicorn, Spellweaver (Life) on unicorn, Spellweaver (Shadows) on unicorn
- fire: 40% Firebark Elders (Tree Kin); -25% Ancient Treeman, Branchwraith, Coeddil, Dryads, Drycha, Durthu, Malevolent Ancient Treeman (Beasts), Malevolent Ancient Treeman (Life), Malevolent Ancient Treeman (Shadows), Malevolent Branchwraith (Beasts), Malevolent Branchwraith (Life), Malevolent Branchwraith (Shadows), Malevolent Dryads, Malevolent Tree Kin, Malevolent Treeman, Tree Kin, Treeman, Wraiths of the Frozen Heart (Dryads)
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- tier 1: Dryads, Eternal Guard, Eternal Guard (Shields), Glade Guard, Glade Guard (Hagbane Tips), Glade Guard (Starfire Shafts), Malevolent Dryads
- tier 2: Deepwood Scouts, Deepwood Scouts (Swiftshiver Shards), Glade Riders, Glade Riders (Hagbane Tips), Glade Riders (Spears), Great Eagle, Malevolent Tree Kin (only Argwylon, Wargrove of Woe), Wardancers, Wardancers (Asrai Spears)
- tier 3: Bladesingers, Hawk Riders, Tree Kin, Wild Riders, Wild Riders (Shields), Wildwood Rangers
- tier 4: Malevolent Treeman (only Argwylon, Wargrove of Woe), Sisters of the Thorn, Waywatchers, Zoats
- tier 5: Forest Dragon, Great Stag Knights, Treeman
- no ordinary building: landmark, ship, mechanic, script or battle only: Cave Bats, Ceithin-Har, Feral Manticore, Giant Spiders, Giant Wolves, Great Hawks, Gwindalor

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Eternal Guard | melee infantry | 100 | 7200 | 40 | 0% | 80 | 33 | 26 | 36 | 10 | 4 + 20 | +15 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Woodsman |
| Dryads | melee infantry | 100 | 7000 | 60 | 0% | 65 | 43 | 35 | 25 | 18 | 35 + 5 magical | - | 20% physical, -25% fire | - | Causes Fear, Hide (forest), Immune to Psychology, Vanguard Deployment, Woodsman |
| Eternal Guard (Shields) | melee infantry | 100 | 7200 | 40 | 55% | 80 | 33 | 26 | 44 | 6 | 4 + 20 | +15 large | - | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Woodsman |
| Malevolent Dryads | melee infantry | 100 | 7000 | 60 | 0% | 65 | 43 | 35 | 25 | 18 | 35 + 5 magical | - | 20% physical, -25% fire | - | Causes Fear, Hide (forest), Immune to Psychology, Vanguard Deployment, Woodsman, Frenzy |
| Wardancers | melee infantry | 100 | 6800 | 15 | 0% | 70 | 46 | 40 | 38 | 24 | 26 + 10 | +12 infantry | 20% physical | - | Hide (forest), Immune to Psychology, Woodsman, The Shadow's Coil, Woven Mist |
| Wardancers (Asrai Spears) | melee infantry | 100 | 6800 | 15 | 0% | 70 | 46 | 30 | 49 | 12 | 12 + 20 | +23 large | 20% physical | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Immune to Psychology, Woodsman, Storm of Blades, Woven Mist |
| Wildwood Rangers | melee infantry | 100 | 8400 | 40 | 0% | 80 | 38 | 40 | 36 | 22 | 10 + 26 | +10 infantry | - | - | Immune to Psychology, Stalk, Vanguard Deployment, Woodsman, Guardians of the Wildwood |
| Bladesingers | melee infantry | 100 | 8400 | 15 | 0% | 80 | 46 | 48 | 42 | 34 | 10 + 26 magical | +12 infantry | 20% physical | - | Hide (forest), Immune to Psychology, Woodsman, The Shadow's Coil, Whirling Death |
| Glade Guard | missile infantry | 90 | 5940 | 15 | 0% | 60 | 36 | 20 | 27 | 7 | 19 + 5 | - | - | 170 m, 18 + 4, 20 per 10 s | Fire Whilst Moving, Hide (forest), Woodsman |
| Glade Guard (Hagbane Tips) | missile infantry | 90 | 5940 | 15 | 0% | 60 | 36 | 20 | 27 | 7 | 19 + 5 | - | - | 170 m, 15 + 7, 20 per 10 s, magical | Fire Whilst Moving, Hide (forest), Woodsman |
| Glade Guard (Starfire Shafts) | missile infantry | 90 | 5940 | 15 | 0% | 60 | 36 | 20 | 27 | 7 | 19 + 5 | - | - | 170 m, 2 + 16, 16 per 10 s, magical, flaming | Fire Whilst Moving, Hide (forest), Woodsman |
| Deepwood Scouts | missile infantry | 80 | 5520 | 15 | 0% | 68 | 38 | 18 | 22 | 7 | 19 + 5 | - | - | 180 m, 20 + 4, 22 per 10 s | Fire Whilst Moving, Stalk, Vanguard Deployment, Woodsman |
| Deepwood Scouts (Swiftshiver Shards) | missile infantry | 80 | 5520 | 15 | 0% | 68 | 38 | 18 | 22 | 7 | 19 + 5 | - | - | 155 m, 14 + 4, 33 per 10 s, magical | Fire Whilst Moving, Stalk, Vanguard Deployment, Woodsman |
| Waywatchers | missile infantry | 60 | 5640 | 15 | 0% | 72 | 40 | 28 | 28 | 12 | 25 + 7 | - | - | 190 m, 10 + 20, 27 per 10 s | Fire Whilst Moving, Stalk, Vanguard Deployment, Woodsman, Hawkish Precision |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Glade Riders (Spears) | melee cavalry | 60 | 5460 | 15 | 35% | 60 | 94 | 28 | 32 | 40 | 21 + 7 | - | - | - | Hide (forest), Vanguard Deployment, Woodsman |
| Wild Riders | melee cavalry | 60 | 6900 | 40 | 0% | 70 | 90 | 34 | 25 | 62 | 27 + 13 | - | 20% physical | - | Causes Fear, Hide (forest), Vanguard Deployment, Woodsman, Frenzy |
| Wild Riders (Shields) | melee cavalry | 60 | 6900 | 40 | 55% | 70 | 90 | 34 | 31 | 62 | 27 + 13 | - | 20% physical | - | Causes Fear, Hide (forest), Vanguard Deployment, Woodsman, Frenzy |
| Glade Riders | missile cavalry | 60 | 5280 | 15 | 0% | 60 | 94 | 28 | 24 | 24 | 21 + 7 | - | - | 150 m, 18 + 4, 20 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Woodsman |
| Glade Riders (Hagbane Tips) | missile cavalry | 60 | 5280 | 15 | 0% | 60 | 94 | 28 | 24 | 24 | 21 + 7 | - | - | 150 m, 15 + 7, 20 per 10 s, magical | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Woodsman |
| Hawk Riders | missile cavalry | 24 | 4560 | 15 | 0% | 60 | 110 flying | 32 | 28 | 55 | 11 + 34 | - | - | 140 m, 19 + 8, 39 per 10 s | Can Fly, Fire Whilst Moving, Vanguard Deployment, Woodsman |
| Sisters of the Thorn | missile cavalry | 60 | 6600 | 15 | 0% | 85 | 90 | 34 | 33 | 30 | 19 + 9 | - | 40% physical | 90 m, 20 + 10, 38 per 10 s | Fire Whilst Moving, Hide (forest), Vanguard Deployment, Woodsman, Shield of Thorns, The Curse of Anraheir |
| Cave Bats | war beast | 60 | 4200 | 0 | 0% | 50 | 110 flying | 19 | 44 | 6 | 20 + 6 | - | - | - | Can Fly, Causes Fear, Expendable, Hide (forest), Vanguard Deployment |
| Giant Wolves | war beast | 48 | 6864 | 15 | 0% | 45 | 95 | 26 | 21 | 38 | 29 + 13 | - | 15% missile | - | Causes Fear, Hide (forest), Strider, Vanguard Deployment |
| Giant Spiders | monstrous infantry | 60 | 5880 | 70 | 0% | 55 | 78 | 32 | 30 | 30 | 12 + 25 | - | - | - | Causes Fear, Hide (forest), Strider, Vanguard Deployment |
| Malevolent Tree Kin | monstrous infantry | 16 | 8768 | 90 | 0% | 70 | 34 | 28 | 46 | 12 | 60 + 26 magical | - | 20% physical, 15% missile, -25% fire | - | Causes Fear, Charge Defence vs. Large, Hide (forest), Immune to Psychology, Siege Attacker, Vanguard Deployment, Woodsman, Frenzy |
| Tree Kin | monstrous infantry | 16 | 8768 | 90 | 0% | 70 | 34 | 26 | 46 | 12 | 60 + 26 magical | - | 20% physical, 15% missile, -25% fire | - | Causes Fear, Charge Defence vs. Large, Hide (forest), Immune to Psychology, Siege Attacker, Vanguard Deployment, Woodsman |
| Great Stag Knights | monstrous cavalry | 32 | 7040 | 60 | 35% | 75 | 90 | 35 | 32 | 70 | 21 + 42 | - | 20% physical | - | Causes Fear, Hide (forest), Vanguard Deployment, Woodsman, Frenzy |
| Zoats | monstrous infantry | 16 | 8416 | 60 | 0% | 75 | 64 | 30 | 40 | 28 | 30 + 70 magical | +26 large | 25% missile | - | Causes Fear, Hide (forest), Siege Attacker, Woodsman, Earth Blood, Flesh to Stone |


| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ceithin-Har | monster | 1 | 7116 | 70 | 0% | 70 | 95 flying | 46 | 38 | 60 | 165 + 315 magical | - | 20% physical, 25% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Ceithin-Har's Tenacity, Soporific Breath |
| Gwindalor | monster | 1 | 4848 | 60 | 0% | 65 | 110 flying | 44 | 30 | 62 | 264 + 176 | - | - | - | Can Fly, Causes Fear |
| Great Eagle | monster | 1 | 4663 | 30 | 0% | 60 | 110 flying | 44 | 30 | 62 | 234 + 156 | - | - | - | Can Fly, Causes Fear |
| Feral Manticore | monster | 1 | 5103 | 45 | 0% | 56 | 85 flying | 40 | 34 | 50 | 290 + 155 | - | 15% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Feral Rage I, Feral Rage II |
| Great Hawks | monster | 24 | 4368 | 15 | 0% | 60 | 110 flying | 30 | 24 | 46 | 11 + 34 | - | - | - | Can Fly, Causes Fear, Vanguard Deployment, Woodsman |
| Malevolent Treeman | monster | 1 | 9828 | 110 | 0% | 90 | 35 | 52 | 56 | 30 | 140 + 380 magical | - | 20% physical, 15% missile, -25% fire | - | Causes Fear, Causes Terror, Expert Charge Defence, Hide (forest), Siege Attacker, Vanguard Deployment, Woodsman, Ancient Protector, Frenzy |
| Treeman | monster | 1 | 9828 | 110 | 0% | 90 | 35 | 52 | 56 | 30 | 140 + 380 magical | - | 20% physical, 15% missile, -25% fire | - | Causes Fear, Causes Terror, Expert Charge Defence, Hide (forest), Siege Attacker, Vanguard Deployment, Woodsman, Ancient Protector |
| Forest Dragon | monster | 1 | 7508 | 60 | 0% | 65 | 95 flying | 46 | 38 | 60 | 135 + 305 magical | - | 20% physical, 25% missile | - | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Soporific Breath |

## Regiments of Renown

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wraiths of the Frozen Heart (Dryads) | melee infantry | 100 | 7000 | 60 | 0% | 75 | 43 | 44 | 32 | 18 | 35 + 5 magical | - | 20% physical, -25% fire | - | Causes Fear, Hide (forest), Immune to Psychology, Vanguard Deployment, Woodsman, Frenzy, The Chilling Aura |
| Winterheart Guard (Eternal Guard, Shields) | melee infantry | 100 | 7200 | 40 | 55% | 100 | 33 | 34 | 54 | 6 | 4 + 20 | +15 large | - | - | Charge Reflection, Encourage, Expert Charge Defence, Hide (forest), Unbreakable, Woodsman |
| Loec's Tricksters (Wardancers, Asrai Spears) | melee infantry | 100 | 6800 | 15 | 0% | 80 | 46 | 40 | 60 | 12 | 12 + 20 | +23 large | 20% physical | - | Charge Defence vs. Large, Charge Reflection, Hide (forest), Immune to Psychology, Woodsman, Frenzy, Loec's Shroud, Storm of Blades, The Shadow's Coil |
| Wardens of Cythral (Wildwood Rangers) | melee infantry | 100 | 8400 | 40 | 55% | 90 | 38 | 46 | 55 | 12 | 7 + 26 magical | +20 large | - | - | Charge Reflection, Expert Charge Defence, Immune to Psychology, Stalk, Vanguard Deployment, Woodsman, Guardians of the Wildwood |
| Hawk-Eyes of Drakira (Waywatchers) | missile infantry | 60 | 5640 | 15 | 0% | 82 | 40 | 36 | 36 | 12 | 25 + 7 | - | - | 190 m, 10 + 20, 33 per 10 s | Fire Whilst Moving, Stalk, Vanguard Deployment, Woodsman, Hawkish Precision, Smoke Bomb |
| Wild Hunters of Kurnous (Wild Riders, Shields) | melee cavalry | 60 | 6900 | 40 | 55% | 80 | 90 | 43 | 39 | 62 | 13 + 27 magical | +15 large | 20% physical | - | Causes Fear, Hide (forest), Vanguard Deployment, Woodsman, Frenzy |
| Firebark Elders (Tree Kin) | monstrous infantry | 16 | 8768 | 90 | 0% | 80 | 34 | 34 | 57 | 12 | 60 + 26 magical flaming | - | 20% physical, 15% missile, 40% fire | - | Causes Fear, Charge Defence vs. Large, Hide (forest), Immune to Psychology, Siege Attacker, Vanguard Deployment, Woodsman, The Wildfire Aura |
| Lost Sylvan Knights (Great Stag Knights) | monstrous cavalry | 32 | 7040 | 0 | 35% | 85 | 90 | 44 | 41 | 70 | 0 + 53 magical | - | 55% physical | - | Causes Fear, Causes Terror, Hide (forest), Strider, Vanguard Deployment, Woodsman, Frenzy |
| Enigmas of Ghyran (Zoats) | monstrous infantry | 16 | 8416 | 60 | 0% | 85 | 64 | 38 | 50 | 28 | 30 + 70 magical | +26 large | 25% missile | - | Causes Fear, Hide (forest), Siege Attacker, Woodsman, Flesh to Stone, Regrowth |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ancient Treeman | - | lord | 9828 | 110 | 0% | 90 | 35 | 42 | 48 | 30 | 150 + 320 magical | - | 20% physical, 15% missile, -25% fire | - | Causes Fear, Causes Terror, Encourage, Expert Charge Defence, Hide (forest), Siege Attacker, Vanguard Deployment, Woodsman, Ancient Protector, Blessing of the Ancients |
| Drycha | - | lord | 4918 | 80 | 0% | 80 | 43 | 60 | 40 | 48 | 300 + 100 magical | - | 20% physical, 15% missile, -25% fire | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Siege Attacker, Vanguard Deployment, Woodsman, Blessing of the Ancients, Fanatical Resolve, Frenzy |
| Durthu | - | lord | 10328 | 110 | 0% | 90 | 35 | 65 | 52 | 40 | 160 + 400 magical | - | 20% physical, 15% missile, -25% fire | - | Causes Fear, Causes Terror, Encourage, Expert Charge Defence, Hide (forest), Siege Attacker, Vanguard Deployment, Woodsman, Ancient Protector, Blessing of the Ancients, Frenzy, Lamentation of Despairs |
| Glade Lord | - | lord | 3908 | 50 | 0% | 75 | 46 | 65 | 60 | 30 | 260 + 100 | - | 15% missile | 190 m, 196 + 84, 350 per 10 s, magical | Encourage, Fire Whilst Moving, Hide (forest), Woodsman |
| Glade Lord | great stag | lord | 4792 | 60 | 0% | 75 | 90 | 65 | 60 | 60 | 130 + 250 | - | 20% physical, 15% missile | 190 m, 196 + 84, 350 per 10 s, magical | Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), Vanguard Deployment, Woodsman |
| Glade Lord | warhorse | lord | 4576 | 50 | 0% | 75 | 94 | 65 | 60 | 45 | 260 + 100 | - | 15% missile | 190 m, 196 + 84, 350 per 10 s, magical | Encourage, Fire Whilst Moving, Hide (forest), Vanguard Deployment, Woodsman |
| Glade Lord | great eagle | lord | 4856 | 50 | 0% | 75 | 110 flying | 65 | 40 | 70 | 264 + 176 | - | 15% missile | 190 m, 196 + 84, 350 per 10 s, magical | Can Fly, Causes Fear, Encourage, Fire Whilst Moving |
| Glade Lord | zombie dragon | lord | 7624 | 60 | 0% | 75 | 95 flying | 48 | 42 | 60 | 135 + 305 magical | - | 20% physical, 25% missile | 190 m, 196 + 84, 350 per 10 s, magical | Can Fly, Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Siege Attacker, Soporific Breath |
| Malevolent Ancient Treeman (Beasts, Life, Shadows) | - | lord | 9828 | 110 | 0% | 90 | 35 | 42 | 48 | 30 | 150 + 320 magical | - | 20% physical, 15% missile, -25% fire | - | Causes Fear, Causes Terror, Encourage, Expert Charge Defence, Hide (forest), Siege Attacker, Vanguard Deployment, Woodsman, Ancient Protector, Blessing of the Ancients, Frenzy |
| Orion | - | lord | 7436 | 30 | 0% | 100 | 55 | 65 | 40 | 65 | 200 + 350 | +15 large | 20% physical | 140 m, 80 + 280, 450 per 10 s; with Hunter's Javelins: 140 m, 80 + 280, 450 per 10 s, +75 vs large | Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Hide (forest), Siege Attacker, Unbreakable, Vanguard Deployment, Woodsman, Frenzy, Hawk's Talon, Hounds of Orion |
| Sisters of Twilight | - | lord | 4788 | 50 | 0% | 80 | 110 flying | 60 | 40 | 60 | 264 + 176 | - | 15% missile | 190 m, 30 + 90, 240 per 10 s, +75 vs large; Talon of Dusk: 190 m, 4 + 12, 320 per 10 s, +40 vs infantry | Can Fly, Causes Fear, Encourage, Fire Whilst Moving, Siege Attacker, Conjoined Destiny, Gwindalor's Vantage |
| Sisters of Twilight | forest dragon | lord | 7688 | 60 | 0% | 80 | 95 flying | 48 | 42 | 60 | 165 + 315 magical | - | 20% physical, 25% missile | 190 m, 30 + 90, 240 per 10 s, +75 vs large; Talon of Dusk: 190 m, 4 + 12, 320 per 10 s, +40 vs infantry | Can Fly, Causes Fear, Causes Terror, Encourage, Fire Whilst Moving, Siege Attacker, Ceithin-Har's Tenacity, Conjoined Destiny, Soporific Breath |
| Spellweaver (Beasts, Dark, High, Life, Shadows) | - | lord | 3720 | 15 | 0% | 75 | 34 | 33 | 34 | 20 | 180 + 60 magical | - | 15% missile | - | Encourage, Hide (forest), Woodsman, Blessing of the Ancients |
| Spellweaver (Beasts, Dark, High, Life, Shadows) | warhorse | lord | 4148 | 15 | 0% | 75 | 94 | 33 | 34 | 34 | 180 + 60 magical | - | 15% missile | - | Encourage, Hide (forest), Woodsman, Blessing of the Ancients |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Spellweaver (Beasts, Dark, High, Life, Shadows) | unicorn | lord | 4704 | 15 | 0% | 75 | 95 | 40 | 34 | 50 | 180 + 60 magical | - | 15% missile, 40% spell | - | Causes Fear, Encourage, Hide (forest), Woodsman, Blessing of the Ancients |
| Spellweaver (Beasts, Dark, High, Life, Shadows) | great eagle | lord | 4980 | 30 | 0% | 75 | 110 flying | 44 | 30 | 62 | 234 + 156 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Blessing of the Ancients |
| Ariel | - | hero | 6660 | 30 | 0% | 90 | 55 | 40 | 50 | 40 | 280 + 160 magical | - | 20% physical, 15% missile | - | Causes Fear, Causes Terror, Encourage, Hide (forest), Strider, Vanguard Deployment, Blessing of the Ancients |
| Branchwraith | - | hero | 4168 | 60 | 0% | 60 | 43 | 47 | 35 | 32 | 230 + 100 magical | - | 20% physical, 15% missile, -25% fire | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Vanguard Deployment, Woodsman, Blessing of the Ancients |
| Coeddil | - | hero | 10328 | 110 | 0% | 100 | 35 | 65 | 52 | 40 | 160 + 400 magical | +25 large | 20% physical, 15% missile, -25% fire | - | Causes Fear, Causes Terror, Encourage, Expert Charge Defence, Hide (forest), Siege Attacker, Unbreakable, Vanguard Deployment, Woodsman, Ancient Protector, Blessing of the Ancients, Frenzy, Murder of Spites, Muster of Malevolents |
| Glade Captain | - | hero | 3688 | 50 | 0% | 70 | 46 | 50 | 45 | 30 | 130 + 200 | +35 large | 15% missile | 190 m, 147 + 67, 238 per 10 s, magical | Charge Defence vs. Large, Charge Reflection, Encourage, Fire Whilst Moving, Hide (forest), Vanguard Deployment, Woodsman, Guardian |
| Glade Captain | warhorse | hero | 4176 | 50 | 0% | 70 | 94 | 50 | 45 | 45 | 130 + 200 | +35 large | 15% missile | 190 m, 147 + 67, 238 per 10 s, magical | Encourage, Fire Whilst Moving, Hide (forest), Vanguard Deployment, Woodsman, Guardian |
| Glade Captain | great eagle | hero | 4768 | 50 | 0% | 70 | 110 flying | 50 | 35 | 70 | 252 + 168 | +35 large | 15% missile | 190 m, 147 + 67, 238 per 10 s, magical | Can Fly, Causes Fear, Encourage, Fire Whilst Moving, Guardian |
| Glade Captain | great stag | hero | 4656 | 60 | 0% | 70 | 90 | 50 | 45 | 60 | 130 + 230 | +35 large | 20% physical, 15% missile | 190 m, 147 + 67, 238 per 10 s, magical | Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), Vanguard Deployment, Woodsman, Guardian |
| Malevolent Branchwraith (Beasts, Life, Shadows) | - | hero | 4168 | 60 | 0% | 60 | 43 | 49 | 35 | 32 | 230 + 100 magical | - | 20% physical, 15% missile, -25% fire | - | Causes Fear, Encourage, Hide (forest), Immune to Psychology, Vanguard Deployment, Woodsman, Blessing of the Ancients, Frenzy |
| Spellsinger (Beasts, Life, Shadows) | - | hero | 3420 | 15 | 0% | 60 | 34 | 33 | 34 | 20 | 180 + 60 magical | - | 15% missile | - | Encourage, Hide (forest), Woodsman, Blessing of the Ancients |
| Spellsinger (Beasts, Life, Shadows) | warhorse | hero | 3848 | 15 | 0% | 60 | 94 | 33 | 34 | 34 | 180 + 60 magical | - | 15% missile | - | Encourage, Hide (forest), Woodsman, Blessing of the Ancients |
| Spellsinger (Beasts, Life, Shadows) | great eagle | hero | 4680 | 30 | 0% | 60 | 110 flying | 44 | 30 | 62 | 234 + 156 | - | 15% missile | - | Can Fly, Causes Fear, Encourage, Blessing of the Ancients |
| Spellsinger (Beasts, Life, Shadows) | unicorn | hero | 4404 | 15 | 0% | 60 | 95 | 40 | 34 | 50 | 180 + 60 magical | - | 15% missile, 40% spell | - | Causes Fear, Encourage, Hide (forest), Woodsman, Blessing of the Ancients |


| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Waystalker | - | hero | 3688 | 40 | 0% | 60 | 42 | 55 | 45 | 28 | 235 + 90 | - | 15% missile | 190 m, 196 + 84, 350 per 10 s, magical | Encourage, Fire Whilst Moving, Snipe, Stalk, Vanguard Deployment, Woodsman, Hawkish Precision |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_kislev.md`: Feral Bears
