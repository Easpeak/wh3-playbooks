"""Page file of Belegar Ironhammer: theme, short lines for the first page, icons and map positions.
Facts and strategy come from strategy/belegar*.md. A short line names the line of the brief it stands for (`ref`),
and the build stops when that line is gone. So a changed brief cannot leave an old short line behind."""

META = dict(lord="Belegar Ironhammer", brand="Belegar", faction="Clan Angrund", race="dwarfs", storageKey="belegar_wh3_905_v1", maxTurn=90,
            lead="A king without a hold, and four dead forefathers who march with him. One army, one road: back to Karak Eight Peaks.",
            description="Campaign playbook for Belegar Ironhammer in Total War: WARHAMMER III, Vanilla, Immortal Empires: timeline with badges, 49 skill points, armies, formation, gear and empire.")
# stone of the deep halls, copper light. The accent stays orange, because the texts of the page call it so
THEME = {"sheet": "#1a2b2b", "panel": "#101d1e", "deepsheet": "#0d181a", "raise": "#263d3b", "line": "#56766f", "rule": "#32504b", "grid": "rgba(222,184,116,.055)", "ink": "#f6f2e7", "deep": "#071011",
         "soft": "#d0d8cd", "mute": "#93a99f", "hot": "#f29c4a", "onhot": "#1f1204", "glow": "rgba(242,156,74,.22)", "ok": "#5fd6a0", "bad": "#ff9d90", "barc": "#29605a", "own": "#58b9ae"}
# the mark of the page: eight peaks, the gate of the hold in the highest one
SHIP = ('<path fill="#1f3b39" d="M-4 50 4 36 9 43 16 26 22 35 29 17 35 28 42 11 48 24 56 3 63 24 70 13 76 27 83 21 88 35 96 30 108 50z"/><path d="M42 11l3 7M56 3l-4 10 4 4 5-3M70 13l-2 8M29 17l3 6M16 26l3 5M83 21l2 8"/>'
        '<path fill="#f29c4a" stroke="#f29c4a" d="M50 50V38a6 6 0 0 1 12 0v12z"/><path d="M-4 50h112"/>')
# the one who walks along the timeline: the banner of the king, and two spirits on each side
MARKER = ('<path fill="#29605a" d="M35 9h34v27l-17 9-17-9z"/><path d="M52 3v50M30 9h44"/><path fill="#f29c4a" stroke="#f29c4a" d="M44 16h16v7H44z"/><path stroke="#f29c4a" stroke-width="3.500" d="M52 23v11"/>'
          '<g stroke-dasharray="3 2.500" fill="rgba(208,216,205,.16)"><path d="M2 52V38a6.500 6.500 0 0 1 13 0v14l-3-3-3.500 3-3.500-3z"/><path d="M19 52V36a6.500 6.500 0 0 1 13 0v16l-3-3-3.500 3-3.500-3z"/><path d="M72 52V36a6.500 6.500 0 0 1 13 0v16l-3-3-3.500 3-3.500-3z"/><path d="M89 52V38a6.500 6.500 0 0 1 13 0v14l-3-3-3.500 3-3.500-3z"/></g>')
# the goal on the strip of the turns: the peaks stand where the usual window for Karak Eight Peaks ends, turn 35
PEAKS = "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 360 70'%3E%3Cpath fill='%23223d3b' stroke='%2356766f' d='M0 70 18 46 32 58 58 26 76 44 98 16 118 36 148 2 176 36 200 14 222 40 248 22 268 46 292 34 308 52 328 44 360 70z'/%3E%3Cpath fill='none' stroke='%23d0d8cd' stroke-opacity='.45' d='M58 26l-8 10 8 5 7-6zM98 16l-10 12 10 6 9-8zM148 2l-13 15 13 8 12-8zM200 14l-10 13 10 6 9-9zM248 22l-9 10 9 5 7-6zM292 34l-7 8 7 4 6-5z'/%3E%3C/svg%3E"
CSS = f"""
/* Belegar: stone instead of a blueprint, and the Eight Peaks on the strip of the turns */
.plan{{background-size:100% 20px}}.cycle{{background-image:none}}
.sky{{background:url("data:image/svg+xml,{PEAKS}") no-repeat calc(38.2% - 10px) 8px/360px 70px}}
"""

# how the clan talks about the number of badges. Decoration only
STANDING = [(0, "King without a hold"), (1, "Exile of the Eight Peaks"), (4, "Lord of The Vaults"), (8, "Reclaimer on the road east"), (12, "King under Eight Peaks"), (16, "True King of the Karaz Ankor")]
STAGES = {n: n for n in ("Act I: The Exile Forge", "Act II: The Fourth Reckoning", "Act III: True King of the Karaz Ankor")}
BADGE_ICONS = ["ghost", "pickaxe", "handshake", "rat", "mountain", "anchor", "hammer", "scroll-text", "flag", "door-open", "axe", "skull", "landmark", "trophy", "crown", "gem"]

# short name of every bar of the timeline, in the order of the brief, and the badges that show it is done
BARS = [("Unite The Vaults", [0, 2]), ("Take Skavenblight", [3]), ("Storm Karak Eight Peaks", [8]),
        ("Broken Nose, Skrag, Clan Skryre", [0, 3, 4]), ("Crooked Moon, Clan Mors, Ironclaw Orcs", []), ("Chaos Dwarfs, Khorne, the Undead", []),
        ("One army, save the Decrees", []), ("Ancestor Tombs, Forge, confederations", [12, 14]),
        ("Guilds: growth, replenishment, a Decree", []), ("Clans: crossbows and gunpowder", []), ("Construction Guilds, then late Clans", []),
        ("Exile Rush", []), ("Eight Peaks Assault", []), ("True King's Throng and new lords", [])]
TRACKS = {"opening": "Opening", "faction mechanic": "Exile and return", "army": "Army", "threats": "Threats", "research": "Research"}

CYCLE = dict(mid="Exile, throne, return of the clans", nodes=[
    ("Endure the exile", "One army only. The +50% upkeep of the exile makes a second one ruinous, and four Ancestors fight for no upkeep.", "battle-army", "no gold is wasted"),
    ("Clear the west", "Unite The Vaults, build Copper Mountain in Karak Izor, take Skavenblight from Ikit Claw.", "empire-places", "nobody stands behind you"),
    ("Take the throne", "Storm Karak Eight Peaks. The upkeep penalty ends for good and An Oath Fulfilled begins.", "goals-first", "new lords start at rank 6"),
    ("Call the clans", "Raise armies of your own around Thanes, hunt Skarsnik, and settle grudges until the other holds join you.", "empire-mechanics", "every hold makes the next one easier")])

