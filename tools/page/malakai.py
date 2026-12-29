"""Page file of Malakai Makaisson: theme, short lines for the first page, icons and map positions.
Facts and strategy come from strategy/malakai.md. A short line names the line of the brief it stands for (`ref`),
and the build stops when that line is gone. So a changed brief cannot leave an old short line behind."""

META = dict(lord="Malakai Makaisson", brand="Malakai", faction="Masters of Innovation", race="dwarfs", storageKey="malakai_wh3_905_v1", maxTurn=90,
            lead="A disgraced Slayer-Engineer with an airship. Every battle is a field trial: each trial you finish makes your guns better for good.",
            description="Campaign playbook for Malakai Makaisson in Total War: WARHAMMER III, Vanilla, Immortal Empires: timeline with badges, 49 skill points, armies, formation, gear and empire.")
THEME = {"sheet": "#123a5a", "panel": "#0c2a43", "deepsheet": "#0a2439", "raise": "#1a4a70", "line": "#3f7097", "rule": "#24557c", "grid": "rgba(120,170,205,.13)", "ink": "#f4f8fb", "deep": "#06182a",
         "soft": "#bdd3e3", "mute": "#7fa3bf", "hot": "#ff8f52", "onhot": "#1c1006", "glow": "rgba(255,143,82,.22)", "ok": "#63d8a2", "bad": "#ff9f96", "barc": "#1d527c", "own": "#5b9bd5"}
SHIP = ('<path fill="#12395a" d="M4 19C8 9 28 3 52 3s42 6 48 16c-6 10-24 16-48 16S8 29 4 19z"/><path d="M22 6.500c-4 8-4 17 0 25M38 3.800c-3 10-3 20 0 30.400M56 3c2 10 2 22 0 32M74 5c3 9 3 19 0 28M4 19h96"/>'
        '<path fill="#12395a" d="M4 19-1 9h9l6 5M4 19l-5 10h9l6-5"/><path d="M34 35l3 7M50 35.500V42M66 35l-2 7"/><path fill="#ff8f52" stroke="#ff8f52" d="M28 42h44l7-2-6 13H36z"/><path d="M28 47h-6M22 41v12"/>')

# how the airship guild talks about the number of badges. Decoration only
STANDING = [(0, "Expelled from the guild"), (1, "Tinkerer on trial"), (4, "Field engineer"), (8, "Airship captain"), (12, "Master of the sky fleet"), (16, "Redeemed by the guild")]
STAGES = {"Early": "Stage 1: Field trials", "Mid": "Stage 2: Flying fortress", "Late": "Stage 3: Redemption"}
BADGE_ICONS = ["mountain-snow", "flame", "rat", "bomb", "plane-takeoff", "moon", "axe", "eye", "landmark", "ship-wheel", "droplet", "trophy", "crosshair", "shield-check", "gem", "crown"]

# short name of every bar of the timeline, in the order of the brief, and the badges that show it is done
BARS = [("Unite Gianthome Mountains", [0]), ("Take Hell Pit", [2]), ("Start Dragonsbane", [1]), ("Second army guards home", []), ("Start Dreadquake Destruction", [4]),
        ("Guilds: growth, replenishment, a Decree", []), ("Ulrika and Garagrim join", [5, 6]), ("Chaos and Norsca attack", []), ("Clans: gunpowder and artillery", []),
        ("Reinforced Airship Frame, then Short Victory", [9, 11]), ("Dark Lands and Chaos Dwarfs, Rune-Etched Hull", [12])]
TRACKS = {"opening": "Opening", "faction mechanic": "Airship and Adventures", "army": "Army", "threats": "Threats", "research": "Research"}

CYCLE = dict(mid="Trial, upgrade, bigger trial", nodes=[
    ("Run a field trial", "Start one of Malakai's Adventures every 5 turns, from turn 5. It hires units and gives you missions.", "goals-adventures", "missions done"),
    ("Keep the upgrade", "Each mission improves one kind of gun or flyer for good, in all your armies.", "goals-adventures", "better guns win bigger battles"),
    ("Grow the airship", "The Spirit of Grungni recruits on the move. Every better frame opens better compartments.", "empire-airship", "it goes where the fight is"),
    ("Hold only good ground", "Keep Frozen, Mountain, Savannah and Wasteland. Sell Chaotic settlements to your Kislev allies.", "empire-places", "gold pays for the next trial")])

