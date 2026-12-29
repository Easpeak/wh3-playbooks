# The land around Zarakzil, start of Clan Angrund, part 1

Game: Total War: WARHAMMER III, Vanilla, Immortal Empires, patch 9.0.6. No mods.
Built: 2026-12-29 by `tools/build_map.py`. Do not edit by hand, run the script again.
Source: game files, github.com/Shazbot/WH3-Dump commit ca81f8b of 2026-12-09.
Every settlement up to 460 from Zarakzil, nearest first, and Kraka Drak further away, because the plan names it. 339 settlements.
Distance = straight line on the campaign map, with the whole map 1374 wide. It is not a number of turns: mountains, seas and roads are not in it. x grows to the east, y to the south.
Climate = for Clan Angrund. Suitable has no penalty. What the others cost stands in `factions_dwarfs.md`.
Walls = can the main settlement building give walls? It does so only in a province capital, and never in Wood Elf, Ogre or Norscan homeland. A garrison building such as Guard Hall adds defenders, but the battle stays unwalled. Special settlements with a chain of their own: see the landmarks files.
Neighbours = regions that touch, some across water. Few neighbours means few ways in, so a settlement that is easier to hold. Which of them are enemies changes during a campaign.
Climate, owner, walls: game files, `[T]`. Position, neighbours, resource: https://twdatabase.com/map, patch 9.0.4, read 2026-12-26, `[T]`. The list of settlements is the same in both patches.
Landmarks: names only, the numbers stand in the landmarks files.
Part 1 of 3: `map_belegar_1.md`, `map_belegar_2.md`, `map_belegar_3.md`.

