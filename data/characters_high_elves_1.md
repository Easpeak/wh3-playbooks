# High Elves: lords and heroes, numbers and mounts, part 1

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values at rank 1 on Ultra unit size, before skills, items and technologies. Damage is normal + armour piercing. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values for this character, `[T]` = not on the site, `[CHECK]` = the site has another value. Health and strength per 10 seconds are worked out from those values with the formulas of the site.
The same lord can stand here twice when the game has several variants.
Part 1 of 2: `characters_high_elves_1.md`, `characters_high_elves_2.md`.

### Alarielle the Radiant (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest), Siege Attacker. Abilities without any skill: Boon of Isha, Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3888 | 15 | 0% | 85 | 36 | 45 | 55 | 23 | 200 + 100 magical | - | 15% missile |
| barded ithilmar steed | 4296 | 50 | 0% | 85 | 84 | 45 | 55 | 43 | 200 + 100 magical | - | 15% missile |
| great eagle | 5080 | 30 | 0% | 85 | 110 flying | 45 | 40 | 62 | 252 + 168 | - | 15% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Hide (forest).

### Alarielle the Radiant (lord)

Recruitment 1100, upkeep 275. Attributes: Encourage, Hide (forest), Siege Attacker. Abilities without any skill: Boon of Isha, Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| always mounted | 4296 | 15 | 0% | 85 | 92 | 45 | 55 | 43 | 200 + 100 magical | - | 15% missile |

### Alastar the White Lion (lord)

Recruitment 1000, upkeep 300. Attributes: Encourage, Hide (forest), Woodsman. Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4068 | 80 | 0% | 80 | 38 | 63 | 40 | 45 | 120 + 280 | - | 35% missile |
| white lion chariot | 5512 | 110 | 0% | 80 | 82 | 42 | 24 | 68 | 120 + 300 | +25 infantry | 30% missile |
| great eagle | 4856 | 60 | 0% | 80 | 110 flying | 63 | 40 | 75 | 264 + 176 | - | 25% missile |
| sun dragon | 6876 | 80 | 0% | 80 | 100 flying | 50 | 44 | 65 | 135 + 325 | - | 25% missile |
| star dragon | 9444 | 90 | 0% | 80 | 85 flying | 64 | 50 | 45 | 145 + 435 | - | 25% missile |

Attributes that differ on a mount: white lion chariot: Causes Fear, Woodsman; great eagle: Can Fly, Causes Fear, Hide (forest), Woodsman; sun dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Woodsman; star dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker, Woodsman.

### Alith Anar (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Fire Whilst Moving, Hide (forest), Siege Attacker, Vanguard Deployment. Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4268 | 40 | 0% | 80 | 46 | 65 | 45 | 30 | 260 + 140 | - | 15% missile |

| Mount | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|
| on foot | 300 | 100 + 300 | - | 364 | 11 | 30 | minimum range 8 m |

### Alith Anar, Decoy (lord)

Recruitment 0, upkeep 0. Attributes: Encourage, Fire Whilst Moving, Hide (forest), Unbreakable. Abilities without any skill: Martial Prowess, Unbinding.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4268 | 40 | 0% | 80 | 46 | 65 | 45 | 30 | 0 + 0 | - | 15% missile |

| Mount | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|
| on foot | 300 | 0 + 0 | - | 0 | 11 | 30 | minimum range 8 m |

### Alith Anar, Decoy (lord)

Recruitment 0, upkeep 0. Attributes: Encourage, Fire Whilst Moving, Hide (forest), Perfect Vigour, Unbreakable. Abilities without any skill: Martial Prowess, Unbinding.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4268 | 40 | 0% | 80 | 46 | 65 | 45 | 30 | 130 + 70 | - | 15% missile |

| Mount | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|
| on foot | 300 | 50 + 150 | - | 182 | 11 | 30 | minimum range 8 m |

### Archmage (Beasts) (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3820 | 15 | 0% | 75 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 4148 | 45 | 0% | 75 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4488 | 110 | 0% | 75 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |
| great eagle | 5080 | 30 | 0% | 75 | 110 flying | 44 | 30 | 62 | 252 + 168 | - | 15% missile |
| moon dragon | 8444 | 70 | 0% | 75 | 95 flying | 50 | 44 | 50 | 140 + 380 | - | 25% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Hide (forest); moon dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.

### Archmage (Death) (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3820 | 15 | 0% | 75 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 4148 | 45 | 0% | 75 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4488 | 110 | 0% | 75 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |
| great eagle | 5080 | 30 | 0% | 75 | 110 flying | 44 | 30 | 62 | 252 + 168 | - | 15% missile |
| moon dragon | 8444 | 70 | 0% | 75 | 95 flying | 50 | 44 | 50 | 140 + 380 | - | 25% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Hide (forest); moon dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.

### Archmage (Fire) (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3820 | 15 | 0% | 75 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 4148 | 45 | 0% | 75 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4488 | 110 | 0% | 75 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |
| great eagle | 5080 | 30 | 0% | 75 | 110 flying | 44 | 30 | 62 | 252 + 168 | - | 15% missile |
| moon dragon | 8444 | 70 | 0% | 75 | 95 flying | 50 | 44 | 50 | 140 + 380 | - | 25% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Hide (forest); moon dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.

### Archmage (Heavens) (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3820 | 15 | 0% | 75 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 4148 | 45 | 0% | 75 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4488 | 110 | 0% | 75 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |
| great eagle | 5080 | 30 | 0% | 75 | 110 flying | 44 | 30 | 62 | 252 + 168 | - | 15% missile |
| moon dragon | 8444 | 70 | 0% | 75 | 95 flying | 50 | 44 | 50 | 140 + 380 | - | 25% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Hide (forest); moon dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.