WIN = [
    ("Short Victory requires 4 Legendary Battles in Malakai's Adventures", "Short Victory", "Win 4 Legendary Battles of Malakai's Adventures, build Reinforced Airship Frame and The Silver Hall in Kraka Drak, end the Age of Reckoning in Gorm twice, settle 1 Legendary Grudge."),
    ("Long Victory adds 3 Legendary Grudges", "Long Victory", "Adds 3 Legendary Grudges, all 7 Legendary Battles of Malakai's Adventures and 2000 Oathgold spent in the Forge."),
]
REFRESH = ["Where you start", "The first army", "Where Malakai stands", "Whom Felix heals", "What the airship can do", "What a Thunderbarge can take", "How the Adventures work", "How other Dwarf lords join"]
NEVER = [
    ("Never fly a Thunderbarge", "Never send a Thunderbarge ahead alone", "It has 11560 health, 4 melee defence and a speed of 30. Flying duelists and +500 vs large rockets with 420 m range kill it fast."),
    ("Never drop Ulrika Magdova's Pit of Shades", "Never cast Pit of Shades or The Penumbral Pendulum on your own line", "Both spells hurt allies, Gotrek included."),
    ("Never rely on Rune of Wrath & Ruin", "Never use Rune of Wrath & Ruin to slow something", "It only deals explosion damage to targets on the ground. Rune of Slowness and Master Rune of Slowness slow them."),
    ("Never treat Gyrocopters (Brimstone Guns)", "Never use Gyrocopters (Brimstone Guns) as snipers", "60 m range, flaming, little armour-piercing damage and no bonus vs large."),
    ("Never count on Airship Camp alone", "Never trust Airship Camp alone against ambushes", "It gives +75% ambush defence, not 100%. The Eyes of Grungni, Alert or Blight of the Skaven close the gap."),
    ("Never invest heavily in Uninhabitable", "Never develop Chaotic settlements", "Uninhabitable: +100% construction time, +50% construction cost, -50% building income, -7 growth, -3 Control, -15% replenishment."),
    ("Never assume Guard Hall adds walls", "Never count on walls in minor settlements", "Guard Hall adds troops, but the battle stays unwalled."),
    ("Never build Guild Foundries", "Never build Guild Foundries while you own more settlements than the turn number", "Their income is +5% per turn number and -5% per settlement. Repurposed Guild Foundries has no such penalty."),
]
# (part of the brief that must exist, choice, effect, link)
WHY = [
    ("Cannot be razed on the map; Reinforced Airship Frame", "Airship frame before towns", "It cannot be razed, and Reinforced Airship Frame is a condition of the Short Victory.", "empire-airship"),
    ("Removes a dangerous southern neighbour", "Hell Pit early", "Clan Moulder is gone, and beating Throt gives Malakai +10% hit points.", "empire-places"),
    ("Grapeshot ammunition switch for all Cannon units factionwide", "Dragonsbane as the first Adventure", "3 Cannons at once, and 800 Cannon kills give Grapeshot to every Cannon you own.", "goals-adventures"),
    ("Malakai has 0 armour and 4620 base health", "Malakai shoots, Gotrek blocks", "Malakai has 0 armour. At 180 m he stays out of melee and makes the guns around him stronger.", "battle-map"),
    ("Hard supply lines add only +2% upkeep per extra army", "A Runelord army at Kraka Drak", "It guards home while Malakai is south, for +2% upkeep and -15% on its guns.", "empire-defence"),
    ("grants +5 Thane recruit rank across all provinces", "The Silver Hall in Kraka Drak", "Condition of the Short Victory, and new Thanes start 5 ranks higher everywhere.", "empire-buildings"),
    ("turning Kislev into an allied shield", "Sell Chaotic settlements to Kislev", "You lose a burden and gain an allied shield in the north.", "empire-places"),
    ("Regeneration adds -20% fire weakness on top of listed resistance", "Fire for Trolls, magic for Daemons and ghosts", "Regeneration makes a unit 20% weaker to fire. Daemons resist 20% to 25% of physical damage, ghosts 55%, but not magical attacks.", "battle-drills"),
]
BEATS = [
    ("Cannonball deals 84 + 336 AP per shot", "300 to 450 m", "Cannons shoot Cannonball at artillery and monsters. Gyrocopters go wide to kill the guns that outrange you."),
    ("Toggle Cannons to Grapeshot (200 m)", "Inside 200 m", "Switch Cannons to Grapeshot. Put Deranged Munitions and Ballistics Calibration on the busiest guns."),
    ("10 to 15 m ahead of infantry", "Contact", "Gotrek and Felix stand 10 to 15 m ahead of the line. Ironbreakers hold it, Thunderers fire through the gaps."),
    ("120 seconds have elapsed in battle", "After 120 seconds", "Summon the Spirit of Grungni over enemies that are already fighting. Fire Spear of Grungni at once."),
    ("Fast flying duelists or monsters dive", "When something dives on you", "Master Rune of Slowness or Flash Bomb first, then all guns on the slowed target."),
]
EVERY_TURN = [
    ("End every turn in Airship Camp", "End the turn in Airship Camp when enemies are near", "+75% ambush defence, immune to most attrition, replenishment."),
    ("5 turn cooldown between starts", "Can the next Adventure start?", "One every 5 turns. Keep the gold for it: 2000 to 5000."),
    ("Unhired Adventure units sit in the Hire Mercenaries pool", "Leave units you do not need in the pool", "They cost no upkeep there and make an emergency army in 1 turn."),
    ("Keeps Control at 50 or higher", "Keep Control at 50 or more where you have Deeps", "Below that Repurposed Counting Room loses its bonuses."),
]
HARD = [("+2% supply lines per extra army", "+2%", "upkeep per extra army"), ("-2 Control in all provinces", "-2", "Control in every province"), ("+5% Age of Reckoning target", "+5%", "Age of Reckoning target")]