| Settlement | Province | Distance and direction | x y | Climate | Walls | Resource | Landmarks for this race | Owner on turn 1 | Neighbours |
|---|---|---|---|---|---|---|---|---|---|
| Zarakzil | The Vaults | start | 539 599 | Mountain, suitable | no, minor | - | - | Clan Angrund | 6: Argalis, Karak Izor, Luccini, Miragliano, Riffraffa, Verdanos |
| Verdanos | Western Border Princes | 18 E | 557 599 | Temperate, unsuitable | no, minor | Exotic Animals | - | Border Princes | 5: Argalis, Karak Izor, Myrmidens, Zarakzil, Zvorak |
| Riffraffa | Tilea | 27 SW | 519 617 | Temperate, unsuitable | no, minor | - | - | Tilea | 3: Luccini, Miragliano, Zarakzil |
| Myrmidens (capital) | Western Border Princes | 39 SE | 572 619 | Temperate, unsuitable | yes | Pottery | - | Border Princes | 2: Verdanos, Zvorak |
| Argalis | Western Border Princes | 40 S | 538 639 | Temperate, unsuitable | no, minor | - | - | Border Princes | 3: Luccini, Verdanos, Zarakzil |
| Miragliano (capital) | Tilea | 42 W | 497 593 | Temperate, unsuitable | yes | Pastures | - | Tilea | 5: Karak Bhufdar, Karak Izor, Riffraffa, Skavenblight, Zarakzil |
| Karak Bhufdar | The Vaults | 56 N | 529 544 | Mountain, suitable | no, minor | Timber | - | Broken Nose | 6: Castle Carcassonne, Grimhold, Karak Izor, King's Glade, Miragliano, Skavenblight |
| Luccini | Tilea | 58 SW | 505 646 | Temperate, unsuitable | no, minor | - | - | Tilea | 3: Argalis, Riffraffa, Zarakzil |
| Zvorak | Western Border Princes | 62 NE | 581 554 | Temperate, unsuitable | no, minor | Marble | - | Border Princes | 5: Karak Angazhar, Karak Izor, Matorca, Myrmidens, Verdanos |
| Gronti Mingol | Southern Badlands | 64 SE | 585 643 | Wasteland, suitable | no, minor | Ancient Elven Colony, Salt | - | Top Knotz | 3: Dragonhorn Mines, Ekrund, Galbaraz |
| Karak Izor (capital) | The Vaults | 65 N | 559 537 | Mountain, suitable | yes | Stone Trolls Den | Copper Mountain | Broken Nose | 10: Fort Soll, Grimhold, Gristle Valley, Karak Angazhar, Karak Bhufdar, Karak Hirn, Miragliano, Verdanos, Zarakzil, Zvorak |
| Tobaro | Estalia | 73 W | 467 608 | Temperate, unsuitable | no, minor | - | - | Estalia | 2: Magritta, Skavenblight |
| Skavenblight (capital) | The Blighted Marshes | 75 W | 465 587 | Wasteland, suitable | yes | - | - | Clan Skryre | 7: Bilbali, Castle Carcassonne, Karak Bhufdar, Magritta, Miragliano, Montenas, Tobaro |
| King's Glade (capital) | Talsyn | 83 N | 512 521 | Magical forest, uninhabitable | no, Wood Elf homeland | - | - | Talsyn | 6: Castle Carcassonne, Crag Halls of Findol, Grimhold, Karak Bhufdar, The Oak of Ages, Vaul's Anvil |
| Sartosa (capital) | Pirate's Current | 85 SW | 492 670 | Temperate, unsuitable | yes | Wine | Peg Street Pawnshop, Smithy's Tavern | Pirates of Sartosa | 0 |
| Grimhold | Southern Grey Mountains | 91 N | 546 508 | Mountain, suitable | no, minor | - | - | Karak Norn | 6: Crag Halls of Findol, Gristle Valley, Karak Bhufdar, Karak Izor, Karak Norn, King's Glade |
| Stonemine Tower | Western Badlands | 94 E | 626 564 | Wasteland, suitable | no, minor | - | - | Clan Verms | 3: Bitterstone Mine, Dok Karaz, Ekrund |
| Castle Carcassonne (capital) | Carcassonne | 95 NW | 465 539 | Temperate, unsuitable | yes | Dyes | - | Carcassonne | 7: Bilbali, Brionne, Karak Bhufdar, King's Glade, Quenelles, Skavenblight, Vaul's Anvil |
| Ekrund (capital) | Western Badlands | 95 E | 634 608 | Wasteland, suitable | yes | Savage Orcs | - | Teef Snatchaz | 4: Bitterstone Mine, Dragonhorn Mines, Gronti Mingol, Stonemine Tower |
| The Oak of Ages (capital) | Yn Edri Eternos | 96 N | 513 507 | Magical forest, uninhabitable | no, Wood Elf homeland | - | Lumber Camp, Oak of Ages (Pacified) | Talsyn | 3: Crag Halls of Findol, King's Glade, Vaul's Anvil |