WIN = [
    ("Short Victory requires Karak Eight Peaks, 1 Legendary Grudge", "Short Victory", "Hold Karak Eight Peaks, complete 1 Legendary Grudge, destroy Crooked Moon Mutinous Gits and Crooked Moon, reach 60 ranks with Belegar and his Ancestors together, and end an Age of Reckoning in Gorm tier twice."),
    ("complete Long Victory (3 Legendary Grudges, 2,000 Oathgold spent in Forge, Ancestor Tombs)", "Long Victory", "Adds 3 Legendary Grudges, 2000 Oathgold spent in the Forge, Ancestor Tombs in Karak Eight Peaks, and an Ornate Great Gate in Karak Eight Peaks, Skavenblight or Zharr-Naggrund."),
]
REFRESH = ["How many armies", "Who marches with Belegar", "What hurts the Ancestors", "The Rune that hurts your own", "The first province", "The road", "What wins"]
NEVER = [
    ("Never recruit a second full standing army", "Never raise a second full army before Karak Eight Peaks falls", "+50% upkeep and +2% supply lines break the economy before a second hold pays for it."),
    ("Never cast Rune of Wrath & Ruin", "Never cast Rune of Wrath & Ruin on Belegar or your Thanes", "It hurts allies within 15 m and slows nobody."),
    ("Never send Ethereal Ancestors unscreened", "Never send the Ancestors alone into magical damage", "It goes past their 55% physical resistance, and they have 0 armour."),
    ("Never invade or trespass in Athel Loren", "Never enter Athel Loren early", "Uninhabitable: -50% income, -15% replenishment, no walls. And the Wood Elves shred an early army."),
    ("Never assume Guard Hall gives walls", "Never count on walls in Zarakzil or Karak Bhufdar", "Minor settlements stay unwalled, whatever garrison building stands there."),
    ("Never spend your starting High King Decrees", "Never spend the first High King Decrees on minor settlements", "A Great Gate costs 9000 gold, 2 growth points and 1 Decree. Skavenblight and Karak Eight Peaks have 7 free Deeps slots."),
    ("Never ignore the Age of Reckoning", "Never ignore the Age of Reckoning, never wait too long for Karak Eight Peaks", "Elgi tier costs 15 growth and 2 Control everywhere, and the lord in Karak Eight Peaks gains experience every turn."),
]
# (part of the brief that must exist, choice, effect, link)
WHY = [
    ("Field strictly one lean army until Karak Eight Peaks falls", "One army until Karak Eight Peaks", "A second one pays supply lines on top of the +50% upkeep of the exile.", "empire-defence"),
    ("cost 0 upkeep, offset their own Hero slots", "All four Ancestors in one army", "They cost no upkeep, and each brings the Hero slot he needs.", "lord-heroes"),
    ("Costs 4,000g for +500g/turn, +30 growth", "Copper Mountain first", "+500 gold, +30 growth and 2 Ironbreakers in the garrison, so Belegar can leave.", "empire-buildings"),
    ("Removes the biggest western threat before you leave The Vaults", "Skavenblight before the march east", "Ikit Claw is gone from your back, his trait gives +10 Research Rate, and the Deeps have 7 free slots.", "empire-places"),
    ("Capturing Karak Eight Peaks removes the +50% upkeep penalty permanently", "Karak Eight Peaks before everything else in the east", "The penalty never comes back, and new lords start 5 ranks higher.", "goals-first"),
    ("steps forward into magical threats that bypass Ancestors' physical resistance", "Belegar in front when magic comes, the Ancestors behind", "He has 120 armour. They have none, only a resistance that magic ignores.", "battle-map"),
    ("Anchored around physical Thanes rather than Runesmiths", "New armies around Thanes", "They hold the tips of the line with armour and shields. A Runelord brings the stronger Runes.", "command-build"),
    ("Spend at least 2,000 Oathgold to satisfy Long Victory", "Spend Oathgold in the Forge", "2000 spent Oathgold are a condition of the Long Victory, and the gear keeps the Ancestors alive.", "lord-gear"),
]
BEATS = [
    ("focus-fire those units with Cannons or Grudge Throwers first", "300 to 440 m", "Cannons and Grudge Throwers shoot at enemy artillery and at weapons teams with magical damage first."),
    ("fire straight through the gaps", "Inside 300 m", "Organ Guns open at 300 m, crossbows at 160 m, Thunderers at 145 m. The lanes in the line stay open for them."),
    ("lock the three Chevron tips", "Contact", "Belegar, King Lunn and Halkenhaf stand ahead of the line and hold the enemy. The infantry behind them keeps the lanes open, Hammerers strike what is pinned."),
    ("Cast Rune of Negation immediately on that Ancestor", "When magic hits an Ancestor", "Rune of Negation on him at once, 40% damage resistance. He goes back behind the shields, Belegar steps forward."),
    ("Drop Rune of Slowness or Flash Bomb on the flyer", "When something dives on your guns", "Rune of Slowness or Flash Bomb first, then all guns on the slowed target."),
]
EVERY_TURN = [
    ("end turns in Encamp or Underway stance whenever operating near Skaven territory", "End the turn in Encamp or Underway stance near Skaven", "Until Unflappable and Valaya's Protection are there, the stance is your protection against ambushes."),
    ("The 15-turn cycle nears completion with settled grudges still below 25% of target", "How far is the Age of Reckoning?", "It lasts 15 turns. Below 25% it costs growth and Control everywhere, from 75% it pays."),
    ("Repurposed Counting Room (-1% global upkeep at Control 50+", "Keep Control at 50 or more where you have Deeps", "Below that Repurposed Counting Room loses its bonus."),
    ("ask for military access before crossing", "Ask before you cross the land of a friend", "Trespassing costs relations, and the friends in the west guard your home."),
]
HARD = [("+2% Supply Lines", "+2%", "upkeep per extra army"), ("to cancel Hard's -2 Control penalty", "-2", "Control in every province"), ("modified by previous tier and +5% on Hard", "+5%", "Age of Reckoning target")]

# armies of the brief: id, start of the name, short name, when, against whom
ARMIES = [
    ("exile-rush", "Exile Rush", "Exile Rush", "Belegar, turns 1 to 15", "The west: Broken Nose, Skrag, Clan Skryre"),
    ("true-king", "True King's Throng", "True King's Throng", "Belegar, late game", "Every enemy"),
    ("runic-chevron", "Runic Chevron", "Runic Chevron", "Runelord, every second army", "Greenskins, Skaven, Ogres and the Undead"),
    ("cold-steel", "Cold Steel and Gromril", "Cold Steel and Gromril", "Lord, the army without fire", "Khorne, Daemons and Chaos Dwarfs"),
]
ARMY_BY_TURN = [(1, "exile-rush"), (16, "eight-peaks-assault"), (36, "true-king")]


# ---- the armies on the map. Every place comes from the metres of the strategist: strategy/belegar_places.md. x to the right, y to the rear, angle.
# Sizes come from data/formation_dwarfs.md. "15 m behind the arms" counts from their rear, "55 m behind the front line" from the middle of the line at y = 16
def chevron(gap, w=30, d=8):
    """Two pairs at 45 degrees, an open lane of `gap` metres between them: places, tip, front, rear, outer end."""
    h = (w + d) / 2 * .5 ** .5
    a, b = gap / 2 + h, gap / 2 + 3 * h + .3
    r = lambda v: round(v, 1)
    return [(-r(b), 16, -45), (-r(a), 16, 45), (r(a), 16, -45), (r(b), 16, 45)], r((a + b) / 2), r(16 - h), r(16 + h), r(b + h)


both = lambda *ps: [q for x, y, t in ps for q in ((-x, y, -t), (x, y, t))]      # the same place left and right
box = lambda front, back, who, y=71: {front: both((22.5, y, 0)), back: both((22.5, y + 25, 0)), who: [(0, y + 12.5, 0)]}      # 2 x 2 batteries, 15 m between the rows, the engineer in the exact centre
LB = dict(w=29, d=7.5)
MAPS, _d = {}, "Dramar Hammerfist"


def _trio(tip, front, ahead, lord="Belegar Ironhammer"):
    y = round(front - ahead, 1)
    return {lord: [(0, y, 0)], "King Lunn Ironhammer": [(-tip, y, 0)], "Halkenhaf Stonebeard": [(tip, y, 0)]}


arms, tip, top, rear, edge = chevron(15)                     # 34.5 m from Belegar to the tips, as he says
MAPS["true-king"] = {**_trio(tip, top, 12), "Throni Ironbrow": [(0, 49, 0)], "Ironbreakers": arms, "Hammerers": both((tip, rear + 15 + 4.3, 0)), "Bugman's Rangers": [(-round(edge + 40.5), 16, 0), (round(edge + 40.5), 16, 0), (-round(edge + 40.5), 30, 0)],
                     "Thunderers": both((21.6, 39.5, -5)), **box("Organ Guns", "Cannons", _d)}
