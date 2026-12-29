# High Elves: special units

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_data.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
All numbers are base values on Ultra unit size, before skills, technologies, difficulty and rank. Damage is normal + armour piercing.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values for this unit, `[T]` = not on the site, `[CHECK]` = the site has another value. Health and strength per 10 seconds are worked out from those values with the formulas of the site.

## Regiments of Renown

Rank = the character rank the tables ask for before the regiment can be hired.

| Unit | Cost | Upkeep | Rank |
|---|---|---|---|
| Company of the Kalendirian (Ship's Company) | 625 | 156 | 2 |
| The Scions of Mathlann (Spearmen) | 800 | 200 | 10 |
| The Puremane Company (White Lions of Chrace) | 1000 | 250 | 20 |
| Keepers of the Flame (Phoenix Guard) | 1500 | 375 | 26 |
| Blades of Hoeth (Swordmasters of Hoeth) | 1600 | 400 | 25 |
| Talons of Tor Caleda (Archers, Light Armour) | 675 | 169 | 10 |
| The Storm Riders (Lothern Sea Guard) | 800 | 200 | 16 |
| The Grey (Shadow Warriors) | 1050 | 263 | 23 |
| Everqueen's Court Guards (Sisters of Avelorn) | 1300 | 325 | 26 |
| The Fireborn (Dragon Princes) | 1850 | 462 | 30 |
| Heralds of the Wind (Ellyrian Reavers, Bows) | 800 | 200 | 13 |
| Sons of Kalagan (Lothern Skycutter) | 1300 | 325 | no rank in the tables |
| Rahagra's Pride (War Lions of Chrace) | 1050 | 263 | 20 |
| Bruwor, Protector of Life | 0 | 500 | 0 |
| Gordinar, Champion of the Flame | 0 | 475 | 0 |
| Lamoureux the Frozen Breath | 0 | 550 | 0 |
| Shackolot the Calamity | 0 | 575 | 0 |
| Ymwrath the Eternal | 0 | 650 | 0 |
| Gordinar, Champion of the Flame | 2000 | 425 | no rank in the tables |
| Bruwor, Protector of Life | 2100 | 450 | no rank in the tables |
| Shackolot the Calamity | 2200 | 525 | no rank in the tables |
| Omen of Asuryan (Arcane Phoenix) | 2250 | 562 | 30 |
| Lamoureux the Frozen Breath | 2300 | 500 | no rank in the tables |
| Silak One-eye (Merwyrm) | 3000 | 725 | 24 |
| Ymwrath the Eternal | 3400 | 600 | no rank in the tables |

### Numbers

| Unit | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Company of the Kalendirian (Ship's Company) | 120 | 7560 | 30 | 0% | 75 | 33 | 36 | 23 | 18 | 10 + 20 | - | - |
| The Scions of Mathlann (Spearmen) | 120 | 7560 | 40 | 55% | 80 | 33 | 27 | 48 | 4 | 19 + 6 | +15 large | - |
| The Puremane Company (White Lions of Chrace) | 100 | 8000 | 90 | 0% | 85 | 33 | 45 | 36 | 18 | 9 + 25 | - | 30% missile |
| Keepers of the Flame (Phoenix Guard) | 100 | 8400 | 110 | 0% | 100 | 33 | 48 | 50 | 10 | 12 + 28 magical | +20 large | 30% physical |
| Blades of Hoeth (Swordmasters of Hoeth) | 100 | 8400 | 100 | 30% | 90 | 33 | 57 | 45 | 28 | 12 + 28 magical | +14 infantry | 25% spell |
| Talons of Tor Caleda (Archers, Light Armour) | 90 | 5670 | 40 | 0% | 70 | 36 | 22 | 24 | 4 | 19 + 5 | - | 30% fire |
| The Storm Riders (Lothern Sea Guard) | 90 | 6120 | 40 | 0% | 80 | 36 | 29 | 41 | 4 | 20 + 8 | +16 large | - |
| The Grey (Shadow Warriors) | 80 | 6400 | 30 | 0% | 82 | 40 | 45 | 29 | 10 | 22 + 10 | - | - |
| Everqueen's Court Guards (Sisters of Avelorn) | 80 | 6720 | 40 | 0% | 92 | 36 | 45 | 48 | 7 | 22 + 10 | - | - |
| The Fireborn (Dragon Princes) | 60 | 6840 | 120 | 35% | 95 | 84 | 45 | 41 | 80 | 13 + 31 flaming | +15 large | 20% physical, 35% fire |
| Heralds of the Wind (Ellyrian Reavers, Bows) | 60 | 5520 | 40 | 0% | 74 | 105 | 38 | 31 | 40 | 21 + 7 | - | - |
| Sons of Kalagan (Lothern Skycutter) | 8 | 6560 | 80 | 0% | 80 | 90 flying | 44 | 38 | 75 | 45 + 22 | +15 large | - |
| Rahagra's Pride (War Lions of Chrace) | 24 | 6336 | 35 | 0% | 65 | 82 | 43 | 38 | 40 | 16 + 34 | +12 infantry | 30% missile |
| Bruwor, Protector of Life | 1 | 8408 | 80 | 0% | 70 | 95 flying | 46 | 48 | 60 | 165 + 315 magical | +10 infantry | 20% physical, 25% missile |
| Gordinar, Champion of the Flame | 1 | 8460 | 80 | 0% | 80 | 100 flying | 52 | 50 | 65 | 155 + 340 | - | 25% missile, 40% fire |
| Lamoureux the Frozen Breath | 1 | 9904 | 85 | 0% | 85 | 95 flying | 50 | 56 | 55 | 170 + 380 | - | 25% missile |
| Shackolot the Calamity | 1 | 10824 | 100 | 0% | 80 | 95 flying | 54 | 56 | 50 | 180 + 400 | - | 25% missile |
| Ymwrath the Eternal | 1 | 11166 | 110 | 0% | 90 | 85 flying | 80 | 64 | 55 | 200 + 490 | +20 large | 25% missile |
| Gordinar, Champion of the Flame [T] | 1 | 13848 | 80 | 0% | 80 | 95 flying | 72 | 60 | 70 | 280 + 340 | +25 infantry | 20% physical, 25% missile, 10% spell, 40% fire |
| Bruwor, Protector of Life [T] | 1 | 13468 | 80 | 0% | 70 | 95 flying | 65 | 58 | 72 | 250 + 290 magical | +25 infantry | 45% physical, 25% missile, 10% spell |
| Shackolot the Calamity [T] | 1 | 14868 | 100 | 0% | 80 | 95 flying | 68 | 62 | 70 | 300 + 400 | +25 infantry | 20% physical, 25% missile, 70% spell, 10% fire |
| Omen of Asuryan (Arcane Phoenix) | 1 | 6898 | 50 | 0% | 100 | 120 flying | 57 | 50 | 58 | 140 + 320 magical flaming | - | 20% physical, 40% fire |
| Lamoureux the Frozen Breath [T] | 1 | 14278 | 85 | 0% | 85 | 95 flying | 64 | 68 | 74 | 320 + 380 | +25 infantry | 20% physical, 70% missile, 10% spell, 10% fire |
| Silak One-eye (Merwyrm) | 1 | 12600 | 70 | 0% | 80 | 75 | 71 | 48 | 42 | 275 + 425 | +30 large | 25% missile |
| Ymwrath the Eternal [T] | 1 | 15308 | 110 | 0% | 90 | 95 flying | 88 | 76 | 78 | 380 + 490 | +20 large, +40 infantry | 25% ward |

| Unit | Shot | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|---|
| Talons of Tor Caleda (Archers, Light Armour) | standard | 180 | 18 + 3 | - | 23 | 9 | 24 | flaming |
| The Storm Riders (Lothern Sea Guard) | standard | 165 | 15 + 4 | - | 21 | 9 | 22 | - |
| The Grey (Shadow Warriors) | standard | 180 | 18 + 4 | - | 24 | 9 | 20 | - |
| Everqueen's Court Guards (Sisters of Avelorn) | standard | 180 | 4 + 18 | - | 27 | 8.2 | 22 | magical, flaming |
| Heralds of the Wind (Ellyrian Reavers, Bows) | standard | 140 | 16 + 3 | - | 21 | 9 | 18 | - |

### Attributes and abilities

| Unit | Attributes | Abilities |
|---|---|---|
| Company of the Kalendirian (Ship's Company) | Hide (forest), Immune to Psychology | Martial Mastery, Naval Discipline |
| The Scions of Mathlann (Spearmen) | Charge Reflection, Expert Charge Defence, Hide (forest) | Aura of Protection, Martial Prowess |
| The Puremane Company (White Lions of Chrace) | Hide (forest), Woodsman | Guardian, Martial Prowess |
| Keepers of the Flame (Phoenix Guard) | Causes Fear, Charge Reflection, Expert Charge Defence, Hide (forest), Immune to Contact Effects, Immune to Psychology | Martial Mastery |
| Blades of Hoeth (Swordmasters of Hoeth) | Hide (forest) | Guardian, Martial Mastery |
| Talons of Tor Caleda (Archers, Light Armour) | Hide (forest) | Martial Mastery |
| The Storm Riders (Lothern Sea Guard) | Causes Fear, Charge Defence vs. Large, Charge Reflection, Fire Whilst Moving, Hide (forest), Vanguard Deployment | Martial Prowess |
| The Grey (Shadow Warriors) | Fire Whilst Moving, Snipe, Stalk, Vanguard Deployment | Loec's Shroud, Martial Prowess |
| Everqueen's Court Guards (Sisters of Avelorn) | Encourage, Hide (forest) | Banner of Avelorn, Martial Prowess |
| The Fireborn (Dragon Princes) | Hide (forest) | Martial Mastery |
| Heralds of the Wind (Ellyrian Reavers, Bows) | Fire Whilst Moving, Hide (forest), Vanguard Deployment | Martial Prowess |
| Sons of Kalagan (Lothern Skycutter) | - | - |
| Rahagra's Pride (War Lions of Chrace) | Causes Fear, Hide (forest), Strider | Mighty Roar |
| Bruwor, Protector of Life | Can Fly, Causes Fear, Causes Terror, Hide (forest), Siege Attacker | Soporific Breath |
| Gordinar, Champion of the Flame | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Vanguard Deployment | Gordinar's Dragon Breath, Rebirth |
| Lamoureux the Frozen Breath | Can Fly, Causes Fear, Causes Terror, Encourage, Siege Attacker | Frost Breath, The Chilling Aura |
| Shackolot the Calamity | Can Fly, Causes Fear, Causes Terror, Siege Attacker | Shackolot's Noxious Breath |
| Ymwrath the Eternal | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Unbreakable | Primal Rage, Star Dragon's Breath |
| Gordinar, Champion of the Flame | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Unbreakable | Gordinar's Dragon Breath, Rebirth |
| Bruwor, Protector of Life | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Unbreakable | Regeneration |
| Shackolot the Calamity | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Unbreakable | Shackolot's Noxious Breath |
| Omen of Asuryan (Arcane Phoenix) | Can Fly, Causes Fear, Causes Terror | Attuned to Magic, Emberstorm, Fiery Rebirth, Omen of Hope |
| Lamoureux the Frozen Breath | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Unbreakable | Frost Breath, The Chilling Aura |
| Silak One-eye (Merwyrm) | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker | Abyssal Cloak, Enfeebling Cold, Regeneration |
| Ymwrath the Eternal | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Unbreakable | Star Dragon's Breath |

## Other units in the tables

No High Elf building recruits these: summoned units, units from missions, rites, quests or allies.

### Numbers

| Unit | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Militia | 90 | 2160 | 15 | 0% | 60 | 36 | 12 | 8 | 4 | 12 + 5 | - | - |
| Gate Guard | 90 | 6120 | 50 | 0% | 72 | 33 | 28 | 32 | 4 | 21 + 9 | +16 large | - |
| Oceanids | 8 | 4720 | 0 | 0% | 65 | 54 | 24 | 55 | 16 | 64 + 31 | +14 infantry | 30% physical, 20% missile, 20% fire |
| Oceanids | 16 | 9440 | 0 | 0% | 65 | 54 | 24 | 55 | 16 | 64 + 31 | +14 infantry | 30% physical, 20% missile, 20% fire |
| Great Eagle | 1 | 4663 | 30 | 0% | 60 | 110 flying | 44 | 30 | 62 | 234 + 156 | - | - |
| Rhuagh [T] | 1 | 13848 | 80 | 0% | 80 | 95 flying | 72 | 60 | 70 | 280 + 340 | +25 infantry | 20% physical, 25% missile, 10% spell, 40% fire |
| Forest Dragon | 1 | 7508 | 60 | 0% | 65 | 95 flying | 46 | 38 | 60 | 135 + 305 magical | - | 20% physical, 25% missile |
| Merwyrm | 1 | 12600 | 70 | 0% | 70 | 75 | 59 | 38 | 42 | 275 + 425 | +30 large | 25% missile |

| Unit | Shot | Range | Damage | Explosion | Strength per 10 s | Reload s | Ammo | Notes |
|---|---|---|---|---|---|---|---|---|
| Gate Guard | standard | 180 | 16 + 3 | - | 17 | 11 | 22 | - |

### Attributes and abilities

| Unit | Attributes | Abilities |
|---|---|---|
| Militia | Hide (forest) | - |
| Gate Guard | Charge Defence vs. Large, Charge Reflection, Hide (forest) | Martial Prowess |
| Oceanids | Causes Fear, Elemental, Hide (forest), Immune to Contact Effects, Perfect Vigour, Strider | Elemental Instability, Fade Away!, Unbinding |
| Oceanids | Causes Fear, Elemental, Hide (forest), Immune to Contact Effects, Perfect Vigour, Strider | Elemental Instability, Fade Away!, Unbinding |
| Great Eagle | Can Fly, Causes Fear | Unbinding |
| Rhuagh | Can Fly, Causes Fear, Causes Terror, Siege Attacker, Unbreakable | Flaming Sword of Rhuin, Kindleflame, Sun Dragon's Breath |
| Forest Dragon | Can Fly, Causes Fear, Causes Terror, Siege Attacker | Soporific Breath |
| Merwyrm | Causes Fear, Causes Terror, Siege Attacker, Wallbreaker | Abyssal Cloak, Regeneration, Unbinding |