| Settlement | Province | Distance and direction | x y | Climate | Walls | Resource | Landmarks for this race | Owner on turn 1 | Neighbours |
|---|---|---|---|---|---|---|---|---|---|
| Crag Halls of Findol (capital) | Wydrioth | 108 N | 528 492 | Magical forest, uninhabitable | no, Wood Elf homeland | Furs | - | Wydrioth | 6: Grimhold, Karak Norn, King's Glade, The Oak of Ages, Vaul's Anvil, Waterfall Palace |
| Karak Hirn (capital) | Black Mountains | 110 NE | 590 501 | Mountain, suitable | yes | Iron | - | Karak Hirn | 7: Fort Soll, Karak Angazhar, Karak Izor, Matorca, Mighdal Vongalbarak, Pfeildorf, Steingart |
| Matorca | Eastern Border Princes | 112 NE | 632 537 | Temperate, unsuitable | no, minor | Salt | - | Border Princes | 6: Akendorf, Barak Varr, Karak Angazhar, Karak Hirn, Mighdal Vongalbarak, Zvorak |
| Dragonhorn Mines | Western Badlands | 112 E | 647 630 | Wasteland, suitable | no, minor | Chaos Trolls Den | - | Clan Verms | 6: Bitterstone Mine, Ekrund, Galbaraz, Gronti Mingol, Morgheim, Sunken Khernarch |
| Fort Soll (capital) | Winter's Teeth Pass | 113 N | 582 495 | Temperate, unsuitable | yes | Empire Fort | - | Black Venom | 4: Gristle Valley, Karak Hirn, Karak Izor, Pfeildorf |
| Gristle Valley | Southern Grey Mountains | 114 N | 561 487 | Mountain, suitable | no, minor | Tusks | - | nobody (ruins) | 6: Fort Soll, Grimhold, Karak Izor, Karak Norn, Pfeildorf, Wissenburg |
| Stormhenge | Southern Badlands | 117 S | 568 712 | Wasteland, suitable | no, minor | - | - | Top Knotz | 3: Agrul Migdhal, Galbaraz, Gor Gazan |
| Quenelles | Forest of Chalons | 118 NW | 481 496 | Temperate, unsuitable | no, minor | Pastures | - | Parravon | 6: Aquitaine, Brionne, Castle Carcassonne, Massif Orcal, Parravon, Vaul's Anvil |
| Vaul's Anvil (capital) | Torgovann | 121 N | 502 484 | Magical forest, uninhabitable | no, Wood Elf homeland | Timber | - | Torgovann | 7: Castle Carcassonne, Crag Halls of Findol, King's Glade, Parravon, Quenelles, The Oak of Ages, Waterfall Palace |
| Galbaraz (capital) | Southern Badlands | 121 SE | 624 685 | Wasteland, suitable | yes | Chaos Trolls Den, Savage Orcs | Oathgold Mine | Top Knotz | 5: Agrul Migdhal, Dragonhorn Mines, Gronti Mingol, Stormhenge, Sunken Khernarch |
| Bitterstone Mine | Western Badlands | 122 E | 661 600 | Wasteland, suitable | no, minor | - | - | Teef Snatchaz | 8: Crooked Fang Fort, Dok Karaz, Dragonhorn Mines, Ekrund, Iron Rock, Morgheim, Stonemine Tower, Valaya's Sorrow |
| Magritta (capital) | Estalia | 125 W | 417 626 | Temperate, unsuitable | yes | Iron | - | Estalia | 4: Montenas, Nuja, Skavenblight, Tobaro |
| Fyrus | Coast of Araby | 125 S | 495 716 | Desert, unsuitable | no, minor | - | - | Strygos Empire | 0 |
| Montenas | Irrana Mountains | 125 W | 414 596 | Temperate, unsuitable | no, minor | River Trolls Den | - | Estalia | 4: Bilbali, Magritta, Nuja, Skavenblight |
| Karak Angazhar | Eastern Border Princes | 129 NE | 629 507 | Mountain, suitable | no, minor | Pastures | - | Disciples of the Maw | 4: Karak Hirn, Karak Izor, Matorca, Zvorak |
| Waterfall Palace (capital) | Argwylon | 135 N | 515 466 | Magical forest, uninhabitable | no, Wood Elf homeland | - | - | Argwylon | 5: Crag Halls of Findol, Karak Azgaraz, Karak Norn, Parravon, Vaul's Anvil |
| Karak Norn (capital) | Southern Grey Mountains | 138 N | 534 461 | Mountain, suitable | yes | Furs | - | Karak Norn | 7: Crag Halls of Findol, Dotternbach, Grimhold, Gristle Valley, Karak Azgaraz, Waterfall Palace, Wissenburg |
| Al Haikk (capital) | Coast of Araby | 140 S | 511 736 | Desert, unsuitable | yes | - | - | Strygos Empire | 4: Copher, Martek, Pools of Despair, Zandri |
| Dok Karaz | Blood River Valley | 140 E | 669 546 | Wasteland, suitable | no, minor | Chaos Trolls Den | - | Scabby Eye | 5: Barag Dawazbag, Barak Varr, Bitterstone Mine, Iron Rock, Stonemine Tower |
| Copher | Coast of Araby | 143 SW | 473 726 | Desert, unsuitable | no, minor | Spices | Copher Harbour | Chevaliers de Lyonesse | 3: Al Haikk, Lashiek, Martek |