MAPS["exile-rush"] = {"Belegar Ironhammer": [(0, -7.8, 0)], "King Lunn Ironhammer": [(-9, -7.8, 0)], "Halkenhaf Stonebeard": [(9, -7.8, 0)], "Dwarf Warriors": both((22, 16, 0), (52, 26, 24)), "Hammerers": [(0, 39, 0)], "Throni Ironbrow": [(-22, 35, 0)],
                      "Thunderers": both((21.6, 47.5, 5)), "Rangers": [(-62, 48, 0), (62, 48, 0), (-33, 59, 0), (33, 59, 0), (0, 59, 0)], "Grudge Throwers": [(-22.5, 72, 0), (22.5, 72, 0), (0, 97, 0)], _d: [(0, 84.5, 0)]}
arms, tip, top, rear, edge = chevron(15, **LB)
MAPS["eight-peaks-assault"] = {**_trio(tip, top, 20), "Throni Ironbrow": [(-22, 48, 0)], "Longbeards": arms, "Hammerers": [(0, rear + 15 + 4.3, 0)], "Bugman's Rangers": both((round(edge + 35.5), 16, -12), (round(edge + 35.5), 31, -12)), "Thunderers": both((21.6, 39, 0)), **box("Grudge Throwers", "Cannons", _d)}
arms, tip, top, rear, edge = chevron(18, **LB)
MAPS["gunline-vanguard"] = {**_trio(tip, top, 20), "Throni Ironbrow": [(0, 47, 0)], "Longbeards": arms + [(0, 130, 0)], "Thunderers": both((21.6, 39, 0), (65, 43, 0)), "Irondrakes (Trollhammer Torpedoes)": both((tip, 49, 0)), **box("Grudge Throwers", "Cannons", _d)}
_wide, _drakes = [(83, 31, 45)], {"Thunderers": both((21.6, 39.5, 0), (68, 49, 0)), "Irondrakes (Trollhammer Torpedoes)": both((32, 46.5, 0))}
MAPS["frontier-chevron"] = {"Runelord": [(0, 47, 0)], "Thane": both((tip, round(top - 20, 1), 0)), "Longbeards": arms + both(*_wide), **_drakes, **box("Grudge Throwers", "Cannons", "Master Engineer")}
_six = both((21.6, 39.5, 0), (64.8, 39.5, 0), (43.2, 50, 0))      # two staggered ranks, 20 m and 30 m behind the lanes
MAPS["gromril-anvil"] = {"Lord": [(0, round(top - 12, 1), 0)], "Thane": both((tip, round(top - 12, 1), 0)), "Longbeards": arms, "Slayers": both((97, 50, 0)), "Thunderers": _six, **box("Grudge Throwers", "Cannons", "Master Engineer", 76)}
arms, tip, top, rear, edge = chevron(18)
MAPS["cold-steel"] = {"Lord": [(0, round(top - 12, 1), 0)], "Thane": both((tip, round(top - 12, 1), 0)), "Ironbreakers": arms, "Giant Slayers": both((97, 50, 0)), "Thunderers": _six, **box("Organ Guns", "Cannons", "Master Engineer", 76)}
MAPS["belegar-ironwall"] = {**_trio(tip, top, 12), "Throni Ironbrow": [(0, 48, 0)], "Ironbreakers": arms, "Longbeards": both((86, 31, 45)), "Thunderers": [(0, 39.5, 0), (-56, 49, 0), (56, 49, 0)], "Irondrakes (Trollhammer Torpedoes)": both((56, 55.5, 0)), **box("Organ Guns", "Cannons", _d)}
MAPS["runic-chevron"] = {"Runelord": [(0, 47, 0)], "Thane": both((tip, round(top - 20, 1), 0)), "Ironbreakers": arms, "Longbeards": both((86, 31, 45)), **_drakes, **box("Organ Guns", "Cannons", "Master Engineer")}
# a small line people can see in front of the guns, everybody else in Stalk: three on each side 120 to 150 m out, the axes 75 m to the side of the place where the enemy meets Belegar
_stalk = {"Belegar Ironhammer": [(0, -7.8, 0)], "Halkenhaf Stonebeard": [(15, -7.8, 0)], "King Lunn Ironhammer": [(96, -72, 0)], "Throni Ironbrow": [(0, 28, 0)],
          "Bugman's Rangers": both((124, -58, -50), (136, -34, -50), (142, -8, -50)), "Rangers (Great Weapons)": [(-75, -48, 60), (75, -48, -60), (80, -72, -60)]}
MAPS["underway-ambushers"] = {**_stalk, "Longbeards": both((19.5, 16, 0)), **box("Grudge Throwers", "Cannons", _d, 40)}
MAPS["oathkeepers-of-the-deeps"] = {**_stalk, "Ironbreakers": both((20, 16, 0)), **box("Organ Guns", "Cannons", _d, 40)}
# the air fleets: two wings, the Thunderbarges in the middle 50 m apart, the rest behind them. The ground units hide in a corner
_hide = {"Bugman's Rangers": [(-146, 92, 0), (-112, 92, 0)]}
_air = {"Thunderbarge": both((39, 10, 0)), "Gyrocopters": both((92, -34, 0), (124, -34, 0), (108, -60, 0)), "Gyrobombers": both((18, 88, 0))}
MAPS["belegar-sky-fleet"] = {**_air, **_hide, "Gyrocopters (Brimstone Guns)": [(-34, 52, 0), (0, 52, 0), (34, 52, 0)], "Belegar Ironhammer": [(-129, 104, 0)], "King Lunn Ironhammer": [(-141, 104, 0)], "Halkenhaf Stonebeard": [(-117, 104, 0)], "Throni Ironbrow": [(-135, 114, 0)], _d: [(-123, 114, 0)]}
MAPS["sky-fleet"] = {**_air, **_hide, "Gyrocopters (Brimstone Guns)": both((17, 52, 0), (51, 52, 0)), "Runelord": [(-135, 106, 0)], "Master Engineer": [(-123, 106, 0)], "Thane": [(-147, 106, 0), (-111, 106, 0)]}
FOREST = {"belegar-sky-fleet": (-168, 83, 78, 38), "sky-fleet": (-168, 83, 78, 30)}
# Slayers in lines of 40 m, as he wants them. Alone they stand 60 m wide
DEEPER = {("slayer-throng", "Slayers"): 40, ("slayer-oathsworn", "Giant Slayers"): 40}
MAPS["slayer-throng"] = {"Slayers": both((25, 16, 0), (75, 16, 0), (125, 16, 0)), "Daemon Slayer": [(0, 14, 0)], "Dragon Slayer": [(9, 3, 0)], "Slayer Pirates": both((75, 48, 0), (137, 48, 0)), "Goblin Hewers": both((22, 53, 0)),
                         "Thane": [(0, 65, 0)], "Longbeards": both((62, 77, 0)), "Cannons": both((25, 77, 0)), "Master Engineer": [(0, 77, 0)]}
MAPS["slayer-oathsworn"] = {"Doomseekers": both((26.8, 16, 0), (80.3, 16, 0)), "Giant Slayers": both((30, 52, 0), (74, 52, 0)), "Daemon Slayer": [(-4.5, 52, 0)], "Dragon Slayer": [(4.5, 52, 0)], "Slayer Pirates": both((82, 79, 0)), "Goblin Hewers": both((22, 89, 0)),
                            "Thane": [(0, 101, 0)], "Ironbreakers": both((62, 113, 0)), "Cannons": both((25, 113, 0)), "Master Engineer": [(0, 113, 0)]}