# armies: id, start of the name in the brief, short name, when, tips = who stands in front
ARMIES = [
    ("flagship", "Spirit of Grungni Flagship", "Spirit of Grungni Flagship", "Malakai, late game", "His endgame army"),
    ("early", "Early Northern Crusher", "Early Northern Crusher", "Malakai, turns 1 to 25", "Skaven, Nurgle and Norsca"),
    ("gunline", "Standard Karaz Ankor Gunline", "Standard Karaz Ankor Gunline", "Runelord, every second army", "Frontier defence and the south"),
    ("sky", "Sky Fleet Supreme", "Sky Fleet Supreme", "Runelord, the sky army", "Chaos Dwarfs and long-range artillery"),
    ("steel", "Runic Steel and Grapeshot", "Runic Steel and Grapeshot", "Runelord, the magic army", "Khorne Daemons"),
]
# Place of the middle of every unit in metres (x to the right, y to the rear, angle). Sizes come from data/formation_dwarfs.md, so blocks must not overlap
ARMS = [(-58.5, 16, -45), (-31.5, 16, 45), (31.5, 16, -45), (58.5, 16, 45)]    # 45 degrees as in the brief: two tips to the enemy, an open lane in the middle. Closer, and the blocks cross
BATTERY = {"Organ Guns": [(-21, 76, 0), (21, 76, 0)], "Cannons": [(-21, 90, 0), (21, 90, 0)], "Master Engineer": [(0, 102, 0)]}
ARMY_BY_TURN = [(1, "early"), (26, "flagship")]                              # turns 1 to 25 are the brief's own window for the first army
MAPS = {
    "flagship": {"Malakai Makaisson": [(0, 46, 0)], "Gotrek": [(-6, -10, 0)], "Felix": [(6, -8, 0)], "Ulrika Magdova": [(14, 48, 0)], "Ironbreakers": ARMS, "Thunderers": [(-44, 44, 0), (44, 44, 0)], **BATTERY,
                 "Gyrocopters": [(-104, 34, 0), (104, 34, 0), (0, -36, 0)], "Thunderbarge": [(-72, 104, 0), (72, 104, 0)]},
    "early": {"Malakai Makaisson": [(0, 48, 0)], "Gotrek": [(-6, -10, 0)], "Felix": [(6, -8, 0)], "Master Engineer": [(0, 96, 0)], "Doomseekers": [(108, 34, 18)], "Miners (Blasting Charges)": [(-108, 34, -18), (-106, 56, -18)],
              "Dwarf Warriors": ARMS, "Thunderers": [(-44, 44, 0), (44, 44, 0), (0, 60, 0)], "Cannons": [(0, 80, 0)], "Cannons (Malakai's Adventures)": [(-43, 80, 0), (43, 80, 0)],
              "Gyrocopters (Brimstone Guns)": [(0, -36, 0)], "Gyrocopters (Malakai's Adventures)": [(-96, -4, 0), (96, -4, 0)]},
    "gunline": {"Runelord": [(0, 34, 0)], "Thane": [(-45, -10, 0), (45, -10, 0)], "Ironbreakers": ARMS, "Longbeards": [(-108, 34, -20), (108, 34, 20)], "Thunderers": [(-65, 46, 0), (-22, 46, 0), (22, 46, 0), (65, 46, 0)],
                "Irondrakes (Trollhammer Torpedoes)": [(-42, 58, 0), (42, 58, 0)], **BATTERY},
    "sky": {"Gyrocopters": [(x, y, 0) for x in (-96, -32, 32, 96) for y in (-30, -4)], "Gyrobombers": [(-60, 24, 0), (-20, 24, 0), (20, 24, 0), (60, 24, 0)], "Thunderbarge": [(-24, 76, 0), (24, 76, 0)],
            "Bugman's Rangers": [(-125, 82, 0), (-91, 82, 0)], "Runelord": [(-108, 92, 0)], "Master Engineer": [(-108, 102, 0)], "Thane": [(-122, 97, 0), (-94, 97, 0)]},
    "steel": {"Runelord": [(0, 34, 0)], "Thane": [(-45, -10, 0)], "Garagrim Ironfist": [(45, -10, 0)], "Ironbreakers": ARMS, "Giant Slayers": [(-112, 36, -20), (112, 36, 20)], "Thunderers": [(-22, 46, 0), (22, 46, 0)],
              "Irondrakes (Trollhammer Torpedoes)": [(-60, 46, 0), (60, 46, 0)], "Gyrobombers": [(-84, -18, 0), (84, -18, 0)], **BATTERY},
}
# the mid army of the sky build hides its ground units in a forest too: "over a hidden forest anchor"
MAPS["mid-sky-squadron"] = {**{u: MAPS["sky"][u] for u in ("Gyrobombers", "Bugman's Rangers", "Runelord", "Master Engineer", "Thane")}, "Gyrocopters": MAPS["sky"]["Gyrocopters"] + [(-32, 52, 0), (32, 52, 0)]}
# best places by unit for armies without a map by hand, from the formation table of the brief: tips 10 to 15 m ahead, Goblin Hewers and Slayers on the flank
TIPS = [(-45, -10, 0), (45, -10, 0)]
PLACES = {"Thane": TIPS, "Garagrim Ironfist": [(45, -10, 0), (-45, -10, 0)], "Dragon Slayer": [(-24, -12, 0), (24, -12, 0)], "Goblin Hewers": [(-88, 50, 0), (88, 50, 0), (132, 58, 0)], "Ulrika Magdova": [(14, 50, 0), (-14, 50, 0)],
          "Thunderbarge": [(-84, 104, 0), (84, 104, 0)],
          "Doomseekers": [(-112, -14, 0), (112, -14, 0), (-146, 24, -20), (146, 24, 20)]}
FOREST = {"sky": (-144, 72, 72, 40), "mid-sky-squadron": (-144, 72, 72, 40)}
MAP_NOTES = {"": "The guns stand in two rows for a reason: side by side, four batteries are 160 m wide, and the 35 m of Gatekeeper's Helm would miss the outer ones.",
             "sky": "The ground units hide in a forest at the side. The Thunderbarges are drawn close to save space: in battle they wait beyond 420 m, or beyond 450 m if a Dreadquake Mortar is there."}
# groups for the quick selection, by the places of the formation table
GROUPS = {"Front": ["Gotrek", "Felix", "Thane", "Garagrim Ironfist", "Ironbreakers", "Dwarf Warriors"], "Second row": ["Malakai Makaisson", "Ulrika Magdova", "Runelord", "Thunderers", "Irondrakes (Trollhammer Torpedoes)", "Irondrakes"],
          "Rear": ["Cannons", "Cannons (Malakai's Adventures)", "Organ Guns", "Master Engineer"], "Flanks": ["Longbeards", "Giant Slayers", "Miners (Blasting Charges)", "Doomseekers"],
          "Air": ["Gyrocopters", "Gyrocopters (Malakai's Adventures)", "Gyrocopters (Brimstone Guns)", "Gyrobombers", "Thunderbarge"]}
GROUPS_OF = {"sky": {"Air": GROUPS["Air"], "In the forest": ["Bugman's Rangers", "Runelord", "Master Engineer", "Thane"]}}
GROUPS["Front"] += ["Dragon Slayer"]
GROUPS["Flanks"] += ["Goblin Hewers", "Slayers"]
GROUPS_OF["mid-sky-squadron"] = GROUPS_OF["sky"]
# places that only the control groups of the brief name: (army, unit) -> (number of the group, place, his words)
HIDE = "Hide deep in forest cover to prevent airborne leadership penalties"
PLACE_FROM_GROUP = {("early", "Dwarf Warriors"): (1, "front", "Form the early Chevron wall"), ("early", "Doomseekers"): (2, "flank", "Doomseekers guard the rear flank or shred low-armour infantry blobs"),
                    ("gunline", "Runelord"): (2, "second row", "Runelord stays behind the center casting Master Rune of Slowness and Rune of Negation"),
                    **{("sky", n): (1, "hidden", HIDE) for n in ("Runelord", "Thane", "Master Engineer", "Bugman's Rangers")}}
# short names the strategist uses in his texts
NICK = {"Trollhammers": "Irondrakes (Trollhammer Torpedoes)", "Brimstone Guns": "Gyrocopters (Brimstone Guns)"}
NICK_FOE = {"Deathshrieker rockets": "Deathshrieker Rocket Launcher"}
# cases of "What to do when" that need an enemy or a unit: words of the case -> (races, units). The others fit every battle
DRILL_FOR = {"Fighting Khorne": (["Khorne", "Warriors of Chaos", "Daemons of Chaos"], []), "Fighting Chaos Dwarfs": (["Chaos Dwarfs"], []), "Fighting Norsca or Clan Moulder": (["Norsca", "Skaven"], []),
             "Fighting Vampire Counts": (["Vampire Counts"], []), "Enemy infantry blobs around Gotrek": ([], ["Gotrek", "Ulrika Magdova"]), "120 seconds have elapsed": ([], ["Malakai Makaisson"]),
             "A Thunderbarge (11560 HP) or Gyrocopter takes": ([], ["Malakai Makaisson", "Thunderbarge"]), "Malakai takes chip damage": ([], ["Malakai Makaisson"])}
