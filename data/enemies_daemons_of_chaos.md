# Daemons of Chaos as an opponent

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_enemies.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Base values on Ultra unit size, before skills, technologies, items, difficulty and rank. Damage is normal + armour piercing. Roster: the custom battle list of the race.
Compared on 2026-12-26 with twwstats.com (Patch 9.0.6): no mark = the site has the same raw values, `[CHECK]` = it has other values, `[T]` = not on the site.
Bonus vs = melee attacks only. Shots: range, damage of one projectile, explosion, strength of one model per 10 s, bonus of the shot. A shot can aim at flying units if nothing else stands there. Abilities stand here by name only: do not state numbers for them. Siege Attacker = can attack city gates, so a siege battle can start at once, without siege towers or rams.
Flaming attacks, in the words of the game: a unit that is on fire heals at half the usual rate.

## Resistances at a glance

Base values. A minus is a weakness. Every unit, lord and hero of the tables below is counted.

- physical: 20% Arcalux, Prince of Fury, Be'lakor, Caress, the Darkling Prince, Chaos Furies, Daemon Prince, Red Ulgor, Prince of Slaughter, Zarrivyk, Feathered-Prince; 10% Grand Vomitus, Prince of Buboes
- missile: 25% Be'lakor
- spell: 35% Red Ulgor, Prince of Slaughter
- fire: none
- ward: none
- Regeneration: none

## Settlement tier a unit needs

The lowest tier of an ordinary building that gives the unit. Landmarks, ships and buildings of single factions count only where a line says so. It shows what can stand in a late army, not what the AI recruits. `[T]`: only the game tables.

- any settlement: Chaos Furies

## Units

| Unit | Type | Models | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chaos Furies | monstrous infantry | 60 | 5280 | 25 | 0% | 50 | 110 flying | 36 | 18 | 24 | 32 + 12 magical | - | 20% physical | - | Can Fly, Causes Fear, Daemonic, Vanguard Deployment, Banished!, Daemonic Instability |

## Lords and heroes

Without skills and items. Mount: - is the version without a mount to choose.

| Name | Mount | Type | Health | Armour | Block | Leadership | Speed | Melee attack | Melee defence | Charge | Weapon damage | Bonus vs | Resistance | Shots | Attributes and abilities |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arcalux, Prince of Fury | - | lord | 8288 | 30 | 0% | 70 | 80 flying | 50 | 45 | 40 | 180 + 270 magical | - | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker |
| Be'lakor | - | lord | 9304 | 45 | 0% | 90 | 90 flying | 70 | 55 | 55 | 150 + 350 magical | - | 20% physical, 25% missile | - | Can Fly, Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Banished!, Daemonic Instability |
| Caress, the Darkling Prince | - | lord | 7828 | 50 | 30% | 80 | 80 flying | 50 | 60 | 35 | 115 + 355 magical | +25 large | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Devastating Flanker, Encourage, Mark of Slaanesh, Siege Attacker |
| Daemon Prince | - | lord | 8588 | 20 | 0% | 70 | 80 flying | 55 | 45 | 40 | 180 + 270 magical | - | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Encourage, Siege Attacker, Arcane Mirth, Banished!, Cloud of Flies, Copious Vomit, Daemonic Instability, Frenzy, Gorefeast, Hidden in Time, Pestilent Breath, Slime Trail, Swarm of Flies |
| Grand Vomitus, Prince of Buboes | - | lord | 9588 | 60 | 0% | 70 | 80 flying | 45 | 55 | 30 | 90 + 280 magical | +25 infantry | 10% physical | - | Causes Fear, Causes Terror, Daemonic, Encourage, Mark of Nurgle, Siege Attacker |
| Red Ulgor, Prince of Slaughter | - | lord | 8588 | 90 | 0% | 80 | 80 flying | 50 | 50 | 50 | 150 + 365 magical flaming | +25 large | 20% physical, 35% spell | - | Causes Fear, Causes Terror, Daemonic, Encourage, Mark of Khorne, Siege Attacker |
| Zarrivyk, Feathered-Prince | - | lord | 7728 | 50 | 0% | 80 | 80 flying | 45 | 45 | 30 | 135 + 295 magical flaming | - | 20% physical | - | Causes Fear, Causes Terror, Daemonic, Encourage, Mark of Tzeentch, Siege Attacker |