SET_BY_HAND = True                                          # arrange() and moved() of the builder read other words. by_words() sets the new places against an enemy
PLACES = {}
# places of units that come in early or mid for one enemy: nobody has written them, so they follow the reason of the swap
SWAP_PLACES = {("Skaven", "exile-rush"): {"Dwarf Warriors": both((82, 39, 24))}, ("Skaven", "eight-peaks-assault"): {"Longbeards": both((62, 43, 30))}, ("Greenskins", "eight-peaks-assault"): {"Irondrakes (Trollhammer Torpedoes)": [(14.2, 39, 0), (42, 39, 0)]},
               ("Skaven", "gunline-vanguard"): {"Bugman's Rangers": both((103, 16, -12))}, ("Vampire Counts", "gunline-vanguard"): {"Hammerers": both((22, 58, 0))}, ("Skaven", "frontier-chevron"): {"Bugman's Rangers": both((116, 11, -12))},
               ("Chaos Dwarfs", "frontier-chevron"): {"Thunderers": both((25.8, 47, 0))}, ("Khorne", "frontier-chevron"): {"Slayers": both((54, 86, 90))}, ("Skaven", "slayer-throng"): {"Longbeards": both((32, 94, 0))},
               ("Wood Elves", "slayer-throng"): {"Irondrakes": both((22, 37, 0))}, ("Vampire Counts", "slayer-throng"): {"Hammerers": both((50, 35, 0))}, ("Skaven", "underway-ambushers"): {"Longbeards": both((52, 20, 18))}}
MAP_NOTES = {"": "The batteries stand in two rows of two, so that all four are inside the 35 m of Gatekeeper's Helm and Prospector's Spyglass.",
             "exile-rush": "The advice puts Hammerers and Thunderers behind the same gap. On the map the Hammerers stand in front, the Thunderers 25 m behind the line.",
             "underway-ambushers": "The units on both sides are in Stalk. The enemy sees Belegar, one Ancestor, the Longbeards and the guns.", "oathkeepers-of-the-deeps": "The units on both sides are in Stalk. The enemy sees Belegar, one Ancestor, the Ironbreakers and the guns.",
             "belegar-sky-fleet": "The ground units hide in a forest at the side. Flyers that wait beyond 450 m are drawn closer to save space.", "sky-fleet": "The ground units hide in a forest at the side. Flyers that wait beyond 450 m are drawn closer to save space.",
             "slayer-throng": "Slayers are drawn at the 40 m he asks for. Without your drag they stand 60 m wide.", "slayer-oathsworn": "Giant Slayers are drawn at the 40 m he asks for. Without your drag they stand 60 m wide."}
ARMS = chevron(15)[0]
# groups for the quick selection and the table, by the places of the formation table. Armies that use a unit in another way have groups of their own
_G = {"Front": ["Belegar Ironhammer", "King Lunn Ironhammer", "Halkenhaf Stonebeard", "Lord", "Daemon Slayer", "Dragon Slayer", "Thane", "Ironbreakers", "Dwarf Warriors", "Slayers", "Doomseekers"],
      "Second row": ["Throni Ironbrow", "Runelord", "Hammerers", "Thunderers", "Irondrakes (Trollhammer Torpedoes)", "Irondrakes", "Rangers", "Slayer Pirates", "Goblin Hewers"],
      "Rear": ["Dramar Hammerfist", "Master Engineer", "Organ Guns", "Cannons", "Grudge Throwers", "Flame Cannons"], "Flanks": ["Longbeards", "Giant Slayers", "Bugman's Rangers", "Rangers (Great Weapons)", "Miners"],
      "Air": ["Gyrocopters", "Gyrocopters (Brimstone Guns)", "Gyrobombers", "Thunderbarge"]}


def _groups(**move):
    """The usual groups, with some units in another one."""
    g = {k: [n for n in v if not any(n in m for m in move.values())] for k, v in _G.items()}
    for k, m in move.items():
        g.setdefault(k.replace("_", " "), []).extend(m)
    return g


GROUPS = _G
_stalkers, _anchor = ["King Lunn Ironhammer", "Bugman's Rangers", "Rangers (Great Weapons)"], ["Belegar Ironhammer", "King Lunn Ironhammer", "Halkenhaf Stonebeard", "Throni Ironbrow", "Dramar Hammerfist", "Runelord", "Thane", "Master Engineer", "Bugman's Rangers"]
GROUPS_OF = {**{a: _groups(Front=["Longbeards"]) for a in ("eight-peaks-assault", "gunline-vanguard", "frontier-chevron")}, "gromril-anvil": _groups(Front=["Longbeards"], Flanks=["Slayers"]),
             "underway-ambushers": _groups(Front=["Longbeards"], In_Stalk=_stalkers), "oathkeepers-of-the-deeps": _groups(In_Stalk=_stalkers),
             **{a: {"Air": _G["Air"], "In the forest": _anchor} for a in ("belegar-sky-fleet", "sky-fleet")},
             "slayer-throng": _groups(Rear=["Longbeards", "Thane"]), "slayer-oathsworn": _groups(Second_row=["Giant Slayers", "Daemon Slayer", "Dragon Slayer"], Rear=["Ironbreakers", "Thane"])}
# short names the strategist uses in his texts. NO_NICK: first words that mean something else
NICK = {"Trollhammers": "Irondrakes (Trollhammer Torpedoes)", "Brimstone Gyrocopters": "Gyrocopters (Brimstone Guns)", "Brimstone guns": "Gyrocopters (Brimstone Guns)", "King Lunn": "King Lunn Ironhammer", **{w: ("King Lunn Ironhammer", "Halkenhaf Stonebeard") for w in ("Ancestor Thanes", "Ethereal Thanes", "V-tip heroes")}, "Slayers": ("Slayers", "Giant Slayers"), "Rangers": ("Rangers", "Bugman's Rangers", "Rangers (Great Weapons)")}
NO_NICK = ("King", "Dragon", "Daemon")
NICK_FOE = {"Jezzails": "Warplock Jezzails", "Terrorgheists": ("Terrorgheist", "Death Shriek Terrorgheist"), "Deathshriekers": "Deathshrieker Rocket Launcher", "Helstorm Rocket Batteries": "Helstorm Rocket Battery"}
# paragraphs of the brief that belong to no table: place on the page, heading, first and last words
ASIDE = {"start": ("Another way to start: upkeep first", "If you prefer immediate upkeep relief over early missile damage", "Skrag, and Ikit Claw."), "command": ("A lord with a name", "Mikael Leadstrong (unlocked only by completing"),
         "tech": ("Not before Ikit Claw", "Valaya's Protection requires 9 earlier Guilds technologies", "early Ikit Claw")}
# places that only the control groups of the brief name: (army, unit) -> (number of the group, place, his words)
_cast = "Cast Rune of Slowness, Negation, and Oath & Steel "
PLACE_FROM_GROUP = {("true-king", "Throni Ironbrow"): (7, "second row", "Support the front line from 15 m behind the center Ironbreakers with Runes"), ("eight-peaks-assault", "Throni Ironbrow"): (7, "second row", _cast + "from safely behind the Longbeards"),
                    ("gunline-vanguard", "Throni Ironbrow"): (6, "second row", "Cast Rune of Slowness on chargers and Rune of Negation on Ancestors from behind center"), ("belegar-ironwall", "Throni Ironbrow"): (6, "second row", _cast + "behind the center Ironbreakers"),
                    ("eight-peaks-assault", "Thunderers"): (4, "second row", "Fire directly down Chevron corridors or through breached siege gates into Trolls and Black Orcs")}
# cases of "What to do when" that need an enemy or a unit: words of the case -> (races, units). The others fit every battle
DRILL_FOR = {"Enemy Skaven bring Warp Lightning Cannons": (["Skaven"], ["King Lunn Ironhammer"]), "Enemy Skaven bring Warplock Jezzails": (["Skaven"], ["King Lunn Ironhammer"]), "Clan Skryre has a Doomrocket": (["Skaven"], []),
             "You face non-magical early Greenskins": (["Greenskins", "Ogre Kingdoms"], ["King Lunn Ironhammer"]), "An Ethereal Ancestor gets clipped": ([], ["King Lunn Ironhammer"])}