# circles on the map: unit -> abilities of the brief. Radius or reach comes from the ability tables. The first one shows at once
AURAS = {"Malakai Makaisson": ["Artillery Master", "The Eyes of Grungni", "Deranged Munitions Upgraded", "Makaisson's Persuader"], "Master Engineer": ["Gatekeeper's Helm", "Prospector's Spyglass", "Ballistics Calibration", "Restock!", "Flash Bomb"],
         "Garagrim Ironfist": ["The War-Mourner"], "Felix": ["Blood Oath", "Committed Blood Oath"], "Runelord": ["Rune of Oath & Steel", "Rune of Negation", "Rune of Wrath & Ruin", "Master Rune of Slowness"], "Thunderbarge": ["Spear of Grungni"]}
# steps of a battle on the map, in the order of BEATS: view, units to select, abilities to show, enemy gun. Only steps whose units are there appear
STEPS = [(2, ["Cannons", "Cannons (Malakai's Adventures)", "Gyrocopters", "Gyrocopters (Malakai's Adventures)"], [], "Warp Lightning Cannons"), (1, ["Cannons", "Cannons (Malakai's Adventures)", "Organ Guns", "Malakai Makaisson", "Master Engineer"], ["Deranged Munitions Upgraded", "Ballistics Calibration"], ""),
         (0, ["Gotrek", "Felix", "Thane", "Garagrim Ironfist", "Ironbreakers", "Dwarf Warriors", "Thunderers"], [], ""), (1, ["Malakai Makaisson"], [], ""), (0, ["Runelord", "Master Engineer", "Thunderers", "Irondrakes (Trollhammer Torpedoes)", "Ulrika Magdova"], ["Master Rune of Slowness", "Flash Bomb"], "")]


def step_text(i, text, here):
    """Text of step i for an army. here = {unit: count}. Same advice as the brief, but only about units that are there."""
    if i == 1 and "Malakai Makaisson" not in here:          # only he has Deranged Munitions
        text = text.replace("Put Deranged Munitions and Ballistics Calibration on", "Put Ballistics Calibration on")
    if i == 1 and "Master Engineer" not in here:            # only he has Ballistics Calibration
        text = text.replace("Put Deranged Munitions and Ballistics Calibration on", "Put Deranged Munitions on").replace(" Put Ballistics Calibration on the busiest guns.", "")
    if i == 2 and "Gotrek" not in here:
        tip = "The Thane and Garagrim Ironfist stand" if {"Thane", "Garagrim Ironfist"} <= set(here) else "The Thanes stand" if here.get("Thane", 0) > 1 else "The Thane stands" if "Thane" in here else ""
        text = text.replace("Gotrek and Felix stand 10 to 15 m ahead of the line.", tip + " 10 to 15 m ahead of the line." if tip else "").strip()
    if i == 4:
        have = [t for u, t in (("Runelord", "Master Rune of Slowness"), ("Master Engineer", "Flash Bomb")) if u in here]
        text = text.replace("Master Rune of Slowness or Flash Bomb", " or ".join(have)) if have else ""
    return text


STEP_NEEDS = {3: "Malakai Makaisson"}                                          # only he can summon the Spirit of Grungni
# armies with steps of their own: (words of the brief, heading, text, view, units, abilities, enemy gun)
STEPS_OF = {"sky": [
    ("Hold Thunderbarges back beyond 420 m", "Barges wait", "Hold the Thunderbarges beyond 420 m, or beyond 450 m if a Dreadquake Mortar is there. Deathshrieker rockets can aim at flyers and have +500 vs large.", 2, ["Thunderbarge"], [], "Dreadquake Mortar"),
    ("sending 8 Vanguard non-flaming Gyrocopters", "Kill the guns", "Send the Gyrocopters onto Deathshrieker Rocket Launcher and Dreadquake Mortar first. They also kite Bale Taurus.", 1, ["Gyrocopters"], [], "Deathshrieker Rocket Launcher"),
    ("use 4 standard Gyrobombers", "Kill the shooters", "Gyrobombers clear Infernal Guard (Fireglaives) at 145 m, Infernal Castellan at 180 m, Blunderbusses and K'daai.", 1, ["Gyrobombers"], [], "Infernal Castellan"),
    ("move Thunderbarges into 300 m for Spear of Grungni", "Barges move in", "Now the Thunderbarges come to 300 m for Spear of Grungni, then to 100 m for the broadsides.", 1, ["Thunderbarge"], ["Spear of Grungni"], "")]}
STEPS_OF["mid-sky-squadron"] = STEPS_OF["sky"]                                 # without the steps of the Thunderbarges, which this army does not have yet
MAP_NOTES["mid-sky-squadron"] = "The ground units hide in a forest at the side."
ARMY_FACTS = {a: f"Dragonsbane gives 3 Cannons (Malakai's Adventures) for all your armies together. This army uses {n} of them." for a, n in (("early", 2), ("early-slayer-trial", 2), ("early-runic-frontier", 1), ("early-hold-levy", 1))}
# A reason of the strategist says how many units an ability covers. The build measures it on the map and speaks up when it covers fewer, for every army and enemy where his words stand on the page: army, who, ability, units with his number, his words
REACH_CLAIMS = [("steel", "Garagrim Ironfist", "The War-Mourner", {"Ironbreakers": 4}, "covers all 4 Ironbreakers instead of only 2"),
                ("mid-slayer-airship", "Garagrim Ironfist", "The War-Mourner", {"Giant Slayers": 4}, "Two lines fit all 4 wide Giant Slayer units"),
                ("late-slayer-airship", "Garagrim Ironfist", "The War-Mourner", {"Giant Slayers": 4}, "Two lines fit all 4 wide Giant Slayer units"),
                ("mid-runic-daemon-guard", "Garagrim Ironfist", "The War-Mourner", {"Longbeards": 4}, "covers all 4 Longbeards instead of only 2"),
                ("mid-runic-gunline", "Runelord", "Rune of Hearth & Home", {"Thane": 2, "Longbeards": 4}, "covers both Thanes and the central Longbeards with 55 m"),
                ("mid-runic-gunline", "Runelord", "Forgefire", {"Longbeards": 2}, "2 central Longbeards with 35 m Forgefire"),
                ("mid-hold-phalanx", "Lord", "Aura of Endurance", {"Thane": 2, "Longbeards": 2}, "cover both Thanes and the 2 central Longbeards"),
                ("late-hold-bulwark", "Lord", "Aura of Endurance", {"Ironbreakers": 2, "Hammerers": 2}, "cover the 2 central Ironbreakers and both Hammerers"),
                ("mid-slayer-hunt", "Daemon Slayer", "Glorious Death", {"Slayers": 4}, "covers 4 of 6 Slayers"),
                ("late-slayer-throng", "Daemon Slayer", "Glorious Death", {"Giant Slayers": 3}, "covers 3 of 5 Giant Slayers"),
                ("steel", "Garagrim Ironfist", "The War-Mourner", {"Ironbreakers": 4}, "covering all 4 spread Ironbreakers with magical attacks"),
                *(("steel", "Garagrim Ironfist", "The War-Mourner", {"Giant Slayers": 2}, words) for words in ("inside Garagrim Ironfist's 55 m The War-Mourner aura", "Organ Guns inside Garagrim Ironfist's 55 m aura", "inside Garagrim Ironfist's 55 m magical-attack aura")),
                ("late-slayer-airship", "Garagrim Ironfist", "The War-Mourner", {"Giant Slayers": 4}, "The War-Mourner aura over all 4 Giant Slayers at launch"),
                ("late-slayer-airship", "Garagrim Ironfist", "The War-Mourner", {"Giant Slayers": 4}, "The War-Mourner aura centered on all 4 Giant Slayers"),
                ("mid-hold-phalanx", "Lord", "Aura of Endurance", {"Hammerers": 2}, "inside his 35 m Aura of Endurance"),
                ("mid-airship-battery", "Malakai Makaisson", "Deranged Munitions Upgraded", {"Irondrakes": 1}, "inside Malakai Makaisson's 35 m Deranged"),
                ("late-hold-bulwark", "Lord", "Aura of Endurance", {"Ironbreakers": 2}, "over both front Ironbreakers"),
                *((army, "Master Engineer", "Gatekeeper's Helm", {"Organ Guns": n}, words) for army, n, words in (
                    ("flagship", 2, "still within 35 m of Master Engineer"), ("gunline", 2, "staying inside Master Engineer's 35 m aura"),
                    *((x, 2, "behind the centre inside Master Engineer's aura") for x in ("flagship", "gunline", "steel", "late-hold-bulwark"))))]
