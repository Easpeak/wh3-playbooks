# High Elves: lords and heroes, numbers and mounts, part 2

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values at rank 1 on Ultra unit size, before skills, items and technologies. Damage is normal + armour piercing. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values for this character, `[T]` = not on the site, `[CHECK]` = the site has another value. Health and strength per 10 seconds are worked out from those values with the formulas of the site.
The same lord can stand here twice when the game has several variants.
Part 2 of 2: `characters_high_elves_1.md`, `characters_high_elves_2.md`.

### Princess (lord)

Recruitment 850, upkeep 213. Attributes: Encourage, Fire Whilst Moving, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4068 | 50 | 0% | 80 | 40 | 65 | 45 | 30 | 260 + 140 | - | 15% missile |
| hef griffon | 6112 | 80 | 0% | 80 | 90 flying | 50 | 38 | 70 | 160 + 290 | - | 15% missile |
| barded ithilmar steed | 4680 | 80 | 0% | 80 | 84 | 65 | 45 | 50 | 260 + 140 | - | 15% missile |
| great eagle | 4856 | 50 | 0% | 80 | 110 flying | 65 | 35 | 80 | 264 + 176 | - | 15% missile |
| moon dragon | 8444 | 70 | 0% | 80 | 95 flying | 50 | 44 | 50 | 140 + 380 | - | 25% missile |
| star dragon | 9444 | 90 | 0% | 80 | 85 flying | 64 | 50 | 45 | 145 + 435 | - | 25% missile |

| Mount | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|
| on foot | 180 | 190 + 80 | - | 338 | 8 | 40 | - |
| on foot, with Reaver Arrows | 180 | 190 + 80 | 90 + 40, radius 5 m | 500 | 8 | 40 | magical |
| hef griffon | 180 | 190 + 80 | - | 338 | 8 | 40 | - |
| barded ithilmar steed | 180 | 190 + 80 | - | 338 | 8 | 40 | - |
| great eagle | 180 | 190 + 80 | - | 338 | 8 | 40 | - |
| moon dragon | 180 | 190 + 80 | - | 338 | 8 | 40 | - |
| star dragon | 180 | 190 + 80 | - | 338 | 8 | 40 | - |

Attributes that differ on a mount: hef griffon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker; great eagle: Can Fly, Causes Fear, Hide (forest); moon dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker; star dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.

### Sea Helm (lord)

Recruitment 750, upkeep 200. Attributes: Charge Reflection, Encourage, Expert Charge Defence, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4118 | 70 | 55% | 80 | 36 | 40 | 60 | 20 | 235 + 140 | +35 large | 15% missile |
| great eagle | 4856 | 60 | 0% | 80 | 110 flying | 40 | 48 | 70 | 264 + 176 | - | 15% missile |
| sky cutter | 6460 | 80 | 0% | 80 | 90 flying | 48 | 38 | 75 | 230 + 220 | - | 15% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Charge Reflection, Expert Charge Defence, Hide (forest); sky cutter: Can Fly, Causes Fear, Charge Reflection, Expert Charge Defence, Hide (forest).

### Sea Lord Aislinn (lord)

Recruitment 1000, upkeep 250. Attributes: Causes Fear, Encourage, Hide (forest), Siege Attacker. Abilities without any skill: Iron-Handed Captain, Martial Mastery.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4288 | 90 | 0% | 85 | 36 | 55 | 65 | 50 | 310 + 150 | +28 infantry | 15% missile |
| star dragon | 9450 | 90 | 0% | 85 | 85 flying | 69 | 57 | 50 | 140 + 440 | - | 25% missile |
| sky cutter | 6760 | 80 | 0% | 80 | 90 flying | 52 | 35 | 75 | 230 + 220 | +28 infantry | 15% missile |

Attributes that differ on a mount: star dragon: Can Fly, Causes Terror, Hide (forest); sky cutter: Can Fly, Hide (forest).

