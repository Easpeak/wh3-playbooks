"use strict";
/* One page for every lord. Everything the player reads comes from the JSON block; this file only draws it and keeps the save. */
const D = JSON.parse(document.getElementById("data").textContent);
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const ic = (n, c = "") => `<svg class="ic ${c}" aria-hidden="true"><use href="#i-${n}"/></svg>`;
const strip = t => t.replace(/<button.*?<\/button>/g, "").replace(/<[^>]+>/g, "").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">");
const slug = t => strip(t).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
const ARROW = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12h17M13 5l7 7-7 7"/></svg>';
const calm = matchMedia("(prefers-reduced-motion:reduce)");

/* ---------- save. Fields of the older page keep their names, and fields we do not know stay in the save ---------- */
const KEY = D.meta.storageKey;
const FRESH = { checked: [], flexMode: "main", rosterPreset: "early", mapPreset: "early", openerDone: [], traitsDone: [], advDone: [], rpActsDone: [], rpOathsActive: [], unlockedLHs: [], turn: 1, badges: [], missions: [] };
let S = { ...FRESH }, canSave = true;
try { const raw = JSON.parse(localStorage.getItem(KEY) || "null"); if (raw && typeof raw === "object") S = { ...FRESH, ...raw }; } catch (e) { canSave = false; }
for (const k in FRESH) if (Array.isArray(FRESH[k]) && !Array.isArray(S[k])) S[k] = [];
S.turn = Math.min(999, Math.max(1, Math.round(+S.turn) || 1));
if (!D.variants.some(v => v.id === S.flexMode)) S.flexMode = D.oldbuilds[S.flexMode] || "main";
let army = D.armies.some(a => a.id === S.rosterPreset) ? S.rosterPreset : "early";
function save() { S.rosterPreset = S.mapPreset = army; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { canSave = false; } }
const has = (f, id) => S[f].includes(id);
function flip(f, id, on) { const i = S[f].indexOf(id); if (on && i < 0) S[f].push(id); if (!on && i >= 0) S[f].splice(i, 1); }

/* ---------- skills ---------- */
const path = () => { const v = D.variants.find(v => v.id === S.flexMode); return D.skills.map(s => v.rows.find(r => r.r === s.r) || s); };
const rank = () => { let r = 1; while (r < 50 && has("checked", r + 1)) r++; return r; };
function setRank(n) { S.checked = Array.from({ length: Math.max(0, Math.min(50, n) - 1) }, (_, i) => i + 2); }

/* ---------- small pieces ---------- */
const more = (t, label = "The full reason") => `<details class="more"><summary>${label}</summary><p class="sm">${t}</p></details>`;
const tick = (f, id, label) => `<input type="checkbox" class="check" data-f="${f}" data-id="${id}" aria-label="${label}" ${has(f, id) ? "checked" : ""}>`;
const lines = (rows, mark, cls = "") => `<ul class="lines ${cls}">${rows.map(r => `<li>${mark}<div><h3>${r.go ? `<a href="#${r.go}">${r.h}</a>` : r.h}</h3><p>${r.p}</p>${r.more ? more(r.more) : ""}</div></li>`).join("")}</ul>`;
const band = (id, title, text, body, dark) => `<section class="band ${dark ? "dark" : ""}" id="${id}"><div class="wrap"><header class="head"><h2>${title}</h2>${text ? `<p>${text}</p>` : ""}</header>${body}</div></section>`;
const title = (id, h, p, subs) => `<div class="pagetitle"><div class="wrap"><h1 id="h-${id}">${h}</h1><p>${p}</p></div></div><nav class="sub" aria-label="On this page"><div class="wrap">${subs.map(([a, t]) => `<a href="#${a}">${t}</a>`).join("")}</div></nav>`;
const fold = (id, h, small, body) => `<details class="fold" id="${id}"><summary><div><h3>${h}</h3>${small ? `<small>${small}</small>` : ""}</div></summary><div class="in">${body}</div></details>`;

/* ---------- badges, timeline ---------- */
const badge = i => D.badges[i];
const nextBadge = () => D.badges.find(b => !has("badges", b.id));
const standing = () => D.standing.filter(s => S.badges.length >= s[0]).pop()[1];
const barDone = b => b.g.length > 0 && b.g.every(i => has("badges", badge(i).id));
const X = t => (Math.min(D.meta.maxTurn, Math.max(1, t)) - 1) / (D.meta.maxTurn - 1) * 100;
let picked = -1;
function plan() {
  const maxT = D.meta.maxTurn, rowsHtml = Object.entries(D.tracks).map(([key, name]) => {
    const lanes = [];
    D.bars.map((b, i) => ({ ...b, i })).filter(b => b.t === key).sort((a, b) => a.a - b.a).forEach(b => {
      const from = X(b.a), w = Math.max(X(b.b) - from, 1.2), text = (b.s.length + (barDone(b) ? 2 : 0)) * 0.58 + 1.6, inside = text <= w, end = inside ? from + w : from + w + text;
      let l = lanes.find(l => l.end <= from); if (!l) lanes.push(l = { end: 0, h: "" }); l.end = end + .6;
      const now = S.turn >= b.a && S.turn <= b.b;
      l.h += `<button class="bar ${key === "threats" ? "threat" : ""} ${barDone(b) ? "done" : ""} ${now ? "on" : ""}" style="left:${from}%;width:${w}%" data-bar="${b.i}" aria-pressed="${picked === b.i}" aria-label="${b.s}, turns ${b.w}"><i style="width:100%"></i><span ${inside ? "" : 'class="out"'}>${barDone(b) ? "✓ " : ""}${b.s}</span></button>`;
    });
    return `<div class="trk"><b>${name}</b>${lanes.map(l => `<div class="lane">${l.h}</div>`).join("")}</div>`;
  }).join("");
  const ticks = [1, ...Array.from({ length: Math.floor(maxT / 10) }, (_, i) => (i + 1) * 10)];
  $("#plan").innerHTML = `<div class="sky" id="sky" title="Click to set your turn"><div class="path"></div><div class="ship" style="left:${X(S.turn)}%"><svg viewBox="-4 0 110 56" aria-hidden="true"><use href="#ship"/></svg></div><div class="ticks">${ticks.filter(t => Math.abs(X(t) - X(S.turn)) > 2.2).map(t => `<span style="left:${X(t)}%">${t}</span>`).join("")}<span class="on" style="left:${X(S.turn)}%">${S.turn}</span></div></div><div style="position:relative">${rowsHtml}<div class="nowline" style="top:-8px;left:${X(S.turn)}%"></div></div>`;
  const b = D.bars[picked], now = D.bars.filter(b => S.turn >= b.a && S.turn <= b.b && !barDone(b));
  $("#planinfo").innerHTML = b ? `<b>${b.s}, turns ${b.w}.</b> ${b.p}` : now.length ? `<b>Usual around turn ${S.turn}:</b> ${now.map(b => b.s).join("; ")}. Tap a bar for the details.` : `Tap a bar for the details. Bars show the usual window, not a deadline.`;
}
function shelf() {
  const n = nextBadge(), own = D.byturn.filter(b => S.turn >= b[0]).pop()[1], nx = path().find(s => !has("checked", s.r));
  $("#shelf").innerHTML = D.badges.map(b => `<button class="medal ${has("badges", b.id) ? "got" : n === b ? "next" : ""}" data-goal="${b.id}" title="${strip(b.n)}" aria-label="${strip(b.n)}, ${has("badges", b.id) ? "earned" : "open"}">${ic(b.ic)}</button>`).join("");
  $("#standing").innerHTML = `<b>${standing()}</b><span class="soft">${S.badges.length} of ${D.badges.length} badges</span>`;
  const st = n && D.stages[n.st];
  $("#where").innerHTML = (n ? `<div><span class="lab">Next goal, ${st}</span><label class="tickrow">${tick("badges", n.id, "Done: " + strip(n.n))}<span><b>${n.n}</b><br>${n.goal}</span></label><span class="soft sm">${n.why}</span></div>` : `<div><span class="lab">All ${D.badges.length} badges earned</span><b>${standing()}</b></div>`)
    + (nx ? `<div><span class="lab">Next skill, rank ${nx.r}</span><b>${nx.n}</b><span class="soft sm">${nx.l} line, point ${nx.pt}. ${nx.why}</span><a class="link" href="#lord-skills">All 49 points</a></div>` : `<div><span class="lab">Skills</span><b>All 49 points spent</b></div>`)
    + `<div><span class="lab">Army for now</span><b>${D.armies.find(a => a.id === own).n}</b><span class="soft sm">${D.w.ownarmy} around turn ${S.turn}.</span><a class="link" href="#battle-army" data-army="${own}">Units and positions</a></div>`;
}
function status() {
  $$("[data-turn]").forEach(e => e.textContent = S.turn); $$("[data-rank]").forEach(e => e.textContent = rank());
  const t = $("#turnout"), r = $("#rankout"); if (t) { t.textContent = S.turn; r.textContent = rank(); $('[data-step="turn-1"]').disabled = S.turn <= 1; $('[data-step="rank-1"]').disabled = rank() <= 1; $('[data-step="rank1"]').disabled = rank() >= 50; }
  $$("[data-savewarn]").forEach(e => e.hidden = canSave);
}