# A step of the strategist that also gives a place: the unit goes there on the map and in the table. (enemy, army): units, where, his words
STEP_PLACES = {("Skaven (Clan Eshin)", "late-hold-bulwark"): [("1 Lord", "rear", "the Lord plus 2 Hammerers wait inside behind the guns")]}
SWAP_FACTS = {("Early Runic Frontier", "Warriors of Chaos"): "The swap takes this army from 3 Thunderers to 5."}
FOE_FACTS = {**{n: "Flyers see hidden units no better than your other units do. They are only faster, so they get close sooner." for n in ("Clan Eshin", "Dark Elves", "Wood Elves")},
             "Kislev": "Daughters of the Forest, the faction of Mother Ostankya, can recruit Cave Bats, and those fly. No other faction of Kislev has a flyer.",
             "High Elves": "Arcane Phoenix and Flamespyre Phoenix resist 40% of fire damage. Frostheart Phoenix has no fire resistance."}
FRIEND_FACTS = {"Reikland": "On turn 1 Middenheim belongs to Middenland, not to Reikland.",
                "Knights of Caledor": "On turn 1 Darkhold belongs to Dark Land Orcs. Imrik holds The Fortress of Vorag, and he starts at war with Clan Helhein, a Dwarf faction.",
                "The Great Orthodoxy": "The tables have the -60 for a destroyed faction. They do not say who holds it against you.",
                "Ursun Revivalists": "+40 is the value for giving a settlement away. The tables do not say if a sale counts too."}
HERO_FACTS = {"Runesmith": "Hold Warden Throng already uses all 3 copies of Rune of Iron. In the place of a Thane the Runesmith can wear that one, as an extra hero he goes without."}
# The section "When things go wrong" on the Empire page: a short title of ours, then the risks and the cases of the strategist that belong to it, by the first words of their titles
TROUBLE = [("The north attacks while Malakai is away", ["Multi-front northern invasions"], ["A second war opens in Norsca", "Kraka Drak is lost"]),
           ("The treasury runs dry", ["Adventure activation gold drain"], ["Treasury runs dry"]),
           ("Control falls below 50", ["Hard Control -2"], ["Control drops below 50"]),
           ("Thunderbarges under fire", ["Thunderbarge losses"], []),
           ("Chaos Dwarfs come from the southeast", ["Chaos Dwarf Dreadquake Mortars"], ["Chaos Dwarfs attack from the southeast"]),
           ("Khorne shrugs off your damage", ["Khorne Physical Resistance"], []),
           ("Ambush near Hell Pit", ["Ambush attacks"], []),
           ("Land that costs more than it gives", ["Uninhabitable Chaotic climate"], []),
           ("The Undead attack Silver Pinnacle", ["Undead counter-attacks"], []),
           ("Kislev falls", [], ["Kislev collapses"]),
           ("The grudge target is out of reach", [], ["An Age of Reckoning target"])]
# What each row of compartments is for, in a word or two. The first words of the row in the building table, then our label
SHIP_ROWS = {"Cargo Racks": "Growth, replenishment", "Beer Hall": "Upkeep", "Target Practice": "Experience", "Engine Room": "Speed, summon", "Compact Forge": "Artillery", "Engineering Workbench": "Aircraft, engineers",
             "Arms Store": "Shooters", "Bunks": "Infantry", "Signals System": "Range of its bonuses"}
# Words the playbook uses and the game does not explain. The build stops when a word is not used any more
GLOSSARY = [("Chevron", "Pairs of infantry units set at 45 degrees, like two roofs side by side, with open lanes between them. The enemy runs into the arms, and your guns shoot through the lanes."),
         ("V-gap", "The open lane in a Chevron. Units that shoot straight need it."),
         ("Tip", "The point of a Chevron that the enemy reaches first. A Thane or Gotrek stands just ahead of it."),
         ("Refused flanks", "A straight line in which the outer unit on each side stands back, so that nobody gets around it easily."),
         ("Second wave", "Infantry behind the first line. It fills a hole or strikes when the enemy is tired."),
         ("Pin", "To hold an enemy in melee, so that he cannot move on and your guns can hit him."),
         ("Blob", "Many enemies packed together around one of your units. The best target for area fire."),
         ("Killbox", "The ground that all your guns can hit at the same time."),
         ("AP", "Armour-piercing damage. Armour does not reduce it."),
         ("vs large", "Extra damage against monsters, cavalry and other big targets."),
         ("Magical attacks", "They go past Physical Resistance, for example that of Daemons and Ethereals."),
         ("Circle of influence", "The area around the airship on the campaign map. Armies inside it share some of its bonuses."),
         ("Frame", "The size of the airship. Each better frame opens the next compartments.")]