### Archmage (High) (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3820 | 15 | 0% | 75 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 4148 | 45 | 0% | 75 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4488 | 110 | 0% | 75 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |
| great eagle | 5080 | 30 | 0% | 75 | 110 flying | 44 | 30 | 62 | 252 + 168 | - | 15% missile |
| moon dragon | 8444 | 70 | 0% | 75 | 95 flying | 50 | 44 | 50 | 140 + 380 | - | 25% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Hide (forest); moon dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.

### Archmage (Life) (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3820 | 15 | 0% | 75 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 4148 | 45 | 0% | 75 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4488 | 110 | 0% | 75 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |
| great eagle | 5080 | 30 | 0% | 75 | 110 flying | 44 | 30 | 62 | 252 + 168 | - | 15% missile |
| moon dragon | 8444 | 70 | 0% | 75 | 95 flying | 50 | 44 | 50 | 140 + 380 | - | 25% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Hide (forest); moon dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.

### Archmage (Light) (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3820 | 15 | 0% | 75 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 4148 | 45 | 0% | 75 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4488 | 110 | 0% | 75 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |
| great eagle | 5080 | 30 | 0% | 75 | 110 flying | 44 | 30 | 62 | 252 + 168 | - | 15% missile |
| moon dragon | 8444 | 70 | 0% | 75 | 95 flying | 50 | 44 | 50 | 140 + 380 | - | 25% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Hide (forest); moon dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.

### Archmage (Metal) (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3820 | 15 | 0% | 75 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 4148 | 45 | 0% | 75 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4488 | 110 | 0% | 75 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |
| great eagle | 5080 | 30 | 0% | 75 | 110 flying | 44 | 30 | 62 | 252 + 168 | - | 15% missile |
| moon dragon | 8444 | 70 | 0% | 75 | 95 flying | 50 | 44 | 50 | 140 + 380 | - | 25% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Hide (forest); moon dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.

### Archmage (Shadows) (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 3820 | 15 | 0% | 75 | 35 | 36 | 28 | 15 | 200 + 85 | - | 15% missile |
| barded ithilmar steed | 4148 | 45 | 0% | 75 | 84 | 36 | 28 | 35 | 200 + 85 | - | 15% missile |
| ithilmar chariot | 4488 | 110 | 0% | 75 | 84 | 24 | 18 | 64 | 200 + 85 | +30 infantry | 15% missile |
| great eagle | 5080 | 30 | 0% | 75 | 110 flying | 44 | 30 | 62 | 252 + 168 | - | 15% missile |
| moon dragon | 8444 | 70 | 0% | 75 | 95 flying | 50 | 44 | 50 | 140 + 380 | - | 25% missile |

Attributes that differ on a mount: great eagle: Can Fly, Causes Fear, Hide (forest); moon dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.

### Eltharion the Grim (lord)

Recruitment 1000, upkeep 250. Attributes: Encourage, Hide (forest), Siege Attacker. Abilities without any skill: Grim Discipline.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4288 | 100 | 0% | 85 | 36 | 65 | 55 | 35 | 290 + 130 | - | 15% missile |
| barded ithilmar steed | 4900 | 100 | 0% | 85 | 84 | 65 | 55 | 55 | 290 + 130 | - | 15% missile |
| hef griffon | 6684 | 100 | 0% | 85 | 90 flying | 56 | 44 | 80 | 150 + 300 | - | 15% missile |

Attributes that differ on a mount: hef griffon: Can Fly, Causes Fear, Causes Terror, Hide (forest).

### Imrik (lord)

Recruitment 1200, upkeep 300. Attributes: Charge Defence vs. Large, Charge Reflection, Encourage, Hide (forest), Siege Attacker. Abilities without any skill: Martial Mastery.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4130 | 110 | 0% | 85 | 36 | 60 | 60 | 45 | 130 + 290 | +30 large | 15% missile, 25% fire |
| barded ithilmar steed | 4864 | 110 | 0% | 85 | 78 | 60 | 60 | 90 | 130 + 290 | +30 large | 15% missile, 25% fire |
| star dragon | 9578 | 90 | 0% | 85 | 85 flying | 74 | 56 | 50 | 130 + 450 | - | 25% missile, 25% fire |

Attributes that differ on a mount: barded ithilmar steed: Charge Defence vs. Large, Charge Reflection; star dragon: Can Fly, Causes Fear, Causes Terror, Charge Defence vs. Large, Charge Reflection, Hide (forest).

### Prince (lord)

Recruitment 850, upkeep 213. Attributes: Encourage, Hide (forest). Abilities without any skill: Martial Prowess.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot | 4068 | 80 | 55% | 80 | 36 | 60 | 60 | 30 | 260 + 140 | - | 15% missile |
| hef griffon | 6112 | 80 | 0% | 80 | 90 flying | 54 | 42 | 70 | 160 + 290 | - | 15% missile |
| barded ithilmar steed | 4680 | 100 | 35% | 80 | 84 | 60 | 60 | 50 | 260 + 140 | - | 15% missile |
| great eagle | 4856 | 60 | 0% | 80 | 110 flying | 60 | 50 | 80 | 264 + 176 | - | 15% missile |
| sun dragon | 7124 | 80 | 0% | 80 | 100 flying | 50 | 44 | 65 | 135 + 325 | - | 25% missile |
| star dragon | 9444 | 90 | 0% | 80 | 85 flying | 68 | 54 | 45 | 145 + 435 | - | 25% missile |

Attributes that differ on a mount: hef griffon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker; great eagle: Can Fly, Causes Fear, Hide (forest); sun dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker; star dragon: Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker.