/* ---------- page 1 ---------- */
const mark = t => t === "-" ? "?" : t === "D" ? "✕" : t;
const landList = t => D.places.map((p, i) => [p, i]).filter(([p]) => p.t === t).map(([p, i]) => `<li style="--c:${D.tiers[t].c}"><span class="no">${mark(t)}</span><div><button data-pin="${i}">${p.n.replace(/ \(.*/, "")}</button><p>${p.v[0][1]}${p.pins.length === 1 ? `. ${wall(D.land[p.pins[0][0]]).split(",")[0]}, ${ways(D.land[p.pins[0][0]])} ways in` : ""}</p></div></li>`).join("");
function overview() {
  const st = (k, lab, min) => `<div class="step"><button data-step="${k}-1" aria-label="${lab} down">−</button><div><output id="${k}out"></output>${lab}</div><button data-step="${k}1" aria-label="${lab} up">+</button></div>`;
  $("#p-overview").innerHTML = `<section class="console" id="overview-plan"><div class="wrap"><div class="topline"><div><h1 id="h-overview">${D.meta.lord}</h1><p>${D.meta.lead}</p></div><div class="steppers">${st("turn", "Turn")}${st("rank", "Rank")}</div></div></div>
  <div class="plan scroll" id="planbox"><div class="in" id="plan"></div></div><div class="planinfo"><div class="wrap"><p id="planinfo" aria-live="polite"></p></div></div>
  <div class="wrap statusbar"><div class="shelfrow"><div class="standing" id="standing"></div><div class="shelf" id="shelf"></div></div><div class="where" id="where"></div></div></section>`
  + band("overview-how", "How this faction works", "", `<div class="cycle">${D.cycle.nodes.map((n, i) => `<a class="nd n${i + 1}" href="#${n.go}"><h3>${n.h}</h3><p>${n.p}</p></a><div class="so s${i + 1}">${i % 2 ? "" : ""}${ARROW}<span>${n.to}</span></div>`).join("")}<div class="mid"><span>${D.cycle.mid}</span></div></div><div class="where goalrow">${D.goal.map(g => `<div><span class="lab">${g.h}</span><span>${g.p}</span></div>`).join("")}</div>${more(D.win, "How the faction wins, in full")}`)
  + band("overview-never", "Never do this", "", `<div class="cols c2 tight">${half(D.never).map(h => lines(h, '<span class="xx" aria-hidden="true"></span>')).join("")}</div>`, 1)
  + band("overview-land", "Land worth holding, and traps", "", `<div class="cols c2"><div><h3 class="lab">Hold at any price</h3><ul class="land">${landList("S")}</ul></div><div><h3 class="lab">Worth the trip</h3><ul class="land">${landList("A")}</ul><h3 class="lab" style="margin-top:20px">Traps, do not settle</h3><ul class="land">${landList("D")}</ul></div></div><p style="margin-top:18px"><a class="btn go" href="#empire-places">Open the map</a></p>`)
  + `<section class="band dark" id="overview-why"><div class="wrap cols c2"><div><header class="head"><h2>Why these choices</h2></header>${lines(D.why, ARROW)}</div><div><header class="head"><h2>Every battle in five beats</h2><p>Formation, ranges and what to do against each enemy are on the Battle page.</p></header><ol class="lines">${D.beats.map((b, i) => `<li><span class="no">${i + 1}</span><div><h3>${b.h}</h3><p>${b.p}</p></div></li>`).join("")}</ol>
  <h2 class="gap">Every turn</h2>${lines(D.turn, "", "plain")}</div></div></section>`
  + `<section class="band" id="overview-back"><div class="wrap cols c2"><div><header class="head"><h2>Back after a long break</h2><p>Read these eight lines, then set the turn and the rank at the top.</p></header><ol class="lines">${D.refresh.map((r, i) => `<li><span class="no">${i + 1}</span><div><h3>${r.h}</h3><p>${r.p}</p></div></li>`).join("")}</ol></div>
  <div><header class="head"><h2>Pick the army by what you see</h2></header><ul class="lines plain">${D.armies.map(a => `<li><h3><a href="#battle-army" data-army="${a.id}">${a.n}</a></h3><p>${a.foe}. ${a.who}.</p></li>`).join("")}</ul><h2 class="gap">What ${D.meta.setting.split(" (")[0]} changes</h2><div class="facts">${D.hard.map(h => `<div><b>${h.n}</b>${h.p}</div>`).join("")}</div></div></div></section>`
  + `<section class="band dark foot"><div class="wrap"><p class="soft sm">Turn, rank and badges are saved in this browser only.<span class="warn" data-savewarn hidden> This browser blocks saving, so they are lost when you close the page.</span><br>Patch ${D.meta.patch}. ${D.meta.setting}.</p><div class="seg"><a class="btn" href="./index.html">All playbooks</a><button data-act="backup">Copy my progress</button><button data-act="restore">Load progress</button><button data-act="reset">Clear all progress</button></div></div></section>`;
}