## Units shared with other races

Their numbers are in the file of the other race.

- `enemies_khorne.md`: Blood Shrine of Khorne, Bloodcrushers of Khorne, Bloodletters of Khorne, Bloodreaper, Bloodthirster, Chaos Furies (Khorne), Exalted Bloodletters of Khorne, Exalted Bloodthirster, Flesh Hounds of Khorne, Hellforged Bellowers (Skullcannon), Hellforged Host (Exalted Bloodletters of Khorne), Herald of Khorne, Heralds of Khorne's Fury (Bloodcrushers of Khorne), Hounds of the Blood Hunt (Flesh Hounds of Khorne), Karanak, Khorne's Bloody Fist (Bloodthirster), Skullcannon, Soul Grinder of Khorne
- `enemies_nurgle.md`: Barons of the Bog (Pox Riders of Nurgle), Beast of Nurgle, Chaos Furies (Nurgle), Exalted Great Unclean One (Death), Exalted Great Unclean One (Nurgle), Exalted Plaguebearers of Nurgle, Festering Stooges (Exalted Plaguebearers of Nurgle), Great Unclean One, Herald of Nurgle (Death), Herald of Nurgle (Nurgle), Noxbringer (Soul Grinder of Nurgle), Nurglings, Plague Drones of Nurgle, Plague Drones of Nurgle (Death's Heads), Plague Toads of Nurgle, Plaguebearers of Nurgle, Plagueridden (Death), Plagueridden (Nurgle), Pox Riders of Nurgle, Rot Flies, Soul Grinder of Nurgle, The Angels of Decay (Plague Drones, Death's Heads), The Frolickers Bubonic (Nurglings), Uncle Furuncle (Great Unclean One)
- `enemies_slaanesh.md`: Alluress (Shadows), Alluress (Slaanesh), Bringers of Beguilement (Exalted Daemonettes of Slaanesh), Chaos Furies (Slaanesh), Daemonettes of Slaanesh, Eternal Entourage (Heartseekers of Slaanesh), Exalted Daemonettes of Slaanesh, Exalted Keeper of Secrets (Shadows), Exalted Keeper of Secrets (Slaanesh), Exalted Seeker Chariot, Fiends of Slaanesh, Heartseekers of Slaanesh, Hellflayers, Herald of Slaanesh (Shadows), Herald of Slaanesh (Slaanesh), Heralds of Excess (Seeker Chariots), Keeper of Secrets, Pleasureseekers, Seeker Chariots, Seekers of Slaanesh, Soul Grinder of Slaanesh, The Marquis of Masochism (Keeper of Secrets)
- `enemies_tzeentch.md`: Blazing Squealers (Exalted Pink Horrors of Tzeentch), Blue Horrors of Tzeentch, Burning Chariot of Tzeentch, Changebringers, Chaos Furies (Tzeentch), Exalted Flamer of Tzeentch, Exalted Lord of Change (Metal), Exalted Lord of Change (Tzeentch), Exalted Pink Horrors of Tzeentch, Flamers of Tzeentch, Herald of Tzeentch (Metal), Herald of Tzeentch (Tzeentch), Iridescent Horror (Metal), Iridescent Horror (Tzeentch), Lord of Change, Pink Horrors of Tzeentch, Screamers of Tzeentch, Shrieking Skyrays (Screamers of Tzeentch), Soul Grinder of Tzeentch, The Blue Scribes, The Chromatic Abominations (Blue Horrors of Tzeentch), The Golden Griffin of Theurgy (Lord of Change), The Sourguts (Pink Horrors of Tzeentch)
- `enemies_warriors_of_chaos_1.md` and `enemies_warriors_of_chaos_2.md`: Daemon Prince, Daemon Prince of Khorne, Daemon Prince of Nurgle, Daemon Prince of Slaanesh, Daemon Prince of Tzeentch