FIELD_VIEWS = [("Formation", (-165, -66, 330, 220)), ("Up to 200 m", (-255, -224, 510, 340)), ("Up to 450 m", (-480, -510, 960, 640))]

# reach chart: name in the data, shot (None = longest), label, extra range with its reason
REACH_OWN = [("Cannons", "Cannonball", "Cannons, Cannonball", (506, "Laboured +15%")), ("Organ Guns", None, "Organ Guns", (420, "Dig In! x1.4")), ("*Spear of Grungni", None, "Spear of Grungni (Thunderbarge)", None),
             ("Cannons", "Grapeshot", "Cannons, Grapeshot", (230, "Laboured +15%")), ("Malakai Makaisson", None, "Malakai Makaisson", None), ("Ulrika Magdova", None, "Ulrika Magdova", None),
             ("Irondrakes (Trollhammer Torpedoes)", None, "Irondrakes (Trollhammer Torpedoes)", None), ("Thunderers", None, "Thunderers", (174, "two technologies +20%")), ("Gyrobombers", None, "Gyrobombers", None),
             ("Gyrocopters", None, "Gyrocopters", None), ("Thunderbarge", None, "Thunderbarge, all guns", None), ("Goblin Hewers", None, "Goblin Hewers", None), ("Gyrocopters (Brimstone Guns)", None, "Gyrocopters (Brimstone Guns)", None), ("Ironbreakers", None, "Ironbreakers, Blasting Charges", None)]
REACH_FOE = [("chaos_dwarfs", "Dreadquake Mortar"), ("skaven", "Warp Lightning Cannons"), ("chaos_dwarfs", "Deathshrieker Rocket Launcher"), ("warriors_of_chaos", "Hellcannon"), ("skaven", "Plagueclaw Catapults"), ("khorne", "Skullcannon"),
             ("chaos_dwarfs", "Magma Cannon"), ("skaven", "Warplock Jezzails"), ("chaos_dwarfs", "Infernal Castellan"), ("chaos_dwarfs", "Infernal Guard (Fireglaives)")]

TRAITS = [("tr1", "Throt the Unclean", "Hell Pit is your second target anyway."), ("tr2", "Zhatan the Black", "Pushes Cannons from 440 m to 506 m, past the 450 m of the Dreadquake Mortar. Counts for the army of the lord who has it."), ("tr3", "Daemon Prince", "Conquer in the Chaos Wastes only for the trait, then sell the land."),
          ("tr4", "Archaon the Everchosen", "Conquer in the Chaos Wastes only for the trait, then sell the land."), ("tr5", "Drazhoath the Ashen", "More income from every province."), ("tr6", "Throgg", "Found at The Monolith of Flesh.")]
# the ids are those of the older page, so finished Adventures stay finished
ADV = {"Dragonsbane": ("adv1", "flame"), "Dreadquake Destruction": ("adv2", "bomb"), "Bloodletting": ("adv3", "droplet"), "Vampireslayer": ("adv5", "moon"), "The Skaven Scheme": ("adv4", "rat"), "Goblin's Monstrosity": ("adv6", "axe"), "Anger of the Forest": ("adv7", "tree-pine")}

# what each build is for, in the words of the user (2026-12-29): "Most efficient" and "Best option" said nothing. Wins over the label in strategy/malakai_builds.md
LABELS = {"Sky Artillery Flagship": "All-rounder", "Ironbreaker Anvil": "Against melee armies", "Blackpowder Gunline": "Maximum firepower",
          "Karaz Ankor Gunline": "All-rounder", "Sky Fleet Armada": "Against artillery", "Runic Daemon Breaker": "Against Daemons", "Hold Warden Throng": "Defends a hold"}
# builds: a kind of army and the lord who leads it. Levels, gear and heroes follow the build. id -> army and time for each stage of the campaign.
# The builds of the main lord are the main build and the variants of the brief, by letter. The other builds have the id of their army. New tables of the strategist (Build, Stage of) win over this list
OWN_STAGES = {"early": ("early", "Turns 1 to 25"), "late": ("flagship", "")}    # the brief gives all his builds the same two armies
BUILDS = {"main": OWN_STAGES, "A": OWN_STAGES, "B": OWN_STAGES, "C": OWN_STAGES, "gunline": {"late": ("gunline", "")}, "sky": {"late": ("sky", "")}, "steel": {"late": ("steel", "")}}
START_ARMY = "early"                                                           # the first army grows out of the one of turn 1
GENERIC = ["Runelord", "Lord", "Daemon Slayer"]                               # every other lord is legendary and stands on the page of the main lord

# for make_additions.py: characters whose skill trees go to the strategist, the parts of his answer, and what the player wants
LEVELS = ["Malakai Makaisson", "Runelord", "Lord", "Daemon Slayer", "Thane", "Master Engineer", "Runesmith", "Dragon Slayer", "Gotrek", "Felix", "Ulrika Magdova", "Garagrim Ironfist"]
# part "late": the late enemies the user named on 2026-12-28, the friends next door, and the words by which a row of the brief counts on a friend
LATE = dict(enemies=["Skaven", "The Empire", "Dark Elves", "High Elves", "Wood Elves"], next_door=["Kislev", "Dwarfs"], friends=["Kislev", "Dwarfs", "The Empire", "Bretonnia", "Grand Cathay", "High Elves", "Wood Elves"],
            words=r"Kislev|Ice Court|Ursun Revivalists|Great Orthodoxy|Druzhina|Ropsmenn|Karak Kadrin|Karaz-a-Karak|Ungrim|Thorgrim|Trade Agreement|non-aggression|\| Ally|allied|Confederat",
            guards=["Spirit of Grungni Flagship", "Standard Karaz Ankor Gunline"])
LEVEL_PARTS = ["Malakai's builds: the tables Build, Stage of and New army",
               "Malakai's builds: Level path of Malakai for each build, Gear of and Trait of Malakai",
               "generic lords: the tables Build, Stage of and New army",
               "generic lords: Level path, Gear of and Trait of the Runelord, the Lord and the Daemon Slayer",
               "regular heroes: Level path and Gear of Thane, Master Engineer, Runesmith and Dragon Slayer, for each build that has them",
               "legendary heroes: Level path and Gear of Gotrek, Felix, Ulrika Magdova and Garagrim Ironfist, for each build that has them",
               "swaps for the new armies"]