/* ---------- page 2: battle ---------- */
const KINDS = { lord: "Lord", hero: "Hero", line: "Front line", shot: "Missile infantry", gun: "Artillery", air: "Flying" };
const brief = n => Object.entries(D.w.slots).reduce((t, [a, b]) => t.replace(a, b), n);
let sel = 0, zoom = false;
const A = () => D.armies.find(a => a.id === army);
function battle() {
  $("#p-battle").innerHTML = title("battle", "Battle", "Five armies, where every unit stands, how far it shoots, and what to do when the fight changes.", [["battle-army", "Armies"], ["battle-map", "Formation"], ["battle-reach", "Ranges"], ["battle-drills", "What to do when"], ["battle-start", "Starting army"]])
  + `<section class="band" id="battle-army"><div class="wrap"><header class="head"><h2>Choose the army</h2></header><div class="seg armies" id="armies"></div><p class="intro" id="armytext"></p><div class="slots" id="slots"></div><div class="field" id="battle-map"><div><div class="mapbox"><svg id="map" viewBox="-134 -56 268 176" role="img" aria-label="Formation from above"></svg></div><div class="maptools"><div class="legend">${Object.entries(KINDS).map(([k, n]) => `<span style="--c:var(--k-${k})">${n}</span>`).join("")}</div><button class="btn" data-act="zoom" id="zoom" aria-pressed="false">Show the whole range</button></div><p class="soft sm" id="mapnote" style="margin-top:10px"></p></div><aside class="insp" id="insp" aria-live="polite"></aside></div></div></section>`
  + band("battle-line", "The formation, unit by unit", "It holds for every army with a front line. Distances are in metres.", `<div class="cols c2">${half(D.formation).map(h => `<ul class="lines plain">${h.map(f => `<li><h3>${f.u}</h3><p>${cap(f.at)}. ${f.job}.</p>${more(f.why, "Why there")}</li>`).join("")}</ul>`).join("")}</div>`, 1)
  + band("battle-reach", "Who outranges whom", "Longest shot in metres. The striped part needs a skill, a trait or technologies.", `<div class="legend" style="margin-bottom:12px"><span style="--c:var(--own)">Ours</span><span style="--c:#c0605b">Enemy</span></div><div class="reach">${D.reach.map(r => { const m = 500, long = Math.max(r.m, r.x); return `<div class="r ${r.f ? "foe" : ""}"><span>${r.n}</span><div class="tr" style="--v:${long / m}">${r.x ? `<i class="ext"></i>` : ""}<i style="--v:${r.m / m}"></i><em>${r.m}${r.x ? `, ${r.x} with ${r.xw.replace(/ (\+|x).*/, "")}` : ""}</em></div></div>`; }).join("")}</div>`)
  + band("battle-drills", "What to do when", "The decisions inside a battle, with the reason.", D.drills.map(d => `<details class="fold" id="drill-${slug(d.h)}"><summary><h3>${d.h}</h3></summary><div class="in"><dl class="dw"><div><dt>Do</dt><dd>${d.p}</dd></div><div class="y"><dt>Why</dt><dd>${d.why}</dd></div></dl></div></details>`).join(""), 1)
  + band("battle-start", "The army of turn 1", "Read from your own save, since the game files do not hold it.", `<div class="chips">${D.start.map(([n, c]) => `<span class="chip">${c > 1 ? c + " x " : ""}${n}</span>`).join("")}</div>`);
  drawArmy();
}
const cap = t => t[0].toUpperCase() + t.slice(1);
const half = a => [a.slice(0, Math.ceil(a.length / 2)), a.slice(Math.ceil(a.length / 2))];
function drawArmy() {
  const a = A(); if (sel >= a.u.length) sel = 0;
  $("#armies").innerHTML = D.armies.map(x => `<button data-army="${x.id}" aria-pressed="${x.id === army}">${x.n}<small>${x.who}</small></button>`).join("");
  $("#armytext").innerHTML = a.p;
  $("#slots").innerHTML = a.u.flatMap((u, i) => Array.from({ length: u.c }, () => `<button class="slot" style="--c:var(--k-${u.k})" data-u20="${i}" aria-pressed="${i === sel}" title="${u.n}">${ic("k-" + u.k)}<span>${brief(u.n)}</span></button>`)).join("");
  $("#mapnote").innerHTML = (a.u.some(u => brief(u.n).endsWith("*")) ? D.w.special + " " : "") + (a.note || "A sketch of the table below, the enemy is at the top. Distances and ranges are to scale, the size of the blocks is not.");
  const u = a.u[sel], top = zoom && u.r ? Math.min(-56, Math.min(...u.at.map(p => p[1])) - u.r - 12) : -56, H = 120 - top, W = H * 268 / 176, f = W / 268;
  $("#map").setAttribute("viewBox", `${-W / 2} ${top} ${W} ${H}`);
  const zb = $("#zoom"); zb.hidden = !u.r; zb.setAttribute("aria-pressed", zoom); zb.textContent = zoom ? "Show the formation" : `Show the whole range, ${u.r} m`;
  const label = (x, y, t, c, size = 6) => `<text x="${x}" y="${y}" text-anchor="middle" font-size="${size * f * (innerWidth < 620 ? 1.7 : 1)}" font-weight="600" fill="${c}" stroke="var(--deep)" stroke-width="${1.6 * f}" paint-order="stroke" font-family="var(--cond)">${t}</text>`;
  let g = `<defs><pattern id="gr" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M10 0H0V10" fill="none" stroke="var(--grid)" stroke-width=".4"/></pattern></defs><rect x="${-W / 2}" y="${top}" width="${W}" height="${H}" fill="url(#gr)"/>` + label(0, top + 9 * f, "Enemy side", "var(--bad)");
  if (army === "sky") g += `<rect x="-128" y="70" width="64" height="40" rx="8" fill="rgba(99,216,162,.13)" stroke="var(--ok)" stroke-dasharray="2 2" stroke-width=".6"/><text x="-96" y="116" text-anchor="middle" font-size="4.500" fill="var(--ok)" font-family="var(--cond)">Forest</text>`;
  if (u.r) { u.at.forEach(([x, y]) => g += `<circle cx="${x}" cy="${y}" r="${u.r}" fill="none" stroke="var(--hot)" stroke-width="${.7 * f}" stroke-dasharray="${3 * f} ${2 * f}"/>`); const [x, y] = u.at[0]; if (y - u.r > top) g += label(x, y - u.r + 19 * f, u.r + " m", "var(--hot)"); }
  a.u.forEach((u, i) => u.at.forEach(([x, y, r]) => { const w = u.k === "lord" || u.k === "hero" ? 8 : u.k === "gun" ? 12 : u.k === "air" ? 14 : 26, h = u.k === "lord" || u.k === "hero" ? 8 : u.k === "gun" ? 8 : u.k === "air" ? 9 : 7, on = i === sel;
    g += `<g data-u20="${i}" transform="translate(${x} ${y}) rotate(${r || 0})" style="cursor:pointer"><title>${u.n}</title><rect x="${-w / 2 - 2}" y="${-h / 2 - 2}" width="${w + 4}" height="${h + 4}" fill="transparent"/><rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="${w === 8 ? 4 : 1.4}" fill="var(--k-${u.k})" stroke="${on ? "var(--hot)" : "var(--deep)"}" stroke-width="${on ? 1.6 : .7}"/></g>`; }));
  a.u.forEach((u, i) => u.at.slice(0, 1).forEach(([x, y]) => { if (i === sel) g += label(x, y - 8 * f, brief(u.n).replace("*", ""), "var(--ink)"); }));
  $("#map").innerHTML = g;
  $("#insp").innerHTML = `<h3>${u.n}</h3><p class="soft">${u.c > 1 ? u.c + " units. " : ""}${KINDS[u.k]}</p><p class="job">${u.job}</p><p>${u.why}</p><dl class="kv"><dt>Health</dt><dd>${u.hp}</dd><dt>Armour</dt><dd>${u.ar}</dd><dt>Speed</dt><dd>${u.sp}</dd>${u.shots.length ? `<dt>Range</dt><dd>${u.shots.map(s => `${s[1]} m${s[0] ? ", " + s[0] : ""}`).join("<br>")}</dd>` : ""}<dt>Resistance</dt><dd>${u.res}</dd></dl>`;
}