# circles on the map: unit -> abilities of the brief. Radius or reach comes from the ability tables. The first one shows at once
AURAS = {"Belegar Ironhammer": ["Mighty Oath Stone", "Aura of Endurance", "Stand Your Ground!"], "Lord": ["Aura of Endurance", "Stand Your Ground!"], "Runelord": ["Rune of Hearth & Home", "Forgefire", "Rune of Slowness", "Rune of Negation", "Rune of Oath & Steel"],
         "Throni Ironbrow": ["Rune of Slowness", "Rune of Negation", "Rune of Oath & Steel"], "Daemon Slayer": ["Glorious Death"], "Thunderbarge": ["Spear of Grungni"],
         **{n: ["Gatekeeper's Helm", "Prospector's Spyglass", "Ballistics Calibration", "Restock!", "Flash Bomb"] for n in ("Dramar Hammerfist", "Master Engineer")}}
# steps of a battle on the map, in the order of BEATS: view, units to select, abilities to show, enemy gun. Only steps whose units are there appear
STEPS = [(2, ["Cannons", "Grudge Throwers", "Gyrocopters"], [], "Warp Lightning Cannons"), (1, ["Organ Guns", "Flame Cannons", "Bugman's Rangers", "Rangers", "Thunderers", "Irondrakes (Trollhammer Torpedoes)", "Goblin Hewers", "Slayer Pirates"], [], ""),
         (0, ["Belegar Ironhammer", "King Lunn Ironhammer", "Halkenhaf Stonebeard", "Lord", "Thane", "Daemon Slayer", "Dragon Slayer", "Ironbreakers", "Longbeards", "Dwarf Warriors", "Slayers", "Giant Slayers", "Doomseekers", "Hammerers"], [], ""),
         (0, ["King Lunn Ironhammer", "Halkenhaf Stonebeard", "Throni Ironbrow", "Belegar Ironhammer"], ["Rune of Negation"], ""),
         (0, ["Throni Ironbrow", "Runelord", "Dramar Hammerfist", "Master Engineer", "Thunderers", "Irondrakes (Trollhammer Torpedoes)"], ["Rune of Slowness", "Flash Bomb"], "")]


def step_text(i, text, here):
    """Text of step i for an army. here = {unit: count}. Same advice as the brief, but only about units that are there."""
    some = lambda ps: [t for ns, t in ps if any(n in here for n in ns)]
    if i == 0:
        text = text.replace("Cannons and Grudge Throwers shoot", " and ".join(some([(["Cannons"], "Cannons"), (["Grudge Throwers"], "Grudge Throwers")])) + " shoot")
    if i == 1:
        ls = some([(["Organ Guns"], "Organ Guns open at 300 m"), (["Flame Cannons"], "Flame Cannons at 280 m"), (["Irondrakes (Trollhammer Torpedoes)"], "Trollhammers at 170 m"), (["Bugman's Rangers", "Rangers"], "crossbows at 160 m"), (["Thunderers"], "Thunderers at 145 m"), (["Slayer Pirates"], "Slayer Pirates at 90 m"), (["Goblin Hewers"], "Goblin Hewers at 80 m")])
        ls = [ls[0].replace(" at ", " open at ") if "open" not in ls[0] else ls[0], *ls[1:]] if ls else []
        text = (ls[0][0].upper() + ", ".join(ls)[1:] + "." + (" The lanes in the line stay open for them." if {"Thunderers", "Organ Guns"} & set(here) and not {"Slayers", "Doomseekers"} & set(here) else "")) if ls else ""
    if i == 4:
        have = some([(["Runelord", "Throni Ironbrow"], "Rune of Slowness"), (["Master Engineer", "Dramar Hammerfist"], "Flash Bomb")])
        text = text.replace("Rune of Slowness or Flash Bomb", " or ".join(have)) if have else ""
    return text


STEP_NEEDS = {3: "King Lunn Ironhammer"}
_sky = lambda ref: [
    (ref, "Thunderbarges", "Hold the Thunderbarges out of range of the enemy artillery, because its long guns can aim at flyers.", 2, ["Thunderbarge"], [], "Dreadquake Mortar"),
    ("fast 100-speed Gyrocopters", "Gyrocopters", "Gyrocopters go wide on both sides and silence the guns first, with shots that reach 100 m.", 1, ["Gyrocopters"], [], "Warp Lightning Cannons"),
    ("Ground anchor", "Contact", "The ground units stay hidden.", 1, ["Gyrocopters", "Thunderbarge", "Gyrocopters (Brimstone Guns)", "Gyrobombers"], ["Spear of Grungni"], "")]
STEPS_OF = {"belegar-sky-fleet": _sky("Thunderbarges held beyond enemy artillery range until Gyrocopters clear long-range guns"), "sky-fleet": _sky("Thunderbarges held beyond enemy artillery range until Gyrocopters silence long-range guns")}
# A reason of the strategist says how many units an ability covers. The build measures it on the map and speaks up when it covers fewer: army, who, ability, units with his number, his words
_AURA = "Aura of Endurance"
REACH_CLAIMS = [("true-king", "Belegar Ironhammer", _AURA, {"Ironbreakers": 2}, "covers at least half of both inner Ironbreakers"), ("belegar-ironwall", "Belegar Ironhammer", _AURA, {"Ironbreakers": 2}, "brings half of both inner Ironbreakers inside his 35 m Aura of Endurance"),
                ("gromril-anvil", "Lord", _AURA, {"Longbeards": 2}, "keeps half of both inner Longbeards inside his 35 m Aura of Endurance"), ("cold-steel", "Lord", _AURA, {"Ironbreakers": 2}, "keeps half of both inner Ironbreakers inside his 35 m Aura of Endurance"),
                ("exile-rush", "Belegar Ironhammer", "Mighty Oath Stone", {"Dwarf Warriors": 2}, "keeps both center Dwarf Warriors inside Belegar's 55 m Mighty Oath Stone"), ("eight-peaks-assault", "Belegar Ironhammer", "Mighty Oath Stone", {"Longbeards": 2}, "inner pair sits inside Belegar's 55 m Mighty Oath Stone"),
                ("runic-chevron", "Runelord", "Rune of Hearth & Home", {"Ironbreakers": 2}, "inner pair sits inside Runelord's 55 m Rune of Hearth & Home aura"),
                ("slayer-throng", "Daemon Slayer", "Glorious Death", {"Slayers": 2}, "covers the center two to three units once compressed in melee"), ("slayer-oathsworn", "Daemon Slayer", "Glorious Death", {"Giant Slayers": 2}, "covers the center two to three units in melee")]
ARMY_FACTS = {}
_magic = "Magical damage hurts a Lord and Thanes like any other damage. They only have no 55% physical resistance to lose, as the Ancestors have."
FOE_FACTS = {"Dark Elves": _magic, "Bretonnia": _magic, "Khorne": "Chaos Furies (Khorne) and Valkia the Bloody fly too. No unit of Khorne resists fire. The Daemons resist 20% to 25% of physical damage.",
             "High Elves": "Arcane Phoenix and Flamespyre Phoenix resist 40% of fire damage. Frostheart Phoenix has no fire resistance.",
             "Wood Elves": "Glade Guard (Starfire Shafts) come from a building of tier 1, so they are not only a late enemy.", "Vampire Counts": "Cairn Wraiths come from a building of tier 2, so they can be there early.",
             "Vampire Coast": "Carronades and Syreens come from buildings of tier 2, so they can be there early.", "Chaos Dwarfs": "The Iron Daemon comes from a building of tier 2, so it can be there early."}