LEVEL_WISH = ["Malakai and the generic lords are kept completely apart.",
              "Malakai gets options: a main build, one for the front line with Ironbreakers, one for the gunline. How he is levelled, what he wears, which traits he hunts and which heroes go with him depend on the army he leads.",
              "The generic lords get optional builds too. The label of each one says what it is for: All-rounder, against one kind of enemy, or lore friendly.",
              "Every build can be chosen in the Battle tab as an early, a mid and a late army. For one enemy he swaps up to 2 units out and 2 in.",
              "He builds his armies around Thanes rather than Runesmiths. Lowering corruption is not their main job."]
MAIN_BUILD = ("Caps Alert at +30% ambush defence", "Main build: ambush defence and experience", "Alert against ambushes outside Airship Camp, then Mentor for the heroes.")
OLD_BUILDS = {"anvil": "ironbreaker-anvil", "A": "ironbreaker-anvil", "B": "blackpowder-gunline", "C": "slayer-airship-expedition"}      # names of older pages, for a saved choice
# tests of the strategist's answer that still fail, by the name of the test. The page is built all the same, leaves the army out and says what is open
OPEN = {}                                                                   # failed tests of check_brief.py that wait for the strategist: name of the test -> what the page says
CHECKS_SKIP = ["When you take Fire & Fury"]                                 # the build does not take this skill
CHECKS_EXTRA = ["Does Ulrika Magdova's one slot take a Rune? The tables give her a slot of that kind and do not shut her out.",
                "Is Malakai immortal from the start? His skill tree has no such skill."]
ACT_IDS, OATH_IDS, LEGEND_IDS = ["act1", "act2", "act3"], ["oath1", "oath3", "oath2"], ["gotrek_felix", "ulrika", "garagrim"]

WORDS = dict(ownarmy="Malakai's own army", advtitle="Malakai's Adventures", advhead="Malakai's Adventures, in this order", advtext="One start every 5 turns. The price buys the units, the missions give the upgrades for good.",
             special="* The version you hire from Malakai's Adventures.", ship="The Spirit of Grungni", shiptab="Spirit of Grungni", shiptext="Your moving city, and the only one that cannot be razed. The better frame opens the better compartments, so the frame comes first.",
             story="Expelled, then redeemed", slots={" (Malakai's Adventures)": "*", "Irondrakes (Trollhammer Torpedoes)": "Trollhammers", "Gyrocopters (Brimstone Guns)": "Brimstone Guns", "Miners (Blasting Charges)": "Miners"})