/* ---------- page 3: the lord ---------- */
const LC = l => ({ Blue: "var(--Blue)", Red: "var(--Red)", Yellow: "var(--Yellow)" })[l] || "var(--soft)";
function lord() {
  $("#p-lord").innerHTML = title("lord", D.meta.lord, "Skills, heroes, gear and the traits worth hunting.", [["lord-skills", "Skills"], ["lord-heroes", "Heroes"], ["lord-gear", "Gear"], ["lord-traits", "Traits"]])
  + `<section class="band" id="lord-skills"><div class="wrap"><header class="head"><h2>49 skill points, in order</h2><p>Rank 1 gives no point, so rank 2 is point 1. Tick a rank and everything before it is ticked too.</p></header><h3 style="margin-bottom:10px">The last points, from rank 44</h3><div class="seg" id="variants"></div><p class="soft sm" id="varwhy" style="margin:10px 0 20px"></p><div class="ribbon" id="ribbon"></div><div class="legend" style="margin:10px 0 18px"><span style="--c:var(--Blue)">Blue line</span><span style="--c:var(--Red)">Red line</span><span style="--c:var(--Yellow)">Yellow line</span></div><div id="skills"></div>
  <div class="cols c2" style="margin-top:28px"><div><h3>Skills that come by themselves</h3><p class="soft sm" style="margin-top:6px">${D.skillnote}</p></div><div><h3>Skills to leave alone</h3><ul class="lines plain" style="margin-top:8px">${D.skip.map(s => `<li><p>${s}</p></li>`).join("")}</ul></div></div></div></section>`
  + band("lord-heroes", "Heroes and second lords", "Each skill with its line and the points to put in.", D.heroes.map(h => fold("hero-" + slug(h.n), h.n, h.job, `<div class="chips">${h.s.map(s => `<span class="chip" style="--c:${LC(s[2])}">${s[0]}<em>${s[1]}${s[2] ? ", " + s[2] : ""}</em></span>`).join("")}</div>${h.alt ? `<p class="soft sm">${h.alt[0].toUpperCase() + h.alt.slice(1)}.</p>` : ""}<p>${h.why}</p>`)).join(""), 1)
  + band("lord-gear", "Gear and Runes", "The cost is what you pay at the forge.", D.gear.map(g => `<h3 class="gap">${g.n}</h3><div class="slotsg">${g.s.map(s => `<div class="item"><span class="lab">${s.slot}</span><h4>${s.i}</h4><p>${s.w}</p><span class="cost">${s.c}</span></div>`).join("")}</div>`).join(""))
  + band("lord-traits", "Lords worth beating for their trait", `The trait goes to the lord who wins the battle. Tick it when you have it.`, `<div>${D.traits.map(t => `<label class="trait ${has("traitsDone", t.id) ? "dn" : ""}">${tick("traitsDone", t.id, t.n)}<div><h3>${t.n}: ${t.t}</h3><p>${t.e}</p><p class="soft sm">${t.w} ${t.where && t.where !== "-" ? "Turn 1: " + t.where + "." : ""}</p></div></label>`).join("")}</div>`, 1);
  drawSkills();
}
function drawSkills() {
  const p = path(), nx = p.find(s => !has("checked", s.r));
  $("#variants").innerHTML = D.variants.map(v => `<button data-var="${v.id}" aria-pressed="${v.id === S.flexMode}">${v.n}<small>${v.id === "main" ? "Recommended" : "Variant " + v.id}</small></button>`).join("");
  $("#varwhy").innerHTML = D.variants.find(v => v.id === S.flexMode).w;
  $("#ribbon").innerHTML = p.map(s => `<button style="--c:${LC(s.l)}" class="${has("checked", s.r) ? "dn" : ""} ${s === nx ? "nx" : ""}" data-jump="sk-${s.r}" title="Rank ${s.r}: ${s.n}" aria-label="Rank ${s.r}: ${s.n}"></button>`).join("");
  const row = s => `<label class="sk ${has("checked", s.r) ? "dn" : ""} ${s === nx ? "nx" : ""}" id="sk-${s.r}"><span class="rk">${s.r}</span>${`<input type="checkbox" class="check" data-sk="${s.r}" aria-label="Rank ${s.r}, ${s.n}" ${has("checked", s.r) ? "checked" : ""}>`}<div><h4>${s.n}<span class="br" style="--c:${LC(s.l)}">${s.l} line, point ${s.pt}</span></h4><p>${s.why}</p></div></label>`;
  const parts = [[2, 10], [11, 20], [21, 30], [31, 43], [44, 50]], open = $$("#skills details[open]").map(d => d.dataset.p);
  $("#skills").innerHTML = parts.map(([a, b]) => { const r = p.filter(s => s.r >= a && s.r <= b), n = r.filter(s => has("checked", s.r)).length; const names = r.map(s => s.n).filter((x, i, l) => l.indexOf(x) === i);
    const isOpen = open.length ? open.includes(String(a)) : nx && nx.r >= a && nx.r <= b;
    return `<details class="fold" data-p="${a}" ${isOpen ? "open" : ""}><summary><div><h3>Rank ${a} to ${b}</h3><small>${n} of ${r.length} spent. ${names.slice(0, 4).join(", ")}${names.length > 4 ? " and " + (names.length - 4) + " more" : ""}</small></div></summary><div>${r.map(row).join("")}</div></details>`; }).join("");
}

/* ---------- page 4: goals ---------- */
function goals() {
  $("#p-goals").innerHTML = title("goals", "Goals", "Tick a badge once it has happened in the game. The page then says what you gained and what comes next.", [["goals-badges", "Badges"], ...(D.adv.length ? [["goals-adventures", D.w.advtitle]] : [])])
  + `<section class="band" id="goals-badges"><div class="wrap"><div class="stages" id="stages"></div></div></section>`
  + (D.adv.length ? band("goals-adventures", D.w.advhead, D.w.advtext, `<div id="advs"></div>${`<details class="more"><summary>Rules from the campaign script</summary><ul class="lines plain">${D.advnote.map(a => `<li><p>${a}</p></li>`).join("")}</ul></details>`}`, 1) : "");
  drawGoals();
}
function drawGoals() {
  $("#stages").innerHTML = Object.entries(D.stages).map(([k, name]) => { const bs = D.badges.filter(b => b.st === k), n = bs.filter(b => has("badges", b.id)).length;
    return `<section class="stage ${n === bs.length ? "full" : ""}"><header><h3>${name}</h3><span class="soft">${n} of ${bs.length}</span><div class="meter"><i style="width:${n / bs.length * 100}%"></i></div></header>${bs.map(b => { const g = has("badges", b.id); return `<article class="goal ${g ? "got" : ""}" id="goal-${b.id}"><button class="gl" data-badge="${b.id}" aria-pressed="${g}"><span class="medal ${g ? "got" : ""}">${ic(b.ic)}</span><h4>${b.n}</h4></button><p>${b.goal}</p><p class="w">${b.why}</p><p class="g"><b>${g ? "Gained: " : "You gain: "}</b>${b.gain}</p></article>`; }).join("")}</section>`; }).join("");
  if (!D.adv.length) return;
  const open = $$("#advs details[open]").map(d => d.id), first = D.adv.find(a => !has("advDone", a.id));
  $("#advs").innerHTML = D.adv.map((a, i) => { const w = has("advDone", a.id), n = a.m.filter((_, j) => has("missions", a.id + "-" + j)).length;
    return `<details class="adv ${w ? "won" : ""}" id="${a.id}" ${open.includes(a.id) || (!open.length && a === first && booted === 0) ? "open" : ""}><summary>${ic(a.ic)}<div><h3>${i + 1}. ${a.n}</h3><small>${a.price} for ${a.units}</small></div><span class="tag">${w ? "Finished" : n + " of " + a.m.length + " missions"}</span></summary><div class="body"><ul class="mis">${a.m.map((m, j) => `<li><label>${tick("missions", a.id + "-" + j, m[0])}<span><b><em>${m[0]}:</em> ${m[1]}</b><span>${m[2] === "-" ? "No reward in the script." : "Gives: " + m[2]}</span></span></label></li>`).join("")}</ul></div></details>`; }).join("");
}

