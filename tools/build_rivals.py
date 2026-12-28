#!/usr/bin/env python3
"""Two kinds of files about the other factions: `rivals_` with every legendary lord, his faction, its start and what makes it special,
and `diplomacy.md` with what the game tables say about friendship: base relations between races, and what each deed costs or gives.
Run it after build_enemies.py.

  python3 -B tools/build_rivals.py --dump ../WH3-Dump --patch 9.0.6 --out data
"""
import argparse, collections, glob, os, re
import build_data as bd
from build_data import num, table
from build_data_campaign import Campaign

CAMPAIGN = bd.CAMPAIGN
# deeds of the table cai_personality_diplomatic_event_values in plain words, in the order of the file
DEEDS = [("What makes a friend angry", [
            ("MILITARY_ALLIANCE_BROKEN", "Break a military alliance"), ("VASSALAGE_BROKEN", "Break a vassalage"), ("DEFENSIVE_ALLIANCE_BROKEN", "Break a defensive alliance"), ("FACTION_KILLED", "Destroy a faction"),
            ("ULTIMATUM_ISSUED", "Threaten him with an ultimatum"), ("CITY_RAZED", "Raze a settlement"), ("NON_AGGRESSION_PACT_BROKEN", "Break a non-aggression pact"), ("MILITARY_ACCESS_BROKEN", "Break military access"),
            ("ALLY_REFUSED_TO_JOIN_WAR", "Refuse to join the war of an ally"), ("TRADE_AGREEMENT_BROKEN", "Break a trade agreement"), ("DEMANDED_TRIBUTE", "Demand tribute"), ("CITY_SACKED", "Sack a settlement"),
            ("CITY_LOOTED", "Loot a settlement"), ("CITY_OCCUPIED", "Occupy a settlement"), ("BATTLE_ATTACK", "Attack an army"), ("BATTLE_ALLY_SUPPORT_REFUSED", "Refuse to support an ally in battle"), ("RAIDING", "Raid"),
            ("TRESPASSING", "March through his land without military access"), ("STATE_GIFT_REFUSED", "Refuse a gift"), ("FOREIGN_SLOT_RENOUNCED", "Give up an outpost in his settlement"), ("HOSTILE_AGENT_ACTION", "Hostile hero action"), ("HOSTILE_AGENT_ACTION_TOWARDS_ALLY", "Hostile hero action against an ally")]),
         ("What makes a friend", [
            ("FACTION_LIBERATED", "Bring a dead faction back"), ("REGION_GIFT", "Give a settlement"), ("STATE_GIFT_LARGE", "Large gift of gold"), ("STATE_GIFT_MEDIUM", "Medium gift of gold"), ("STATE_GIFT_SMALL", "Small gift of gold"),
            ("PEACE", "Make peace"), ("BATTLE_SUPPORT", "Support him in battle")])]