RESERVE = {"Gotrek": "Embed both into Belegar's stack", "Felix": "Embed both into Belegar's stack", "Garagrim Ironfist": "Embed him in the Slayer Oathsworn army", "Runesmith": "Generic Runesmiths are not embedded in standard generic armies"}
SKILL_FACTS = {("Throni Ironbrow", s): f"{s} is an action of the Hero on the campaign map. The skill opens it and makes it stronger. It does nothing by itself." for s in ("Sharpen Weapons", "Harden Armour")}
KIT_FACTS = {"Ironwarden's Shield": "It needs Wine. The only sure source is Sartosa, and that is not part of the plan.",
             "Ironwarden's Tankard": "Liquid Fortification heals 0.1% of health per second, and only while his leadership is above wavering.",
             "Alaric's Armour": "One copy in a campaign: for King Lunn in the Ranger Vanguard or for a Lord in Cold Steel and Gromril, not for both."}
# general steps that give way when his step against one enemy sends the same flyers in at once
_at_once = r"Thunderbarges (?:advance immediately|and \w+ (?:non-flaming |AP )?Gyrocopters (?:engage immediately|push in immediately|focus-fire))"
GIVES_WAY = {"Thunderbarges": _at_once, "Gyrocopters": _at_once}
# a fact beside the reason of a step: (enemy, army) -> text
STEP_FACTS = {("The Empire (Wissenland & Nuln)", "cold-steel"): _magic, ("Khorne", "cold-steel"): _magic}
# numbers in his words that mean a part of the units: one for each lane, the four in the arms of the Chevron
COUNT_OK = ("One Thunderer covers each open lane", "all four Longbeards")
LEFT_OUT = {"Updates the remaining count cleanly after swapping two Bugman's Rangers out for Giant Slayers.": "a remark about the table, not about the battle"}
LEFT_OUT.update({w: "a remark about the table, not about the battle" for w in ("Covers every non-swapped late opponent cleanly without referencing race-specific enemy units.", "Fits both the base army and every enemy swap cleanly without hardcoding counts that change in swaps.")})
# the reason of his older row for the same step, because the newer row only has a remark about the table. True = it fits every enemy
STEP_WHY = {("Anyone", "underway-ambushers"): ("Destroys enemy lines from three unseen directions without ever giving enemy shooters a target.", True),
            ("Anyone", "cold-steel"): ("Neutralizes Daemonic magical melee and Chaos Dwarf fire resistance with 100% physical Tankard heroes and non-flaming AP firepower.", False)}
OATH_FACTS = {"oath1": "The plan for The Dragonback Grudge takes Dramar Hammerfist or Throni Ironbrow out of the army for a turn."}
# missions of turn 1: first and last words of what the brief says about them, and a fact beside it
FIRST_PLAN = {"The Greatest of Grudges": ("push east across the Badlands", "onto Karak Eight Peaks", ""),
              "The Dragonback Grudge": ("Complete The Dragonback Grudge by detaching", "before capturing it", "The action succeeds with a base chance of 50% for Steal Technology and 60% for Damage Walls. A failure can wound the Hero."),
              "The Perfidious Sneak Grudge": ("complete The Perfidious Sneak Grudge", "Master Rune of Spite)", ""), "The Mad Rodent Grudge": ("The Mad Rodent Grudge (5 battles vs Clan Mors", "along your march", "The Short Victory does not ask for Clan Mors."),
              "The Immediate Threat": ("Resolve The Immediate Threat", "as a buffer", "")}
_exile, _air_tiers = "Clan Angrund runs strictly one army until Karak Eight Peaks falls and ends the +50% Exile Upkeep penalty", "Gyrobombers require Tier 4 Engineers' Guild Hall and Thunderbarge requires Tier 5 Guild Masters' Council"
NO_STAGE = {**{b: {"early": _exile} for b in ("Runic Chevron", "Cold Steel and Gromril", "Slayer Oathsworn")}, **{b: {"early": _air_tiers, "mid": _air_tiers} for b in ("Sky Fleet of Angrund", "Sky Fleet")}}
# The section "When things go wrong" on the Empire page: a short title of ours, then the risks and the cases of the strategist that belong to it, by the first words of their titles
TROUBLE = [("Magic cuts through the Ancestors", ["Magical attacks melting"], []),
           ("The treasury runs dry in exile", ["Bankruptcy during"], ["Your treasury hits zero"]),
           ("Clan Skryre strikes The Vaults", ["Clan Skryre backstabbing"], ["Clan Skryre declares war"]),
           ("Somebody else takes Karak Eight Peaks", ["Crooked Moon Mutinous Gits outscaling"], ["Queek Headtaker or Skarsnik seizes"]),
           ("Karak Eight Peaks is lost again", ["Losing Karak Eight Peaks"], ["You lose Karak Eight Peaks"]),
           ("War with the Wood Elves", ["Wood Elf war"], ["Wood Elves (Talsyn"]),
           ("Raids on towns without walls", ["Unwalled minor settlements"], []),
           ("Karak Hirn dies before it can join you", [], ["Karak Hirn is destroyed"]),
           ("An Age of Reckoning ends too low", [], ["An Age of Reckoning is about"])]
# Words the playbook uses and the game does not explain. The build stops when a word is not used any more
GLOSSARY = [("Chevron", "Pairs of infantry units set at 45 degrees, like two roofs side by side, with an open lane between them. The enemy runs into the arms, and your guns shoot through the lane."),
            ("V-gap", "The open lane in a Chevron. Units that shoot straight need it."),
            ("Tip", "The point of a pair that the enemy reaches first. A Thane or an Ancestor stands just ahead of it. Where the text speaks of three tips, the third is Belegar or the Lord in the middle of the lane."),
            ("Refused flanks", "A straight line in which the outer unit on each side stands back, so that nobody gets around it easily."),
            ("Straight line", "Infantry side by side, with a gap to shoot through."),
            ("Two lines", "One line in front, a second one behind it that fills a hole or strikes when the enemy is tired."),
            ("No front line", "Nobody holds the ground. The ground units hide, the flyers fight."),
            ("Ethereal", "The four Ancestors are ghosts: 55% physical resistance, but no armour, and nothing against magical attacks."),
            ("Magical attacks", "They go past physical resistance. An Ancestor loses his 55% against them. Everybody else takes the damage as usual, armour still counts."),
            ("Blob", "Many enemies packed together around one of your units. The best target for area damage."),
            ("Pin", "To hold an enemy in melee, so that he cannot move on and your guns can hit him."),
            ("Killbox", "The ground that all your guns can hit at the same time."),
            ("Counter-battery", "Your artillery shoots at the artillery of the enemy."),
            ("AP", "Armour-piercing damage. Armour does not reduce it."),
            ("vs large", "Extra damage against monsters, cavalry and other big targets."),
            ("Exile Upkeep", "The +50% upkeep of Clan Angrund until Karak Eight Peaks is yours. It is on every army, the first one too."),
            ("Stack", "An army on the campaign map, 20 units when it is full.")]
FIELD_VIEWS = [("Formation", (-165, -66, 330, 220)), ("Up to 200 m", (-255, -224, 510, 340)), ("Up to 450 m", (-480, -510, 960, 640))]

# reach chart: name in the data, shot (None = longest), label, extra range with its reason
REACH_OWN = [("Cannons", "Cannonball", "Cannons, Cannonball", (506, "Laboured +15%")), ("Grudge Throwers", None, "Grudge Throwers", (506, "Laboured +15%")), ("*Spear of Grungni", None, "Spear of Grungni (Thunderbarge)", None), ("Organ Guns", None, "Organ Guns", (345, "Laboured +15%")),
             ("Flame Cannons", None, "Flame Cannons", None), ("Dramar Hammerfist", None, "Dramar Hammerfist", None), ("Irondrakes (Trollhammer Torpedoes)", None, "Irondrakes (Trollhammer Torpedoes)", None), ("Bugman's Rangers", None, "Bugman's Rangers", None), ("Rangers", None, "Rangers", None),
             ("Thunderers", None, "Thunderers", (174, "two technologies +20%")), ("Gyrobombers", None, "Gyrobombers", None), ("Gyrocopters", None, "Gyrocopters", None), ("Thunderbarge", None, "Thunderbarge, all guns", None), ("Slayer Pirates", None, "Slayer Pirates", None),
             ("Goblin Hewers", None, "Goblin Hewers", None), ("Rangers (Great Weapons)", None, "Rangers (Great Weapons)", None), ("Gyrocopters (Brimstone Guns)", None, "Gyrocopters (Brimstone Guns)", None), ("Ironbreakers", None, "Ironbreakers, Blasting Charges", None)]