/* ---------- page 5: empire ---------- */
const tc = t => D.tiers[t].c;
let view = innerWidth < 760 ? 1 : 0, at = { place: 0 }, only = "";
const ways = r => r[10].split(":")[0] * 1;
const wall = r => r[4] === "yes" ? "Walls possible" : r[4].includes("minor") ? "No walls, minor settlement" : "No walls, " + r[4].slice(4);
const values = p => `<ul class="vals">${p.v.map(([k, t]) => `<li class="v-${k}"><b>${D.kinds[k]}</b>${t}</li>`).join("")}</ul>`;
function facts(p) {
  const rows = p.pins.map(([i]) => D.land[i]);
  if (rows.length === 1) { const r = rows[0]; return `<dl class="kv"><dt>Climate</dt><dd>${r[5]}</dd><dt>Defence</dt><dd>${wall(r)}, ${ways(r)} ways in</dd><dt>Borders</dt><dd>${r[10].split(": ")[1] || "none"}</dd>${r[6] !== "-" ? `<dt>Resource</dt><dd>${r[6]}</dd>` : ""}<dt>From ${D.home}</dt><dd>${r[8] === "start" ? "your capital" : r[8] + " on the map"}</dd><dt>Turn 1</dt><dd>${r[7]}</dd></dl>`; }
  return `<ul class="lines plain">${rows.map(r => `<li><h3>${r[0]}</h3><p>${r[5]}. ${wall(r)}, ${ways(r)} ways in. ${r[8]}. Turn 1: ${r[7]}.</p></li>`).join("")}</ul>`;
}
const placeBody = p => `${values(p)}${p.note ? `<p class="warn sm">${p.note}</p>` : ""}<dl class="dw"><div><dt>What to do</dt><dd>${p.do}</dd></div><div><dt>Build</dt><dd>${p.b}</dd></div><div class="y"><dt>Why</dt><dd>${p.w}</dd></div></dl>${facts(p)}`;
function landMap() {
  const svg = $("#land"); if (!svg) return;
  const [, x0, y0, W, H] = D.views[view], px = svg.clientWidth || 700, k = W / px, out = [], small = px < 520;
  svg.setAttribute("viewBox", `${x0} ${y0} ${W} ${H}`);
  $("#views").innerHTML = D.views.map((v, i) => `<button data-view="${i}" aria-pressed="${i === view}">${v[0]}</button>`).join("");
  $("#tierkey").innerHTML = Object.entries(D.tiers).filter(([t]) => D.places.some(p => p.t === t)).map(([t, v]) => `<button style="--c:${v.c}" data-tier="${t}" aria-pressed="${only === t}"><i>${mark(t)}</i>${v.n}</button>`).join("");
  const inside = r => r[1] > x0 && r[1] < x0 + W && r[2] > y0 && r[2] < y0 + H, text = (x, y, t, size, fill, anchor = "middle", w = 600) => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="${anchor}" font-size="${(size * k).toFixed(2)}" font-weight="${w}" fill="${fill}" stroke="var(--deep)" stroke-width="${(3 * k).toFixed(2)}" paint-order="stroke" font-family="var(--cond)">${t}</text>`;
  out.push(`<rect x="${x0}" y="${y0}" width="${W}" height="${H}" fill="var(--deepsheet)"/><path d="${D.mesh.map(([a, b]) => `M${D.land[a][1]} ${D.land[a][2]}L${D.land[b][1]} ${D.land[b][2]}`).join("")}" stroke="var(--rule)" stroke-width="${k}" fill="none"/>`);
  D.land.forEach((r, i) => { if (inside(r)) out.push(`<circle cx="${r[1]}" cy="${r[2]}" r="${(small ? 2.6 : 3.4) * k}" fill="var(--fit${r[3]})" data-dot="${i}" style="cursor:pointer"><title>${r[0]}</title></circle>`); });
  if (at.dot >= 0) out.push(`<circle cx="${D.land[at.dot][1]}" cy="${D.land[at.dot][2]}" r="${8 * k}" fill="none" stroke="var(--hot)" stroke-width="${2.5 * k}"/>`);
  D.route.forEach(([a, b]) => { const [p, q] = [D.land[a], D.land[b]], dx = q[1] - p[1], dy = q[2] - p[2], l = Math.hypot(dx, dy), g = 15 * k, ux = dx / l, uy = dy / l; if (l < 2.6 * g) return;
    const x2 = q[1] - ux * g, y2 = q[2] - uy * g, s = 9 * k; out.push(`<path d="M${p[1] + ux * g} ${p[2] + uy * g}L${x2} ${y2}M${x2 - ux * s - uy * s * .6} ${y2 - uy * s + ux * s * .6}L${x2} ${y2}L${x2 - ux * s + uy * s * .6} ${y2 - uy * s - ux * s * .6}" stroke="var(--hot)" stroke-width="${3 * k}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`); });
  /* pins, then labels where they do not cover a pin or another label */
  const R = (small ? 10 : 12.5) * k, boxes = [], hit = b => boxes.some(c => b[0] < c[2] && b[2] > c[0] && b[1] < c[3] && b[3] > c[1]), order = Object.keys(D.tiers), labels = [];
  D.places.map((p, i) => [p, i]).sort((a, b) => order.indexOf(b[0].t) - order.indexOf(a[0].t)).forEach(([p, i]) => p.pins.forEach(([li, t]) => { const r = D.land[li]; if (!inside(r)) return; const dim = only && only !== t, on = at.place === i;
    boxes.push([r[1] - R, r[2] - R, r[1] + R, r[2] + R]);
    out.push(`<g data-pin="${i}" tabindex="0" role="button" aria-label="${r[0]}, ${D.tiers[t].n}" style="cursor:pointer" opacity="${dim ? .2 : 1}"><title>${r[0]}</title><circle cx="${r[1]}" cy="${r[2]}" r="${R * 1.35}" fill="transparent"/><circle cx="${r[1]}" cy="${r[2]}" r="${R}" fill="${tc(t)}" stroke="${on ? "var(--hot)" : "var(--deep)"}" stroke-width="${(on ? 4 : 2) * k}"/><text x="${r[1]}" y="${r[2] + 5 * k}" text-anchor="middle" font-size="${15 * k}" font-weight="600" fill="var(--deep)" font-family="var(--cond)" pointer-events="none">${mark(t)}</text></g>`); }));
  D.places.map((p, i) => [p, i]).sort((a, b) => (at.place === b[1]) - (at.place === a[1]) || order.indexOf(a[0].t) - order.indexOf(b[0].t)).forEach(([p, i]) => p.pins.forEach(([li, t], n) => { const r = D.land[li]; if (!inside(r) || (only && only !== t) || (n && at.place !== i && W > 600)) return;
    const size = small ? 13 : 15, w = r[0].length * size * .5 * k, h = size * 1.1 * k, g = R + 4 * k;
    for (const s of [p.side, "r", "l", "t", "b", "tl", "tr", "bl", "br"]) { const cx = s[1] === "l" ? r[1] - w : s[1] === "r" ? r[1] : s === "r" ? r[1] + g : s === "l" ? r[1] - g - w : r[1] - w / 2, cy = s[0] === "t" ? r[2] - g - h : s[0] === "b" ? r[2] + g : r[2] - h / 2, b = [cx, cy, cx + w, cy + h];
      if (hit(b) || b[0] < x0 || b[2] > x0 + W) continue; boxes.push(b); labels.push(text(cx + w / 2, cy + h * .82, r[0], size, "var(--ink)")); break; } }));
  D.areas.forEach(([n, x, y]) => { const size = small ? 14 : 18, w = n.length * size * .5 * k, h = size * 1.1 * k;
    for (const d of [0, -1.3, 1.3, -2.6, 2.6]) { const b = [x - w / 2, y + d * h - h * .8, x + w / 2, y + d * h + h * .3]; if (hit(b) || b[0] < x0 || b[2] > x0 + W || b[1] < y0 || b[3] > y0 + H) continue; boxes.push(b); labels.push(text(x, y + d * h, n, size, "var(--mute)")); break; } });
  svg.innerHTML = out.join("") + labels.join("");
  const p = D.places[at.place], r = D.land[at.dot];
  $("#landcard").innerHTML = p ? `<div class="tierhead" style="--c:${tc(p.t)}"><span class="no">${mark(p.t)}</span><div><h3>${p.n.replace(/ \(.*/, "")}</h3><b>${D.tiers[p.t].n}</b></div></div>${placeBody(p)}` : `<h3>${r[0]}</h3><p class="soft">Not in the plan of this playbook. These are the facts from the game.</p>${facts({ pins: [[at.dot]] })}<dl class="kv"><dt>Province</dt><dd>${r[9]}</dd></dl>`;
}
function empire() {
  $("#p-empire").innerHTML = title("empire", "Empire", "What to take, what to sell, what to build, and why.", [["empire-places", "Map of the land"], ["empire-airship", D.w.shiptab], ["empire-buildings", "Buildings"], ["empire-tech", "Technologies"], ["empire-mechanics", "Mechanics"], ["empire-defence", "Risks"]])
  + `<section class="band" id="empire-places"><div class="wrap"><header class="head"><h2>Which land to hold, and which to leave</h2><p>Real positions from the campaign map. Every dot is a settlement, a line means the two regions touch. Few lines means few ways in. The orange line is the way through the three acts.</p></header>
  <div class="seg views" id="views"></div><div class="field" id="empire-map"><div><div class="mapbox"><svg id="land" role="group" aria-label="Map of the settlements"></svg></div><div class="legend" id="tierkey"></div><div class="legend dots"><span style="--c:var(--fit0)">Good climate for you</span><span style="--c:var(--fit1)">Unsuitable</span><span style="--c:var(--fit2)">Uninhabitable</span></div><p class="soft sm" style="margin-top:12px">Climate, owners and walls: game files, patch ${D.meta.patch}. Positions, borders and resources: <a class="link" href="https://twdatabase.com/map" target="_blank" rel="noopener">TW Database</a>, patch 9.0.4. The tiers are a judgement, not a measurement.</p></div><aside class="insp" id="landcard" aria-live="polite"></aside></div>
  <h3 class="gap">All of them, by value</h3><div id="places"></div></div></section>`
  + band("empire-airship", D.w.ship, D.w.shiptext, `<div class="ladder">${D.ship.map(b => `<div class="rung"><div><h3>${b.n}</h3><small>${b.when}</small></div><p>${b.w}</p></div>`).join("")}</div>`, 1)
  + band("empire-buildings", "Buildings on the ground", "", `<div class="ladder">${D.build.map(b => `<div class="rung"><div><h3>${b.n}</h3><small>${b.where}. ${b.when}</small></div><p>${b.w}</p></div>`).join("")}</div>`)
  + band("empire-tech", "Technologies, in order", `${D.tech.length} technologies. After that, take what your enemies ask for.`, `<div class="cols c2 tech">${half(D.tech).map((h, k) => `<ol>${h.map((t, i) => `<li><b>${i + 1 + k * Math.ceil(D.tech.length / 2)}</b><div><h4>${t.n}</h4><p>${t.w}</p></div></li>`).join("")}</ol>`).join("")}</div>`, 1)
  + band("empire-mechanics", "How the mechanics work", "", D.mech.map(m => fold("mech-" + slug(m.h), m.h, "", `<p>${m.p}</p>`)).join(""))
  + band("empire-defence", "Risks and how to answer them", "", D.risks.map(r => fold("risk-" + slug(r.h), r.h, r.sign, `<dl class="dw"><div><dt>Do</dt><dd>${r.p}</dd></div><div class="y"><dt>Why</dt><dd>${r.why}</dd></div></dl>`)).join("") + `<h3 class="gap">Who guards home</h3><p class="soft">${D.garrison}</p>`, 1);
  const row = p => { const i = D.places.indexOf(p); return `<details class="fold hold" id="place-${i}" style="--c:${tc(p.t)}"><summary><span class="no">${mark(p.t)}</span><div><h3>${p.n}</h3><small>${p.v[0][1]}</small></div></summary><div class="in">${placeBody(p)}<button class="btn" data-pin="${i}">Show on the map</button></div></details>`; };
  $("#places").innerHTML = Object.entries(D.tiers).map(([k, t]) => { const ps = D.places.filter(p => p.t === k); return ps.length ? `<section class="tier" style="--c:${tc(k)}"><h4>${k === "-" ? "" : k + ": "}${t.n}</h4><div class="cols c2 tight">${half(ps).map(h => `<div>${h.map(row).join("")}</div>`).join("")}</div></section>` : ""; }).join("");
}