| Settlement | Province | Distance and direction | x y | Climate | Walls | Resource | Landmarks for this race | Owner on turn 1 | Neighbours |
|---|---|---|---|---|---|---|---|---|---|
| Bilbali (capital) | Irrana Mountains | 144 W | 399 566 | Temperate, unsuitable | yes | Wine | - | Estalia | 3: Castle Carcassonne, Montenas, Skavenblight |
| Gor Gazan | The Barrier Idols | 145 S | 589 735 | Wasteland, suitable | no, minor | Iron, Savage Orcs | - | Top Knotz | 5: Agrul Migdhal, Black Tower of Arkhan, Khemri, Stormhenge, Zandri |
| Zandri | The Cracked Land | 145 S | 541 744 | Desert, unsuitable | no, minor | Pottery | - | Knights of Origo | 4: Al Haikk, Black Tower of Arkhan, Gor Gazan, Pools of Despair |
| Pfeildorf (capital) | Solland | 146 N | 588 461 | Temperate, unsuitable | yes | - | - | The Court of Night | 6: Averheim, Fort Soll, Gristle Valley, Karak Hirn, Steingart, Wissenburg |
| Brionne | Carcassonne | 147 NW | 420 512 | Temperate, unsuitable | no, minor | Salt | - | Red Cloud | 3: Aquitaine, Castle Carcassonne, Quenelles |
| Sunken Khernarch | Marshes of Madness | 149 SE | 647 702 | Wasteland, suitable | no, minor | - | - | Sires of Mourkain | 5: Agrul Migdhal, Dragonhorn Mines, Floating Village, Galbaraz, Morgheim |
| Barak Varr (capital) | Blood River Valley | 151 NE | 673 529 | Mountain, suitable | yes | Dyes | - | Barak Varr | 5: Akendorf, Barag Dawazbag, Dok Karaz, Matorca, Varenka Hills |
| Dotternbach | Wissenland | 152 N | 546 447 | Temperate, unsuitable | no, minor | Iron | - | The Court of Night | 6: Averheim, Grunburg, Karak Azgaraz, Karak Norn, Nuln, Wissenburg |
| Parravon (capital) | Forest of Chalons | 154 N | 483 456 | Temperate, unsuitable | yes | Marble | - | Parravon | 7: Castle Bastonne, Karak Azgaraz, Massif Orcal, Montfort, Quenelles, Vaul's Anvil, Waterfall Palace |
| Steingart | Solland | 154 NE | 620 468 | Temperate, unsuitable | no, minor | - | - | Black Venom | 5: Averheim, Grenzstadt, Karak Hirn, Mighdal Vongalbarak, Pfeildorf |
| Morgheim (capital) | Marshes of Madness | 155 E | 686 647 | Wasteland, suitable | yes | River Trolls Den | - | Sires of Mourkain | 6: Bitterstone Mine, Crooked Fang Fort, Dragonhorn Mines, Floating Village, Karak Azgal, Sunken Khernarch |
| Massif Orcal (capital) | Barrows of Cuileux | 156 NW | 458 466 | Mountain, suitable | yes | Stone Trolls Den | - | Broken Axe | 4: Aquitaine, Castle Bastonne, Parravon, Quenelles |
| Wissenburg | Wissenland | 161 N | 577 443 | Temperate, unsuitable | no, minor | Marble | - | The Court of Night | 5: Averheim, Dotternbach, Gristle Valley, Karak Norn, Pfeildorf |
| Nuja | Estalia | 161 W | 381 628 | Temperate, unsuitable | no, minor | Spices | - | Estalia | 2: Magritta, Montenas |
| Mighdal Vongalbarak | Black Mountains | 163 NE | 651 481 | Mountain, suitable | no, minor | - | - | Karak Hirn | 5: Akendorf, Grenzstadt, Karak Hirn, Matorca, Steingart |
| Martek | Atalan Mountains | 163 S | 489 754 | Mountain, suitable | no, minor | Iron | - | Thegan's Errantry | 5: Al Haikk, Copher, Eye of the Panther, Lashiek, Pools of Despair |
| Karak Azgaraz | Southern Grey Mountains | 167 N | 505 436 | Mountain, suitable | no, minor | - | - | nobody (ruins) | 8: Dotternbach, Grunburg, Helmgart, Karak Norn, Montfort, Parravon, Ubersreik, Waterfall Palace |
| Pools of Despair | The Cracked Land | 171 S | 523 769 | Desert, unsuitable | no, minor | - | - | Knights of Origo | 7: Al Haikk, Black Tower of Arkhan, El-Kalabad, Eye of the Panther, Great Desert of Araby, Martek, Zandri |
| Floating Village | Marshes of Madness | 171 SE | 684 690 | Wasteland, suitable | no, minor | - | - | Sires of Mourkain | 5: Agrul Migdhal, Deff Gorge, Karak Azgal, Morgheim, Sunken Khernarch |
| Akendorf (capital) | Eastern Border Princes | 173 NE | 679 497 | Temperate, unsuitable | yes | Pastures | - | Border Princes | 7: Barak Varr, Forest of Gloom, Grenzstadt, Karag Dromar, Matorca, Mighdal Vongalbarak, Varenka Hills |