REACH_FOE = [("empire", "Helstorm Rocket Battery"), ("chaos_dwarfs", "Dreadquake Mortar"), ("empire", "Great Cannons"), ("vampire_coast", "Carronades"), ("skaven", "Warp Lightning Cannons"), ("chaos_dwarfs", "Deathshrieker Rocket Launcher"), ("skaven", "Plagueclaw Catapults"), ("greenskins", "Goblin Rock Lobbers"), ("skaven", "Warplock Jezzails"), ("wood_elves", "Waywatchers")]

TRAITS = [("tr1", "Ikit Claw", "Next door in Skavenblight, and the whole faction researches faster."), ("tr2", "Gorbad Ironclaw", "He stands on your road to Karak Eight Peaks."), ("tr3", "Skarsnik", "The old rival. The Short Victory asks for his faction anyway."),
          ("tr4", "Queek Headtaker", "The other rival for the Eight Peaks."), ("tr5", "Drazhoath the Ashen", "More income from every settlement.")]

# what each build is for, in the words of the user (2026-12-29): "Most efficient" and "Best option" said nothing. Wins over the label in strategy/belegar_builds.md
LABELS = {"True King's Throng": "All-rounder", "Ironwall Gunline": "Against monsters and armour", "Sky Fleet of Angrund": "Against artillery",
          "Runic Chevron": "All-rounder", "Cold Steel and Gromril": "Against Chaos", "Sky Fleet": "Against artillery"}
BUILDS = {"main": {"late": ("true-king", "")}}               # the tables Build and Stage of in strategy/belegar_builds.md win over this
START_ARMY = "exile-rush"
GENERIC = ["Runelord", "Lord", "Daemon Slayer"]               # every other lord is legendary and stands on the page of the main lord
MAIN_BUILD = ("Raises ambush defence to +40% and Underway interception to +20%", "True King's Throng", "The main build.")
OLD_BUILDS = {"heavy": "main", "sky": "A", "blue": "ranger-vanguard"}      # names of the older page, for a saved choice
OPEN = {}                                                   # failed tests of check_brief.py that wait for the strategist
CHECKS_SKIP = []
CHECKS_EXTRA = ["Does The Dragonback Grudge still work once Ekrund is yours? The goal is a Hero action against the settlement. The files do not say what happens when you own it.",
                "How well does the action on Ekrund go in practice? The base chance is 50% for Steal Technology and 60% for Damage Walls.",
                "Does Lightning Strike keep reinforcements out of the siege of Karak Eight Peaks? The files do not say.",
                "Ironwarden's Shield and Belegar's own bonus add up to 95% missile block on King Lunn and Halkenhaf. The files name no limit.",
                "Do two auras of the same item, for example two Gatekeeper's Helms, add up? The files do not say.",
                "Does a confederated Malakai bring Ulrika Magdova with him? The files do not say.",
                "How many Heroes of each kind can you have on turn 1? It is not in the files.",
                "Which goods, above all Wine, does a trade partner send? It is not in the files."]
ACT_IDS, OATH_IDS, LEGEND_IDS = ["act1", "act2", "act3"], ["oath1", "oath2", "oath3", "oath4"], ["ancestors", "gotrek_felix", "garagrim", "ulrika"]
WORDS = dict(ownarmy="Belegar's own army", marker="marker", story="Exile, return, restoration", slots={"Irondrakes (Trollhammer Torpedoes)": "Trollhammers", "Gyrocopters (Brimstone Guns)": "Brimstone Guns", "Rangers (Great Weapons)": "Rangers (axes)"})