/* ---------- page 6: lore ---------- */
function lore() {
  const tickList = (f, rows) => `<div class="cols c3 tight">${rows.map(r => `<label class="trait ${has(f, r.id) ? "dn" : ""}">${tick(f, r.id, strip(r.h))}<div><h3>${r.h}</h3><p class="soft">${r.p}</p></div></label>`).join("")}</div>`;
  $("#p-lore").innerHTML = title("lore", "Lore", "The story around the campaign, rules of your own, and how sure this guide is.", [["lore-story", "Story"], ["lore-oaths", "Oaths"], ["lore-heroes", "Legendary heroes"], ["lore-sure", "How sure is this"]])
  + band("lore-story", D.w.story, D.theme, tickList("rpActsDone", D.acts))
  + band("lore-oaths", "Oaths you can swear", "Optional rules that make the campaign harder or closer to the story.", tickList("rpOathsActive", D.oaths), 1)
  + band("lore-heroes", "Legendary heroes", "How each one joins you.", tickList("unlockedLHs", D.legends))
  + band("lore-sure", "How sure is this", "Names, numbers, ranks and conditions come from the game files of patch " + D.meta.patch + ". Unit numbers and skills were compared with a second site that reads the same files. The strategy is a judgement, not a measurement. These points are only visible in the game:", `<ul class="lines plain">${D.checks.map(c => `<li><p>${c}</p></li>`).join("")}</ul>`, 1);
}

