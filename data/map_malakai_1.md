# The land around Kraka Drak, start of Masters of Innovation, part 1

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-28 by `tools/build_map.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Every settlement up to 585 from Kraka Drak, nearest first. 352 settlements.
Distance = straight line on the campaign map, with the whole map 1374 wide. It is not a number of turns: mountains, seas and roads are not in it. x grows to the east, y to the south.
Climate = for Masters of Innovation. Suitable has no penalty. What the others cost stands in `factions_dwarfs.md`.
Walls = can the main settlement building give walls? It does so only in a province capital, and never in Wood Elf, Ogre or Norscan homeland. A garrison building such as Guard Hall adds defenders, but the battle stays unwalled. Special settlements with a chain of their own: see the landmarks files.
Neighbours = regions that touch, some across water. Few neighbours means few ways in, so a settlement that is easier to hold. Which of them are enemies changes during a campaign.
Climate, owner, walls: game files, `[T]`. Position, neighbours, resource: https://twdatabase.com/map, patch 9.0.4, read 2026-12-26, `[T]`. The list of settlements is the same in both patches.
Landmarks: names only, the numbers stand in the landmarks files.
Part 1 of 3: `map_malakai_1.md`, `map_malakai_2.md`, `map_malakai_3.md`.

| Settlement | Province | Distance and direction | x y | Climate | Walls | Resource | Landmarks for this race | Owner on turn 1 | Neighbours |
|---|---|---|---|---|---|---|---|---|---|
| Kraka Drak (capital) | Gianthome Mountains | start | 710 149 | Mountain, suitable | yes | Gemstones | The Silver Hall | Masters of Innovation | 3: Lair of the Troll King, Sjoktraken, Winter Pyre |
| Sjoktraken | Gianthome Mountains | 23 SE | 727 165 | Frozen, suitable | no, minor | - | - | Maggoth Kin | 6: Frozen Landing, Hell Pit, Kraka Drak, Lair of the Troll King, Praag, Yetchitch |
| Lair of the Troll King | Gianthome Mountains | 30 SW | 688 170 | Mountain, suitable | no, minor | - | - | Maggoth Kin | 6: Fort Straghov, Hell Pit, Kraka Drak, Sjoktraken, The Tower of Khrakk, Winter Pyre |
| Hell Pit (capital) | Black Blood Pass | 39 S | 706 188 | Wasteland, suitable | yes | Exotic Animals | - | Clan Moulder | 5: Fort Ostrosk, Fort Straghov, Lair of the Troll King, Praag, Sjoktraken |
| Winter Pyre | Mountains of Hel | 42 NW | 679 121 | Frozen, suitable | no, minor | - | - | Aesling | 4: Altar of Spawns, Kraka Drak, Lair of the Troll King, The Tower of Khrakk |
| The Tower of Torment | Bloodfire Falls | 54 E | 761 130 | Frozen, suitable | no, minor | - | - | Bloody Sword | 4: Monolith of Bubonicus, Monolith of Festerlung, Port of Secrets, The Howling Citadel |
| Fort Straghov | Troll Country | 57 SW | 671 190 | Frozen, suitable | no, minor | - | - | Druzhina Enclave | 5: Fort Ostrosk, Hell Pit, Lair of the Troll King, The Tower of Khrakk, Zoishenk |
| Frozen Landing | Goromadny Mountains | 57 SE | 762 173 | Frozen, suitable | no, minor | - | - | nobody (ruins) | 3: Sjoktraken, Temple of Heimkel, Yetchitch |
| Yetchitch | Eastern Oblast | 60 SE | 743 199 | Frozen, suitable | no, minor | - | - | nobody (ruins) | 5: Frozen Landing, Praag, Sjoktraken, Temple of Heimkel, Volksgrad |
| Altar of Spawns | Mountains of Hel | 68 NW | 651 115 | Frozen, suitable | no, minor | - | - | Aesling | 4: The Forbidden Citadel, The Monolith of Flesh, The Tower of Khrakk, Winter Pyre |
| Port of Secrets | Plain of Illusions | 69 N | 719 81 | Chaotic, uninhabitable | no, minor | - | - | All-Seeing Eye | 4: The Crystal Spires, The Howling Citadel, The Tower of Flies, The Tower of Torment |
| Fort Ostrosk (capital) | Troll Country | 70 SW | 681 213 | Frozen, suitable | yes | - | - | Druzhina Enclave | 7: Erengrad, Fort Straghov, Hell Pit, Kislev, Praag, Zavastra, Zoishenk |
| The Tower of Khrakk (capital) | Trollheim Mountains | 82 W | 632 173 | Mountain, suitable | no, Norscan homeland | - | - | Brotherhood of the Bear | 9: Altar of Spawns, Bay of Blades, Castle Alexandronov, Fort Straghov, Lair of the Troll King, Sarl Encampment, The Forbidden Citadel, Winter Pyre, Zoishenk |
| Praag (capital) | The Cursed City | 83 S | 724 231 | Frozen, suitable | yes | Marble | - | Ropsmenn Clan | 7: Fort Ostrosk, Hell Pit, Kislev, Plesk, Sjoktraken, Volksgrad, Yetchitch |
| Volksgrad (capital) | Eastern Oblast | 83 SE | 750 222 | Frozen, suitable | yes | Timber | - | Ropsmenn Clan | 5: Novchozy, Plesk, Praag, Temple of Heimkel, Yetchitch |
| Zoishenk | Troll Country | 85 SW | 645 203 | Frozen, suitable | no, minor | - | - | Ungol Kindred | 5: Castle Alexandronov, Erengrad, Fort Ostrosk, Fort Straghov, The Tower of Khrakk |
| The Forbidden Citadel (capital) | Mountains of Hel | 91 W | 619 140 | Mountain, suitable | no, Norscan homeland | Iron | - | Aesling | 5: Altar of Spawns, Naglfari Plain, Sarl Encampment, The Monolith of Flesh, The Tower of Khrakk |
| The Tower of Flies | The Noisome Tumour | 95 N | 685 57 | Chaotic, uninhabitable | no, minor | Bile Trolls Den | - | All-Seeing Eye | 5: Bilious Cliffs, Port of Secrets, The Crystal Spires, The Forest of Decay, Volcano's Heart |
| Temple of Heimkel | Goromadny Mountains | 98 SE | 789 207 | Frozen, suitable | no, minor | Iron | - | Goromadny Tribe | 5: Frozen Landing, Karak Vlag, Novchozy, Volksgrad, Yetchitch |
| Stormvrack Mount | The Skull Road | 101 E | 810 164 | Mountain, suitable | no, minor | - | - | Challengers of Khorne | 2: Monolith of Bubonicus, Pillar of Skulls |

| Settlement | Province | Distance and direction | x y | Climate | Walls | Resource | Landmarks for this race | Owner on turn 1 | Neighbours |
|---|---|---|---|---|---|---|---|---|---|
| The Crystal Spires (capital) | Plain of Illusions | 106 N | 750 51 | Chaotic, uninhabitable | yes | Chaos Trolls Den | - | All-Seeing Eye | 4: Port of Secrets, The Howling Citadel, The Tower of Flies, Volcano's Heart |
| Erengrad (capital) | River Lynsk | 112 SW | 634 231 | Temperate, unsuitable | yes | Pottery | Erengrad Port | The Great Orthodoxy | 5: Castle Alexandronov, Castle von Rauken, Fort Ostrosk, Zavastra, Zoishenk |
| Castle Alexandronov | Troll Country | 112 SW | 613 205 | Frozen, suitable | no, minor | - | - | The Great Orthodoxy | 4: Bay of Blades, Erengrad, The Tower of Khrakk, Zoishenk |
| Novchozy | Eastern Oblast | 112 SE | 783 234 | Frozen, suitable | no, minor | - | - | Ropsmenn Clan | 5: Karak Ungor, Karak Vlag, Plesk, Temple of Heimkel, Volksgrad |
| Plesk | Eastern Oblast | 115 SE | 766 249 | Frozen, suitable | no, minor | - | - | Ropsmenn Clan | 5: Karak Ungor, Kislev, Novchozy, Praag, Volksgrad |
| Monolith of Festerlung | Bloodfire Falls | 115 E | 821 118 | Chaotic, uninhabitable | no, minor | Bile Trolls Den, Salt | - | Bloody Sword | 4: Monolith of Bubonicus, The Burning Monolith, The Howling Citadel, The Tower of Torment |
| Volcano's Heart | Plain of Illusions | 116 N | 698 34 | Chaotic, uninhabitable | no, minor | - | - | All-Seeing Eye | 3: The Crystal Spires, The Forest of Decay, The Tower of Flies |
| The Howling Citadel (capital) | Bloodfire Falls | 116 NE | 791 66 | Chaotic, uninhabitable | yes | - | - | Bloody Sword | 5: Monolith of Festerlung, Port of Secrets, The Burning Monolith, The Crystal Spires, The Tower of Torment |
| Castle von Rauken | Ostland | 121 SW | 646 252 | Temperate, unsuitable | no, minor | - | - | Ostland | 6: Brass Keep, Erengrad, Kappelburg, Norden, Wolfenburg, Zavastra |
| Kislev (capital) | River Urskoy | 121 S | 720 270 | Temperate, unsuitable | yes | Furs | - | The Ice Court | 8: Fort Jakova, Fort Ostrosk, Igerov, Karak Ungor, Plesk, Praag, Vitevo, Zavastra |
| Sarl Encampment | Trollheim Mountains | 124 W | 586 144 | Mountain, suitable | no, minor | - | - | Sarl | 5: Bay of Blades, Longship Graveyard, Naglfari Plain, The Forbidden Citadel, The Tower of Khrakk |
| The Monolith of Flesh | Mountains of Hel | 126 NW | 600 88 | Frozen, suitable | no, minor | Carved Obsidian | - | Wintertooth | 4: Altar of Spawns, Kraken's Cove, Naglfari Plain, The Forbidden Citadel |
| Zavastra | Southern Oblast | 127 S | 675 271 | Temperate, unsuitable | no, minor | - | - | The Ice Court | 7: Bechafen, Castle von Rauken, Erengrad, Fort Ostrosk, Kappelburg, Kislev, Vitevo |
| Bay of Blades | Trollheim Mountains | 132 W | 582 181 | Frozen, suitable | no, minor | - | - | Brotherhood of the Bear | 4: Castle Alexandronov, Longship Graveyard, Sarl Encampment, The Tower of Khrakk |
| The Forest of Decay (capital) | The Noisome Tumour | 133 NW | 640 36 | Chaotic, uninhabitable | yes | Bile Trolls Den, Medicinal Plants | - | Tallymen of Pestilence | 4: Bilious Cliffs, Black Rock, The Tower of Flies, Volcano's Heart |
| Igerov | Southern Oblast | 136 S | 752 278 | Temperate, unsuitable | no, minor | - | - | Baersonling | 3: Fort Jakova, Karak Ungor, Kislev |
| Bilious Cliffs | The Noisome Tumour | 138 NW | 608 56 | Chaotic, uninhabitable | no, minor | - | - | Tallymen of Pestilence | 3: Black Rock, The Forest of Decay, The Tower of Flies |
| Norden | Ostland | 142 SW | 594 231 | Temperate, unsuitable | no, minor | - | - | Nordland | 3: Brass Keep, Castle von Rauken, Salzenmund |
| Monolith of Bubonicus | The Blood Marshes | 144 E | 854 141 | Chaotic, uninhabitable | no, minor | Bile Trolls Den | - | Exquisite Pain | 7: Monolith of Festerlung, Pillar of Skulls, Stormvrack Mount, The Bleeding Spire, The Burning Monolith, The Tower of Torment, The Writhing Fortress |
| Karak Vlag (capital) | Goromadny Mountains | 146 SE | 818 247 | Mountain, suitable | yes | Marble | - | Goromadny Tribe | 6: Fort Dwarrslav, Karak Ungor, Novchozy, Temple of Heimkel, Tribeslaughter, Uzkulak |

| Settlement | Province | Distance and direction | x y | Climate | Walls | Resource | Landmarks for this race | Owner on turn 1 | Neighbours |
|---|---|---|---|---|---|---|---|---|---|
| Bechafen (capital) | Ostermark | 148 S | 678 293 | Temperate, unsuitable | yes | Pottery | - | Ostermark | 7: Essen, Gryphon Wood, Kappelburg, Mordheim, Nagenhof, Vitevo, Zavastra |
| Vitevo | Southern Oblast | 150 S | 710 299 | Temperate, unsuitable | no, minor | - | - | Baersonling | 5: Bechafen, Fort Jakova, Kislev, Nagenhof, Zavastra |
| The Burning Monolith | Bloodfire Falls | 153 NE | 849 86 | Chaotic, uninhabitable | no, minor | - | - | Bloody Sword | 4: Monolith of Bubonicus, Monolith of Festerlung, The Howling Citadel, The Writhing Fortress |
| Tribeslaughter | The Skull Road | 154 SE | 848 217 | Frozen, suitable | no, minor | - | - | Lazarghs | 4: Fort Dwarrslav, Karak Dum, Karak Vlag, Pillar of Skulls |
| Wolfenburg (capital) | Ostland | 158 SW | 624 281 | Temperate, unsuitable | yes | Gold | - | Ostland | 4: Brass Keep, Castle von Rauken, Hergig, Kappelburg |
| Naglfari Plain | Mountains of Naglfari | 158 W | 552 153 | Frozen, suitable | no, minor | Marble | - | Naglfarlings | 8: Doomkeep, Great Drake's Rest, Kraken's Cove, Longship Graveyard, Sarl Encampment, The Forbidden Citadel, The Monolith of Flesh, Varg Camp |
| Kraken's Cove | - | 160 W | 557 102 | Frozen, suitable | no, minor | - | - | Varg | 3: Naglfari Plain, The Monolith of Flesh, Varg Camp |
| Kappelburg | Talabecland | 163 S | 654 302 | Temperate, unsuitable | no, minor | Timber | - | Talabecland | 8: Bechafen, Castle von Rauken, Gryphon Wood, Hergig, Krugenheim, Talabheim, Wolfenburg, Zavastra |
| Fort Jakova (capital) | Southern Oblast | 164 S | 741 310 | Temperate, unsuitable | yes | Iron | - | Baersonling | 6: Igerov, Karak Raziak, Karak Ungor, Kislev, Nagenhof, Vitevo |
| Brass Keep (capital) | The Middle Mountains | 169 SW | 592 270 | Mountain, suitable | yes | Bile Trolls Den, Dyes | - | The Fecundites | 7: Castle von Rauken, Hergig, Krudenwald, Middenheim, Norden, Salzenmund, Wolfenburg |
| Black Rock (capital) | The Eternal Lagoon | 169 NW | 583 37 | Chaotic, uninhabitable | yes | Carved Obsidian | - | Broken Wheel | 4: Bilious Cliffs, Cliff of Beasts, The Blighted Grove, The Forest of Decay |
| Pillar of Skulls | The Skull Road | 173 E | 877 195 | Frozen, suitable | no, minor | Tusks | - | Lazarghs | 6: Karak Dum, Monolith of Bubonicus, Stormvrack Mount, The Bleeding Spire, The Gallows Tree, Tribeslaughter |
| Longship Graveyard | Ice Tooth Mountains | 177 W | 543 209 | Frozen, suitable | no, minor | - | - | Skaeling | 6: Altar of the Crimson Harvest, Bay of Blades, Doomkeep, Graeling Moot, Naglfari Plain, Sarl Encampment |
| Salzenmund (capital) | Nordland | 181 SW | 557 246 | Temperate, unsuitable | yes | River Trolls Den, Timber | - | Nordland | 5: Brass Keep, Dietershafen, Laurelorn Forest, Middenheim, Norden |
| Karak Ungor | Northern World's Edge Mountains | 181 S | 773 319 | Mountain, suitable | no, minor | Gold | - | Rock Skulls | 9: Fort Jakova, Igerov, Karak Raziak, Karak Vlag, Khazid Irkulaz, Kislev, Novchozy, Plesk, Uzkulak |
| Nagenhof | Ostermark | 183 S | 718 332 | Temperate, unsuitable | no, minor | - | - | Ostermark | 5: Bechafen, Essen, Fort Jakova, Karak Raziak, Vitevo |
| Gryphon Wood (capital) | Gryphon Wood | 187 S | 670 332 | Magical forest, uninhabitable | no, Wood Elf homeland | - | - | Wargrove of Woe | 4: Bechafen, Kappelburg, Krugenheim, Mordheim |
| Fort Dwarrslav | - | 190 SE | 860 265 | Mountain, suitable | no, minor | - | - | Goromadny Tribe | 4: Karak Dum, Karak Vlag, Tribeslaughter, Uzkulak |
| Hergig (capital) | Hochland | 194 SW | 601 309 | Temperate, unsuitable | yes | Timber | - | Hochland | 5: Brass Keep, Kappelburg, Krudenwald, Middenstag, Wolfenburg |
| Doomkeep (capital) | Mountains of Naglfari | 196 W | 514 155 | Mountain, suitable | no, Norscan homeland | - | - | Naglfarlings | 4: Graeling Moot, Great Drake's Rest, Longship Graveyard, Naglfari Plain |

| Settlement | Province | Distance and direction | x y | Climate | Walls | Resource | Landmarks for this race | Owner on turn 1 | Neighbours |
|---|---|---|---|---|---|---|---|---|---|
| The Blighted Grove | The Eternal Lagoon | 198 NW | 560 20 | Chaotic, uninhabitable | no, minor | Bile Trolls Den, Timber | - | Broken Wheel | 3: Black Rock, Cliff of Beasts, The Twisted Towers |
| Krudenwald | - | 199 SW | 574 294 | Temperate, unsuitable | no, minor | - | - | Hochland | 4: Brass Keep, Hergig, Middenheim, Middenstag |
| Karak Dum (capital) | The Skull Road | 199 SE | 888 238 | Mountain, suitable | yes | Stone Trolls Den | - | Lazarghs | 7: Fort Dwarrslav, Icespewer, Pillar of Skulls, Sabre Mountain, The Gallows Tree, Tribeslaughter, Uzkulak |
| Uzkulak (capital) | Zorn Uzkul | 199 SE | 855 286 | Wasteland, suitable | yes | Iron | - | Disciples of Hashut | 8: Fort Dorznye-vort, Fort Dwarrslav, Great Skull Lakes, Karak Dum, Karak Ungor, Karak Vlag, Khazid Irkulaz, Sabre Mountain |
| Varg Camp (capital) | Kraken Coast | 200 W | 515 106 | Frozen, suitable | no, Norscan homeland | - | - | Varg | 3: Great Drake's Rest, Kraken's Cove, Naglfari Plain |
| Karak Raziak | Northern World's Edge Mountains | 204 S | 760 347 | Mountain, suitable | no, minor | - | - | Rock Skulls | 6: Essen, Fort Jakova, Karak Kadrin, Karak Ungor, Khazid Irkulaz, Nagenhof |
| Talabheim (capital) | Talabecland | 205 SW | 604 324 | Temperate, unsuitable | yes | River Trolls Den, Furs | - | Talabecland | 4: Kappelburg, Kemperbad, Krugenheim, Wurtbad |
| Dietershafen | Nordland | 206 SW | 526 241 | Temperate, unsuitable | no, minor | Furs | - | Nordland | 4: Laurelorn Forest, Salzenmund, The Black Pit, Wrecker's Point |
| Essen | Ostermark | 207 S | 694 355 | Temperate, unsuitable | no, minor | Pastures | - | Ostermark | 7: Bechafen, Castle Templehof, Karak Kadrin, Karak Raziak, Mordheim, Nagenhof, Waldenhof |
| Great Drake's Rest | - | 209 W | 502 125 | Frozen, suitable | no, minor | - | - | Naglfarlings | 5: Doomkeep, Graeling Moot, Naglfari Plain, The Monolith of Katam, Varg Camp |
| Mordheim | Ostermark | 211 S | 676 357 | Temperate, unsuitable | no, minor | - | - | Clan Kreepus | 7: Bechafen, Castle Templehof, Essen, Fort Oberstyre, Gryphon Wood, Krugenheim, Niedling |
| Cliff of Beasts | The Eternal Lagoon | 211 NW | 527 43 | Chaotic, uninhabitable | no, minor | Chaos Trolls Den, Tusks | - | Broken Wheel | 3: Black Rock, The Blighted Grove, The Twisted Towers |
| Khazid Irkulaz (capital) | Northern World's Edge Mountains | 212 SE | 801 340 | Mountain, suitable | yes | Stone Trolls Den | - | Bonerattlaz | 7: Gnashrak's Lair, Great Skull Lakes, Karak Kadrin, Karak Raziak, Karak Ungor, Silver Pinnacle, Uzkulak |
| The Writhing Fortress (capital) | The Blood Marshes | 213 E | 916 96 | Chaotic, uninhabitable | yes | - | - | Exquisite Pain | 4: Monolith of Bubonicus, The Bleeding Spire, The Burning Monolith, Zanbaijin |
| The Bleeding Spire | The Blood Marshes | 214 E | 924 154 | Chaotic, uninhabitable | no, minor | Chaos Trolls Den | - | Kul | 5: Monolith of Bubonicus, Pillar of Skulls, The Gallows Tree, The Writhing Fortress, Zanbaijin |
| Altar of the Crimson Harvest (capital) | Ice Tooth Mountains | 218 W | 503 216 | not in the tables | no, Norscan homeland | - | - | Skaeling | 4: Graeling Moot, Longship Graveyard, Pack Ice Bay, Troll Fjord |
| Middenheim (capital) | Middenland | 221 SW | 554 305 | Temperate, unsuitable | yes | - | Stolen Flame of Ulric | Middenland | 7: Brass Keep, Krudenwald, Laurelorn Forest, Middenstag, Salzenmund, The Black Pit, Weismund |
| Waldenhof | Northern Sylvania | 223 S | 721 372 | Temperate, unsuitable | no, minor | - | - | Templehof | 5: Castle Templehof, Eschen, Essen, Karak Kadrin, Zhufbar |
| Laurelorn Forest (capital) | Laurelorn Forest | 223 SW | 527 277 | Magical forest, uninhabitable | no, Wood Elf homeland | - | - | Laurelorn | 4: Dietershafen, Middenheim, Salzenmund, The Black Pit |
| Great Skull Lakes | Zorn Uzkul | 224 SE | 854 321 | Wasteland, suitable | no, minor | Chaos Trolls Den, Pastures | - | Slaves of Zharr | 5: Fort Dorznye-vort, Khazid Irkulaz, Silver Pinnacle, The Blasted Expanse, Uzkulak |

| Settlement | Province | Distance and direction | x y | Climate | Walls | Resource | Landmarks for this race | Owner on turn 1 | Neighbours |
|---|---|---|---|---|---|---|---|---|---|
| Middenstag | Middenland | 225 SW | 568 324 | Temperate, unsuitable | no, minor | - | - | Clan Gnaw | 4: Hergig, Krudenwald, Middenheim, Weismund |
| Krugenheim | Talabecland | 229 S | 634 365 | Temperate, unsuitable | no, minor | - | - | Talabecland | 6: Gryphon Wood, Kappelburg, Mordheim, Niedling, Talabheim, Wurtbad |
| Karak Kadrin (capital) | Peak Pass | 231 S | 749 377 | Mountain, suitable | yes | - | Great Slayer Shrine of Karak Kadrin | Karak Kadrin | 7: Essen, Fallen King Mountain, Gnashrak's Lair, Karak Raziak, Khazid Irkulaz, Waldenhof, Zhufbar |
| Graeling Moot | Mountains of Naglfari | 231 W | 479 163 | Mountain, suitable | no, minor | - | - | Skaeling | 8: Altar of the Crimson Harvest, Doomkeep, Great Drake's Rest, Longship Graveyard, Monolith of Borkill the Bloody-Handed, Serpent Jetty, The Monolith of Katam, Troll Fjord |
| Eschen | Southern Sylvania | 238 S | 715 387 | Temperate, unsuitable | no, minor | Wine | - | Templehof | 4: Castle Drakenhof, Castle Templehof, Waldenhof, Zhufbar |
| Silver Pinnacle (capital) | The Blasted Wastes | 239 SE | 825 358 | Mountain, suitable | yes | Gemstones | Reclaimed Hold | The Lahmian Sisterhood | 5: Desolation of Drakenmoor, Gnashrak's Lair, Great Skull Lakes, Khazid Irkulaz, The Blasted Expanse |
| Niedling | Stirland | 239 S | 654 381 | Temperate, unsuitable | no, minor | - | - | Stirland | 4: Fort Oberstyre, Krugenheim, Mordheim, Wurtbad |
| Gnashrak's Lair | Peak Pass | 244 S | 793 378 | Mountain, suitable | no, minor | Dyes | - | Red Eye | 5: Desolation of Drakenmoor, Fallen King Mountain, Karak Kadrin, Khazid Irkulaz, Silver Pinnacle |
| Fort Dorznye-vort | - | 246 SE | 886 321 | Wasteland, suitable | no, minor | - | - | Slaves of Zharr | 6: Eagle Eyries, Great Skull Lakes, Sabre Mountain, The Blasted Expanse, The Falls of Doom, Uzkulak |
| Castle Templehof (capital) | Northern Sylvania | 247 S | 687 395 | Temperate, unsuitable | yes | Timber | - | Templehof | 6: Castle Drakenhof, Eschen, Essen, Fort Oberstyre, Mordheim, Waldenhof |
| The Twisted Towers (capital) | The Cold Mires | 252 NW | 485 36 | Chaotic, uninhabitable | yes | - | - | Subtle Torture | 4: Cliff of Beasts, Infernius, The Blighted Grove, The Folly of Malofex |
| The Folly of Malofex | The Cold Mires | 252 W | 470 72 | Chaotic, uninhabitable | no, minor | Medicinal Plants | - | Subtle Torture | 4: Blood Mountain, Infernius, The Foetid Catacombs, The Twisted Towers |
| The Black Pit (capital) | The Misty Hills | 254 SW | 510 306 | Mountain, suitable | yes | - | - | The Black Pit Tribe | 7: Aarnau, Dietershafen, Gorssel, Laurelorn Forest, Middenheim, Weismund, Wrecker's Point |
| Fort Oberstyre | Northern Sylvania | 257 S | 669 403 | Temperate, unsuitable | no, minor | - | - | Templehof | 7: Castle Drakenhof, Castle Templehof, Mordheim, Niedling, Swartzhafen, The Moot, Wurtbad |
| Weismund | Middenland | 259 SW | 529 334 | Temperate, unsuitable | no, minor | Timber | - | Clan Gnaw | 5: Carroburg, Gorssel, Middenheim, Middenstag, The Black Pit |
| Fallen King Mountain | Rib Peaks | 259 S | 789 396 | Mountain, suitable | no, minor | - | - | Red Eye | 6: Desolation of Drakenmoor, Gnashrak's Lair, Grom Peak, Karak Kadrin, Mount Gunbad, Zhufbar |
| Wrecker's Point | The Misty Hills | 260 SW | 474 257 | Temperate, unsuitable | no, minor | - | - | The Black Pit Tribe | 3: Aarnau, Dietershafen, The Black Pit |
| Wurtbad (capital) | Stirland | 260 SW | 607 388 | Temperate, unsuitable | yes | - | - | Stirland | 8: Averheim, Flensburg, Fort Oberstyre, Kemperbad, Krugenheim, Niedling, Talabheim, The Moot |
| The Monolith of Katam (capital) | Helspire Mountains | 260 W | 451 122 | Frozen, suitable | no, Norscan homeland | Carved Obsidian | - | Helspire Tribe | 3: Graeling Moot, Great Drake's Rest, Serpent Jetty |
| Monolith of Borkill the Bloody-Handed (capital) | Vanaheim Mountains | 264 W | 450 196 | Mountain, suitable | no, Norscan homeland | - | - | Bjornling | 4: Graeling Moot, Helspire Bay, Serpent Jetty, Troll Fjord |

| Settlement | Province | Distance and direction | x y | Climate | Walls | Resource | Landmarks for this race | Owner on turn 1 | Neighbours |
|---|---|---|---|---|---|---|---|---|---|
| Castle Drakenhof (capital) | Southern Sylvania | 265 S | 717 414 | Temperate, unsuitable | yes | Gold | - | Sylvania | 6: Castle Templehof, Eschen, Fort Oberstyre, Oakenhammer, Swartzhafen, Zhufbar |
| The Gallows Tree | K'datha | 267 E | 976 174 | Chaotic, uninhabitable | no, minor | Timber | - | The Narj | 6: Floating Mountain, Icespewer, Karak Dum, Pillar of Skulls, The Bleeding Spire, Zanbaijin |
| Pack Ice Bay | Ice Tooth Mountains | 275 W | 452 244 | Frozen, suitable | no, minor | Iron | - | Skaeling | 2: Altar of the Crimson Harvest, Troll Fjord |
| Kemperbad | Talabecland | 276 SW | 565 384 | Temperate, unsuitable | no, minor | - | - | Talabecland | 5: Altdorf, Flensburg, Grunburg, Talabheim, Wurtbad |
| The Foetid Catacombs | The Cold Mires | 277 W | 441 85 | Chaotic, uninhabitable | no, minor | - | - | Subtle Torture | 3: Blood Mountain, Palace of Princes, The Folly of Malofex |
| Sabre Mountain (capital) | Path to the East | 279 SE | 936 312 | Mountain, suitable | no, Ogre homeland | - | - | Sabreskin | 5: Eagle Eyries, Fort Dorznye-vort, Icespewer, Karak Dum, Uzkulak |
| The Blasted Expanse | - | 282 SE | 859 388 | Wasteland, suitable | no, minor | - | - | Drippin Fangs | 7: Desolation of Drakenmoor, Fort Dorznye-vort, Great Skull Lakes, Howling Rock, Silver Pinnacle, The Falls of Doom, Zharr-Naggrund |
| The Moot (capital) | Mootland | 284 S | 649 426 | Temperate, unsuitable | yes | River Trolls Den, Pastures | - | Stirland | 5: Averheim, Fort Oberstyre, Grenzstadt, Swartzhafen, Wurtbad |
| Flensburg | Stirland | 285 SW | 587 406 | Temperate, unsuitable | no, minor | - | - | Stirland | 5: Averheim, Grunburg, Kemperbad, Nuln, Wurtbad |
| Aarnau | The Wasteland | 285 SW | 459 284 | Temperate, unsuitable | no, minor | - | - | Marienburg | 3: Gorssel, The Black Pit, Wrecker's Point |
| Zhufbar (capital) | Black Water | 285 S | 738 433 | Mountain, suitable | yes | Iron | - | Zhufbar | 8: Castle Drakenhof, Eschen, Fallen King Mountain, Grom Peak, Karak Kadrin, Karaz-a-Karak, Oakenhammer, Waldenhof |
| Altdorf (capital) | Reikland | 288 SW | 527 372 | Temperate, unsuitable | yes | Pottery | - | Reikland | 4: Eilhart, Grunburg, Kemperbad, Ubersreik |
| Swartzhafen | Southern Sylvania | 289 S | 675 436 | Temperate, unsuitable | no, minor | Pastures | - | Sylvania | 6: Castle Drakenhof, Fort Oberstyre, Grenzstadt, Karag Dromar, Oakenhammer, The Moot |
| Oakenhammer | Black Water | 290 S | 716 439 | Mountain, suitable | no, minor | - | - | Zhufbar | 5: Castle Drakenhof, Karag Dromar, Karaz-a-Karak, Swartzhafen, Zhufbar |
| Desolation of Drakenmoor | The Blasted Wastes | 293 SE | 834 414 | Wasteland, suitable | no, minor | Chaos Trolls Den | - | Drippin Fangs | 7: Fallen King Mountain, Gnashrak's Lair, Howling Rock, Mount Gunbad, Silver Pinnacle, The Blasted Expanse, World's Edge Archway |
| Carroburg | Middenland | 293 SW | 509 362 | Temperate, unsuitable | no, minor | Pastures | - | Middenland | 2: Gorssel, Weismund |
| Zanbaijin (capital) | K'datha | 293 E | 1003 153 | Chaotic, uninhabitable | yes | Bile Trolls Den | - | The Maggot Host | 4: Floating Mountain, The Bleeding Spire, The Gallows Tree, The Writhing Fortress |
| Serpent Jetty | Helspire Mountains | 294 W | 416 141 | Frozen, suitable | no, minor | - | - | Helspire Tribe | 4: Graeling Moot, Helspire Bay, Monolith of Borkill the Bloody-Handed, The Monolith of Katam |
| Averheim (capital) | Averland | 295 S | 615 428 | Temperate, unsuitable | yes | - | - | Averland | 9: Dotternbach, Flensburg, Grenzstadt, Nuln, Pfeildorf, Steingart, The Moot, Wissenburg, Wurtbad |
| Grom Peak (capital) | Rib Peaks | 297 S | 769 440 | Mountain, suitable | yes | Pastures, Stone Trolls Den | - | Red Eye | 6: Fallen King Mountain, Karaz-a-Karak, Mount Gunbad, The High Place, The Pillars of Grungni, Zhufbar |
