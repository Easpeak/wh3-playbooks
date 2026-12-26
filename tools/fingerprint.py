"""Fingerprints used to compare the game tables with totalwarhammerplanner.com.
planner_check.js builds the same strings from the planner's own data."""
import re


def norm(t):
    t = re.sub(r"\[\[.*?\]\]", "", t).replace("\\\\n", "").replace("\\n", "").replace("\\\\t", "").replace("%%", "%")
    return re.sub(r"[^a-z0-9%+.\-]", "", t.lower())


def fnv(s):
    h = 0x811C9DC5
    for b in s.encode("ascii", "ignore"):
        h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return "%08x" % h


def raw_text(d, key, value):
    t = d.resolve(d.effect_loc.get("effects_description_" + key, ""))
    m = re.search(r"%(\+?)n", t)
    if m:
        t = t[:m.start()] + ("+" if m.group(1) and value > 0 else "") + ("%g" % round(value, 4)) + t[m.end():]
    return t


def skill(d, k):
    out = [norm(d.skill_name(k))]
    lv = d.levels(k)
    if not lv:
        return out[0]                       # placeholder without any level
    for l in range(1, max(lv or {1: 0}) + 1):
        auto, rank = d.auto.get(k, {}).get(l), d.rank.get(k, {}).get(l)
        es = []
        for e, sc, v in lv.get(l, []):
            t = norm(raw_text(d, e, v))
            if t:
                es.append(t + norm(d.scope_loc.get("campaign_effect_scopes_localised_text_" + sc, "")))
        out.append(f"L{l}:" + (f"A{auto}" if auto and auto > 1 else f"R{rank or auto}" if rank or auto else "") + ":" + ";".join(sorted(es)))
    return "|".join(out)


def tree(d, s):
    nodes = d.visible(s)
    keys = {n["key"] for n in nodes}
    out = []
    for n in sorted(nodes, key=lambda n: n["key"]):
        by = {"REQUIRED": [], "SUBSET_REQUIRED": []}
        for l in d.links.get(n["key"], []):
            if l["parent_key"] in keys:
                by[l["link_type"]].append(l["parent_key"])
        bl = sorted(b for b in d.blocks.get(n["character_skill_key"], ()) if b in keys)
        out.append(",".join([n["key"], n["character_skill_key"], n["indent"], n["tier"], n["required_num_parents"],
                             "+".join(sorted(by["REQUIRED"])), "+".join(sorted(by["SUBSET_REQUIRED"])), "+".join(bl)]))
    return "|".join(out)


def ability(d, ab):
    a = d.special[ab]
    f = lambda v: "%g" % max(0, round(float(v or 0), 4))
    g = lambda v: "%g" % round(float(v or 0), 4)
    ph = []
    for p in sorted(d.phases_of.get(ab, []), key=lambda p: int(p["order"])):
        q = d.phase[p["phase"]]
        st = sorted(f"{x['stat']}{x['how']}{g(x['value'])}" for x in d.phase_stats.get(p["phase"], []))
        at = sorted(x["attribute"] for x in d.phase_attr.get(p["phase"], []))
        ph.append("/".join([f(q["duration"]), "+".join(st), "+".join(at), f(q["heal_amount"]), f(q["damage_amount"])]))
    cond = [sorted(norm(d.flag(x)) for x in c.get(ab, []) if d.flag_shown(x)) for c in (d.only_if, d.target_if)]   # the planner leaves out the others
    cols = ("active_time", "recharge_time", "shared_recharge_time", "num_uses", "mana_cost", "effect_range", "target_intercept_range")
    return "|".join([f(a[c]) for c in cols] + ["+".join(c) for c in cond] + ph)


def compare(d, planner, skills, sets, abilities):
    """planner = file written by planner_check.js. Returns {kind: {key: same | differs | missing}}."""
    out = {"skills": {}, "trees": {}, "abilities": {}}
    jobs = (("skills", skills, skill), ("trees", sets, tree), ("abilities", abilities, ability))
    for kind, keys, fn in jobs:
        have = planner.get(kind, {})
        for k in keys:
            if kind == "abilities" and k not in d.special:
                continue
            out[kind][k] = "missing" if k not in have else "same" if have[k] == fnv(fn(d, k)) else "differs"
    return out