/* ---------- search ---------- */
const INDEX = [
  ...D.armies.flatMap(a => a.u.map(u => [u.n, `${a.n}: ${u.job}`, "battle-army", a.id])), ...D.skills.concat(...D.variants.map(v => v.rows.map(r => ({ ...r, v: v.id })))).map(s => [s.n, `Skill, ${s.l} line, rank ${s.r}${s.v ? ", variant " + s.v : ""}. ${s.why}`, "sk-" + s.r, , s.v]),
  ...D.heroes.flatMap(h => [[h.n, h.job, "hero-" + slug(h.n)], ...h.s.map(s => [s[0], `Skill of ${h.n}, ${s[1]}`, "hero-" + slug(h.n)])]), ...D.gear.flatMap(g => g.s.map(s => [s.i, `${g.n}, ${s.slot}. ${s.w}`, "lord-gear"])),
  ...D.traits.map(t => [t.t, `Trait for beating ${t.n}. ${t.e}`, "lord-traits"]), ...D.badges.map(b => [b.n, `Badge. ${b.goal}`, "goal-" + b.id]), ...D.adv.flatMap(a => [[a.n, `Adventure, ${a.price} for ${a.units}`, a.id], ...a.m.map(m => [m[1], `${a.n}. Gives: ${m[2]}`, a.id])]),
  ...D.places.map((p, i) => [p.n, `${D.tiers[p.t].n}. ${p.do}. ${p.w}`, "place-" + i]), ...D.ship.map(b => [b.n, `${D.w.shiptab}. ${b.w}`, "empire-airship"]), ...D.build.map(b => [b.n, `Building, ${b.where}. ${b.w}`, "empire-buildings"]), ...D.tech.map(t => [t.n, `Technology. ${t.w}`, "empire-tech"]),
  ...D.mech.map(m => [m.h, m.p, "mech-" + slug(m.h)]), ...D.risks.map(r => [r.h, r.p, "risk-" + slug(r.h)]), ...D.drills.map(d => [d.h, d.p, "drill-" + slug(d.h)]), ...D.never.map(n => [n.h, n.p, "overview-never"]), ...D.bars.map(b => [b.s, b.p, "overview-plan"])
].map(r => ({ n: strip(r[0]), t: strip(r[1]), go: r[2], a: r[3], v: r[4] }));
function search() {
  const words = $("#q").value.toLowerCase().split(/\s+/).filter(Boolean);
  const hits = words.length ? INDEX.map(x => { const n = x.n.toLowerCase(), all = n + " " + x.t.toLowerCase(); return words.every(w => all.includes(w)) ? [words.every(w => n.includes(w)) ? (n.startsWith(words[0]) ? 0 : 1) : 2, x] : 0; }).filter(Boolean).sort((a, b) => a[0] - b[0]).slice(0, 40) : [];
  $("#res").innerHTML = hits.length ? hits.map(([, x]) => `<button data-go="${x.go}" ${x.a ? `data-army="${x.a}"` : ""} ${x.v ? `data-build="${x.v}"` : ""}><b>${x.n}</b><small>${x.t.slice(0, 130)}${x.t.length > 130 ? "..." : ""}</small></button>`).join("") : `<p class="soft" style="padding:14px">${words.length ? "Nothing found. Try one word of the in-game name." : "Type a name from the game."}</p>`;
}

