# Gotrek, Felix and Ulrika Magdova: numbers and mounts

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values at rank 1 on Ultra unit size, before skills, items and technologies. Damage is normal + armour piercing. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values for this character, `[T]` = not on the site, `[CHECK]` = the site has another value. Health and strength per 10 seconds are worked out from those values with the formulas of the site.
The same lord can stand here twice when the game has several variants.

### Felix (hero)

Recruitment 800, upkeep 0. Attributes: Encourage, Hide (forest). Abilities without any skill: none.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot [T] | 4168 | 70 | 0% | 70 | 34 | 50 | 55 | 35 | 115 + 265 | +20 infantry | 15% missile |

### Gotrek (hero)

Recruitment 1100, upkeep 0. Attributes: Charge Defence vs. Large, Encourage, Hide (forest), Slayer, Unbreakable. Abilities without any skill: Heroic Fortitude.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot [T] | 5902 | 0 | 0% | 100 | 42 | 70 | 50 | 65 | 120 + 350 magical | +35 large | 15% missile, 35% spell |

### Ulrika Magdova (hero)

Recruitment 1000, upkeep 0. Attributes: Causes Fear, Encourage, Fire Whilst Moving, Hide (forest), Undead. Abilities without any skill: Crumbling, Disintegrating.

| Mount | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| on foot [T] | 3968 | 50 | 0% | 80 | 40 | 50 | 46 | 25 | 250 + 200 | +30 infantry | 5% physical, 15% missile |
| warhorse [T] | 4580 | 80 | 0% | 80 | 78 | 50 | 46 | 50 | 250 + 200 | +30 infantry | 5% physical, 15% missile |

| Mount | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|
| on foot | 180 | 124 + 84 | - | 297 | 7 | 30 | - |
| on foot, with Heavy Arrow | 180 | 124 + 142 | - | 380 | 7 | 30 | +80 vs large |
| warhorse | 180 | 124 + 84 | - | 297 | 7 | 30 | - |
| warhorse, with Heavy Arrow | 180 | 124 + 142 | - | 380 | 7 | 30 | +80 vs large |
