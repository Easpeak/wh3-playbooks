// Cross-check with totalwarhammerplanner.com, Vanilla 3 only.
// 1. Print the tree list:  python3 tools/build_skills.py --dump ../WH3-Dump --race dwarfs --patch 9.0.6 --list-sets
// 2. Paste that list into SETS below. RACE is the race part of the planner's own address, for example dwf_dwarfs.
// 3. Open any page under https://totalwarhammerplanner.com/planner/vanilla3/, open the console (F12), paste this whole file.
// 4. It downloads planner_check.json. Give that file to build_skills.py with --planner.
const RACE = "dwf_dwarfs";
const SETS = [];

(async (SETS, RACE) => {
  const norm = t => (t || "").replace(/\[\[.*?\]\]/g, "").replace(/%%/g, "%").toLowerCase().replace(/[^a-z0-9%+.\-]/g, "");
  const fnv = s => { let h = 0x811C9DC5; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 0x01000193) >>> 0; return h.toString(16).padStart(8, "0"); };
  const g = v => String(Math.round((v || 0) * 1e4) / 1e4), f = v => String(Math.max(0, Math.round((v || 0) * 1e4) / 1e4));
  const cmp = (a, b) => a < b ? -1 : a > b ? 1 : 0;
  const text = n => [norm(n.localised_name)].concat((n.levels || []).map((l, i) => "L" + (i + 1) + ":" +
    (l.auto_unlock_at_rank ? "A" + l.auto_unlock_at_rank : l.unlocked_at_rank ? "R" + l.unlocked_at_rank : "") + ":" +
    (l.effects || []).map(e => norm(e.description)).filter(Boolean).sort().join(";"))).join("|");
  const abil = a => [a.active_time, a.recharge_time, a.shared_recharge_time, a.num_uses, a.mana_cost, a.effect_range, a.target_intercept_range].map(f)
    .concat([a.enabled_if, a.target_if].map(c => (c || []).map(norm).sort().join("+")))
    .concat((a.phases || []).slice().sort((x, y) => x.order - y.order).map(p => [f(p.duration),
      (p.stat_effects || []).map(z => z.stat + z.how + g(z.value)).sort().join("+"),
      (p.attributes || []).map(z => z.key).sort().join("+"), f(p.heal_amount), f(p.damage_amount)].join("/"))).join("|");
  const out = { source: location.origin, read: new Date().toISOString().slice(0, 10), skills: {}, trees: {}, abilities: {}, missing: [] };
  for (const s of SETS) {
    const r = await fetch(`/api/skills/vanilla3.${RACE}.${s}.false`);
    if (!r.ok) { out.missing.push(s); continue; }
    const d = await r.json(), ns = d.skillTree.flat(), keys = new Set(ns.map(n => n.key));
    for (const n of ns.concat(d.backgroundSkills || [])) {
      out.skills[n.character_skill_key] = fnv(text(n));
      for (const l of n.levels || []) for (const e of l.effects || []) for (const x of e.related_abilities || [])
        out.abilities[x.unit_ability.key] = fnv(abil(x.unit_ability));
    }
    const own = a => (a || []).filter(x => keys.has(x)).sort().join("+");
    out.trees[s] = fnv(ns.slice().sort((a, b) => cmp(a.key, b.key)).map(n => [n.key, n.character_skill_key, n.indent, n.tier,
      n.required_num_parents, own(n.parent_required), own(n.parent_subset_required),
      own([...new Set(n.levels.flatMap(l => l.blocks_skill_node_keys || []))])].join(",")).join("|"));
    await new Promise(z => setTimeout(z, 250));
  }
  window.PLANNER_CHECK = out;
  if (!window.NO_DOWNLOAD) {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([JSON.stringify(out, null, 1)], { type: "application/json" }));
    a.download = "planner_check.json"; a.click();
  }
  return out;
})(SETS, RACE);