/* ---------- moving around ---------- */
const PAGES = ["overview", "battle", "lord", "goals", "empire", "lore"];
const OWN = [["sk-", "lord"], ["hero-", "lord"], ["goal-", "goals"], ["adv", "goals"], ["place-", "empire"], ["mech-", "empire"], ["risk-", "empire"], ["drill-", "battle"]];
let booted = 0, cur = "";
function go(id, push = true) {
  id = id || "overview";
  const page = PAGES.find(p => id === p || id.startsWith(p + "-")) || (OWN.find(o => id.startsWith(o[0])) || [])[1] || "overview";
  const fresh = page !== cur; cur = page;
  $$(".page").forEach(p => p.classList.toggle("on", p.id === "p-" + page));
  $$(".nav a").forEach(a => a.hash === "#" + page ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current"));
  document.title = `${$("#h-" + page).textContent}: ${D.meta.lord} playbook`;
  try { if (push && location.hash !== "#" + id) history.pushState(null, "", "#" + id); } catch (e) { /* a preview inside another page has no address of its own */ }
  const el = id === page ? null : document.getElementById(id);
  if (page === "empire" && fresh) landMap();
  if (!el) { if (fresh) scrollTo(0, 0); return spy(); }
  for (let d = el; d; d = d.parentElement) if (d.tagName === "DETAILS") d.open = true;
  const y = el.getBoundingClientRect().top + scrollY - 118;
  scrollTo({ top: Math.max(0, y), behavior: fresh || calm.matches ? "auto" : "smooth" });
  if (page === "empire") landMap();
  if (/^(sk|hero|goal|adv\d|place|mech|risk|drill)/.test(id)) { el.classList.remove("flash"); void el.offsetWidth; el.classList.add("flash"); }
  spy();
}
function spy() { const links = $$(".page.on .sub a"); let on = links[0]; links.forEach(a => { const e = document.getElementById(a.hash.slice(1)); if (e && e.getBoundingClientRect().top < 170) on = a; }); links.forEach(a => a === on ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current")); }

/* ---------- messages ---------- */
let tt;
function toast(html) { const t = $("#toast"); t.innerHTML = html + `<button data-act="hidetoast">OK</button>`; t.hidden = true; void t.offsetWidth; t.hidden = false; clearTimeout(tt); tt = setTimeout(() => t.hidden = true, 9000); }
function setBadge(id, on) {
  flip("badges", id, on); save();
  const b = D.badges.find(b => b.id === id), n = nextBadge(), before = D.standing.find(s => s[0] === S.badges.length);
  if (on) { toast(`<span class="medal got">${ic(b.ic)}</span><div><b>${strip(b.n)}${before ? ". You are now: " + before[1] : ""}</b><p>${strip(b.gain)}</p><p>${n ? "Next goal: " + strip(n.n) : "That was the last badge."}</p></div>`); }
  shelf(); plan(); drawGoals(); status();
  if (on && !calm.matches) { const s = $(".ship"); s.classList.add("cheer"); setTimeout(() => s.classList.remove("cheer"), 900); }
}
function ask(html) { $("#askin").innerHTML = html; $("#ask").showModal(); }
function centre() { const b = $("#planbox"), s = $(".ship"); if (b && s && b.scrollWidth > b.clientWidth) b.scrollLeft = s.offsetLeft + 118 - b.clientWidth / 2; }
function redraw() { status(); plan(); shelf(); drawArmy(); lord(); drawGoals(); lore(); }

document.addEventListener("click", e => {
  const t = e.target, q = s => t.closest(s), tip = $("#tip");
  const u = q("[data-u]");
  if (u) { e.preventDefault(); e.stopPropagation(); const r = u.getBoundingClientRect(), open = !tip.hidden && tip.dataset.for === u.dataset.u + r.top; tip.hidden = open; if (!open) { tip.dataset.for = u.dataset.u + r.top; tip.textContent = D.groups[u.dataset.u]; tip.style.top = r.bottom + scrollY + 6 + "px"; tip.style.left = Math.max(8, Math.min(r.left, innerWidth - 330)) + "px"; } return; }
  tip.hidden = true;
  const st = q("[data-step]");
  if (st) { const up = !st.dataset.step.endsWith("-1"); if (st.dataset.step.startsWith("turn")) S.turn = Math.max(1, S.turn + (up ? 1 : -1)); else { setRank(rank() + (up ? 1 : -1)); drawSkills(); } picked = -1; save(); status(); plan(); shelf(); centre(); return; }
  const bar = q("[data-bar]"); if (bar) { picked = picked === +bar.dataset.bar ? -1 : +bar.dataset.bar; plan(); return; }
  const sky = q("#sky"); if (sky) { const r = sky.getBoundingClientRect(); S.turn = Math.max(1, Math.min(D.meta.maxTurn, Math.round((e.clientX - r.left) / r.width * (D.meta.maxTurn - 1)) + 1)); picked = -1; save(); status(); plan(); shelf(); return; }
  const g = q("[data-goal]"); if (g) return go("goal-" + g.dataset.goal);
  const b = q("[data-badge]"); if (b) return setBadge(b.dataset.badge, !has("badges", b.dataset.badge));
  const go1 = q("[data-go]"); if (go1) { if (go1.dataset.army) { army = go1.dataset.army; sel = 0; save(); drawArmy(); } if (go1.dataset.build) { S.flexMode = go1.dataset.build; save(); drawSkills(); shelf(); } $("#find").close(); return go(go1.dataset.go); }
  const ar = q("[data-army]"); if (ar) { army = ar.dataset.army; sel = 0; save(); drawArmy(); if (ar.hash) { e.preventDefault(); go(ar.hash.slice(1)); } return; }
  const un = q("[data-u20]"); if (un) { sel = +un.dataset.u20; drawArmy(); return; }
  const v = q("[data-var]"); if (v) { S.flexMode = v.dataset.var; save(); drawSkills(); shelf(); return; }
  const j = q("[data-jump]"); if (j) return go(j.dataset.jump);
  const pin = q("[data-pin]"); if (pin) { at = { place: +pin.dataset.pin }; if (pin.tagName === "BUTTON") { const [li] = D.places[at.place].pins[0], r = D.land[li], v = D.views[view]; if (r[1] < v[1] || r[1] > v[1] + v[3] || r[2] < v[2] || r[2] > v[2] + v[4]) view = 0; } landMap(); if (pin.tagName !== "g") go("empire-map"); return; }
  const dot = q("[data-dot]"); if (dot) { at = { dot: +dot.dataset.dot }; landMap(); return; }
  const vw = q("[data-view]"); if (vw) { view = +vw.dataset.view; landMap(); return; }
  const tr = q("[data-tier]"); if (tr) { only = only === tr.dataset.tier ? "" : tr.dataset.tier; landMap(); return; }
  const act = q("[data-act]");
  if (act) { const a = act.dataset.act;
    if (a === "zoom") { zoom = !zoom; drawArmy(); }
    if (a === "hidetoast") $("#toast").hidden = true;
    if (a === "backup") { const text = JSON.stringify(S); ask(`<h2>Your progress</h2><p class="soft">Keep this text. On another device choose "Load progress" and paste it.</p><textarea readonly rows="5" style="width:100%;background:var(--deepsheet);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:10px">${text.replace(/</g, "&lt;")}</textarea><div class="seg"><button data-act="copy">Copy</button><button data-close>Close</button></div>`); }
    if (a === "copy") { const x = $("#askin textarea"); x.select(); (navigator.clipboard ? navigator.clipboard.writeText(x.value) : Promise.reject()).catch(() => document.execCommand("copy")).finally(() => act.textContent = "Copied"); }
    if (a === "restore") ask(`<h2>Load progress</h2><p class="soft">Paste the text you copied. It replaces the progress in this browser.</p><textarea rows="5" id="paste" style="width:100%;background:var(--deepsheet);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:10px"></textarea><p class="warn" id="pastebad" hidden>This is not a progress text from this page.</p><div class="seg"><button data-act="load">Load</button><button data-close>Close</button></div>`);
    if (a === "load") { try { const x = JSON.parse($("#paste").value); if (!x || !Array.isArray(x.checked)) throw 0; S = { ...FRESH, ...x }; for (const k in FRESH) if (Array.isArray(FRESH[k]) && !Array.isArray(S[k])) S[k] = []; save(); $("#ask").close(); redraw(); } catch (x) { $("#pastebad").hidden = false; } }
    if (a === "reset") ask(`<h2>Clear all progress?</h2><p>Turn, rank, badges, missions and traits go back to the start. This cannot be undone.</p><div class="seg"><button data-act="reallyreset">Clear everything</button><button data-close>Keep it</button></div>`);
    if (a === "reallyreset") { S = JSON.parse(JSON.stringify(FRESH)); army = "early"; save(); $("#ask").close(); redraw(); centre(); }
    return; }
  if (q("#opensearch")) { $("#find").showModal(); $("#q").focus(); search(); return; }
  if (q("[data-close]")) return q("dialog").close();
  if (t.tagName === "DIALOG") return t.close();
  const a = q('a[href^="#"]'); if (a) { e.preventDefault(); go(a.hash.slice(1)); }
});
document.addEventListener("change", e => {
  const c = e.target; if (!c.matches(".check")) return;
  if (c.dataset.sk) { const r = +c.dataset.sk; setRank(c.checked ? Math.max(rank(), r) : r - 1); save(); drawSkills(); status(); shelf(); return; }
  if (c.dataset.f === "badges") return setBadge(c.dataset.id, c.checked);
  flip(c.dataset.f, c.dataset.id, c.checked);
  if (c.dataset.f === "missions") { const a = D.adv.find(a => c.dataset.id.startsWith(a.id + "-")); flip("advDone", a.id, a.m.every((_, j) => has("missions", a.id + "-" + j))); save(); drawGoals(); const again = $(`[data-id="${c.dataset.id}"]`); if (again) again.focus({ preventScroll: true }); return; }
  save(); const l = c.closest(".trait"); if (l) l.classList.toggle("dn", c.checked);
});
$("#q").addEventListener("input", search);
document.addEventListener("keydown", e => { if (e.key === "/" && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); $("#opensearch").click(); } if (e.key === "Escape") $("#tip").hidden = true; });
addEventListener("resize", () => { if (cur === "empire") landMap(); });
document.addEventListener("keydown", e => { if ((e.key === "Enter" || e.key === " ") && e.target.matches && e.target.matches("g[data-pin]")) { e.preventDefault(); const i = e.target.dataset.pin; at = { place: +i }; landMap(); const n = $(`g[data-pin="${i}"]`); if (n) n.focus(); } });
addEventListener("popstate", () => go(location.hash.slice(1), false));
addEventListener("scroll", () => requestAnimationFrame(spy), { passive: true });

/* an older save knows finished adventures but no single missions */
D.adv.forEach(a => { if (has("advDone", a.id)) a.m.forEach((_, j) => flip("missions", a.id + "-" + j, true)); });
overview(); battle(); lord(); goals(); empire(); lore(); status(); plan(); shelf(); booted = 1;
go(location.hash.slice(1), false); centre();