| Settlement | Province | Distance and direction | x y | Climate | Walls | Resource | Landmarks for this race | Owner on turn 1 | Neighbours |
|---|---|---|---|---|---|---|---|---|---|
| Montfort | Bastonne | 175 N | 474 436 | Temperate, unsuitable | no, minor | Iron | - | Bastonne | 7: Blackstone Post, Castle Bastonne, Gisoreux, Helmgart, Karak Azgaraz, Karak Ziflin, Parravon |
| Eye of the Panther | Atalan Mountains | 176 S | 481 765 | Mountain, suitable | no, minor | Gemstones | - | Greybeard's Prospectors | 5: Great Desert of Araby, Lashiek, Martek, Pools of Despair, Vulture Mountain |
| Grenzstadt | Averland | 178 NE | 649 459 | Temperate, unsuitable | no, minor | Pottery | - | Averland | 7: Akendorf, Averheim, Karag Dromar, Mighdal Vongalbarak, Steingart, Swartzhafen, The Moot |
| Agrul Migdhal | The Barrier Idols | 180 SE | 654 737 | Wasteland, suitable | no, minor | Savage Orcs | - | Top Knotz | 9: Deff Gorge, Floating Village, Galbaraz, Gor Gazan, Karag Orrud, Khemri, Numas, Stormhenge, Sunken Khernarch |
| Aquitaine | River Brienne | 180 NW | 421 463 | Temperate, unsuitable | no, minor | - | - | Aquitaine | 5: Bordeleaux, Brionne, Castle Bastonne, Massif Orcal, Quenelles |
| Nuln (capital) | Wissenland | 181 N | 553 419 | Temperate, unsuitable | yes | - | - | Wissenland & Nuln | 4: Averheim, Dotternbach, Flensburg, Grunburg |
| Black Tower of Arkhan (capital) | The Cracked Land | 182 S | 550 781 | Desert, unsuitable | yes | - | - | Rakaph Dynasty | 6: Black Pyramid of Nagash, El-Kalabad, Gor Gazan, Khemri, Pools of Despair, Zandri |
| Lashiek | Land of Assassins | 182 SW | 448 757 | Desert, unsuitable | no, minor | Pottery | - | Knights of the Flame | 5: Copher, Eye of the Panther, Martek, Vulture Mountain, Wizard Caliph's Palace |
| Helmgart (capital) | Axe Bite Pass | 183 N | 487 424 | Temperate, unsuitable | yes | Empire Fort | - | Reikland | 5: Eilhart, Karak Azgaraz, Karak Ziflin, Montfort, Ubersreik |
| Barag Dawazbag | Blood River Valley | 184 E | 710 532 | Wasteland, suitable | no, minor | - | - | Scabby Eye | 5: Barak Varr, Dok Karaz, Iron Rock, Karag Dron, Varenka Hills |
| Varenka Hills | Blood River Valley | 187 NE | 703 510 | Wasteland, suitable | no, minor | Furs | - | Barak Varr | 6: Akendorf, Barag Dawazbag, Barak Varr, Forest of Gloom, Karag Dron, Karaz-a-Karak |
| Averheim (capital) | Averland | 187 NE | 615 428 | Temperate, unsuitable | yes | - | - | Averland | 9: Dotternbach, Flensburg, Grenzstadt, Nuln, Pfeildorf, Steingart, The Moot, Wissenburg, Wurtbad |
| Karag Dromar | Black Water | 187 NE | 676 471 | Mountain, suitable | no, minor | - | Bugman's Brewery | Clan Scruten | 6: Akendorf, Forest of Gloom, Grenzstadt, Karaz-a-Karak, Oakenhammer, Swartzhafen |
| Karak Azgal (capital) | Blightwater | 188 E | 715 664 | Mountain, suitable | yes | Gemstones | - | Red Fangs | 6: Crooked Fang Fort, Deff Gorge, Floating Village, Kradtommen, Misty Mountain, Morgheim |
| Ubersreik | Reikland | 191 N | 505 411 | Temperate, unsuitable | no, minor | - | - | Empire Secessionists | 5: Altdorf, Eilhart, Grunburg, Helmgart, Karak Azgaraz |
| Karak Ziflin | Northern Grey Mountains | 192 N | 476 418 | Mountain, suitable | no, minor | Dyes | - | Karak Ziflin | 4: Blackstone Post, Eilhart, Helmgart, Montfort |
| Iron Rock | Death Pass | 195 E | 729 553 | Wasteland, suitable | no, minor | Iron | Deep Magma Caverns | Scabby Eye | 6: Barag Dawazbag, Bitterstone Mine, Black Crag, Dok Karaz, Karag Dron, Valaya's Sorrow |
| Crooked Fang Fort (capital) | Eastern Badlands | 197 E | 732 639 | Mountain, suitable | yes | - | - | Red Fangs | 7: Bitterstone Mine, Dringorackaz, Karak Azgal, Karak Eight Peaks, Kradtommen, Morgheim, Valaya's Sorrow |
| Black Pyramid of Nagash (capital) | Great Mortis Delta | 198 S | 579 793 | Desert, unsuitable | yes | - | Vault of Nagash | Host of Nagash | 6: Bhagar, Black Tower of Arkhan, El-Kalabad, Khemri, Springs of Eternal Life, Sudenburg |
| Grunburg | Reikland | 198 N | 548 401 | Temperate, unsuitable | no, minor | Pastures | - | Empire Secessionists | 7: Altdorf, Dotternbach, Flensburg, Karak Azgaraz, Kemperbad, Nuln, Ubersreik |