### Teclis (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest), Siege Attacker. Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3688 | 15 | 0% | 85 | 36 | 36 | 28 | 15 | 168 + 112 | - | 15% missile |
| arcane phoenix | 6906 | 50 | 0% | 85 | 120 flying | 46 | 40 | 58 | 140 + 320 magical flaming | - | 20% physical, 40% fire |
| barded ithilmar steed | 4184 | 50 | 0% | 85 | 84 | 36 | 28 | 35 | 168 + 112 | - | 15% missile |

Attributes that differ on a mount: arcane phoenix: Can Fly, Causes Fear, Causes Terror, Hide (forest).

### Tyrion (lord)

Recruitment 1300, upkeep 325. Attributes: Encourage, Hide (forest), Siege Attacker. Abilities without any skill: Martial Mastery.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4288 | 125 | 0% | 85 | 36 | 75 | 60 | 45 | 140 + 330 magical flaming | - | 15% missile, 40% fire |
| barded ithilmar steed | 4900 | 125 | 0% | 85 | 95 | 75 | 60 | 90 | 140 + 330 magical flaming | - | 15% missile, 40% fire |

### Caradryan (hero)

Recruitment 1000, upkeep 0. Attributes: Causes Fear, Charge Reflection, Encourage, Expert Charge Defence, Hide (forest), Immune to Psychology. Abilities without any skill: Mark of Asuryan, Martial Mastery.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4068 | 110 | 0% | 90 | 38 | 48 | 53 | 30 | 120 + 300 flaming | +25 large | 30% physical, 15% spell |
| arcane phoenix | 7006 | 80 | 0% | 90 | 100 flying | 43 | 51 | 45 | 120 + 300 magical flaming | +25 large | 15% spell |
| ithilmar chariot | 5438 | 110 | 0% | 90 | 84 | 38 | 27 | 82 | 210 + 90 | +20 infantry | 30% physical, 15% spell |
| barded ithilmar steed | 4564 | 130 | 0% | 90 | 84 | 48 | 53 | 50 | 120 + 300 flaming | +25 large | 30% physical, 15% spell |

Attributes that differ on a mount: arcane phoenix: Can Fly, Causes Terror, Charge Reflection, Expert Charge Defence, Hide (forest), Immune to Psychology; ithilmar chariot: Charge Reflection, Expert Charge Defence; barded ithilmar steed: Charge Reflection, Expert Charge Defence.

### Hand of the Shadow Crown (hero)

Recruitment 1200, upkeep 250. Attributes: Encourage, Fire Whilst Moving, Stalk, Vanguard Deployment. Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3688 | 40 | 0% | 76 | 46 | 40 | 45 | 30 | 260 + 140 | - | 15% missile |

| Mount | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|
| on foot | 300 | 100 + 300 | - | 364 | 11 | 30 | minimum range 8 m |

### Handmaiden of the Everqueen (hero)

Recruitment 750, upkeep 187. Attributes: Charge Defence vs. Large, Charge Reflection, Encourage, Fire Whilst Moving, Hide (forest). Abilities without any skill: Martial Prowess, Quicksilver Shot.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3688 | 40 | 0% | 75 | 40 | 40 | 52 | 22 | 250 + 110 | +35 large | 15% missile |
| barded ithilmar steed | 4176 | 70 | 0% | 75 | 84 | 40 | 52 | 42 | 250 + 110 | +35 large | 15% missile |

| Mount | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|
| on foot | 180 | 55 + 125 | - | 200 | 9 | 30 | magical, flaming |
| barded ithilmar steed | 180 | 55 + 125 | - | 200 | 9 | 30 | magical, flaming |

Attributes that differ on a mount: barded ithilmar steed: Charge Defence vs. Large, Charge Reflection.

### Handmaiden of the Everqueen (hero)

