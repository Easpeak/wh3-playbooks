// Cross-check with twwstats.com for units, traits and difficulty effects.
// 1. Open https://twwstats.com/unitscards, open the console (F12), set PATCH below, paste this whole file.
// 2. It downloads stats_check.json. Give that file to build_data.py with --stats.
// Only fingerprints are stored, not the data of the site. stats_check.py builds the same strings from the game tables.
const PATCH = "9.0.6";

(async PATCH => {
  const ask = q => fetch("https://broker.twwstats.com/graphql", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ query: q }) }).then(r => r.json()).then(r => { if (r.errors) throw new Error(JSON.stringify(r.errors).slice(0, 500)); return r.data; });
  const fnv = s => { let h = 0x811C9DC5; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 0x01000193) >>> 0; return h.toString(16).padStart(8, "0"); };
  const n = v => String(Math.round(Number(v || 0) * 100) / 100), b = v => (v === true || v === "true" || v === "TRUE" ? "1" : "0");
  const ent = e => e ? [e.hit_points, e.run_speed, e.fly_speed].map(n).join("/") : "-";
  const shot = w => { const p = w && w.default_projectile; if (!p) return "-"; const x = p.explosion;
    return [p.effective_range, p.damage, p.ap_damage, p.projectile_number, p.shots_per_volley, p.burst_size, p.base_reload_time, p.bonus_v_large, p.bonus_v_infantry].map(n).join("/") + "/" + b(p.is_magical)
      + "/" + (x ? [x.detonation_damage, x.detonation_damage_ap, x.detonation_radius].map(n).join("/") : "-"); };
  const health = u => { const l = u.land_unit, k = u.caste.toLowerCase(), g = l.engine, n = l.num_engines, m = l.num_mounts, men = u.num_men, plus = l.bonus_hit_points, man = l.battle_entity;   // the formula of the site
    const eng = g ? g.battle_entity.hit_points : 0, mt = l.mount ? l.mount.battle_entity.hit_points : 0, art = l.articulated_vehicle_entity ? l.articulated_vehicle_entity.hit_points : 0;
    if (n && k === "war machine" && man.type === "man" && g.battle_entity.type !== "chariot" && !/no_crew/i.test(g.engine_type)) return men * (man.hit_points + plus) + n * (eng + plus);
    if (n) return men * man.hit_points + m * (k === "chariot" ? n : 1) * mt + n * (eng + plus) + n * art;
    if (m) return men * man.hit_points + (["melee cavalry", "missile cavalry", "war beast"].includes(k) ? men : m) * (mt + plus);
    return men * (man.hit_points + plus); };
  const parts = u => { const l = u.land_unit, m = l.primary_melee_weapon || {}, e = l.engine || {};
    return { cost: [u.recruitment_cost, u.upkeep_cost, u.num_men].map(n).join("/"),
      melee: [l.melee_attack, l.melee_defence, l.morale, l.charge_bonus, m.damage, m.ap_damage, m.bonus_v_large, m.bonus_v_infantry].map(n).join("/") + "/" + b(m.is_magical),
      body: [l.bonus_hit_points, l.num_engines, l.num_mounts, (l.armour || {}).armour_value].map(n).join("/") + "/" + ((l.shield || {}).key || "none"),
      resist: [l.damage_mod_physical, l.damage_mod_missile, l.damage_mod_magic, l.damage_mod_flame, l.damage_mod_all].map(n).join("/"),
      entities: [ent(l.battle_entity), ent((l.mount || {}).battle_entity), ent(e.battle_entity)].join(","),
      missile: [n(l.primary_ammo), n(l.secondary_ammo), n(l.reload), shot(l.primary_missile_weapon), shot(e.missile_weapon)].join(","),
      attributes: (l.attributes || []).map(a => a.key).sort().join("+"), health: String(Math.round(health(u))) }; };
  const ver = (await ask("{ versions { game id name } }")).versions.filter(v => v.name.includes(PATCH));
  const id = ver[0].id, P = "{ default_projectile { effective_range damage ap_damage projectile_number shots_per_volley burst_size base_reload_time bonus_v_large bonus_v_infantry is_magical explosion { detonation_damage detonation_damage_ap detonation_radius } } }", E = "{ hit_points run_speed fly_speed type }";
  const out = { source: "twwstats.com", version: ver[0].name, read: new Date().toISOString().slice(0, 10), units: {}, traits: {}, difficulty: {} }, raw = {};
  for (let o = 0, got = 1; got; o += 400) {
    const us = (await ask(`{ tww(tww_version: "${id}") { units(offset: ${o}, size: 400, includeQb: true, includeSummoned: true) { unit caste recruitment_cost upkeep_cost num_men land_unit { melee_attack melee_defence morale charge_bonus bonus_hit_points primary_ammo secondary_ammo reload num_engines num_mounts damage_mod_physical damage_mod_missile damage_mod_magic damage_mod_flame damage_mod_all armour { armour_value } shield { key } primary_melee_weapon { damage ap_damage bonus_v_large bonus_v_infantry is_magical } primary_missile_weapon ${P} battle_entity ${E} mount { battle_entity ${E} } articulated_vehicle_entity { hit_points } engine { engine_type battle_entity ${E} missile_weapon ${P} } attributes { key } } } } }`)).tww.units;
    got = us.length;
    for (const u of us) { const p = parts(u); raw[u.unit] = p; out.units[u.unit] = fnv(Object.values(p).join("|")); }
  }
  const eff = es => (es || []).map(e => [e.effect.effect, e.effect_scope, n(e.value)].join(":")).sort().join("|");
  for (const t of (await ask(`{ tww(tww_version: "${id}") { character_trait_levels { key level trait_level_effects { value effect_scope effect { effect } } } } }`)).tww.character_trait_levels) if (t.key.includes("defeated")) out.traits[t.key] = fnv(eff(t.trait_level_effects));
  const D = {};
  for (const r of (await ask(`{ tww(tww_version: "${id}") { campaign_difficulty_handicap_effects { campaign_difficulty_handicap human effect_scope effect_value optional_campaign_key effect { effect } } } }`)).tww.campaign_difficulty_handicap_effects) {
    if (r.optional_campaign_key && r.optional_campaign_key !== "wh3_main_combi") continue;
    (D[r.campaign_difficulty_handicap + "/" + b(r.human)] ||= []).push([(r.effect || {}).effect, n(r.effect_value)].join(":"));   // the site has no scope here
  }
  for (const k in D) out.difficulty[k] = fnv(D[k].sort().join("|"));
  const sorted = o => Object.fromEntries(Object.keys(o).sort().map(k => [k, o[k]]));
  for (const k of ["units", "traits", "difficulty"]) out[k] = sorted(out[k]);
  window.STATS_CHECK = out; window.STATS_RAW = raw; window.STATS_DIFF = D;
  if (!window.NO_DOWNLOAD) {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([JSON.stringify(out, null, 1)], { type: "application/json" })); a.download = "stats_check.json"; a.click();
  }
})(PATCH);