# ---------------------------------------------------------------- the map of settlements. Tiers: strategy/<lord>_map.md. Positions, climate, walls, neighbours: data/map_<lord>_*.md
TIERS = {"S": ("Hold at any price", "#e9b949"), "A": ("Worth the trip", "#63d8a2"), "B": ("Leave to an ally", "#6fb1ea"), "C": ("Only if it is easy", "#b9a3e3"), "D": ("Trap, do not settle", "#ff7d72"), "-": ("No tier yet", "#a9bccb")}
# start of the row in the brief -> settlements that get a pin (first one carries the label), side of the label, value: (kind, short text, words of the row that prove it)
LAND = {
    "Kraka Drak": (["Kraka Drak"], "t", [("army", "New Thanes start 5 ranks higher everywhere", "+5 Thane recruit rank across all provinces"), ("goal", "Short Victory needs The Silver Hall here", "The Silver Hall is a Short Victory objective")]),
    "Lair of the Troll King": (["Lair of the Troll King"], "l", [("hold", "Completes your start province", "completes starting province"), ("goal", "Counts for the Grudge The Umgi of Chaos", "The Umgi of Chaos")]),
    "Sjoktraken": (["Sjoktraken"], "r", [("gold", "A port for Dwarf Wharf", "Dwarf Wharf"), ("hold", "Completes your start province", "completes starting province")]),
    "Hell Pit": (["Hell Pit"], "b", [("army", "Beating Throt: +10% hit points for Malakai", "(+10% HP)"), ("hold", "Sheltered by Kislev", "Sheltered by Kislev"), ("goal", "Counts for the Grudge The Thaggoraki Menace", "The Thaggoraki Menace")]),
    "Kislev, Zavastra": (["Kislev", "Zavastra", "Praag", "Erengrad"], "b", [("ally", "Shields your south", "Kislev shields your south"), ("goal", "A Trade Agreement completes missions in two Adventures", "Trade Agreement completes")]),
    "Northern Chaos Wastes": (["The Forest of Decay", "Bilious Cliffs", "Dark Tower", "The Writhing Fortress"], "b", [("trap", "Uninhabitable for you", "Uninhabitable"), ("army", "Go there only for the traits of Daemon Prince and Archaon", "Conquer only to defeat Daemon Prince and Archaon"), ("ally", "Sold to Ursun Revivalists or The Ice Court it shields the north", "to build an Order northern shield")]),
    "Norscan Mountain Holds": (["The Forbidden Citadel", "The Tower of Khrakk", "Sarl Encampment", "Monolith of Borkill the Bloody-Handed", "Doomkeep", "Graeling Moot"], "b", [("gold", "Take and sell, for example to Kislev", "!selling them pays"), ("hold", "No walls: Dwarf main buildings add none in Norscan homeland", "*homeland"), ("goal", "All 6 with Lair of the Troll King complete the Grudge The Umgi of Chaos", "complete The Umgi of Chaos Legendary Grudge")]),
    "Silver Pinnacle": (["Silver Pinnacle"], "r", [("gold", "Reclaimed Hold: 800 gold", "Reclaimed Hold grants 800 gold"), ("army", "No Vampiric attrition, +25% hero action success", "+25% hero action success chance"), ("goal", "Completes the Grudge The Shame of Silver Pinnacle", "Completes The Shame of Silver Pinnacle")]),
    "The Volary": (["Granite Spikes", "The Volary"], "b", [("army", "Beating Zhatan: +15% Artillery range for that army", "+15% Artillery range own army"), ("trap", "The Volary is Uninhabitable, Granite Spikes is not", "The Volary is Chaotic (Uninhabitable)")]),
    "Uzkulak": (["Uzkulak"], "t", [("goal", "Step to the Grudge The Fallen Ones, which opens Underway travel", "unlocks Underway travel")]),
    "Zharr-Naggrund": (["Zharr-Naggrund"], "r", [("gold", "500 gold, 30 Oathgold, +10 research", "landmark adds 500 gold, 30 Oathgold, and +10 research"), ("gold", "Unique Deeps: 7 free slots, all building costs -10%", "-10% factionwide building cost")]),
    "Black Fortress": (["Black Fortress"], "r", [("gold", "Beating Drazhoath: +10% settlement income everywhere", "+10% settlement building income factionwide")]),
    "Karak Kadrin": (["Karak Kadrin"], "l", [("army", "Slayers: -5% upkeep, +2 recruit rank", "-5% Slayer upkeep and +2 Slayer recruit rank"), ("ally", "Friend first, joins you through the Book of Grudges", "Confederate via Book of Grudges")]),
    "Karaz-a-Karak": (["Karaz-a-Karak"], "l", [("army", "+5% campaign movement for all armies, cheaper Gyrocopters", "+5% campaign movement all armies"), ("gold", "Great Hold: up to 300 gold and 9 slots", "up to 300 gold and 9 slots")]),
    "Mount Gunbad": (["Mount Gunbad"], "r", [("gold", "Brightstone Mine: 800 gold, 8 Golden Idols, +10% trade tariffs", "800 gold, 8 Golden Idols, +10% trade tariffs"), ("army", "Artillery upkeep -5% in all armies", "-5% artillery upkeep all armies")]),
    "Karag Dromar": (["Karag Dromar"], "l", [("gold", "Bugman's Brewery: 100 Dwarf Beer, Hostelry and Ranger Barracks 25% cheaper", "-25% cost and -1 turn"), ("hold", "+10 Control", "+10 Control")]),
    "Karak Eight Peaks": (["Karak Eight Peaks"], "r", [("gold", "Unique Deeps without Blocked Tunnels, +10% trade tariffs", "+10% trade tariffs"), ("army", "+20% movement for armies that start here", "+20% movement starting here")]),
    "Karak Izor": (["Karak Izor"], "l", [("army", "+1 Global recruitment capacity", "+1 Global recruitment capacity factionwide"), ("gold", "Copper Mountain: 500 gold at tier 2", "500 gold at tier 2")]),
    "Dark Tower": (["Dark Tower"], "r", [("trap", "Uninhabitable for you, and far in the east", "Uninhabitable Chaotic province capital far to the east"), ("army", "Beating Sayl the Faithless: +20% spell resistance for Infantry", "+20% spell resistance for Infantry")]),
    "Fort Straghov": (["Fort Straghov"], "l", [("ally", "Kislev guards your western border there", "Kislev guards your western border")]),
    "Fort Ostrosk": (["Fort Ostrosk"], "l", [("ally", "Buffer of friends south of Norsca", "strong Order buffer south of Norsca")]),
    "Winter Pyre": (["Winter Pyre"], "l", [("hold", "Unites Mountains of Hel with The Forbidden Citadel", "unify Mountains of Hel"), ("trap", "Never gets walls", "unwalled Norscan homeland town")]),
    "Karak Vlag": (["Karak Vlag"], "r", [("goal", "Hold of the old Dwarf realm: settles grudges", "settles old-realm grudges"), ("army", "Underway travel, once Retake the Realms is done", "Underway Network hub after Retake the Realms")]),
    "Karak Ungor": (["Karak Ungor"], "r", [("goal", "Its province counts for the Grudge Retake the Realms", "required province for Retake the Realms"), ("hold", "Links the north with Karak Kadrin", "connects your northern realm south toward Karak Kadrin")]),
    "Galbaraz": (["Galbaraz"], "l", [("gold", "Oathgold Mine: 800 gold and 20 Oathgold", "800 gold, 20 Oathgold"), ("army", "+1 Runesmith capacity and recruit rank", "+1 Runesmith cap")]),
}
PIN_TIER = {"The Volary": ("D", "Sell or raze The Volary")}                   # one pin that differs from its row
# rows that stand for whole provinces: every settlement of them gets a pin
PROVINCES = {"Northern Chaos Wastes": ["The Noisome Tumour", "The Blood Marshes", "The Cold Mires"]}
# answers whose letter and reason do not fit together. They show no tier until the strategist has decided
TIER_OPEN = {}
# decided by the player: tier and his reason
TIER_PLAYER = {"Norscan Mountain Holds": ("C", "Take them and sell them, for example to Kislev. Holding this land costs too much, but selling them pays in the mid and late game.")}
# facts from the game files, where a reason of the strategist is not exact
LAND_NOTES = {}
FACTS = {"Control drops below 50 in a Deeps Hold on Hard difficulty": "A Runesmith lowers corruption by 2 in his province. A Thane does not: he adds 1 Control.",
         "An Age of Reckoning target spikes too high to reach Gorm tier safely": "Delaying raises the target after it by 20%, but the delayed age ends without a penalty. Not delaying is the risk if you have many Grudge Settler units: an age that ends below 25% adds 100% to their upkeep for 15 turns, below 50% it adds 50%.",
         "Northern Cauldron Defender": "Dragonsbane gives 3 of these Cannons in all, and the Early Northern Crusher uses 2. Both armies together need 4."}
KIND_NAMES = {"gold": "Economy", "army": "Military", "hold": "Defence", "ally": "Diplomacy", "goal": "Goal or Grudge", "trap": "Trap"}
# the way of the three acts, and the words of the story that say so
ROUTE = [("Kraka Drak", "Hell Pit", "drive south to purge Clan Moulder from Hell Pit"), ("Hell Pit", "Silver Pinnacle", "The Shame of Silver Pinnacle"), ("Silver Pinnacle", "Zharr-Naggrund", "Push southeast past Silver Pinnacle into the Dark Lands"), ("Zharr-Naggrund", "Black Fortress", "De-Towered from Drazhoath the Ashen")]
# name of an area -> settlements whose middle carries it
AREAS = [("Norsca", ["Varg Camp"]), ("Chaos Wastes", ["The Crystal Spires", "The Writhing Fortress"]), ("Kislev", ["Vitevo", "Castle Alexandronov"]), ("The Empire", ["Altdorf", "Hergig"]), ("World's Edge Mountains", ["Karak Raziak", "Zhufbar"]), ("Dark Lands", ["The Falls of Doom", "Black Fang"]), ("Badlands", ["Ekrund", "Stonemine Tower"]), ("Grand Cathay", ["Nan-Gau", "Dragon's Crossroad"]), ("The Vaults", ["Zarakzil", "Karak Bhufdar"])]
VIEWS = [("Whole map", (430, 10, 870, 696)), ("Home and the north", (430, 20, 460, 368)), ("Way to the Dark Lands", (690, 230, 460, 368)), ("Karaz Ankor and the south", (480, 340, 470, 376))]