Recruitment 950, upkeep 237. Attributes: Encourage, Fire Whilst Moving, Hide (forest). Abilities without any skill: Martial Prowess, Quicksilver Shot.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| always mounted | 4176 | 40 | 0% | 75 | 92 | 40 | 52 | 42 | 250 + 110 | +35 large | 15% missile |

| Mount | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|
| always mounted | 180 | 55 + 125 | - | 200 | 9 | 30 | magical, flaming |

### Loremaster of Hoeth (hero)

Recruitment 800, upkeep 200. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Mastery.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3688 | 100 | 30% | 80 | 36 | 55 | 45 | 35 | 135 + 265 | +16 infantry | 15% missile |

### Mage (Beasts) (hero)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3420 | 15 | 0% | 60 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 3848 | 45 | 0% | 60 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4188 | 110 | 0% | 60 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |

### Mage (Death) (hero)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3420 | 15 | 0% | 60 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 3848 | 45 | 0% | 60 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4188 | 110 | 0% | 60 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |

### Mage (Fire) (hero)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3420 | 15 | 0% | 60 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 3848 | 45 | 0% | 60 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4188 | 110 | 0% | 60 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |
| sun dragon | 7124 | 70 | 0% | 70 | 100 flying | 50 | 44 | 65 | 135 + 325 | - | 25% missile |

Attributes that differ on a mount: sun dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.

### Mage (Heavens) (hero)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3420 | 15 | 0% | 60 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 3848 | 45 | 0% | 60 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4188 | 110 | 0% | 60 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |

### Mage (High) (hero)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3420 | 15 | 0% | 60 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 3848 | 45 | 0% | 60 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4188 | 110 | 0% | 60 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |

### Mage (Life) (hero)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3420 | 15 | 0% | 60 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 3848 | 45 | 0% | 60 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4188 | 110 | 0% | 60 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |

### Mage (Light) (hero)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3420 | 15 | 0% | 60 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 3848 | 45 | 0% | 60 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4188 | 110 | 0% | 60 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |

### Mage (Metal) (hero)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3420 | 15 | 0% | 60 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 3848 | 45 | 0% | 60 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4188 | 110 | 0% | 60 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |

### Mage (Shadows) (hero)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3420 | 15 | 0% | 60 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 3848 | 45 | 0% | 60 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4188 | 110 | 0% | 60 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |

### Mist Mage (hero)

Recruitment 800, upkeep 200. Attributes: Encourage, Hide (forest), Strider. Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3420 | 30 | 0% | 65 | 35 | 40 | 32 | 20 | 200 + 85 | - | 15% missile |
| great eagle | 4768 | 60 | 0% | 65 | 110 flying | 44 | 30 | 62 | 252 + 168 | - | 15% missile |
| sky cutter | 6460 | 80 | 0% | 70 | 90 flying | 45 | 30 | 60 | 230 + 220 | - | 15% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Hide (forest), Strider; sky cutter: Can Fly, Hide (forest), Strider.

### Noble (hero)

Recruitment 750, upkeep 187. Attributes: Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3688 | 80 | 0% | 75 | 36 | 42 | 50 | 22 | 120 + 220 | +35 large | 15% missile |
| barded ithilmar steed | 4176 | 100 | 0% | 75 | 84 | 42 | 50 | 42 | 120 + 220 | +35 large | 15% missile |
| great eagle | 4768 | 60 | 0% | 75 | 110 flying | 47 | 35 | 72 | 252 + 168 | - | 15% missile |
| ithilmar chariot | 5012 | 110 | 0% | 75 | 84 | 32 | 24 | 74 | 210 + 90 | +20 infantry | 15% missile |

Attributes that differ on a mount: barded ithilmar steed: Charge Defence vs. Large, Charge Reflection; great eagle: Can Fly, Causes Fear, Charge Defence vs. Large, Charge Reflection, Hide (forest); ithilmar chariot: Charge Defence vs. Large, Charge Reflection.
