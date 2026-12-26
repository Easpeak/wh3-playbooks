# High Elves: shared skills, part 1 of 3

Game: Total War: WARHAMMER III, Vanilla, patch 9.0.6. No mods.
Built: 2026-12-26 by `tools/build_skills.py`. Do not edit by hand, run the script again.
Source: game database tables, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Goes with `skills_high_elves_lords_1.md` to `skills_high_elves_lords_3.md`, `skills_high_elves_heroes.md` and `skills_high_elves_lookup_1.md` to `skills_high_elves_lookup_2.md`.
Checked against totalwarhammerplanner.com (Vanilla 3) on 2026-12-26: 524 of 524 skills identical; 37 of 65 skill trees identical, 28 not on the planner. Includes Gotrek, Felix and Ulrika.
This part: How to read these files to Standard lines.

## How to read these files

- **Points** is the most you can put into a skill: 1, 2 or 3.
- **Effect** with slashes is the total at 1, 2 and 3 points, not the gain per point. `none` means that level does not have it.
- **Rank** or `R8` means available from character rank 8. `auto 10` means free at rank 10, no point needed.
- **Needs** follows the game: "4 points in the group above" means 4 points spent in the row directly above it.
- In **Effect**, `;` separates independent effects. `&` joins stats that share the same units and scope.
- `[U6]` is the exact unit list in `skills_high_elves_lookup_1.md` to `skills_high_elves_lookup_2.md`. It wins over the in-game wording if the two differ.
- `[a]`, `[b]` separate different skills that share one in-game name. The letters are not in the game.
- Round brackets such as (Lord's army) give the scope. A star, as in (own army*), means the game does not print that scope and it comes from the table. No scope means the character only.
- `[T]` means found in the game tables only. `[CHECK]` means the tables and the planner disagree. No mark means both agree.

## Standard lines

Two or more characters share these exact lines.

**Red 1**, used by Alith Anar, Archmage (Beasts), Archmage (Death), Archmage (Fire), Archmage (Fire) (Knights of Caledor), Archmage (Heavens), Archmage (Heavens) (Order of Loremasters), Archmage (High), Archmage (Life), Archmage (Life) (Avelorn), Archmage (Light), Archmage (Metal), Archmage (Shadows), Princess, Princess (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Inspiring Presence 1 |
| Inspiring Presence | Militia Master 3, Bow Master [a] 3, Cavalry Master 3, Vanguard Master 3, Sky Master 3, Master Strategist 3 |
| 6 points in the group above | Loose! 1 |
| Loose! | Immovable Force 1, Favourable Winds 1, Silver Torrent 1, Heart of the Flame 1 |
| 1 point in the group above | Darken the Skies 1 |

**Red 2**, used by Alarielle the Radiant, Sea Lord Aislinn, Teclis, Alastar the White Lion, Prince, Prince (Eataine), Prince (Yvresse)

| Needs | Skills and points |
|---|---|
| - | Inspiring Presence 1 |
| Inspiring Presence | Militia Master 3, Bow Master [a] 3, Cavalry Master 3, Vanguard Master 3, Sky Master 3, Master Strategist 3 |

**Red 2**, used by Alarielle the Radiant, Sea Lord Aislinn, Teclis, Alastar the White Lion, Prince, Prince (Eataine), Prince (Yvresse)

| Needs | Skills and points |
|---|---|
| - | Inspiring Presence 1 |
| Inspiring Presence | Militia Master 3, Bow Master [a] 3, Cavalry Master 3, Vanguard Master 3, Sky Master 3, Master Strategist 3 |
| 6 points in the group above | Rally! 1 |
| Rally! | Immovable Force 1, Favourable Winds 1, Silver Torrent 1, Heart of the Flame 1 |
| 1 point in the group above | Stand Your Ground! 1 |

**Red 3**, used by Sea Helm (High Elf Sea Patrol), Sea Helm (sea_helm)

| Needs | Skills and points |
|---|---|
| - | Naval Discipline [b] 1 |
| Naval Discipline [b] | Militia Master 3, Bow Master [a] 3, Cavalry Master 3, Vanguard Master 3, Sky Master 3, Master Strategist 3 |
| 6 points in the group above | Rally! 1 |
| Rally! | Immovable Force 1, Favourable Winds 1, Silver Torrent 1, Heart of the Flame 1 |
| 1 point in the group above | Stand Your Ground! 1 |

**Blue 1**, used by Alith Anar, Archmage (Beasts), Archmage (Death), Archmage (Fire), Archmage (Fire) (Knights of Caledor), Archmage (Heavens), Archmage (Heavens) (Order of Loremasters), Archmage (High), Archmage (Life), Archmage (Life) (Avelorn), Archmage (Light), Archmage (Metal), Archmage (Shadows), Sea Helm (High Elf Sea Patrol), Sea Helm (sea_helm)

| Needs | Skills and points |
|---|---|
| - | Route Marcher 1 |
| Route Marcher | Iron Disciplinarian 3, Looter 3, Bonded Service 3, Wary 3 |
| 4 points in the group above | Draftmaster [a] 1 |
| Draftmaster [a] | Lightning Strike 3, Quartermaster 3, Elven Healing 3, Ancient Cunning 3 |
| 4 points in the group above | Renowned & Feared 1 |

**Blue 2**, used by Mage (Beasts), Mage (Death), Mage (Death) (Yvresse), Mage (Fire), Mage (Fire) (Order of Loremasters), Mage (Heavens), Mage (Heavens) (Eataine), Mage (High), Mage (Life), Mage (Light), Mage (Light) (Avelorn), Mage (Metal), Mage (Metal) (Knights of Caledor), Mage (Shadows), Mage (Shadows) (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Scouting 3 (R1/5/10), Cleanse Corruption 3 (R1/5/10), Steal Technology 3 (R1/5/10), Wound 3 (R1/5/10), Block Army 3 (R1/5/10), Specialist 3 |

**Blue 3**, used by Eltharion the Grim, Imrik, Teclis, Tyrion, Alastar the White Lion, Prince, Prince (Eataine), Prince (Yvresse), Princess, Princess (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Route Marcher 1 |
| Route Marcher | Iron Disciplinarian 3, Merchant Lord 3, Bonded Service 3, Wary 3 |
| 4 points in the group above | Draftmaster [a] 1 |
| Draftmaster [a] | Lightning Strike 3, Quartermaster 3, Elven Healing 3, Elven Scholar 3 |
| 4 points in the group above | Renowned & Feared 1 |

**Blue 4**, used by Sea Lord Aislinn, Sea Helm (High Elf Sea Patrol)

| Needs | Skills and points |
|---|---|
| - | Route Marcher 1 |
| Route Marcher | Renowned Admiral 3, Ancient Cunning 3, Bonded Service 3, Wary 3 |
| 4 points in the group above | Draftmaster [b] 1 |
| Draftmaster [b] | Lightning Strike 3, Quartermaster 3, Elven Healing 3, Elven Scholar 3 |
| 4 points in the group above | Renowned & Feared 1 |

**Blue 5**, used by Handmaiden of the Everqueen, Handmaiden of the Everqueen (Avelorn), Handmaiden of the Everqueen (High Elf Sea Patrol)

| Needs | Skills and points |
|---|---|
| - | Replenish Troops 3 (R1/5/10), Stimulate Growth 3 (R1/5/10), Damage Building 3 (R1/5/10), Wound 3 (R1/5/10), Hinder Replenishment 3 (R1/5/10), Specialist 3 |

**Blue 6**, used by Loremaster of Hoeth, Loremaster of Hoeth (Knights of Caledor), Loremaster of Hoeth (Order of Loremasters)

| Needs | Skills and points |
|---|---|
| - | Training 3 (R1/5/10), Spread Control 3 (R1/5/10), Damage Walls 3 (R1/5/10), Wound 3 (R1/5/10), Hinder Replenishment 3 (R1/5/10), Specialist 3 |

**Blue 7**, used by Mist Mage, Mist Mage (High Elf Sea Patrol), Mist Mage (Yvresse)

| Needs | Skills and points |
|---|---|
| - | Increase Mobility 3 (R1/5/10), Boost Income 3 (R1/5/10), Damage Walls 3 (R1/5/10), Wound 3 (R1/5/10), Block Army 3 (R1/5/10), Specialist 3 |

**Blue 8**, used by Noble, Noble (Eataine), Noble (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Replenish Troops 3 (R1/5/10), Increase Trade 3 (R1/5/10), Secure Influence 3 (R1/5/10), Assassinate 3 (R1/5/10), Assault Units 3 (R1/5/10), Specialist 3 |

**Yellow 1**, used by Tyrion, Archmage (Beasts), Archmage (Death), Archmage (Fire), Archmage (Fire) (Knights of Caledor), Archmage (Heavens), Archmage (Heavens) (Order of Loremasters), Archmage (High), Archmage (Life), Archmage (Life) (Avelorn), Archmage (Light), Archmage (Metal), Archmage (Shadows), Prince, Prince (Eataine), Prince (Yvresse), Princess, Princess (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Dedicated to Asuryan 1 (R10), Dedicated to Hoeth 1 (R10), Dedicated to Vaul 1 (R10), Dedicated to Kurnous 1 (R10), Dedicated to Isha 1 (R10), Dedicated to Addaioth 1 (R10), Dedicated to Mathlann 1 (R10), Dedicated to Hukon 1 (R10) |

**Yellow 2**, used by Mage (Beasts), Mage (Death), Mage (Death) (Yvresse), Mage (Fire), Mage (Fire) (Order of Loremasters), Mage (Heavens), Mage (Heavens) (Eataine), Mage (High), Mage (Life), Mage (Light), Mage (Light) (Avelorn), Mage (Metal), Mage (Metal) (Knights of Caledor), Mage (Shadows), Mage (Shadows) (Nagarythe), Mist Mage, Mist Mage (High Elf Sea Patrol), Mist Mage (Yvresse)

| Needs | Skills and points |
|---|---|
| - | Focused Mind 1 (R10), Student of the White Tower 1 (R20), Excellent Efficiency 1 (R25) |

**Yellow 3**, used by Mage (Beasts), Mage (Death), Mage (Death) (Yvresse), Mage (Heavens), Mage (Heavens) (Eataine), Mage (High), Mage (Life), Mage (Light), Mage (Light) (Avelorn), Mage (Metal), Mage (Metal) (Knights of Caledor), Mage (Shadows), Mage (Shadows) (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Barded Ithilmar Steed [g] 1 (auto 7), Ithilmar Chariot [a] 1 (auto 14), Lileath's Blessing 1 (R4), Ward of Loec 1 (R8), Ward of Hoeth 1 (R8), Immortality [b] 1 (auto 20), Mentor [b] 3 (R30/40/50) |

**Yellow 4**, used by Archmage (Beasts), Archmage (Death), Archmage (Fire), Archmage (Fire) (Knights of Caledor), Archmage (Heavens), Archmage (Heavens) (Order of Loremasters), Archmage (High), Archmage (Life), Archmage (Life) (Avelorn), Archmage (Light), Archmage (Metal), Archmage (Shadows)

| Needs | Skills and points |
|---|---|
| - | Crackling Potency 1 (R12) |
| Crackling Potency | Absolute Control 1 (R14), Peerless Abjuration 1, Aberrant Sensitivity 1 |
| 2 points in the group above | Scholarly Brilliance 1 |

**Yellow 5**, used by Archmage (Beasts), Archmage (Death), Archmage (Fire), Archmage (Heavens), Archmage (Heavens) (Order of Loremasters), Archmage (High), Archmage (Life), Archmage (Life) (Avelorn), Archmage (Light), Archmage (Metal), Archmage (Shadows)

| Needs | Skills and points |
|---|---|
| - | Barded Ithilmar Steed [d] 1 (auto 11), Ithilmar Chariot [a] 1 (auto 14), Great Eagle [a] 1 (auto 16), Moon Dragon [a] 1 (auto 22), Speed of Asuryan 1 (R4), Greater Ward 1 (R8), Soldiers of Renown 3 (auto 10/20/30), Immortality [a] 1 (auto 20), Mentor [a] 3 (R30/40/50) |

**Yellow 6**, used by Sea Helm (High Elf Sea Patrol), Sea Helm (sea_helm)

| Needs | Skills and points |
|---|---|
| - | War by Wealth 1 (R12), Dedicated to Mathlann 1 (R10), Dedicated to Isha 1 (R10), Dedicated to Addaioth 1 (R10) |
| War by Wealth | High Navigator 1, Unstoppable Force 1 |
| 1 point in the group above | By Order of the Phoenix Court 1 |

**Yellow 7**, used by Sea Helm (High Elf Sea Patrol), Sea Helm (sea_helm)

| Needs | Skills and points |
|---|---|
| - | Revered Tactician 1 (R12) |
| Revered Tactician | Unending Volley 1, Always Prepared 1 |
| 1 point in the group above | Ulthuan's First Line 1 |

**Yellow 8**, used by Sea Helm (High Elf Sea Patrol), Sea Helm (sea_helm)

| Needs | Skills and points |
|---|---|
| - | Trident Techniques 1 |
| Trident Techniques | Valour of Ages 2, Hard to Hit [a] 2, Trident Mastery 2, Indomitable [a] 2 |
| 4 points in the group above | Foe-Seeker 1 |
| Foe-Seeker | Wound-Maker [a] 2, Full Plate Armour [a] 2, Blade Shield [a] 2, Expeditious Endeavour [a] 2 |
| 4 points in the group above | Quicksilver Strike 1 |

**Yellow 9**, used by Sea Helm (High Elf Sea Patrol)

| Needs | Skills and points |
|---|---|
| - | Great Eagle [c] 1 (auto 8), Skycutter Chariot [b] 1 (auto 12), Leviathan Slayer 1 (R9), Ward of Loec 1 (R8), Ward of Hoeth 1 (R8), Immortality [a] 1 (auto 20), Soldiers of Renown 3 (auto 10/20/30), Mentor [a] 3 (R30/40/50) |

**Yellow 10**, used by Prince, Prince (Eataine), Prince (Yvresse)

| Needs | Skills and points |
|---|---|
| - | Barded Ithilmar Steed [a] 1 (auto 7), Great Eagle [b] 1 (auto 12), Griffon 1 (auto 14), Sun Dragon [a] 1 (auto 16), Star Dragon [b] 1 (auto 20), Speed of Asuryan 1 (R4), Ward of Loec 1 (R8), Ward of Hoeth 1 (R8), Soldiers of Renown 3 (auto 10/20/30), Immortality [a] 1 (auto 20), Mentor [a] 3 (R30/40/50) |

**Yellow 11**, used by Prince, Prince (Eataine), Prince (Yvresse)

| Needs | Skills and points |
|---|---|
| - | Regent of the Kingdom 1 (R12) |
| Regent of the Kingdom | Pace-Setter 1, Fortified 1 |
| 2 points in the group above | The Glittering Host 1 |
| The Glittering Host | Vaul's Legacy [a] 1 (R18) |

**Yellow 12**, used by Prince, Prince (Eataine), Prince (Yvresse)

| Needs | Skills and points |
|---|---|
| - | Swordplayer 1 |
| Swordplayer | Valour of Ages 2, Hard to Hit [a] 2, Blade Master [a] 2, Indomitable [a] 2 |
| 4 points in the group above | Foe-Seeker 1 |
| Foe-Seeker | Wound-Maker [a] 2, Full Plate Armour [a] 2, Blade Shield [a] 2, Expeditious Endeavour [a] 2 |
| 4 points in the group above | Deadly Onslaught 1 |

**Yellow 13**, used by Handmaiden of the Everqueen, Handmaiden of the Everqueen (Avelorn), Handmaiden of the Everqueen (High Elf Sea Patrol)

| Needs | Skills and points |
|---|---|
| - | Barded Ithilmar Steed [f] 1 (auto 4), Speed of Asuryan 1 (R4), Ward of Loec 1 (R8), Ward of Hoeth 1 (R8), Favoured of Isha 1 (R16), Immortality [b] 1 (auto 20), Mentor [b] 3 (R30/40/50) |

**Yellow 14**, used by Handmaiden of the Everqueen, Handmaiden of the Everqueen (Avelorn), Handmaiden of the Everqueen (High Elf Sea Patrol)

| Needs | Skills and points |
|---|---|
| - | Diplomat of the Everqueen 1 (R12) |
| Diplomat of the Everqueen | Tactful 1 (R12), Forthcoming 1 (R12) |
| 2 points in the group above | Discreet 1 (R12) |

**Yellow 15**, used by Handmaiden of the Everqueen, Handmaiden of the Everqueen (Avelorn), Handmaiden of the Everqueen (High Elf Sea Patrol)

| Needs | Skills and points |
|---|---|
| - | Protector of the Everqueen 1 (R12) |
| Protector of the Everqueen | Iron Maidens 1 (R12), Guardian [a] 1 (R12) |
| 2 points in the group above | Entangle 1 (R12) |

**Yellow 16**, used by Handmaiden of the Everqueen, Handmaiden of the Everqueen (Avelorn), Handmaiden of the Everqueen (High Elf Sea Patrol)

| Needs | Skills and points |
|---|---|
| - | Lieutenant of the Everqueen 1 (R12) |
| Lieutenant of the Everqueen | Elven Ranger 1 (R12), Bow Master [b] 1 (R12) |
| 2 points in the group above | Hawkish Precision 1 (R12) |

**Yellow 17**, used by Handmaiden of the Everqueen, Handmaiden of the Everqueen (Avelorn), Handmaiden of the Everqueen (High Elf Sea Patrol)

| Needs | Skills and points |
|---|---|
| - | Weapon Master 1 |
| Weapon Master | Valour of Ages 2, Hard to Hit [b] 3, Spear Master 2, Indomitable [b] 3 |
| 4 points in the group above | Foe-Seeker 1 |
| Foe-Seeker | Wound-Maker [b] 3, Full Plate Armour [b] 3, Shield of Avelorn 2, Expeditious Endeavour [b] 3 |
| 4 points in the group above | Colossal Strike 1 |

**Yellow 18**, used by Loremaster of Hoeth, Loremaster of Hoeth (Knights of Caledor), Loremaster of Hoeth (Order of Loremasters)

| Needs | Skills and points |
|---|---|
| - | Speed of Asuryan 1 (R4), Ward of Loec 1 (R8), Ward of Hoeth 1 (R8), Glamour of Hoeth [b] 1 (R14), Immortality [b] 1 (auto 20), Mentor [b] 3 (R30/40/50) |

**Yellow 19**, used by Loremaster of Hoeth, Loremaster of Hoeth (Knights of Caledor), Loremaster of Hoeth (Order of Loremasters)

| Needs | Skills and points |
|---|---|
| - | Deflective Pattern 1 (R10), Chronicler's Wisdom 1 (R10), Sundry Skillset 1 (R10) |

**Yellow 20**, used by Loremaster of Hoeth, Loremaster of Hoeth (Knights of Caledor), Loremaster of Hoeth (Order of Loremasters)

| Needs | Skills and points |
|---|---|
| - | Swordplayer 1 |
| Swordplayer | Valour of Ages 2, Hard to Hit [b] 3, Blade Master [b] 3, Indomitable [b] 3 |
| 4 points in the group above | Foe-Seeker 1 |
| Foe-Seeker | Wound-Maker [b] 3, Full Plate Armour [b] 3, Blade Shield [b] 3, Expeditious Endeavour [b] 3 |
| 4 points in the group above | Student of Hoeth 1 |

**Yellow 21**, used by Loremaster of Hoeth, Loremaster of Hoeth (Knights of Caledor), Loremaster of Hoeth (Order of Loremasters)

| Needs | Skills and points |
|---|---|
| - | Shem's Burning Gaze 2 |
| Shem's Burning Gaze | Wyssan's Wildform [b] 3, Earth Blood [b] 3, Harmonic Convergence [b] 3, Spirit Leech [b] 3, Melkoth's Mystifying Miasma [b] 3 |
| 4 points in the group above | Evasion 1 |
| Evasion | Life-Leeching 1, Metalshifting 1, Earthing 1, Magical Reserves 1 |

**Yellow 22**, used by Mist Mage, Mist Mage (High Elf Sea Patrol), Mist Mage (Yvresse)

| Needs | Skills and points |
|---|---|
| - | Great Eagle [d] 1 (auto 10), Skycutter Chariot [c] 1 (auto 14), Lileath's Blessing 1 (R4), Ward of Loec 1 (R8), Ward of Hoeth 1 (R8), Immortality [b] 1 (auto 20), Mentor [b] 3 (R30/40/50) |

**Yellow 23**, used by Mist Mage, Mist Mage (High Elf Sea Patrol), Mist Mage (Yvresse)

| Needs | Skills and points |
|---|---|
| - | Envelop in Mist 1 (R12) |
| Envelop in Mist | From the Fog 1, Supernatural Mist 1 |
| 1 point in the group above | Cloak of Dew 1 |

**Yellow 24**, used by Mist Mage, Mist Mage (High Elf Sea Patrol), Mist Mage (Yvresse)

| Needs | Skills and points |
|---|---|
| - | Mathlann's Spite 2 |
| Mathlann's Spite | Obscuring Haze 1, Ladrielle's Shroud 3, Flensing Haar 3, Walk Between Worlds 3 |
| 4 points in the group above | Evasion 1 |
| Evasion | Mistress of the Deeps 2, The Writhing Mist 3, Earthing 1, Magical Reserves 1 |
| 4 points in the group above | Arcane Conduit 1 |

**Yellow 25**, used by Noble, Noble (Eataine), Noble (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Barded Ithilmar Steed [a] 1 (auto 7), Great Eagle [b] 1 (auto 12), Ithilmar Chariot [c] 1 (auto 12), Speed of Asuryan 1 (R4), Ward of Loec 1 (R8), Ward of Hoeth 1 (R8), Immortality [b] 1 (auto 20), Mentor [b] 3 (R30/40/50) |

**Yellow 26**, used by Noble, Noble (Eataine), Noble (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Guardian [b] 1 (R14), Magical Heirlooms 1 (R14), Spirited Presence 1 (R14) |
| Guardian [b] | Keen Mind 1 |
| Magical Heirlooms | Courageous Lineage 1 |
| Spirited Presence | Sense of Duty 1 |

**Yellow 27**, used by Noble, Noble (Eataine), Noble (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Blade Stewardship 1 (R8), Reins Stewardship 1 (R8), Sky Stewardship 1 (R8), Knowledge of High Elf Affairs 1 (R10), Knowledge of Man's Affairs 1 (R10), Knowledge of Lizardmen Affairs 1 (R10) |

**Yellow 28**, used by Noble, Noble (Eataine), Noble (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Weapon Master 1 |
| Weapon Master | Valour of Ages 2, Hard to Hit [b] 3, Blade Master [b] 3, Indomitable [b] 3 |
| 4 points in the group above | Foe-Seeker 1 |
| Foe-Seeker | Wound-Maker [b] 3, Full Plate Armour [b] 3, Blade Shield [b] 3, Expeditious Endeavour [b] 3 |
| 4 points in the group above | Colossal Strike 1 |

**Yellow 29**, used by Archmage (Fire), Archmage (Fire) (Knights of Caledor)

| Needs | Skills and points |
|---|---|
| - | Fireball 2 |
| Fireball | Cascading Fire-Cloak [b] 1, Kindleflame 1, Flaming Sword of Rhuin [a] 2, The Burning Head [a] 2 |
| 4 points in the group above | Potential Energy 1 |
| Potential Energy | Piercing Bolts of Burning [a] 2, Flame Storm [a] 2, Earthing 1, Magical Reserves 1 |
| 4 points in the group above | Greater Arcane Conduit 1 |

**Yellow 30**, used by Archmage (Heavens), Archmage (Heavens) (Order of Loremasters)

| Needs | Skills and points |
|---|---|
| - | Harmonic Convergence [a] 2 |
| Harmonic Convergence [a] | Roiling Skies 1, Wind Blast [a] 2, Curse of the Midnight Wind [a] 2, Urannon's Thunderbolt [a] 2 |
| 4 points in the group above | Potential Energy 1 |
| Potential Energy | Comet of Casandora [a] 2, Chain Lightning [a] 1, Earthing 1, Magical Reserves 1 |
| 4 points in the group above | Greater Arcane Conduit 1 |

**Yellow 31**, used by Archmage (Life), Archmage (Life) (Avelorn)

| Needs | Skills and points |
|---|---|
| - | Awakening of the Wood 2 |
| Awakening of the Wood | Life Bloom 1, Earth Blood [a] 2, Flesh to Stone [a] 2, Shield of Thorns [a] 2 |
| 4 points in the group above | Potential Energy 1 |
| Potential Energy | Regrowth [a] 2, The Dwellers Below [a] 2, Earthing 1, Magical Reserves 1 |
| 4 points in the group above | Greater Arcane Conduit 1 |

**Yellow 32**, used by Princess, Princess (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Barded Ithilmar Steed [e] 1 (auto 4), Great Eagle [b] 1 (auto 12), Griffon 1 (auto 14), Moon Dragon [b] 1 (auto 16), Star Dragon [b] 1 (auto 20), Speed of Asuryan 1 (R4), Ward of Loec 1 (R8), Ward of Hoeth 1 (R8), Soldiers of Renown 3 (auto 10/20/30), Immortality [a] 1 (auto 20), Mentor [a] 3 (R30/40/50) |

**Yellow 33**, used by Princess, Princess (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Regent of the Kingdom 1 (R12) |
| Regent of the Kingdom | Informed 1, Unmatched Swiftness 1 |
| 2 points in the group above | Master Archer 1 |
| Master Archer | Vaul's Legacy [b] 1 (R18) |

**Yellow 34**, used by Princess, Princess (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Seeking Arrows 1 |
| Seeking Arrows | Valour of Ages 2, Deadeye 2, Blade Master [a] 2, Indomitable [a] 2 |
| 4 points in the group above | Foe-Seeker 1 |
| Foe-Seeker | Wound-Maker [a] 2, Full Plate Armour [a] 2, Piercing Shots 2, Expeditious Endeavour [a] 2 |
| 4 points in the group above | Volley of High Arrows 1 |

**Yellow 35**, used by Mage (Death), Mage (Death) (Yvresse)

| Needs | Skills and points |
|---|---|
| - | Spirit Leech [a] 2 |
| Spirit Leech [a] | Life-Leeching 1, Aspect of the Dread Knight [b] 3, Soulblight [b] 3, Doom & Darkness [b] 3 |
| 4 points in the group above | Evasion 1 |
| Evasion | The Fate of Bjuna [b] 2, The Purple Sun of Xereus [b] 3, Earthing 1, Magical Reserves 1 |
| 4 points in the group above | Arcane Conduit 1 |

**Yellow 36**, used by Mage (Fire), Mage (Fire) (Order of Loremasters)

| Needs | Skills and points |
|---|---|
| - | Barded Ithilmar Steed [g] 1 (auto 7), Ithilmar Chariot [a] 1 (auto 14), Sun Dragon [b] 1 (auto 22), Lileath's Blessing 1 (R4), Ward of Loec 1 (R8), Ward of Hoeth 1 (R8), Immortality [b] 1 (auto 20), Mentor [b] 3 (R30/40/50) |

**Yellow 37**, used by Mage (Fire), Mage (Fire) (Order of Loremasters)

| Needs | Skills and points |
|---|---|
| - | Fireball 2 |
| Fireball | Cascading Fire-Cloak [c] 2, Kindleflame 1, Flaming Sword of Rhuin [b] 3, The Burning Head [b] 3 |
| 4 points in the group above | Evasion 1 |
| Evasion | Piercing Bolts of Burning [b] 3, Flame Storm [b] 3, Earthing 1, Magical Reserves 1 |
| 4 points in the group above | Arcane Conduit 1 |

**Yellow 38**, used by Mage (Heavens), Mage (Heavens) (Eataine)

| Needs | Skills and points |
|---|---|
| - | Harmonic Convergence [a] 2 |
| Harmonic Convergence [a] | Roiling Skies 1, Wind Blast [b] 3, Curse of the Midnight Wind [b] 3, Urannon's Thunderbolt [b] 3 |
| 4 points in the group above | Evasion 1 |
| Evasion | Comet of Casandora [b] 3, Chain Lightning [b] 2, Earthing 1, Magical Reserves 1 |
| 4 points in the group above | Arcane Conduit 1 |

**Yellow 39**, used by Mage (Light), Mage (Light) (Avelorn)

| Needs | Skills and points |
|---|---|
| - | Shem's Burning Gaze 2 |
| Shem's Burning Gaze | Exorcism 1, Pha's Protection [b] 3, Light of Battle [b] 3, Net of Amyntok [b] 3 |
| 4 points in the group above | Evasion 1 |
| Evasion | Banishment [b] 3, Birona's Timewarp [b] 3, Earthing 1, Magical Reserves 1 |
| 4 points in the group above | Arcane Conduit 1 |

**Yellow 40**, used by Mage (Metal), Mage (Metal) (Knights of Caledor)

| Needs | Skills and points |
|---|---|
| - | Searing Doom 2 |
| Searing Doom | Plague of Rust [b] 3, Metalshifting 1, Glittering Robe [b] 3, Gehenna's Golden Hounds [b] 3 |
| 4 points in the group above | Evasion 1 |
| Evasion | Transmutation of Lead [b] 3, Final Transmutation [b] 3, Earthing 1, Magical Reserves 1 |
| 4 points in the group above | Arcane Conduit 1 |

**Yellow 41**, used by Mage (Shadows), Mage (Shadows) (Nagarythe)

| Needs | Skills and points |
|---|---|
| - | Melkoth's Mystifying Miasma [a] 2 |
| Melkoth's Mystifying Miasma [a] | Smoke & Mirrors 1, The Enfeebling Foe [b] 3, The Withering [b] 3, The Penumbral Pendulum [b] 3 |
| 4 points in the group above | Evasion 1 |
| Evasion | Pit of Shades [b] 3, Okkam's Mindrazor [b] 3, Earthing 1, Magical Reserves 1 |
| 4 points in the group above | Arcane Conduit 1 |