# ---------------------------------------------------------------- the map of settlements. Tiers and reasons: strategy/belegar.md. Positions, climate, walls, neighbours: data/map_belegar_*.md
TIERS = {"S": ("Hold at any price", "#e9b949"), "A": ("Worth the trip", "#63d8a2"), "B": ("Leave to an ally", "#6fb1ea"), "C": ("Only if it is easy", "#b9a3e3"), "D": ("Trap, do not settle", "#ff7d72"), "-": ("No tier yet", "#a9bccb")}
# start of the row in the brief -> settlements that get a pin (first one carries the label), side of the label, value: (kind, short text, words of the row that prove it)
LAND = {
    "Karak Izor": (["Karak Izor"], "l", [("gold", "Copper Mountain at tier 2: 500 gold and 30 growth", "gives +500g, +30 growth"), ("army", "+1 recruitment capacity, global and local", "+1 global and local recruit cap"), ("hold", "Walls and 2 Ironbreakers in the garrison, but 10 neighbours", "2 Ironbreakers garrison")]),
    "Zarakzil": (["Zarakzil", "Karak Bhufdar"], "r", [("hold", "Completes The Vaults, so you can issue a commandment", "completing The Vaults for commandments"), ("gold", "Timber in Karak Bhufdar", "Karak Bhufdar adds Timber"), ("trap", "No walls, not even with Guard Hall", "Both stay unwalled even with Guard Hall")]),
    "Skavenblight": (["Skavenblight"], "b", [("gold", "One of the three great Deeps: 7 free slots, no Blocked Tunnels", "7-free-slot Deeps without Blocked Tunnels"), ("gold", "Beating Ikit Claw: +10 Research Rate", "+10 Research Rate"), ("goal", "Counts for the Grudge The Thaggoraki Menace", "advances The Thaggoraki Menace")]),
    "Sartosa": (["Sartosa"], "b", [("gold", "Peg Street Pawnshop: 5 goods for the Forge at once, and Wine", "gives 5 Forge resources at once"), ("hold", "An island, no neighbours by land", "0 land neighbours"), ("trap", "Unsuitable climate", "Temperate climate is Unsuitable")]),
    "Verdanos": (["Myrmidens", "Verdanos", "Argalis", "Zvorak"], "r", [("ally", "Border Princes trade with you and shield your south", "keep Border Princes alive as a trade partner and southern buffer")]),
    "Riffraffa": (["Luccini", "Riffraffa", "Miragliano"], "l", [("ally", "Tilea shields Zarakzil in the southwest", "keep Tilea alive to shield Zarakzil's southwest border")]),
    "Tobaro": (["Tobaro"], "l", [("ally", "Leave it to Estalia", "leave to Estalia or sell back")]),
    "King's Glade": (["King's Glade", "The Oak of Ages", "Crag Halls of Findol", "Vaul's Anvil", "Waterfall Palace"], "l", [("trap", "Uninhabitable, and never any walls", "can never have walls"), ("trap", "Brings the armies of the Wood Elves down on you", "triggers deadly Wood Elf stacks")]),
    "Castle Carcassonne": (["Castle Carcassonne", "Quenelles"], "l", [("ally", "Peace here keeps your northern flank quiet", "keeping peace protects your northern flank")]),
    "Grimhold": (["Karak Norn", "Grimhold", "Gristle Valley"], "l", [("ally", "Dwarfs hold it, a buffer against Argwylon", "held by fellow Dwarfs")]),
    "Karak Hirn": (["Karak Hirn", "Mighdal Vongalbarak"], "t", [("goal", "Can join you through The Immediate Threat", "offered free via The Immediate Threat"), ("gold", "Iron for Dragon Slayer's Fang and Gatekeeper's Helm", "Iron unlocks Dragon Slayer's Fang and Gatekeeper's Helm"), ("hold", "7 neighbours to watch", "7 neighbours at Karak Hirn")]),
    "Karak Angazhar": (["Karak Angazhar"], "r", [("hold", "Closes the eastern border of Karak Izor, only 4 ways in", "secures Karak Izor's eastern border"), ("gold", "Pastures: growth and replenishment", "Pastures (+growth, +replenishment)")]),
    "Fort Soll": (["Fort Soll"], "t", [("hold", "A walled choke point", "Defence choke point"), ("trap", "Unsuitable climate, better sold to the Empire", "Unsuitable Temperate climate makes selling it")]),
    "Galbaraz": (["Galbaraz", "Gronti Mingol", "Stormhenge"], "b", [("gold", "Oathgold Mine at tier 3: 800 gold and 20 Oathgold", "Tier 3 Oathgold Mine gives +800g, +20 Oathgold"), ("army", "+1 Runesmith capacity and recruit rank", "+1 Runesmith cap and rank"), ("gold", "Salt in Gronti Mingol for The Ankor Chain", "Gronti Mingol supplies Salt for The Ankor Chain")]),
    "Ekrund": (["Ekrund", "Stonemine Tower", "Dragonhorn Mines", "Bitterstone Mine"], "l", [("goal", "The Dragonback Grudge: a Hero action before you take it", "completing The Dragonback Grudge for 300 settled grudges and 2,500 gold"), ("hold", "Links The Vaults with Death Pass", "directly linking The Vaults to Death Pass")]),
    "Barak Varr": (["Barak Varr"], "t", [("ally", "Trade partner and harbour, held by Dwarfs", "use as a trade partner and naval landing hub early"), ("goal", "Counts for the Grudge Retake the Realms", "count it toward Retake the Realms")]),
    "Black Crag": (["Black Crag", "Iron Rock"], "t", [("gold", "Gold, Iron and 100 Carved Obsidian", "yields Gold, Iron, 100 Carved Obsidian"), ("army", "Beating Gorbad gives his trait", "Gorbad's defeat trait"), ("goal", "Counts for the Grudge Retake the Realms", "Retake the Realms progress")]),
    "Karak Eight Peaks": (["Karak Eight Peaks", "Valaya's Sorrow"], "b", [("goal", "Ends the +50% upkeep for good, starts An Oath Fulfilled", "ends +50% Exile Upkeep forever"), ("army", "New lords start 5 ranks higher, magical attacks for everybody at tier 5", "+5 Lord recruit rank"), ("gold", "Cheap upgrades of the hold and a second great Deeps", "second 7-free-slot Deeps")]),
    "Karag Dromar": (["Karag Dromar"], "t", [("gold", "Bugman's Brewery: 100 Dwarf Beer, cheaper Ranger Barracks", "100 Dwarf Beer"), ("hold", "+10 Control", "+10 Control"), ("army", "Rangers: +4 recruit rank, -5% upkeep", "+4 Ranger rank, -5% Ranger upkeep")]),
    "Karaz-a-Karak": (["Karaz-a-Karak"], "t", [("ally", "Friend first, joins you through the Book of Grudges", "confederate Thorgrim via Book of Grudges"), ("army", "+5% campaign movement, flyers cost 10% less upkeep", "Airfield (-10% air upkeep, +5% campaign movement)"), ("gold", "Gemstones and +5% local income", "+5% local income")]),
    "Karak Azul": (["Karak Azul"], "b", [("hold", "Shields the eastern border of Karak Eight Peaks", "shielding Karak Eight Peaks' eastern border"), ("army", "Ironbrow's Weapons Shops: Runesmiths start 3 ranks higher", "+3 global Runesmith rank")]),
    "Mount Gunbad": (["Mount Gunbad"], "r", [("goal", "Home of Skarsnik, whose end the Short Victory asks for", "eliminating Skarsnik for Short Victory"), ("gold", "Brightstone Mine: 800 gold, 8 Golden Idols, +10% trade tariffs", "+800g, 8 Golden Idols, +10% trade tariffs"), ("army", "Artillery upkeep -5% everywhere", "-5% global Artillery upkeep")]),
    "Nagashizzar": (["Nagashizzar"], "b", [("trap", "10000 gold and 10 turns for 200 gold a turn", "costs 10,000g and 10 turns, pays only 200g"), ("trap", "+50 Vampiric Corruption ruins Control", "+50 local Vampiric Corruption")]),
    "Silver Pinnacle": (["Silver Pinnacle"], "t", [("goal", "Completes the Grudge The Shame of Silver Pinnacle", "Legendary Grudge The Shame of Silver Pinnacle"), ("gold", "Reclaimed Hold: 800 gold", "Reclaimed Hold grants +800g"), ("hold", "Closes the mountain pass in the north", "sealing the northern mountain pass")]),
    "Zharr-Naggrund": (["Zharr-Naggrund"], "t", [("goal", "The third great Deeps, one of the three places for the Long Victory", "Long Victory prize"), ("gold", "All building costs -10%", "-10% factionwide construction cost"), ("gold", "500 gold, 30 Oathgold, +10 Research", "+500g, +30 Oathgold, +10 Research")]),
    "Kraka Drak": (["Kraka Drak"], "r", [("army", "The Silver Hall: new Thanes start 5 ranks higher everywhere", "+5 Thane recruit rank globally"), ("ally", "Joins you with Malakai through the Book of Grudges", "confederating Malakai Makaisson via Book of Grudges")]),
}
PIN_TIER, PROVINCES, TIER_OPEN, TIER_PLAYER = {}, {}, {}, {}
LAND_NOTES = {"Sartosa": "Decided by the player: the detour is not part of the plan. If the campaign leads you there, it is a good option."}
FACTS = {"Your treasury hits zero during the +50% Exile Upkeep phase": "The +50% is on every army, the first one too. With one army you save only the supply lines.",
         "Queek Headtaker or Skarsnik seizes Karak Eight Peaks before you arrive": "Whether Lightning Strike keeps reinforcements out of a siege is not in the files."}
KIND_NAMES = {"gold": "Economy", "army": "Military", "hold": "Defence", "ally": "Diplomacy", "goal": "Goal or Grudge", "trap": "Trap"}
# the way of the three acts, and the words of the story that say so
_east = "drives across the Badlands through Ekrund, Galbaraz, Iron Rock, and Black Crag to storm Karak Eight Peaks"
ROUTE = [("Zarakzil", "Karak Izor", "raises Copper Mountain in Karak Izor"), ("Karak Izor", "Skavenblight", "purges Ikit Claw from Skavenblight"), ("Skavenblight", "Ekrund", _east), ("Ekrund", "Galbaraz", _east), ("Galbaraz", "Iron Rock", _east), ("Iron Rock", "Black Crag", _east),
         ("Black Crag", "Karak Eight Peaks", _east), ("Karak Eight Peaks", "Mount Gunbad", "hunts down Skarsnik to finish Short Victory"), ("Mount Gunbad", "Zharr-Naggrund", "breaks the Chaos Dwarfs at Zharr-Naggrund")]
# name of an area -> settlements whose middle carries it
AREAS = [("The Vaults", ["Karak Izor", "Zarakzil"]), ("Athel Loren", ["The Oak of Ages", "King's Glade"]), ("Estalia", ["Magritta", "Montenas"]), ("The Empire", ["Altdorf", "Nuln"]), ("Black Mountains", ["Karak Hirn", "Akendorf"]), ("Badlands", ["Dragonhorn Mines", "Galbaraz"]), ("World's Edge Mountains", ["Karag Dromar", "Karaz-a-Karak"])]
VIEWS = [("The three acts", (385, 330, 620, 426)), ("Home and the west", (405, 440, 270, 300)), ("Road to Karak Eight Peaks", (530, 445, 340, 290)), ("The far north", (560, 110, 440, 340))]
