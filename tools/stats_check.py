"""Compares units, traits and difficulty effects of the game tables with twwstats.com. stats_check.js writes the fingerprints of the site."""
import collections
from fingerprint import fnv

CAMPAIGN = "wh3_main_combi"


def n(v):
    x = round(float(v or 0) * 100 + 1e-9) / 100
    return "%g" % x if abs(x) < 1e5 else str(int(x)) if x == int(x) else repr(x)


def b(v):
    return "1" if str(v).lower() == "true" else "0"


def unit_parts(U, u):
    """The same strings as parts() in stats_check.js, built from the tables."""
    m, l = U.main[u], U.land[U.main[u]["land_unit"]]
    w, en = U.melee.get(l["primary_melee_weapon"], {}), U.eng.get(l["engine"])
    j = lambda row, *cs: "/".join(n((row or {}).get(c)) for c in cs)
    ent = lambda e: j(e, "hit_points", "run_speed", "fly_speed") if e else "-"

    def shot(k):
        mw = U.missile.get(k)
        p = U.shot.get(mw["default_projectile"]) if mw else None
        if not p:
            return "-"
        x = U.boom.get(p["explosion_type"])
        return j(p, "effective_range", "damage", "ap_damage", "projectile_number", "shots_per_volley", "burst_size", "base_reload_time", "bonus_v_large", "bonus_v_infantry") + "/" + b(p["is_magical"]) \
            + "/" + (j(x, "detonation_damage", "detonation_damage_ap", "detonation_radius") if x else "-")
    mount = U.ent.get(U.mount[l["mount"]]["entity"]) if l["mount"] in U.mount else None
    return {"cost": j(m, "recruitment_cost", "upkeep_cost", "num_men"),
            "melee": j(l, "melee_attack", "melee_defence", "morale", "charge_bonus") + "/" + j(w, "damage", "ap_damage", "bonus_v_large", "bonus_v_infantry") + "/" + b(w.get("is_magical")),
            "body": j(l, "bonus_hit_points", "num_engines", "num_mounts") + "/" + n(U.arm.get(l["armour"])) + "/" + (l["shield"] or "none"),
            "resist": j(l, "damage_mod_physical", "damage_mod_missile", "damage_mod_magic", "damage_mod_flame", "damage_mod_all"),
            "entities": ",".join([ent(U.ent.get(l["man_entity"])), ent(mount), ent(U.ent.get(en["battle_entity"]) if en else None)]),
            "missile": ",".join([n(l["primary_ammo"]), n(l["secondary_ammo"]), n(l["reload"]), shot(l["primary_missile_weapon"]), shot(en["missile_weapon"] if en else "")]),
            "attributes": "+".join(sorted(U.attr.get(l["attribute_group"], []))),
            "health": str(round(U.health(u)))}


def compare(U, raw):
    """-> {'units': {key: same|differs|missing}, 'traits': ..., 'difficulty': ..., 'read': date, 'version': text}"""
    T, out = U.g.T, {"units": {}, "traits": {}, "difficulty": {}, "read": raw["read"], "version": raw["version"]}
    word = lambda have, k, text: "missing" if k not in have else "same" if have[k] == fnv(text) else "differs"
    for u in U.all:
        out["units"][u] = word(raw["units"], u, "|".join(unit_parts(U, u).values()))
    eff = collections.defaultdict(list)
    for r in T("trait_level_effects"):
        eff[r["trait_level"]].append(":".join([r["effect"], r["effect_scope"], n(r["value"])]))
    for r in T("character_trait_levels"):
        if "defeated" in r["key"]:
            out["traits"][r["key"]] = word(raw["traits"], r["key"], "|".join(sorted(eff[r["key"]])))
    D = collections.defaultdict(list)
    for r in T("campaign_difficulty_handicap_effects"):
        if r["optional_campaign_key"] in ("", CAMPAIGN):
            D[r["campaign_difficulty_handicap"] + "/" + b(r["human"])].append(":".join([r["effect"], n(r["effect_value"])]))
    for k, v in D.items():
        out["difficulty"][k] = word(raw["difficulty"], k, "|".join(sorted(v)))
    return out
