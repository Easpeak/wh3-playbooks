"""Second half of build_data.py: factions, mechanics, settlements, defeat traits, campaign rules and the lookup file."""
import collections, re
import read_script

CAMPAIGN = "wh3_main_combi"
DIFF = {"easy": "Easy", "normal": "Normal", "hard": "Hard", "very hard": "Very Hard", "legendary": "Legendary"}


def num(v):
    return "%g" % round(float(v or 0), 2)


def table(cols, rows):
    return ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)] + ["| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows]


class Campaign:
    # ------------------------------------------------------------ helpers
    def lua(self, name, var, **kw):
        return read_script.py(read_script.run(f"{self.g.dump}/script/campaign/{name}", **kw).eval(var))

    def world(self):
        if hasattr(self, "owner"):
            return
        T, g = self.g.T, self.g
        self.fid = {r["ID"]: r["faction"] for r in T("start_pos_factions") if r["campaign"] == CAMPAIGN}
        self.start = {r["faction"]: r for r in T("start_pos_factions") if r["campaign"] == CAMPAIGN}
        self.owner = {r["region"]: self.fid.get(r["owning_faction"], "") for r in T("start_pos_regions") if r["campaign"] == CAMPAIGN}
        self.climate = {re.search(r"wh.*$", r["settlement_id"]).group(): r["climate_type"] for r in T("campaign_map_settlements")}
        self.climate[f"{CAMPAIGN}_region_nonchang"] = self.climate.get(f"{CAMPAIGN}_region_nongchang", "")          # spelled in two ways in the tables
        self.prov, self.capital = {}, set()
        for r in T("region_to_province_junctions"):
            if f"{CAMPAIGN}_region_" in r["region"]:
                self.prov[r["region"]] = r["province"]
                if r["is_capital"] == "true":
                    self.capital.add(r["region"])
        self.sub_of = {r["key"]: r["subculture"] for r in T("factions")}

    def climate_name(self, k):
        t = self.g.get("climates", "climates_name_" + k) if self.has_loc("climates") else ""
        return t or k.replace("climate_", "").replace("magicforest", "magical forest").capitalize()

    def has_loc(self, name):
        import os
        return os.path.exists(f"{self.g.dump}/text/db/{name}__.loc.tsv")

    def bundle(self, k):
        n = self.g.get("effect_bundles", "effect_bundles_localised_title_" + k)
        return n, self.g.effects(self.g.bundle_eff.get(k, []))

    def province(self, k):
        return self.g.get("provinces", "provinces_onscreen_" + k) or k

    # ------------------------------------------------------------ factions
    def victory(self):
        base = f"{self.g.dump}/script/campaign/main_warhammer/victory_objectives_config"
        stub = 'region_key_list_from_region_group = function(k) return {"group " .. tostring(k)} end; province_key_list_from_region_group = region_key_list_from_region_group; '
        lua = read_script.run(base + "_utils.lua", base + ".lua", after=stub + 'callbacks["InitializeVictoryObjectivesIEConfig"]({})')
        return read_script.py(lua.eval("_victory_objectives_ie_config"))["factions"]

    def objective(self, o):
        g, c = self.g, [str(x) for x in o["conditions"]]
        val = lambda k: [x.split(" ", 1)[1] for x in c if x.startswith(k + " ")]
        total = (val("total") or [""])[0]
        n = val("override_text")
        if n:
            t = g.get("mission_text", n[0])
            t = re.sub(r"\s*Current total:.*$", "", t).replace("%2%", total).replace("%n", total).strip()
            if t.endswith(":"):                              # the game lists the places below, here they come from the landmark table
                b = next((c for c in g.chains for x in g.chain_levels[c] if self.place.get(c) and g.building(x["level_name"]) and g.building(x["level_name"]) in t), None)
                spots = self.place[b] if b else ["Karak Eight Peaks", "Skavenblight", "Zharr-Naggrund"] if "Great Gate" in t else []
                t = re.sub(r" in (the following settlement|any of the following unique locations):$", " in " + " or ".join(spots) if spots else "", t)
            if t:
                return t
        names = lambda k, f: ", ".join(f(x) for x in val(k))
        kind = o["type"]
        if kind == "DESTROY_FACTION":
            return "Destroy " + names("faction", g.faction) + (" (confederating them counts)" if "confederation_valid" in c else "")
        if kind == "CONTROL_N_REGIONS_FROM":
            return f"Control {total} of: " + names("region", g.region)
        if kind == "CONTROL_N_PROVINCES_INCLUDING":
            return f"Control {total} provinces, including: " + names("province", self.province)
        if kind == "OCCUPY_LOOT_RAZE_OR_SACK_X_SETTLEMENTS":
            return f"Occupy, loot, raze or sack {total} settlements"
        if kind == "FIGHT_SET_PIECE_BATTLE":
            k = val("set_piece_battle")[0]
            return "Win the quest battle " + (g.get("battle_set_pieces", "battle_set_pieces_localised_name_" + k) or g.get("missions", "missions_localised_title_" + k) or k)
        return kind.replace("_", " ").capitalize() + ": " + "; ".join(c)

    def payload(self, p):
        g, out = self.g, []
        for k, v in p.items():
            vs = v if isinstance(v, list) else [v]
            if k == "effect_bundle":
                for b in vs:
                    n, e = self.bundle(b)
                    out.append(f"{n.strip()}: {e}" if n else e)
            elif k == "ancillary":
                self.items_prepare()
                out.append("items " + ", ".join(f"{self.item_name(x)} ({g.effects(self.anc_eff[x])})" for x in vs))
            elif k == "pooled_resource":
                out += [f"{num(x[2])} {g.get('pooled_resources', 'pooled_resources_display_name_' + x[0])}" for x in vs]
            elif k == "scripted_reward":
                out += [self.bundle(b)[1] or f"scripted reward {b}" for b in vs]
            else:
                out.append(f"{num(v) if isinstance(v, (int, float)) else v} {k}")
        return "; ".join(out)

    def climates(self, faction):
        """climate -> suitability for one faction, by the priority the tables give."""
        T, g = self.g.T, self.g
        if not hasattr(self, "_clim"):
            self._clim = [(r["id"], r["group"], float(r["priority"] or 0)) for r in T("campaign_group_members") if "_climate_" in r["group"]]
            col = lambda t, c: collections.defaultdict(set, {})
            self._cc, self._cf, self._cs, self._cu = (collections.defaultdict(set) for _ in range(4))
            for t, c, d in (("climates", "climate", self._cc), ("factions", "faction", self._cf), ("subcultures", "subculture", self._cs), ("cultures", "culture", self._cu)):
                for r in T("campaign_group_member_criteria_" + t):
                    d[r["member"]].add(r[c])
        best = {}
        for m, grp, pr in self._clim:
            named = [d[m] for d in (self._cf, self._cs, self._cu) if d[m]]
            if not named:
                continue
            hit = faction in self._cf[m] or (not self._cf[m] and (g.r["sub"] in self._cs[m] or (not self._cs[m] and g.r["culture"] in self._cu[m])))
            if not hit:
                continue
            pr += 0.5 if faction in self._cf[m] else 0
            s = re.search(r"climate_(suitable|unsuitable|uninhabitable)_", grp)
            for c in self._cc[m]:
                if s and pr >= best.get(c, (-1, ""))[0]:
                    best[c] = (pr, s.group(1), grp)
        return best

    def factions(self):
        self.world()
        g, T, blocks = self.g, self.g.T, []
        vic = self.victory()
        gen = {r["agent_subtype"]: r["effect_bundle"] for r in T("faction_starting_general_effects")}
        starts = self.lua("wh2_campaign_custom_starts.lua", "custom_starts")["start_data"]["me_custom_start_factions"]
        dip = T("start_pos_diplomacy")
        words = {"defensive_alliance": "defensive alliance", "military_alliance": "military alliance", "non_aggression_pact": "non-aggression pact", "grants_trade_agreement": "trade agreement",
                 "grants_military_access": "military access", "vassal": "vassal", "soft_military_access": "military access"}
        for lord, fac, sub in g.r["lords"]:
            s, i = self.start[fac], self.start[fac]["ID"]
            own = [r for r, o in self.owner.items() if o == fac]
            rows = [["Settlements", "; ".join(f"{g.region(r)} ({self.province(self.prov[r])}, {self.climate_name(self.climate.get(r, ''))} climate{', province capital' if r in self.capital else ''})" for r in own) or "none"],
                    ["Treasury", num(s["treasury"])]]
            war, other = [], []
            for d in dip:
                if i in (d["faction1"], d["faction2"]):
                    o = d["faction2"] if d["faction1"] == i else d["faction1"]
                    if o not in self.fid:
                        continue
                    n = g.faction(self.fid[o])
                    ag = list(dict.fromkeys(words.get(k, k.replace("_", " ")) for k, v in d.items() if v == "true"))
                    (war if d["stance"] == "war" else other).append(n + (f" ({', '.join(ag)})" if ag else ""))
            rows.append(["At war with", ", ".join(sorted(war)) or "nobody"])
            rows.append(["Treaties and contacts", ", ".join(sorted(other)) or "none"])
            for c in starts:
                h, a = c.get("if_human"), c.get("if_ai")
                if fac == h or (isinstance(h, list) and fac in h):
                    for ch in c["changes"]:
                        rows.append(["Script change for the player", self.change(ch)])
            b = [f"## {lord}: {g.faction(fac)}", ""] + table(["Start, turn 1", "Value"], rows) + ["", "The starting army is not in the tables. It needs a screenshot from turn 1.", ""]
            n, e = self.bundle(gen.get(sub, ""))
            b += [f"**Lord effect \"{n}\"** (faction, from the first turn): {e}", ""]
            for t, title in (("short", "Short victory"), ("long", "Long victory")):
                v = vic[fac][t]
                b += [f"### {title}", ""] + [f"{j}. {self.objective(o)}" for j, o in enumerate(v["objectives"], 1)] + ["", "Reward: " + self.payload(v.get("payloads", {})), ""]
            c = self.climates(fac)
            by = collections.defaultdict(list)
            for k, (_, w, grp) in c.items():
                by[w].append(self.climate_name(k))
            b += ["### Climates", ""] + table(["Suitability", "Climates"], [[w.capitalize(), ", ".join(sorted(by[w]))] for w in ("suitable", "unsuitable", "uninhabitable") if by[w]]) + [""]
            extra = self.faction_extra(fac)
            blocks.append(b + extra)
        eff = {}
        for f in (x[1] for x in g.r["lords"]):
            for k, (_, w, grp) in self.climates(f).items():
                eff.setdefault(self.bundle(grp)[1] or "no effect", set()).add((w, self.climate_name(k)))
        rows = []
        for e, s in eff.items():
            for w in ("suitable", "unsuitable", "uninhabitable"):
                cs = sorted(c for x, c in s if x == w)
                if cs:
                    rows.append([w.capitalize(), ", ".join(cs), e])
        blocks.append(["## What a climate does", "", "A climate can stand in two rows, because it differs by lord. The table of the lord decides.", ""] + table(["Suitability", "Climates", "Effects"], sorted(rows, key=lambda r: ("suitable", "unsuitable", "uninhabitable").index(r[0].lower()))) + [""])
        n, e = self.bundle({"dwf": "wh_main_faction_trait_dwarfs", "hef": "wh2_main_faction_trait_high_elves"}[g.code])
        if e:
            blocks.insert(0, [f"## Every {self.title[:-1] if self.title.endswith('s') and g.code == 'dwf' else 'High Elf'} faction", "", e, ""])
        self.add(f"factions_{self.race}", f"{self.title}: factions, start position and victory conditions", self.meta,
                 [f"Unit lists such as [U4]: {self.look}.", "Victory conditions are read from the campaign script `victory_objectives_config.lua`. `[T]` for the whole file: one source."], blocks)

    def change(self, ch):
        """One line of the custom start script in words."""
        g, u = self.g, self.g.d.unit_name
        if ch[0] == "add_xp_to_unit":
            return f"{u(ch[2])} start with rank {num(ch[3])}"
        if ch[0] == "modify_units_in_army":
            return f"the army of {g.faction(ch[1])} gets " + ", ".join(u(x) for x in ch[4])
        return " ".join(str(x) for x in ch)

    def first_goal(self, k):
        """Goal of a mission that a script starts on turn 1."""
        self.missions_prepare()
        g, o, t = self.g, dict(self.opt.get(k, [])), self.mtype.get(k, "")
        n, w = o.get("VAR_OBJECTIVE_NUM_ARMIES", ""), self.mtext["mission_text_text_mis_defeat_n_armies_of_faction"]
        if t == "DEFEAT_N_ARMIES_OF_FACTION":
            who = g.faction(o["GEN_CND_FACTION"]) if "GEN_CND_FACTION" in o else "any faction of the subculture " + (g.get("cultures_subcultures", "cultures_subcultures_name_" + o.get("VAR_OBJECTIVE_SUBCULTURE", "")) or "not named")
            return g.text(w).replace("%n", n).replace("the following faction:", who).strip().rstrip(".")
        place = g.region(o["GEN_CND_REGION"]) if "GEN_CND_REGION" in o else ""
        if t == "CAPTURE_REGIONS" and place:
            return f"Capture {place}"
        if t == "HINDER_SETTLEMENT" and place:
            return f"{g.text(self.mtext['mission_text_text_mis_hinder_settlement']).strip().rstrip(':')}: {place}"
        return self.goal(k) + (f" ({place})" if place else "")

    def first_missions(self, fac):
        """Missions that the scripts start for this faction: the grudges of turn 1, and a mission that offers a confederation."""
        g, rows, b = self.g, [], []
        if g.code == "dwf":
            for k in self.lua("wh3_campaign_grudges_starting_missions.lua", "starting_grudge_missions")["faction_missions"]["main_warhammer"].get(fac, []):
                rows.append(["1", g.text(g.get("missions", "missions_localised_title_" + k)), self.first_goal(k), self.prize(k, full=True)])
        for c in self.lua("wh2_campaign_confederation_missions.lua", "confed_missions_data").values():
            if fac not in (c["factions"] if isinstance(c["factions"], list) else [c["factions"]]):
                continue
            who, d, m = g.faction(c["target_faction"]), c.get("dilemma_key"), c.get("mission_key")
            pay = collections.defaultdict(list)
            for r in g.T("cdir_events_dilemma_payloads"):
                if r["dilemma_key"] == d:
                    f = dict(re.findall(r"(\w+)\[([^\]]*)\]", r["value"]))
                    pay[r["choice_key"]].append({"TREASURY": f"{f.get('AMOUNT')} gold", "DIPLOMATIC_STANDING": "better relations (value " + f.get("AMOUNT", "") + ")"}.get(r["payload_key"], ""))
            opts = []
            for i, x in enumerate(("FIRST", "SECOND", "THIRD", "FOURTH")):
                n = g.get("cdir_events_dilemma_choice_details", f"cdir_events_dilemma_choice_details_localised_choice_label_{d}{x}")
                if n:
                    what = [p for p in pay[x] if p] + ([f"{who} joins you"] if c["confed_choices"][i] else [])
                    opts.append(f"{n} ({', '.join(what) or 'nothing named in the tables'})")
            rows.append([num(c.get("turn_number") or 1), g.text(g.get("missions", "missions_localised_title_" + m)) if m else "-", self.first_goal(m) if m else "-", f"A choice: {'; '.join(opts)}. The mission is cancelled if {who} is destroyed" + ("" if c.get("disable_diplomatic_confed") else f". Until then anybody can still confederate or attack {who}")])
        if rows:
            b = ["### Missions the scripts give at the start", "", "No time limit.", ""] + table(["Turn", "Mission", "Goal", "Reward"], rows) + [""]
        return b

    def faction_extra(self, fac):
        g, b = self.g, self.first_missions(fac)
        if fac == "wh_main_dwf_karak_izor":
            src = open(f"{g.dump}/script/campaign/main_warhammer/wh_dlc06_karak_eight_peaks.lua", encoding="utf-8").read()
            rows = []
            for m in re.finditer(r"-- ([^\n]+) \[(\w+)\]\s*\n\s*\{.*?start_rank = (\d+), kill_if_AI = (\w+), start_skills = \{(.*?)\}\}", src):
                sk = [g.d.skill_name(x) for x in re.findall(r'"([\w&]+)"', m.group(5))]
                rows.append([m.group(1), m.group(2), m.group(3) if int(m.group(3)) else "1", ", ".join(sk) or "-"])
            b += ["### Characters at the start", ""] + table(["Name", "Type", "Rank given by the script", "Skills already taken"], rows) + [""]
            cap = {r["key"]: r["contributes_to_agent_cap"] for r in g.T("agent_subtypes") if re.match(r"wh_dlc06_dwf_\w+_ghost", r["key"])}
            assert len(cap) == 4 and set(cap.values()) == {"true"}, cap
            eff = collections.defaultdict(list)
            for r in g.T("trait_level_effects"):
                if r["trait_level"].startswith("wh_dlc06_clan_angrund_ancestor_"):
                    eff[r["trait_level"]].append((r["effect"], r["effect_scope"], float(r["value"]), ""))
            up = {k: [e[2] for e in v if "_agent_cap_increase_" in e[0]] for k, v in eff.items()}
            assert len(eff) == 4 and all(v == [1.0] for v in up.values()), up
            b += ["By the tables all four Ancestors count against the Hero capacity of their kind, like a normal Thane, Runesmith or Master Engineer. The trait below gives that capacity back, so each of them is even. How much capacity the faction has on turn 1 is not in the tables: the Hero panel shows it.", ""]
            b += [f"**Trait \"{g.get('character_trait_levels', 'character_trait_levels_onscreen_name_' + min(eff))}\"**, one version for each Ancestor. Which of the two Thanes has which version is not in the tables:", ""]
            b += table(["For", "Effects"], [[t, g.effects(eff["wh_dlc06_clan_angrund_ancestor_" + k + "_1"])] for k, t in (("thane", "Thane, first version"), ("thane_other", "Thane, second version"), ("runesmith", "Runesmith"), ("master_engineer", "Master Engineer"))]) + [""]
            b += ["### Karak Eight Peaks", ""]
            for k, t in (("wh_dlc06_belegar_karak_owned_false_first", "Until Clan Angrund takes it for the first time"), ("wh_dlc06_belegar_karak_owned_true", "While Clan Angrund holds it"),
                         ("wh_dlc06_belegar_karak_owned_false", "After it is lost again")):
                n, e = self.bundle(k)
                b.append(f"- {t} (\"{n}\"): {e or 'no effect in the tables'}")
            b += ["- Peace between Clan Angrund and Crooked Moon (Skarsnik) is switched off by the script. The Crooked Moon Mutinous Gits accept no diplomacy at all."]
            u = lambda t: ", ".join(f"{n} {x}" for x, n in collections.Counter(g.d.unit_name(k) for k in re.findall(r'grant_unit\("settlement:" \.\. karak_eight_peaks_region_name, "(\w+)"\)', t)).items())
            setup = src[src.index("function eight_peaks_setup"):]
            solo = setup[setup.index("local difficulty"):setup.index("-- Give him XP")]
            assert re.findall(r"difficulty > (\d)", solo) == ["1", "2", "3"], "the script of Karak Eight Peaks has changed"
            steps = [u(x) for x in re.split(r"if difficulty > \d then", solo)[1:]]
            defend = self.bundle("wh_dlc06_bundle_eight_peaks_defender")[1]
            b += [f"- Its defenders, the army of the Crooked Moon Mutinous Gits, get on turn 1 on top of their own units: {u(setup[:setup.index('if cm:is_multiplayer')])}. On Normal and above also {steps[0]}, on Hard and above also {steps[1]}, on Very Hard and above also {steps[2]}. Their lord gets experience on turn 1 and more every turn, and the army does not leave the settlement on its own. Its effects: {defend}",
                  f"- When you play Belegar, Crooked Moon (Skarsnik) gets a hidden boost for the whole campaign: {self.bundle('wh_dlc06_rival_hidden_boost')[1]}", ""]
        return b

    # ------------------------------------------------------------ settlements
    def settlements(self):
        self.world()
        g = self.g
        by = collections.defaultdict(list)
        for r, p in self.prov.items():
            if r in self.owner:
                by[p].append(r)
        blocks = []
        items = sorted(by.items(), key=lambda x: self.province(x[0]))
        for i in range(0, len(items), 25):
            rows = []
            for p, rs in items[i:i + 25]:
                for r in sorted(rs, key=lambda r: (r not in self.capital, g.region(r))):
                    rows.append([self.province(p), g.region(r) + (" (capital)" if r in self.capital else ""), self.climate_name(self.climate.get(r, "")) or "not in the tables", g.faction(self.owner[r]) if self.owner[r] else "nobody (ruins)"])
            blocks.append(table(["Province", "Settlement", "Climate", "Owner on turn 1"], rows) + [""])
        self.add("map_settlements", "Immortal Empires: every settlement on turn 1", self.meta,
                 ["Sorted by province. Owners are those of the start position. Scripts can change a few of them when certain factions are played by a human, for example the Oak of Ages.",
                  "`[T]` for the whole file: one source. Distances and travel times are not in the tables."], blocks)

    # ------------------------------------------------------------ campaign rules
    def rules(self):
        g, T = self.g, self.g.T
        H = [r for r in T("campaign_difficulty_handicap_effects") if r["optional_campaign_key"] in ("", CAMPAIGN)]
        lines = lambda h, human: g.effects([(r["effect"], r["effect_scope"], float(r["effect_value"]), "") for r in H if r["campaign_difficulty_handicap"] == str(h) and r["human"] == human])
        src = open(f"{g.dump}/script/campaign/wh_campaign_setup.lua", encoding="utf-8").read()
        b1 = ["## What the campaign difficulty gives the player", ""] + table(["Difficulty", "Effects on a human faction"], [[n, lines(h, "true") or "-"] for n, h in (("Easy", 1), ("Normal", 0), ("Hard", -1), ("Very Hard", -2), ("Legendary", -3))]) + [""]
        ai = [[n, self.ai_cells([r for r in H if r["campaign_difficulty_handicap"] == str(h) and r["human"] == "false"])] for n, h in (("Easy", -1), ("Normal", 0), ("Hard", 1), ("Very Hard", 2), ("Legendary", 3))]
        b2 = ["## What the campaign difficulty gives the AI", "", "The tables number these steps from -1 to 3 for the AI and from 1 to -3 for the player. That the AI step 3 belongs to Legendary is read from the values, the tables do not name it: `[CHECK]` in the game."
              " Effects that only concern the resource of one race are left out.", ""] + table(["Difficulty", "Effects on an AI faction"], ai) + [""]
        b3 = ["## Supply lines", "", *self.supply(src), ""]
        self.add("campaign_rules", "Campaign rules shared by all races", self.meta, ["Difficulty effects: " + ("the values stand the same on twwstats.com." if self.stats and set(self.stats["difficulty"].values()) == {"same"} else "`[T]`, one source.") + " Supply lines: `[T]`, one source."], [b1, b2, b3])

    def ai_cells(self, rows):
        skip = re.compile(r"Rite slaves|Conclave|Armaments|Warp Fuel|Spoils|Skull|Devotion|Offerings|Devotees|Slaves|Influence|Caravans|Horde growth: 0|Research rate: 0", re.I)
        parts = self.g.effect_parts([(r["effect"], r["effect_scope"], float(r["effect_value"]), "") for r in rows])
        out = []
        for p in parts:
            m = re.match(r"(.*?)( \([^()]*\))?$", p)
            keep = [x for x in m.group(1).split(" & ") if not skip.search(x)]
            if keep:
                out.append(" & ".join(keep) + (m.group(2) or ""))
        return "; ".join(out) or "-"

    def supply(self, src):
        """Upkeep per extra army, from apply_upkeep_penalty in wh_campaign_setup.lua, the branch for Immortal Empires."""
        i = src.index("function apply_upkeep_penalty")
        body = src[i:src.index("\nend", i)]
        body = body[body.index("-- Non-chaos"):]
        easy = re.search(r"local upkeep_value = (\d+) -- easy", src[i:]).group(1)
        rows = [["Easy", easy + "%"]] + [[n.title(), v + "%"] for v, n in re.findall(r"upkeep_value = (\d+) -- ([\w ]+)", body)]
        t = self.g.effects([("wh_main_effect_force_all_campaign_upkeep_hidden", "force_to_force_own_factionwide", 1.0, "")])
        return ["Every army of a human faction after the first one, except garrisons and a few army and lord types named in the script, carries an effect that raises the upkeep of the armies of the whole faction:", ""] \
            + table(["Difficulty", "Extra upkeep per army after the first"], rows) + ["", f"Effect as the tables name it: `wh_main_effect_force_all_campaign_upkeep_hidden`, scope `force_to_force_own_factionwide`" + (f" ({t})" if t else "") + "."]

    # ------------------------------------------------------------ missions
    def missions_prepare(self):
        if hasattr(self, "opt"):
            return
        self.opt, self.pay = collections.defaultdict(list), collections.defaultdict(list)
        for r in self.g.T("cdir_events_mission_option_junctions"):
            self.opt[r["mission_key"]].append((r["option_key"], r["value"]))
        for r in self.g.T("cdir_events_mission_payloads"):
            if r["status_key"] == "SUCCESS":
                self.pay[r["mission_key"]].append((r["payload_key"], r["value"]))
        self.mtext = self.g.loc("mission_text")
        self.mtype = {r["key"]: r["mission_type"] for r in self.g.T("missions")}

    SCRIPTED = {"unit_type_battle": "unit_type_battle", "occupy_climate_settlement": "occupy_settlement_climate", "fight_battle_type": "fight_ambush_battle", "make_trade_agreement": "form_trade_agreement",
                "fight_spellcasters": "fight_spellcasters", "research_tech": "research_technology", "fight_battle_vampire_corruption": "fight_in_vampire_corruption", "fight_in_climate": "fight_battle_climate",
                "fight_against_culture": "fight_battles_against_culture", "dilemma_chain": "complete_dilemma_chain", "fight_special_force": "fight_special_force", "use_ability": "use_ability"}

    def goal(self, k, kind=None):
        """What a mission asks for, in the words of the game where they exist. kind = type of a mission of Malakai's Adventures."""
        self.missions_prepare()
        g, o = self.g, dict(self.opt.get(k, []))
        n = o.get("VAR_OBJECTIVE_AMOUNT_INT") or o.get("VAR_OBJECTIVE_NUM_UNITS") or ""

        def fill(t):
            t = re.split(r"\\\\n\\\\n|\\n\\n", t)[0]                      # the counter stands after an empty line
            t = re.sub(r"\[\[col.*", "", t)
            return g.text(t).replace("%n", n or "N").strip()
        if kind:
            key = f"mission_text_text_scripted_{self.SCRIPTED[kind]}_{k}"
            return fill(self.mtext[key]) if key in self.mtext else f"{kind.replace('_', ' ')} (no text in the tables)"
        if o.get("VAR_OBJECTIVE_OVERRIDE_TEXT") in self.mtext:
            return fill(self.mtext[o["VAR_OBJECTIVE_OVERRIDE_TEXT"]])
        t = self.mtype.get(k, "")
        if o.get("VAR_OBJECTIVE_UNIT"):
            return f"Have {n or 1} of these units: " + ", ".join(dict.fromkeys(self.u.name(x) for x in o["VAR_OBJECTIVE_UNIT"].split(";") if x in self.u.main))
        if o.get("VAR_OBJECTIVE_UNIT_SET"):
            return f"{'Have' if 'OWN' in t else 'Kill' if 'KILL' in t else t.replace('_', ' ').capitalize()} {n}{' enemies with' if 'KILL' in t else ' units of'}: " \
                + ", ".join(dict.fromkeys(self.u.name(x) for x in sorted(g.d.members(o["VAR_OBJECTIVE_UNIT_SET"], g.code), key=self.u.name)))
        if o.get("VAR_OBJECTIVE_BUILDING_LEVEL"):
            b = o["VAR_OBJECTIVE_BUILDING_LEVEL"]
            return f"Build {n or 1} \"{g.building(b) or b}\""
        if o.get("VAR_OBJECTIVE_RITUAL"):
            return f"Perform \"{g.get('rituals', 'rituals_display_name_' + o['VAR_OBJECTIVE_RITUAL']) or o['VAR_OBJECTIVE_RITUAL']}\" {n or 1} time" + ("s" if n not in ("", "1") else "")
        if t == "ACHIEVE_CHARACTER_RANK":
            c = o.get("GEN_CND_AGENT_SUBTYPE", "")
            return f"Reach rank {n} with {g.d.char_name(c) or 'a character'}"
        if t == "HAVE_AT_LEAST_X_MONEY":
            return f"Have {n} gold in the treasury"
        if t == "KILL_X_ENTITIES":
            return f"Kill {n} enemies"
        if t == "EARN_X_AMOUNT_FROM_RAIDING" or t == "INCOME_AT_LEAST_X":
            return f"{t.replace('_', ' ').capitalize()}: {n}"
        return (t.replace("_", " ").capitalize() + (f" ({n})" if n else "")) if t else "not in the tables read"

    def prize(self, k, script=None, full=False):
        """Rewards of a mission. full = with slot and effects of an item."""
        self.missions_prepare()
        g, out, script = self.g, [], script or {}

        def eb(b):
            n, e = self.bundle(b)
            return f"{n}: {e}" if n and e else e or n
        for a, v in self.pay.get(k, []):
            f = dict(re.findall(r"(\w+)\[([^\]]*)\]", v))
            if a == "EFFECT_BUNDLE":
                d = f.get("DURATION", "0")
                out.append(eb(f.get("KEY", "")) + (f" ({d} turns)" if d not in ("0", "-1") else ""))
            elif a == "TREASURY":
                out.append(f"{f.get('AMOUNT', v)} gold")
            elif a == "FACTION_POOLED_RESOURCE_TRANSACTION":
                out.append(f"{f.get('AMOUNT')} {g.get('pooled_resources', 'pooled_resources_display_name_' + f.get('RESOURCE', '')) or f.get('RESOURCE')}")
            elif a == "ADD_ANCILLARY":
                self.items_prepare()
                x = f.get("ANCILLARY_KEY", "")
                out.append("item " + self.item_name(x) + (f" ({self.item_kind(x)}. {g.effects(self.anc_eff[x])}" + (f". Only {self.who(x)}" if self.who(x) else "") + ")" if full else ""))
            elif a not in ("TEXT_DISPLAY",):
                out.append(a.replace("_", " ").lower() + (" " + ", ".join(f.values()) if f else ""))
        if script.get("effect_bundle_payload"):
            out.append(eb(script["effect_bundle_payload"]))
        if script.get("treasury_payload"):
            out.append(f"{num(script['treasury_payload'])} gold")
        p = script.get("pooled_resource_payload")
        if p:
            out.append(f"{num(p['amount'])} {g.get('pooled_resources', 'pooled_resources_display_name_' + p['key'])}")
        return "; ".join(x for x in dict.fromkeys(out) if x) or "-"

    # ------------------------------------------------------------ mechanics
    def mechanics(self):
        self.world()
        blocks = [self.commandments()] + (self.dwarf_mechanics() if self.g.code == "dwf" else self.elf_mechanics())
        blocks += self.heroes()
        self.add(f"mechanics_{self.race}", f"{self.title}: faction mechanics", self.meta,
                 [f"Read from the campaign scripts and tables, not from descriptions. Unit lists such as [U4]: {self.look}.", "`[T]` for the whole file: one source."], blocks)

    def commandments(self):
        g, T = self.g, self.g.T
        mine = collections.defaultdict(list)
        for r in T("provincial_initiatives_to_subculture_junctions"):
            if r["subculture"] == g.r["sub"] and not r["faction"]:
                mine[r["provincial_initiative_key"]].append("every faction" + (f", only {self.province(r['province'])}" if r["province"] else ""))
            elif r["faction"] in [f for _, f, _ in g.r["lords"]]:
                mine[r["provincial_initiative_key"]].append(g.faction(r["faction"]) + (f", only {self.province(r['province'])}" if r["province"] else ""))
        rows = []
        for r in sorted((r for r in T("provincial_initiative_records") if r["key"] in mine), key=lambda r: int(r["order"])):
            n = g.get("provincial_initiative_records", "provincial_initiative_records_localised_name_" + r["key"]) or self.bundle(r["effect_bundle"])[0]
            rows.append([n, self.bundle(r["effect_bundle"])[1] or "-", "; ".join(dict.fromkeys(mine[r["key"]]))])
        return ["## Commandments", ""] + table(["Commandment", "Effects", "Who"], rows) + [""]

    def grouped(self, key):
        g = self.g
        return sorted(g.region(r["region"]) for r in g.T("regions_to_region_groups_junctions") if r["region_group"] == key)

    def confederation(self):
        """The Legendary Lords tab of the Great Book of Grudges."""
        g, T = self.g, self.g.T
        c = self.lua("wh3_campaign_grudges.lua", "book_of_grudges")
        rit = {r["key"]: r for r in T("rituals")}
        rs = {f: rit[x["ritual"]] for f, x in c["faction_confederation_data"].items()}
        price = {g.cost(r["required_resources"] or r["expended_resources"]) for r in rs.values()}
        pause = {r["global_cooldown_time"] for r in rs.values()}
        assert len(price) == len(pause) == 1
        return ["## Confederating Dwarf legendary lords", "",
                f"- Book of Grudges, tab Legendary Lords. Price per lord: {price.pop()}, plus {num(c['percent_scale_cost_per_settlement'])}% of that for each settlement his faction owns at the time. {pause.pop()} turns pause between two of them.",
                "- Factions: " + ", ".join(sorted(g.faction(f) for f in rs)) + ". The lord you play is not on the list.",
                f"- The book opens once the faction has {num(c['grudges_required_to_unlock'])} settled grudges.",
                "- This is separate from the Age of Reckoning, which has its own rewards.", ""]

    def dwarf_mechanics(self):
        g, blocks = self.g, []
        c = self.lua("wh3_dlc25_grudge_cycles.lua", "grudge_cycle")
        v, dm = c["values"], c["difficulty_modifiers"]
        pm = dict(enumerate(c["previous_reward_modifiers"]))
        rows = []
        for lv in range(0, 6):
            n, e = self.bundle(f"wh3_dlc25_grudge_cycle_{lv}")
            r = c["ranges"][lv - 1] if lv else None
            us = c["settler_units"][lv - 1] if lv else []
            rows.append([str(lv), n.replace("Current Reward: ", "") or "-", f"{num(r['min'])}% to {num(r['max'])}%" if lv and r["min"] != r["max"] else "100%" if lv else "first cycle or delay", e or "-",
                         ", ".join(self.u.name(u).replace(" (Grudge Settlers)", "").replace(", Grudge Settlers)", ")") for u in us) or "-"])
        b = ["## Age of Reckoning", "", f"- One age lasts {num(c['cycle_time'])} turns. At its end the share of settled grudges decides the level.",
             f"- Target = {num(c['target_grudge_percentage'])}% of the grudges of all factions you have met, plus {num(c['target_grudge_base'])}. This is multiplied by 100% plus three changes: the level of the last age ("
             + ", ".join(f"level {k} {num(x):s}%" if x <= 0 else f"level {k} +{num(x)}%" for k, x in sorted(pm.items())) + "; level 0 means the age was delayed), the difficulty ("
             + ", ".join(f"{DIFF[k]} {'+' if x > 0 else ''}{num(x)}%" for k, x in sorted(dm.items(), key=lambda x: x[1])) + ") and effects that change the requirement.",
             f"- There is no target while all grudges in the world together are {num(c['minimum_world_grudges'])} or less, or while you have met nobody with grudges.",
             "- Grudges are settled by winning a battle against the army that carries them, or by taking the settlement. Several Dwarf factions in the battle share them.",
             "- When an age ends with level 1 or more, a dilemma offers to delay the next one. A delayed age counts as level 0 for the next target.",
             "- A delayed age settles nothing. It ends at level 0, without the rewards and without the higher upkeep of levels 1 and 2. The effects of the level reached before it keep running for these 15 turns.", ""]
        b += table(["Level", "Name", "Share of the target", "Effects during the next age", "Grudge Settlers units added to the pool, one each"], rows)
        b += ["", f"At level 5 an army led by a Daemon Slayer appears next to the faction leader, or at the home settlement if he is wounded or at sea. It has {num(c['grudge_army_size']['base'])} units drawn at random from the Grudge Settlers units, more with effects such as The Way of the Clans. "
              + "It leaves when the next age ends. Effects on it: " + (self.bundle("wh3_dlc25_bundle_force_dwarf_grudge_settler_army")[1] or "-") + ".", ""]
        blocks.append(b)
        cm = collections.defaultdict(list)
        cul = {r["key"]: g.get("cultures", "cultures_name_" + r["key"]) for r in g.T("cultures")}
        for k, x in c["cultural_modifiers"].items():
            cm[x].append(cul.get(k, k))
        hs = v["historical_settlement"]
        r2 = [["Army stands in Dwarf land, per turn", num(v["trespass"])], ["Raiding", num(v["raiding"])], ["Attack on a Dwarf army or settlement", num(v["dwarf_attacked"])],
              ["Hero action against Dwarfs, success or failure", f"{num(v['hero_actions']['success'])} or {num(v['hero_actions']['failure'])}"],
              ["Settlement occupied, sacked or razed, per tier", f"{num(v['occupation_per_tier'])}, {num(v['sack_per_tier'])} or {num(v['razed_per_tier'])}"],
              ["Dwarf units killed, per 1000 points of army value", num(v["army_casualties"])], ["Treaty broken", num(v["broken_treaty"])], ["War declared", num(v["war_declaration"])],
              ["Treaty signed", num(v["positive_diplomacy"])], ["Peace signed", num(v["peace"])],
              ["Settlement of the old Dwarf realm in other hands", f"{num(hs['legendary'])} legendary, {num(hs['holds'])} hold, {num(hs['other'])} other"]]
        b = ["### Where grudges come from", ""] + table(["Event", "Grudges"], r2) + ["", "Multiplied by culture: " + "; ".join(f"x{num(k)} for {', '.join(sorted(x))}" for k, x in sorted(cm.items(), reverse=True)) + ".", ""]
        for key, t in (("legendary", "Legendary settlements"), ("holds", "Holds"), ("other", "Other settlements")):
            rs = self.grouped(f"dwarf_historical_{key}_main_warhammer")
            if rs:
                b.append(f"- {t} of the old realm: {', '.join(rs)}.")
        st = sorted(c["starting_grudges"]["main_warhammer"].items(), key=lambda x: -x[1])
        b += ["", "Grudges on turn 1: " + ", ".join(f"{g.faction(k)} {num(x)}" for k, x in st) + ".", ""]
        blocks.append(b)
        # legendary grudges
        L = self.lua("wh3_campaign_grudges_legendary.lua", "legendary_grudges")
        rows = []
        for mk in L["mission_key_list"]["main_warhammer"]:
            m = L["missions"][L["mission_key_to_data_key"][mk]]
            goal, combi = [], lambda x: x.get("main_warhammer", []) if isinstance(x, dict) else x
            fs, rs, ps = combi(m.get("target_faction_list", [])), combi(m.get("target_region_list", {})), combi(m.get("target_province_list", {}))
            if fs:
                goal.append("destroy " + ", ".join(g.faction(f) for f in fs))
            if rs:
                goal.append("Dwarfs hold " + ", ".join(g.region(r) for r in rs))
            if ps:
                goal.append("Dwarfs hold the provinces " + ", ".join(self.province(p) for p in ps))
            if m.get("target_building"):
                goal.append("build " + g.building(m["target_building"]))
            p, prize = m["payloads"], []
            if p.get("effect_bundle"):
                n, e = self.bundle(p["effect_bundle"])
                prize.append(e or n)
            for x in p.get("pooled_resource", []):
                prize.append(f"{num(x['amount'])} {'settled grudges' if 'grudge_points' in x['key'] else g.get('pooled_resources', 'pooled_resources_display_name_' + x['key'])}")
            if p.get("building_unlock"):
                prize.append("unlocks " + g.building(p["building_unlock"]))
            if p.get("teleport_rituals"):
                prize.append("Underway travel to " + ", ".join(self.teleport(x) for x in p["teleport_rituals"]["main_warhammer"]))
            if p.get("ancillaries"):
                self.items_prepare()
                prize.append("one of these items every few turns: " + ", ".join(self.item_name(x) for x in p["ancillaries"]))
            rows.append([g.get("missions", "missions_localised_title_" + mk) or mk, "; ".join(goal), "; ".join(x for x in prize if x)])
        blocks.append(self.confederation())
        blocks.append(["## Legendary Grudges", "", "Every faction with the Dwarf culture counts as Dwarfs for the settlements.", ""] + table(["Grudge", "Goal", "Reward"], rows) + [""])
        blocks += self.deeps()
        blocks.append(self.stances())
        blocks += self.adventures()
        return blocks

    def teleport(self, k):
        m = re.search(r"teleport_(\w+?)_ie$", k)
        r = f"{CAMPAIGN}_region_{m.group(1)}" if m else ""
        return self.g.region(r) if r in self.owner else k

    def deeps(self):
        g = self.g
        src = open(f"{g.dump}/script/campaign/wh3_campaign_underdeep.lua", encoding="utf-8").read()
        start = {f: n for f, n in re.findall(r'faction:name\(\) == "(\w+)" then -- \w+\s*\n\s*cm:faction_add_pooled_resource\(faction:name\(\), "dwf_underdeeps", "underdeep_faction", (\d+)\)', src)}
        other = re.search(r'else\s*\n\s*cm:faction_add_pooled_resource\(faction:name\(\), "dwf_underdeeps", "underdeep_faction", (\d+)\)', src).group(1)
        weights = [(g.building(k) or "nothing", int(w)) for k, w in re.findall(r'\{key = "(\w+)", weight = (\d+)\}', src)]
        tot = sum(w for _, w in weights)
        val = lambda n: re.search(rf"local {n} = (-?\d+)", src).group(1)
        res = g.get("pooled_resources", "pooled_resources_display_name_dwf_underdeeps")
        deep_slots = collections.Counter(r["slot_set"].replace("wh3_main_slot_set_underdeep_dwarf_", "") for r in g.T("slot_set_items"))
        techs = [g.get("technologies", "technologies_onscreen_name_" + t) for t in dict.fromkeys(re.findall(r'has_technology\("(\w+)"\)', src[:src.index("UnderdeepBuildingCompleted")]))]
        b = ["## The Deeps", "",
             f"- Every Great Gate costs 1 of the {res}. On turn 1: " + ", ".join(f"{g.faction(f)} {n}" for f, n in start.items()) + f", other Dwarf factions {other}. The second and the third level of the Entrance Halls give 1 back each.",
             f"- {g.building('wh3_main_underdeep_dwf_economy_drinking_2')} stays locked until the technologies {', '.join(techs)} are researched.",
             "- Building slots, the Entrance Halls included: " + ", ".join(f"{n} {deep_slots[k]}" for n, k in (("province capital", "major"), ("minor settlement", "minor"), ("Karak Eight Peaks", "karak_eight_peaks"),
                                                                                                             ("Skavenblight", "skavenblight"), ("Zharr-Naggrund", "zharr_naggrund"))) + ".",
             "- Slots counted from the Entrance Halls as 0. In a province capital slots 1, 2, 4 and 5 start with Blocked Tunnels and slot 3 rolls for a special find. In a minor settlement 1 and 3 are blocked and 2 rolls. "
             "In a mountain climate the second level of the Entrance Halls clears slots 1 and 4 (capital) or 3 (minor), the third level clears all. "
             + g.get("technologies", "technologies_onscreen_name_wh_main_tech_dwf_civ_6_2") + " removes and prevents Blocked Tunnels everywhere.",
             "- Karak Eight Peaks, Skavenblight and Zharr-Naggrund have their own, larger Deeps without Blocked Tunnels.",
             "- The special find, only for a human player: always a Gold Vein in a settlement with a gold resource, otherwise " + ", ".join(f"{n} {num(100 * w / tot)}%" for n, w in weights) + ".",
             f"- {g.building('wh3_main_underdeep_dwf_tall_2')}: income of the settlement changes by {val('bonus_income_per_turn')}% per turn number and by {val('bonus_income_per_region')}% per settlement the faction owns. "
             f"Example: turn 40 with 10 settlements gives {int(val('bonus_income_per_turn')) * 40 + int(val('bonus_income_per_region')) * 10:+d}%.",
             f"- {g.building('wh3_main_underdeep_dwf_grudges_2_a')} stops the Age of Reckoning: target and rewards are set to zero until the building is removed.",
             "- If the gate or the Entrance Halls are gone at the start of a turn, the whole Deeps of that settlement is removed.", ""]
        return [b]

    def adventure_start(self, a):
        """How an adventure begins: price, pause, units. Table rituals, the first turn from the script."""
        g, T = self.g, self.g.T
        rit = {r["key"]: r for r in T("rituals")}
        units = collections.defaultdict(list)
        for r in T("campaign_payload_unit_components"):
            units[r["payload"]].append((r["unit"], r["amount"]))
        opened = re.search(r"malakai_faction and cm:turn_number\(\) == (\d+)", open(f"{g.dump}/script/campaign/wh3_dlc25_malakai_battles.lua", encoding="utf-8").read())[1]
        rows, pause = [], set()
        for name in a["mission_set_list"]:
            r = rit[a["mission_data"][name]["activate_ritual"]]
            pause.add(r["global_cooldown_time"])
            m = a["mission_data"][name]["missions_required_to_unlock_battle_mission"][0]
            rows.append([g.get("missions", "missions_localised_title_" + m) or name, g.cost(r["required_resources"] or r["expended_resources"]),
                         ", ".join(f"{n} {self.u.name(u)}" for u, n in units[r["completion_payload"]])])
        return ["### How an adventure starts", "",
                f"- The panel opens on turn {opened}. After one adventure is started, the next can be started {' or '.join(sorted(pause))} turns later. Several can run at the same time.",
                "- Starting one costs gold and puts the units below into the Hire Mercenaries panel. They cost nothing to hire. Their upkeep is in `units_dwarfs_special.md`.",
                "- The script never cancels a mission when the final battle of its adventure is won.",
                "- Some adventures are locked until a number of final battles is won. That number is not in the tables. The panel shows it in red on a locked adventure.", ""] \
            + table(["Adventure", "Price", "Units for hire"], rows) + [""]

    def stances(self):
        """Stances that only Malakai's army has."""
        g, T = self.g, self.g.T
        seen, b = set(), ["## Airship stances", "", "Only the army of Malakai Makaisson.", ""]
        rows = []
        for r in T("campaign_stance_effects_junctions"):
            k = next((v for v in r.values() if v and v.startswith("wh3_dlc25_bundle_stance") and v.endswith("_malakai")), None)
            if k and k not in seen:
                seen.add(k)
                n, e = self.bundle(k)
                rows.append([n.replace("Stance: ", ""), g.get("effect_bundles", "effect_bundles_localised_description_" + k), e])
        return b + table(["Stance", "Text of the game", "Effects"], rows) + ["", "Whether an enemy can intercept Airship Traversal is not in the tables.", ""]

    def adventures(self):
        g = self.g
        a = self.lua("wh3_dlc25_malakai_battles.lua", "malakai_battles")
        blocks = [["## Malakai's Adventures", "", "Only the faction of Malakai Makaisson. The final battle opens when the given number of missions of the adventure is done.", ""] + self.adventure_start(a)]
        for name in a["mission_set_list"]:
            m = a["mission_data"][name]
            keys = m["missions_required_to_unlock_battle_mission"]
            rows = []
            for k in keys:
                s = m["missions"].get(k, {})
                rows.append([k.rsplit("_", 1)[-1], self.goal(k, s.get("type")), self.prize(k, s)])
            nb = m["narrative_battle_mission_key"]["main_warhammer"]
            rows.append(["battle", f"Win the final battle, open after {num(m['missions_required_to_trigger_battle_mission'])} missions", self.prize(nb)])
            blocks.append([f"### {g.get('missions', 'missions_localised_title_' + keys[0]) or name}", ""] + table(["Mission", "Goal", "Reward"], rows) + [""])
        s = self.lua("wh3_dlc25_spirit_of_grungni.lua", "spirit_of_grungni")
        big = re.search(r"building_required_2 then\s*\n\s*self.radius_size = (\d+)", open(f"{g.dump}/script/campaign/wh3_dlc25_spirit_of_grungni.lua", encoding="utf-8").read()).group(1)
        blocks.append(["### Support radius of the Spirit of Grungni", "", f"{g.building(s['building_required_1'])}: {num(s['radius_size'])}. {g.building(s['building_required_2'])}: {big}. Unit of the script, the game shows a circle on the map.", ""])
        return blocks

    # ------------------------------------------------------------ legendary heroes
    def heroes(self):
        self.missions_prepare()
        g, code = self.g, self.g.code
        D = self.lua("wh3_main_legendary_characters.lua", "character_unlocking")["character_data"]
        rows, types = [], {}
        facs = [f for _, f, _ in g.r["lords"]]
        combi = lambda x: x.get("main_warhammer") if isinstance(x, dict) else x
        lst = lambda x: x if isinstance(x, list) else [x] if x else []
        for k, c in D.items():
            who = c.get("override_allowed_factions") or []
            who = who.get("main_warhammer", []) if isinstance(who, dict) else who
            culture = g.r["culture"] in (c.get("allowed_cultures") or [])
            mine = [f for f in facs if f in who or (culture and not who)]
            start = c.get("starting_owner_faction")
            if not mine and start not in facs:
                continue
            sub = c.get("subtype")
            names = ", ".join(g.d.char_name(x) or x for x in (lst(sub) if not isinstance(sub, dict) else list(sub.values()))) or k.replace("_", " ").title()
            types.update({x: g.d.char_name(x) or x for x in (lst(sub) if not isinstance(sub, dict) else list(sub.values()))})
            sm = c.get("starting_mission_keys")
            for f in ([None] if not isinstance(sm, dict) or (culture and g.r["culture"] in sm) else mine):
                first = lst(sm) if not isinstance(sm, dict) else lst(combi(sm.get(f) or sm.get(g.r["culture"])))
                chain = lst(combi(c.get("mission_chain_keys") or {}))
                stem = re.sub(r"(_stage_)\d.*$", r"\1", first[0]) if first else "?"
                steps = first + [m for m in chain if m.startswith(stem) and m not in first and "aislinn" not in m]
                label = g.faction(f) if f else "every faction of the race" if culture and not who else ", ".join(g.faction(x) for x in who)
                rows.append([names, label, f"faction leader at rank {num(c.get('unlock_rank'))}" if c.get("unlock_rank") else "-", ". Then: ".join(self.goal(m) if self.mtype.get(m) != "FIGHT_SET_PIECE_BATTLE" else "Win the quest battle \"" + g.get("missions", "missions_localised_title_" + m) + "\"" for m in steps) or "-"])
            if start in facs:
                rows.append([names, g.faction(start), "turn 1", "starts with the faction"])
        if not rows:
            return []
        return [["## Legendary heroes and how to get them", "", "Read from `wh3_main_legendary_characters.lua`.", ""]
                + table(["Hero", "Who", "Starts at", "Missions"], rows) + [""] + self.slots(types)]

    def slots(self, types):
        """Hero capacity and Rune slots, from the tables."""
        g, T = self.g, self.g.T
        cap = {r["key"]: r["contributes_to_agent_cap"] == "true" for r in T("agent_subtypes")}
        if any("gotrek" in k for k in types):                # Felix comes with him and has no entry of his own in the script
            types["wh2_pro08_neu_felix"] = g.d.char_name("wh2_pro08_neu_felix")
        out = [f"{word} Hero capacity: {', '.join(dict.fromkeys(n for k, n in types.items() if cap.get(k) == use))}." for use, word in ((False, "Do not use"), (True, "Use"))
               if any(cap.get(k) == use for k in types)]
        if g.code == "dwf":                                 # the tables file character Runes under arcane items
            n = {r["faction"]: r["allowed_per_character"] for r in T("ancillaries_categories_faction_junctions") if r["ancillary_category"] == "arcane_item"}
            own = {n.get(f) for _, f, _ in g.r["lords"]}
            extra = [f"{types.get(r['agent_subtype'], r['agent_subtype'])} {r['allowed_per_character']}" for r in T("ancillaries_categories_agent_subtype_override_junctions")
                     if r["ancillary_category"] == "arcane_item" and r["agent_subtype"] in types]
            assert len(own) == 1, own
            out.append(f"Rune slots of a lord or hero: {own.pop()}." + (f" Exception: {', '.join(extra)}." if extra else ""))
        return [x for o in out for x in (o, "")]

    # ------------------------------------------------------------ High Elves
    def ritual_effect(self, r):
        """What a rite or court action does, from the payload tables."""
        g, T, k = self.g, self.g.T, r["completion_payload"]
        if not hasattr(self, "_rp"):
            self._rp = {t: collections.defaultdict(list) for t in ("ritual_payload_effect_bundles", "ritual_payload_spawn_agents", "ritual_payload_ancillaries", "ritual_payload_change_agent_capacities",
                                                                  "ritual_payload_resource_transactions", "ritual_payload_spawn_mercenaries", "ritual_payload_text_displays", "ritual_payload_basic_components")}
            for t, d in self._rp.items():
                for x in T(t):
                    d[x["payload"]].append(x)
        out = []
        for x in self._rp["ritual_payload_effect_bundles"][k]:
            n, e = self.bundle(x["effect_bundle"])
            dur = int(x["duration"] or 0)
            out.append((e or n) + (f" ({dur} turns)" if dur > 0 else ""))
        for x in self._rp["ritual_payload_spawn_agents"][k]:
            out.append(f"gives the hero {g.d.char_name(x['agent_subtype']) or x['agent_type']}")
        an = [self.item_name(x["ancillary"]) for x in self._rp["ritual_payload_ancillaries"][k]]
        if an:
            out.append("gives " + ("one of " if len(an) > 1 else "") + ", ".join(dict.fromkeys(an)))
        for x in self._rp["ritual_payload_resource_transactions"][k]:
            c = g.cost(x["transaction"])
            if c:
                out.append("gives " + c)
        ms = [g.d.unit_name(x["spawnable_unit"]) for x in self._rp["ritual_payload_spawn_mercenaries"][k] if x["spawnable_unit"] in g.d.main]
        if ms:
            out.append("adds units: " + ", ".join(ms))
        for x in self._rp["ritual_payload_text_displays"][k]:
            t = g.get("campaign_payload_ui_details", "campaign_payload_ui_details_description_" + x["lookup"])
            if t:
                out.append(t)
        for x in self._rp["ritual_payload_basic_components"][k]:
            out.append(f"{x['component'].replace('_', ' ').lower()} {num(x['value'])}")
        return "; ".join(x for x in dict.fromkeys(out) if x) or "see its description in the game"

    def ritual_for(self, key, faction):
        """Can this faction use the ritual? From campaign_group_rituals and the member criteria."""
        T, g = self.g.T, self.g
        self.climates(faction)                       # fills the criteria tables
        if not hasattr(self, "_rg"):
            self._rg, self._gm = collections.defaultdict(list), collections.defaultdict(list)
            for r in T("campaign_group_rituals"):
                self._rg[r["ritual"]].append(r["campaign_group"])
            for r in T("campaign_group_members"):
                self._gm[r["group"]].append(r["id"])
        for grp in self._rg.get(key, []):
            for m in self._gm[grp]:
                if faction in self._cf[m] or (not self._cf[m] and (g.r["sub"] in self._cs[m] or g.r["culture"] in self._cu[m])):
                    return True
        return False

    def rite_unlock(self, key):
        """Condition of the rite in words, with the numbers of the script."""
        g = self.g
        src = open(f"{g.dump}/script/campaign/wh2_campaign_rites.lua", encoding="utf-8").read()
        out = []
        for m in re.finditer(r'\["rite_name"\] = "' + key + r'"(.*?)\["show_unlock_message"\]', src, re.S):
            b = m.group(1)
            n = re.search(r">= (\d+)", b)
            n = n.group(1) if n else ""
            if "is_faction_leader" in b:
                t = f"faction leader at rank {n}"
            elif "building:name()" in b:
                t = "build " + g.building(re.search(r'building:name\(\) == "(\w+)"', b).group(1))
            elif "building_exists" in b:
                continue
            elif "region_list" in b or "region_count" in b:
                t = f"own {n} settlements" + (" (colonies count)" if "foreign_slots" in b else "")
            elif "tech_count" in b:
                t = f"research {n} technologies"
            elif "battles_won" in b:
                t = f"a character with {n} won battles"
            elif "initiative_key" in b:
                k = re.search(r'initiative_key\(\) == "(\w+)"', b).group(1)
                t = "issue the commandment " + (g.get("provincial_initiative_records", "provincial_initiative_records_localised_name_" + k) or self.bundle(k)[0] or k)
            else:
                t = "see `wh2_campaign_rites.lua`"
            if t not in out:
                out.append(t)
        return " or ".join(out) or "not in the script"

    def elf_mechanics(self):
        self.items_prepare()
        g, T, blocks = self.g, self.g.T, []
        fac = g.r["lords"][0][1]
        name = lambda r: g.get("rituals", "rituals_display_name_" + r["key"])
        R = T("rituals")
        rows = [[name(r), g.cost(r["expended_resources"]) or "-", num(r["cooldown_time"]), self.rite_unlock(r["key"]), self.ritual_effect(r)]
                for r in R if r["category"] == "STANDARD_RITUAL" and "_ritual_hef_" in r["key"] and self.ritual_for(r["key"], fac)]
        blocks.append([f"## Rites of {g.faction(fac)}", ""] + table(["Rite", "Price", "Cooldown", "Unlocked by", "Effect"], sorted(rows)) + [""])
        C = self.lua("wh3_dlc27_intrigue_at_the_court.lua", "hef_intrigue_at_the_court")["config"]
        rows = [[name(r), num(r["influence_cost"]) + " Influence" if self.f(r["influence_cost"]) > 0 else "-", g.cost(r["expended_resources"]) or "-", num(r["cooldown_time"]),
                 g.get("rituals", "rituals_description_" + r["key"]) + (f" Gives {num(-self.f(r['influence_cost']))} Influence." if self.f(r["influence_cost"]) < 0 else "")]
                for r in R if r["category"].startswith("HEF_COURT_ACTION") and "UNITY" not in r["category"] and not r["key"].endswith("_dilemma")]
        b = ["## Intrigue at the Court", "", f"Opens on turn {num(C['feature_unlock_turn'])} or as soon as the faction has {num(C['feature_unlock_influence_minimum'])} Influence. Prices are base prices, some of them change in the game.", ""]
        blocks.append(b + table(["Action", "Influence", "Gold", "Cooldown", "What it does"], rows) + [""])
        rng = {r["member"]: r for r in T("campaign_group_member_criteria_numeric_ranges")}
        rows = []
        for r in T("campaign_group_pooled_resource_effects"):
            m = re.match(r"wh3_dlc27_hef_favour_(\d+)$", r["campaign_group"])
            if m and r["campaign_group"] in rng:
                x = rng[r["campaign_group"]]
                rows.append((int(m.group(1)), [m.group(1), f"{x['min_range']} to {x['max_range']}", self.bundle(r["effect_bundle"])[1] or "-"]))
        res = g.get("pooled_resources", "pooled_resources_display_name_wh3_dlc27_hef_favour")
        loss, red = C["favour_loss_config"], C["max_favour_reduction_config"]
        b = [f"### {res}", ""] + table(["Level", res, "Effect"], [r for _, r in sorted(rows)]) + ["",
             f"- Lost by the script: {num(loss['winning_vs_hef_config']['favour_loss_amount'])} for a won battle against High Elves, {num(loss['losing_defensive_battles_config']['favour_loss_amount'])} for a lost defensive battle, "
             f"{num(loss['diplomacy_config']['favour_loss_amount'])} for a friendly treaty with a rival race (Dark Elves, Greenskins, Skaven, Vampire Coast, Chaos Dwarfs, Norsca, Warriors of Chaos and the daemon races).",
             f"- The maximum falls while other races hold land on Ulthuan: {num(red['major_settlement_reduction_amount'])} per province capital, {num(red['gate_settlement_reduction_amount'])} per gate, {num(red['minor_settlement_reduction_amount'])} per minor settlement.", ""]
        blocks.append(b)
        slots = collections.defaultdict(dict)
        for r in T("patronage_slots"):
            slots[r["slot"]][int(r["rank"])] = r["occupying_lord_effect_bundle"]
        rows = []
        first = {k: v for k, v in C["starting_occupied_slots"].items()}
        who = dict(re.findall(r'\["(wh3_main_combi_province_\w+)"\] = \{\s*\n\s*occupying_character_startpos_id = "\d+", -- ([^\n]+)', open(f"{g.dump}/script/campaign/wh3_dlc27_intrigue_at_the_court.lua", encoding="utf-8").read()))
        for k, v in sorted(slots.items(), key=lambda x: self.province(x[0])):
            holder = who.get(k, "nobody").strip() + (" (also when his or her faction is played)" if first.get(k, {}).get("assign_if_human") else "")
            rows.append([self.province(k), holder] + [self.bundle(v[n])[1] if n in v else "-" for n in (1, 2, 3)])
        blocks.append(["### Patronage of the provinces of Ulthuan", ""] + table(["Province", "Holder on turn 1", "Rank 1", "Rank 2", "Rank 3"], rows) + [""])
        V = self.lua("wh3_dlc27_valiant_imperatives.lua", "valiant_imperatives")
        rows = []
        ally = {v: k for k, v in V["alliance_ritual_factions"].items()}
        for r in R:
            if r["category"].startswith("TYRION_IMPERATIVE"):
                tg = g.get("ritual_targets", "ritual_targets_description_" + r["target"]) if self.has_loc("ritual_targets") else ""
                rows.append([name(r), num(r["influence_cost"]), num(r["cooldown_time"]), ("needs " + g.faction(ally[r["key"]]) if r["key"] in ally else "-"), self.ritual_effect(r) + (f" Target: {tg}" if tg else "")])
        inf = V["influence"]
        po = lambda d: ", ".join(f"{k.replace('_', ' ')} {num(d[k])}" for k in ("pyrrhic_victory", "close_victory", "decisive_victory", "heroic_victory"))
        blocks.append(["## Champion of Ulthuan (only Tyrion's faction)", ""] + table(["Action", "Influence", "Cooldown", "Condition", "Effect"], rows)
                      + ["", f"- Influence for each battle that {g.faction(V['faction_string'])} wins against another race: {po(inf['battle_payout_tyrion'])}. On Ulthuan times {num(inf['homeland_bonus'])}.",
                         f"- Other High Elf factions get: {po(inf['battle_payout_others'])}.", ""])
        S = self.lua("wh2_dlc10_sword_of_khaine.lua", "sword_of_khaine")
        rows = [[str(i), g.effects(self.anc_eff[a]) or "-", self.bundle(b_)[1] or "-", num(S["growth_time"][i - 1])] for i, (a, b_) in enumerate(zip(S["key_index"], S["negative_index"]), 1)]
        blocks.append([f"## The Sword of Khaine ({self.item_name(S['key_index'][0]) or 'Widowmaker'})", "", f"Lies in {g.region(S['region_key'])}. Only elves can hold it. It grows while a character carries it.", ""]
                      + table(["Level", "For the character", "For the faction", "Turns until it grows"], rows) + [""])
        return blocks

    # ------------------------------------------------------------ traits for beaten lords
    def defeat_traits(self):
        g, T = self.g, self.g.T
        d = self.lua("wh2_campaign_traits.lua", "campaign_traits")["legendary_lord_defeated_traits"]
        lv = collections.defaultdict(list)
        for r in T("character_trait_levels"):
            lv[r["trait"]].append((int(r["level"]), r["key"]))
        eff = collections.defaultdict(list)
        for r in T("trait_level_effects"):
            eff[r["trait_level"]].append((r["effect"], r["effect_scope"], float(r["value"]), ""))
        by = collections.defaultdict(list)
        cul = {r["key"]: g.get("cultures", "cultures_name_" + r["key"]) for r in T("cultures")}
        code = {"emp": "Empire", "dwf": "Dwarfs", "wef": "Wood Elves", "grn": "Greenskins", "vmp": "Vampire Counts", "chs": "Warriors of Chaos", "bst": "Beastmen", "brt": "Bretonnia", "nor": "Norsca", "hef": "High Elves",
                "def": "Dark Elves", "lzd": "Lizardmen", "skv": "Skaven", "tmb": "Tomb Kings", "cst": "Vampire Coast", "ksl": "Kislev", "cth": "Grand Cathay", "ogr": "Ogre Kingdoms", "kho": "Khorne", "nur": "Nurgle",
                "sla": "Slaanesh", "tze": "Tzeentch", "dae": "Daemons of Chaos", "chd": "Chaos Dwarfs", "nag": "Undead Legions"}
        self.world()
        here = {v for r in T("start_pos_factions") if CAMPAIGN in r.values() for v in r.values()}
        lead = collections.defaultdict(list)                 # which faction a lord leads in Immortal Empires
        for r in T("frontend_faction_leaders"):
            if r["faction"] in here and r["faction"] not in lead[r["agent_subtype_record"]]:
                lead[r["agent_subtype_record"]].append(r["faction"])
        held = collections.defaultdict(list)
        for k, f in self.owner.items():
            held[f].append(g.region(k))

        def home(sub):
            out = []
            for f in lead.get(sub, []):
                rs = sorted(held.get(f, []))
                out.append(g.faction(f) + (": " + ", ".join(rs[:4]) + (f" and {len(rs) - 4} more" if len(rs) > 4 else "") if rs else ": no settlement in the tables"))
            return "; ".join(out) or "not in the tables"
        for sub, tr in d.items():
            for t in (tr if isinstance(tr, list) else [tr]):
                m = next((code[x] for x in sub.split("_") if x in code), "Other")
                ls = sorted(lv.get(t, []))
                if ls:
                    n = g.get("character_trait_levels", "character_trait_levels_onscreen_name_" + ls[0][1])
                    e = re.sub(r" \[U\d+\]", "", g.effects(eff[ls[0][1]]))
                    by[m].append([g.d.char_name(sub) or sub, home(sub), n + self.mark("traits", ls[0][1]), e or "-"])
        blocks = [[f"## {m}", ""] + table(["Beaten lord", "Faction and settlements on turn 1", "Trait", "Effects"], sorted(rs)) + [""] for m, rs in sorted(by.items())]
        self.add("traits_defeated_lords", "Traits a lord gains by beating a legendary lord", self.meta,
                 ["Which lord gives which trait: script `wh2_campaign_traits.lua`, one source. Effects of the first level.", self.second("traits", "trait").split(" Health and")[0]], blocks)

    # ------------------------------------------------------------ lookup
    def lookup(self):
        g = self.g
        rows = g.book.group_rows()
        new = rows[g.skill_groups:]
        if new:
            self.add(f"lookup_{self.race}_groups", f"{self.title}: unit lists U{g.skill_groups + 1} and higher", self.meta,
                     [f"Lists used by the files of `build_data.py`. [U1] to [U{g.skill_groups}] stand in `skills_{self.race}_lookup.md`."],
                     [["| Id | Unit rank | Units | Regiments of Renown |", "|---|---|---|---|"] + [x.replace("|  |", "| - |") for x in new[i:i + 40]] + [""] for i in range(0, len(new), 40)])
        self.ability_blocks()

    def ability_blocks(self):
        g = self.g
        keep = [r for r in g.book.ability_rows() if re.sub(r" \[T\]", "", r) not in g.old_abilities]
        head = ["| Ability | Type | Use | What it does |", "|---|---|---|---|"]
        self.add(f"lookup_{self.race}_abilities", f"{self.title}: abilities of units, items, buildings and army abilities", self.meta,
                 [f"Abilities that come from skills stand in `skills_{self.race}_lookup.md`. `[T]` = only the game tables."],
                 [head + keep[i:i + 30] + [""] for i in range(0, len(keep), 30)])