| Settlement | Province | Distance and direction | x y | Climate | Walls | Resource | Landmarks for this race | Owner on turn 1 | Neighbours |
|---|---|---|---|---|---|---|---|---|---|
| Flensburg | Stirland | 199 N | 587 406 | Temperate, unsuitable | no, minor | - | - | Stirland | 5: Averheim, Grunburg, Kemperbad, Nuln, Wurtbad |
| Valaya's Sorrow | Eight Peaks | 199 E | 738 605 | Wasteland, suitable | no, minor | - | - | Crooked Moon Mutinous Gits | 5: Bitterstone Mine, Black Crag, Crooked Fang Fort, Iron Rock, Karak Eight Peaks |
| Forest of Gloom (capital) | Forest of Gloom | 200 NE | 704 486 | Magical forest, uninhabitable | no, Wood Elf homeland | - | - | Creeping Death | 4: Akendorf, Karag Dromar, Karaz-a-Karak, Varenka Hills |
| Khemri (capital) | Land of the Dead | 202 S | 612 787 | Desert, unsuitable | yes | Gold, River Trolls Den | - | Khemri | 6: Agrul Migdhal, Black Pyramid of Nagash, Black Tower of Arkhan, Gor Gazan, Numas, Springs of Eternal Life |
| Sorcerers' Islands | Land of Assassins | 203 SW | 420 763 | Desert, unsuitable | no, minor | - | - | Followers of Nagash | 0 |
| The Moot (capital) | Mootland | 205 NE | 649 426 | Temperate, unsuitable | yes | River Trolls Den, Pastures | - | Stirland | 5: Averheim, Fort Oberstyre, Grenzstadt, Swartzhafen, Wurtbad |
| El-Kalabad | The Cracked Land | 206 S | 532 805 | Desert, unsuitable | no, minor | Dyes | - | Rakaph Dynasty | 5: Black Pyramid of Nagash, Black Tower of Arkhan, Great Desert of Araby, Pools of Despair, Sudenburg |
| Vulture Mountain (capital) | Atalan Mountains | 206 SW | 454 787 | Mountain, suitable | yes | Stone Trolls Den | - | Greybeard's Prospectors | 4: Eye of the Panther, Great Desert of Araby, Lashiek, Wizard Caliph's Palace |
| Castle Bastonne (capital) | Bastonne | 206 NW | 428 425 | Temperate, unsuitable | yes | - | - | Bastonne | 8: Aquitaine, Bordeleaux, Castle Artois, Gisoreux, Massif Orcal, Montfort, Mousillon, Parravon |
| Bordeleaux (capital) | River Brienne | 209 NW | 393 450 | Temperate, unsuitable | yes | Wine | Shrine of Manann, Manann's Dry Docks, Bordeleaux Wine Market | Aquitaine | 3: Aquitaine, Castle Bastonne, Mousillon |
| Numas | Land of the Dead | 211 SE | 652 777 | Desert, unsuitable | no, minor | - | - | Numas | 5: Agrul Migdhal, Karag Orrud, Khemri, Quatar, Springs of Eternal Life |
| Deff Gorge (capital) | The Barrier Idols | 211 SE | 718 711 | Mountain, suitable | yes | - | - | Exiles of Khorne | 6: Agrul Migdhal, Floating Village, Granite Massif, Karag Orrud, Karak Azgal, Misty Mountain |
| Swartzhafen | Southern Sylvania | 212 NE | 675 436 | Temperate, unsuitable | no, minor | Pastures | - | Sylvania | 6: Castle Drakenhof, Fort Oberstyre, Grenzstadt, Karag Dromar, Oakenhammer, The Moot |
| Blackstone Post (capital) | Northern Grey Mountains | 214 N | 457 401 | Mountain, suitable | yes | Iron | - | The Barrow Legion | 6: Eilhart, Fort Bergbres, Gisoreux, Karak Ziflin, Marienburg, Montfort |
| Kemperbad | Talabecland | 217 N | 565 384 | Temperate, unsuitable | no, minor | - | - | Talabecland | 5: Altdorf, Flensburg, Grunburg, Talabheim, Wurtbad |
| Black Crag (capital) | Death Pass | 218 E | 754 562 | Mountain, suitable | yes | Gold | Karak Drazh (Great Hold) | Ironclaw Orcs | 8: Black Iron Mine, Crookback Mountain, Iron Rock, Karag Dron, Karak Eight Peaks, Mount Silverspear, Mount Squighorn, Valaya's Sorrow |
| Great Desert of Araby (capital) | Great Desert of Araby | 218 S | 487 811 | Desert, unsuitable | yes | - | - | The Famished | 5: El-Kalabad, Eye of the Panther, Pools of Despair, Vulture Mountain, Wizard Caliph's Palace |
| Kradtommen | Blightwater | 220 E | 748 667 | Mountain, suitable | no, minor | - | - | Red Fangs | 4: Crooked Fang Fort, Dringorackaz, Karak Azgal, Misty Mountain |
| Wurtbad (capital) | Stirland | 222 N | 607 388 | Temperate, unsuitable | yes | - | - | Stirland | 8: Averheim, Flensburg, Fort Oberstyre, Kemperbad, Krugenheim, Niedling, Talabheim, The Moot |
| Dringorackaz | Eastern Badlands | 222 E | 757 640 | Mountain, suitable | no, minor | Timber | - | Karak Azul | 6: Crooked Fang Fort, Desolation of Nagash, Karak Eight Peaks, Kradtommen, Misty Mountain, Spitepeak |