class Rivals(Campaign):
    def __init__(self, dump, meta):
        self.g, self.meta = bd.Game(dump, "dwarfs"), meta
        self.out = collections.OrderedDict()

    def add(self, *a):
        self.out.update(bd.cut(*a))

    def tidy(self, t):
        t = re.sub(r" \[U\d+\]", "", t)
        t = re.sub(r"(?: & |^|(?<=; ))[^&;()]*\[STATUS: HIDDEN\](?: & )?", lambda m: " & " if m[0].startswith(" & ") and m[0].endswith(" & ") else "", t)
        t = re.sub(r"(^|; ) *\([a-z *]+\)(?=;|$)", "", re.sub(r" & (?=\()", " ", t))          # the bracket of a part that is gone
        return re.sub(r"\s{2,}", " ", t).strip(" ;&") or "-"

    def rivals(self):
        self.world()
        g, T = self.g, self.g.T
        title = {s["subculture"]: g.get("cultures_subcultures", "cultures_subcultures_name_" + s["subculture"]) for s in T("cultures_subcultures")}
        gen = {r["agent_subtype"]: r["effect_bundle"] for r in T("faction_starting_general_effects")}
        war = collections.defaultdict(set)
        deals = collections.defaultdict(set)
        words = {"defensive_alliance": "defensive alliance", "military_alliance": "military alliance", "non_aggression_pact": "non-aggression pact", "grants_trade_agreement": "trade agreement", "vassal": "vassal"}
        for d in T("start_pos_diplomacy"):
            a, b = self.fid.get(d["faction1"]), self.fid.get(d["faction2"])
            if a and b:
                ag = [w for k, w in words.items() if d.get(k) == "true"]
                for x, y in ((a, b), (b, a)):
                    if d["stance"] == "war":
                        war[x].add(g.faction(y))
                    elif ag:
                        deals[x].add(f"{g.faction(y)} ({', '.join(ag)})")
        held = collections.defaultdict(list)
        for r, f in self.owner.items():
            held[f].append(g.region(r))
        by, seen = collections.defaultdict(list), set()
        for r in T("frontend_faction_leaders"):
            f, sub = r["faction"], r["agent_subtype_record"]
            if f not in self.start or (f, sub) in seen:
                continue
            seen.add((f, sub))
            n, e = self.bundle(gen.get(sub, ""))
            own = sorted(held.get(f, []))
            by[title[self.sub_of[f]]].append([g.d.char_name(sub) or sub, g.faction(f), ", ".join(own) or "none", ", ".join(sorted(war[f])) or "nobody", ", ".join(sorted(deals[f])) or "none", f"\"{n}\": {self.tidy(e)}" if n else "-"])
        self.leaders = by
        blocks = [[f"## {race}", ""] + table(["Lord", "Faction", "Settlements on turn 1", "At war with on turn 1", "Treaties on turn 1", "Lord effect"], sorted(rs)) + [""] for race, rs in sorted(by.items())]
        led = {f for f, _ in seen}
        small = collections.defaultdict(set)
        for f, rs in held.items():
            if f and f not in led:
                small[title[self.sub_of[f]]].add(g.faction(f))
        blocks.append(["## Factions without a legendary lord, by race", "", "Only those that hold a settlement on turn 1.", ""] + [f"- {r}: {', '.join(sorted(ns))}" for r, ns in sorted(small.items())] + [""])
        self.add("rivals", "Every legendary lord and his faction, as a rival or a friend", self.meta,
                 ["`[T]` for the whole file: only the game tables. The lord effect is what the game shows when you choose the lord. Some of it speaks of choices of a player: the tables do not say how the AI uses that.",
                  "His units stand in `enemies_` of his race. Not in the data: his skills, his later army, the wars of the campaign."], blocks)

    def diplomacy(self):
        g, T = self.g, self.g.T
        title = {s["subculture"]: g.get("cultures_subcultures", "cultures_subcultures_name_" + s["subculture"]) for s in T("cultures_subcultures")}
        base = {(r["source"], r["target"]): r for r in T("campaign_cultural_relations") if not r["campaign"]}
        blocks = []
        for name, s in (("Dwarfs", "wh_main_sc_dwf_dwarfs"), ("High Elves", "wh2_main_sc_hef_high_elves")):
            rows = []
            for k in sorted(title, key=lambda k: title[k]):
                a, b = base.get((k, s)), base.get((s, k))
                if a and b and k in {self.sub_of[f] for f in self.start}:
                    rows.append([title[k], num(a["attitude_base"]), num(b["attitude_base"]), f"x{num(a['negative_attitude_multiplier'])} / x{num(a['positive_attitude_multiplier'])}"])
            rows.sort(key=lambda r: (-float(r[1]), r[0]))
            blocks.append([f"## Base relations of the {name}", "", f"From him = the value of the row \"{name}\" in his table. To him = the value in the table of the {name}. The last column multiplies bad and good deeds in his eyes. It is the start of a relation, before treaties, gifts and deeds.", ""]
                          + table(["Race", "From him", "To him", "Bad deeds / good deeds"], rows) + [""])
        steps = sorted(((float(r["value"]), r["attitude"].replace("_", " ")) for r in T("diplomatic_relations_attitudes")))
        blocks.append(["## The steps of a relation", "", ", ".join(f"{n} from {num(v)}" for v, n in steps) + ".", ""])
        ev = collections.defaultdict(dict)
        for r in T("cai_personality_diplomatic_event_values"):
            ev[r["component_id"]][r["event_id"]] = (num(r["value"]), num(r["falloff"]))
        threat = {r["id"]: float(r["strategic_threat_multiplier_mod"] or 0) for r in T("cai_personality_diplomatic_events")}
        a, b = ev["wh3_default"], ev["wh3_holds_grudges"]
        for h, ds in DEEDS:
            blocks.append([f"## {h}", "", "Value = change of the relation. Falloff = the number in the table, most likely the turns until it fades. Who sees it besides the one it is done to, and how much of it, is not in the tables."
                           if h == DEEDS[0][0] else "The same columns.", ""]
                          + table(["Deed", "Most races: value", "Falloff", "Dwarfs and Chaos Dwarfs: value", "Falloff", "Strategic threat"],
                                  [[w, *a[k], *b[k], f"+{num(threat[k] * 100)}%" if threat.get(k, 0) > 0 else f"{num(threat[k] * 100)}%" if threat.get(k) else "-"] for k, w in ds if k in a]) + [""])
        simple = {r["event"]: num(r["value"]) for r in T("cai_diplomacy_simple_treacheries")}
        pair = [(r["first_event"], r["second_event"], num(r["value"]), r["max_turn_difference"]) for r in T("cai_diplomacy_complex_treacheries")]
        say = {k: w for _, ds in DEEDS for k, w in ds}
        what = {"MILITARY_ALLIANCE": "a military alliance", "DEFENSIVE_ALLIANCE": "a defensive alliance", "NON_AGGRESSION_PACT": "a non-aggression pact", "MILITARY_ACCESS": "military access", "TRADE_AGREEMENT": "a trade agreement",
                "PEACE": "peace", "STATE_GIFT_ACCEPTED": "accepting a gift", "VASSALAGE": "a vassalage", "CLIENT_STATE": "a client state"}
        rows = [[f"{say.get(k, k.replace('_', ' ').capitalize())}", v, "-"] for k, v in simple.items()]
        for x, y, v, n in pair:
            t = f"War after breaking {what[x[:-7]]}" if x.endswith("_BROKEN") else f"War after {what[x]}" if y == "WAR" else f"Break {what[x]} soon after signing it"
            rows.append([t, v, n])
        blocks.append(["## What counts as treachery", "", "The tables call these deeds treachery and give points for them. The link to the reliability that the game shows for each faction is not in the tables. By the names of the exceptions, joining the war of an ally is excused, and so is a pact or trade agreement broken against somebody who trespasses.", ""]
                      + table(["Deed", "Treachery points", "Within turns"], sorted(rows, key=lambda r: (-float(r[1]), r[0]))) + [""])
        self.add("diplomacy", "Friends and enemies: what the game tables say", self.meta,
                 ["`[T]` for the whole file: only the game tables. The tables give the values, not when the AI declares a war. Rulers have likes and dislikes of their own on top: look at the tooltip of the faction in the game.",
                  "Strategic threat = the column strategic_threat_multiplier_mod. In diplomacy the game names \"Strategic Threat\" as a reason of its own, and the tables tie it to expansion. How fast it grows with your conquests is not in the tables."], blocks)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dump", required=True)
    ap.add_argument("--patch", required=True)
    ap.add_argument("--out", default="data")
    a = ap.parse_args()
    R = Rivals(a.dump, bd.meta_of(a))
    R.rivals()
    R.diplomacy()
    for p in glob.glob(f"{a.out}/rivals*.md") + glob.glob(f"{a.out}/diplomacy*.md"):
        os.remove(p)
    for n, ls in R.out.items():
        t = re.sub("[\u2013\u2014]", "-", "\n".join(ls).rstrip()).replace("\u2019", "'").replace("tools/build_data.py", "tools/build_rivals.py") + "\n"
        open(f"{a.out}/{n}", "w", encoding="utf-8").write(t)
        print(f"{n:24} {len(t.encode()) / 1024:6.1f} KB")
    import write_readme
    write_readme.write(a.out, a.patch)


if __name__ == "__main__":
    main()
