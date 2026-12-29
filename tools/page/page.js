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
const FRESH = { checked: [], flexMode: "main", rosterPreset: "early", mapPreset: "early", openerDone: [], traitsDone: [], advDone: [], rpActsDone: [], rpOathsActive: [], unlockedLHs: [], turn: 1, badges: [], missions: [], techDone: [], firstDone: [], ranks: {}, wish: "", wishAt: "", foe: "" };
const okTurn = n => Math.min(999, Math.max(1, Math.round(+n) || 1));
/* a save from this browser or from a pasted text, on top of a fresh copy: what is broken falls back to the start */
function take(raw) {
  const s = { ...JSON.parse(JSON.stringify(FRESH)), ...raw };
  for (const k in FRESH) if (Array.isArray(FRESH[k]) && !Array.isArray(s[k])) s[k] = [];
  s.turn = okTurn(s.turn); if (!s.ranks || typeof s.ranks !== "object" || Array.isArray(s.ranks)) s.ranks = {}; if (typeof s.foe !== "string") s.foe = "";
  return s;
}
let S = take(), canSave = true;
try { const raw = JSON.parse(localStorage.getItem(KEY) || "null"); if (raw && typeof raw === "object") S = take(raw); } catch (e) { canSave = false; }
/* the choice of the Battle page: a build, a stage of the campaign and an enemy. The page of the legendary lords and the page of the generic lords each keep a build of their own */
const STAGE = { early: "Early", mid: "Mid", late: "Late" };
const bld = id => D.builds.find(b => b.id === id), stageOf = (b, id) => Object.keys(b.st).find(k => b.st[k].a === id);
let stage, wish, army, facing = "";
/* the stage that fits the turn. A stage the player picks by hand stays until the turn reaches the next stage */
const fitting = () => Object.keys(STAGE)[Math.max(0, D.byturn.filter(b => S.turn >= b[0]).length - 1)];
/* the enemy he chose, if this army has advice for him: the faction, or else its race. The choice comes back with the next army that knows it */
const foeHere = () => { const l = D.armies.find(a => a.id === army).swaps.map(s => s.r), r = S.foe.replace(/ \(.*/, ""); return l.includes(S.foe) ? S.foe : l.includes(r) ? r : ""; };
function settle() {                                          /* makes the choice of a save fit the builds of this page */
  if (!bld(S.flexMode) || bld(S.flexMode).lord !== D.meta.lord) S.flexMode = bld(D.oldbuilds[S.flexMode]) ? D.oldbuilds[S.flexMode] : "main";
  if (!bld(S.legend) || bld(S.legend).lord === D.meta.lord) S.legend = S.flexMode;
  if (!bld(S.generic) || bld(S.generic).leg) S.generic = (D.builds.find(b => !b.leg) || {}).id;
  if (!bld(S.build)) S.build = (stageOf(bld(S.legend), S.rosterPreset) ? bld(S.legend) : D.builds.find(b => stageOf(b, S.rosterPreset)) || bld(S.legend)).id;
  const x = bld(S.build), have = Object.keys(x.st), kept = stageOf(x, S.rosterPreset);
  wish = STAGE[S.wish] && S.wishAt === fitting() ? S.wish : !S.wishAt && S.turn === 1 && kept ? kept : fitting(); S.wish = wish; S.wishAt = fitting();
  stage = x.st[wish] ? wish : have[have.length - 1]; army = x.st[stage].a; facing = foeHere();
}
settle();
function save() { S.rosterPreset = S.mapPreset = army; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { canSave = false; } }
const has = (f, id) => S[f].includes(id);
function flip(f, id, on) { const i = S[f].indexOf(id); if (on && i < 0) S[f].push(id); if (!on && i >= 0) S[f].splice(i, 1); }

/* ---------- skills ---------- */
const path = () => { const v = D.variants.find(v => v.id === S.flexMode); return D.skills.map(s => v.rows.find(r => r.r === s.r) || s); };
const rank = () => { let r = 1; while (r < 50 && has("checked", r + 1)) r++; return r; };
/* a new turn. When it reaches the next stage, Battle moves on to that stage */
function setTurn(n) { const was = fitting(); S.turn = okTurn(n); picked = -1; if (fitting() !== was) { wish = S.wish = S.wishAt = fitting(); pick(); } save(); status(); plan(); shelf(); }
function setRank(n) { S.checked = Array.from({ length: Math.max(0, Math.min(50, n) - 1) }, (_, i) => i + 2); }

/* ---------- small pieces ---------- */
const more = (t, label = "The full reason") => `<details class="more"><summary>${label}</summary><p class="sm">${t}</p></details>`;
const tick = (f, id, label) => `<input type="checkbox" class="check" data-f="${f}" data-id="${id}" aria-label="${label}" ${has(f, id) ? "checked" : ""}>`;
const lines = (rows, mark, cls = "") => `<ul class="lines ${cls}">${rows.map(r => `<li>${mark}<div><h3>${r.go ? `<a href="#${r.go}">${r.h}</a>` : r.h}</h3><p>${r.p}</p>${r.more ? more(r.more) : ""}</div></li>`).join("")}</ul>`;
const band = (id, title, text, body, dark) => `<section class="band ${dark ? "dark" : ""}" id="${id}"><div class="wrap"><header class="head"><h2>${title}</h2>${text ? `<p>${text}</p>` : ""}</header>${body}</div></section>`;
const title = (id, h, p, subs) => `<div class="pagetitle"><div class="wrap"><h1 id="h-${id}">${h}</h1><p>${p}</p></div></div><nav class="sub" aria-label="On this page"><div class="wrap">${subs.map(([a, t]) => `<a href="#${a}">${t}</a>`).join("")}</div></nav>`;
const fold = (id, h, small, body) => `<details class="fold" id="${id}"><summary><div><h3>${h}</h3>${small ? `<small>${small}</small>` : ""}</div></summary><div class="in">${body}</div></details>`;

/* a table on wide screens, one card per row on a phone. The first cell of a row is its name */
const rowsOf = (head, rows) => `<thead><tr>${head.map(h => `<th>${h}</th>`).join("")}</tr></thead><tbody>${rows.map(r => `<tr>${r.map((c, i) => i ? `<td data-l="${head[i]}"><div>${c}</div></td>` : `<th>${c}</th>`).join("")}</tr>`).join("")}</tbody>`;
const table = (id, head, rows) => `<div class="scroll"><table class="tbl" ${id ? `id="${id}"` : ""}>${rowsOf(head, rows)}</table></div>`;
const upper = t => t.replace(/(^|\. )([a-z])/g, (m, a, b) => a + b.toUpperCase());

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
      l.h += `<button class="bar ${key === "threats" ? "threat" : ""} ${barDone(b) ? "done" : ""} ${now ? "on" : ""}" style="left:${from}%;width:${w}%" data-bar="${b.i}" aria-pressed="${picked === b.i}" aria-label="${b.s}, ${b.w.toLowerCase()}"><i style="width:100%"></i><span ${inside ? "" : 'class="out"'}>${barDone(b) ? "✓ " : ""}${b.s}</span></button>`;
    });
    return `<div class="trk"><b>${name}</b>${lanes.map(l => `<div class="lane">${l.h}</div>`).join("")}</div>`;
  }).join("");
  const ticks = [1, ...Array.from({ length: Math.floor(maxT / 10) }, (_, i) => (i + 1) * 10)];
  $("#plan").innerHTML = `<div class="sky" id="sky" title="Tap here to set your turn" tabindex="0" role="slider" aria-label="Turn" aria-valuemin="1" aria-valuemax="${maxT}" aria-valuenow="${Math.min(maxT, S.turn)}"><b class="skylab">Tap to set turn</b><div class="path"></div><div class="ship" style="left:${X(S.turn)}%"><svg viewBox="-4 0 110 56" aria-hidden="true"><use href="#${D.w.marker || "ship"}"/></svg></div><div class="ticks">${ticks.filter(t => Math.abs(X(t) - X(S.turn)) > 2.2).map(t => `<span style="left:${X(t)}%">${t}</span>`).join("")}<span class="on" style="left:${X(S.turn)}%">${S.turn}</span></div></div><div style="position:relative">${rowsHtml}<div class="nowline" style="top:-8px;left:${X(S.turn)}%"></div></div>`;
  const b = D.bars[picked], now = D.bars.filter(b => S.turn >= b.a && S.turn <= b.b && !barDone(b));
  $("#planinfo").innerHTML = b ? `<b>${b.s}, ${b.w.toLowerCase()}.</b> ${b.p}` : now.length ? `<b>Usual around turn ${S.turn}:</b> ${now.map(b => b.s).join("; ")}. Tap a bar for the details.` : `Tap a bar for the details. Bars show the usual window, not a deadline.`;
}
function shelf() {
  const n = nextBadge(), mb = bld(S.flexMode), ms = mb.st[fitting()] ? fitting() : Object.keys(mb.st).pop(), own = mb.st[ms].a, nx = path().find(s => !has("checked", s.r));
  $("#shelf").innerHTML = D.badges.map(b => `<button class="medal ${has("badges", b.id) ? "got" : n === b ? "next" : ""}" data-goal="${b.id}" title="${strip(b.n)}" aria-label="${strip(b.n)}, ${has("badges", b.id) ? "earned" : "open"}">${ic(b.ic)}</button>`).join("");
  $("#standing").innerHTML = `<b>${standing()}</b><span class="soft">${S.badges.length} of ${D.badges.length} badges</span>`;
  const st = n && D.stages[n.st];
  $("#where").innerHTML = (n ? `<div><span class="lab">Next goal, ${st}</span><label class="tickrow">${tick("badges", n.id, "Done: " + strip(n.n))}<span><b>${n.n}</b><br>${n.goal}</span></label><span class="soft sm">${n.why}</span></div>` : `<div><span class="lab">All ${D.badges.length} badges earned</span><b>${standing()}</b></div>`)
    + (nx ? `<div><span class="lab">Next skill, rank ${nx.r}</span><b>${nx.n}</b><span class="soft sm">${nx.l} line, point ${nx.pt}. ${nx.why}</span><a class="link" href="#lord-skills">All 49 points</a></div>` : `<div><span class="lab">Skills</span><b>All 49 points spent</b></div>`)
    + `<div><span class="lab">Army for now</span><b>${D.armies.find(a => a.id === own).n}</b><span class="soft sm">${D.w.ownarmy} around turn ${S.turn}, build ${mb.n}.</span><a class="link" href="#battle-army" data-pick="${mb.id}|${ms}|">Units and positions</a></div>`;
}
function status() {
  $$("[data-turn]").forEach(e => e.textContent = S.turn); $$("[data-rank]").forEach(e => e.textContent = rank());
  const t = $("#turnout"), r = $("#rankout"); if (t) { t.value = S.turn; r.value = rank(); $('[data-step="turn-1"]').disabled = S.turn <= 1; $('[data-step="rank-1"]').disabled = rank() <= 1; $('[data-step="rank1"]').disabled = rank() >= 50; }
  $$("[data-savewarn]").forEach(e => e.hidden = canSave);
}

/* ---------- page 1 ---------- */
const mark = t => t === "-" ? "?" : t === "D" ? "✕" : t;
function overview() {
  const st = (k, lab, min) => `<div class="step"><button data-step="${k}-1" aria-label="${lab} down">−</button><label><input id="${k}out" type="number" inputmode="numeric" min="1" max="${k === "rank" ? 50 : 999}" aria-label="${lab}, type a number">${lab}</label><button data-step="${k}1" aria-label="${lab} up">+</button></div>`;
  const hold = D.places.map((p, i) => [p, i]).filter(([p]) => p.t === "S"), traps = D.places.filter(p => p.t === "D").length;
  $("#p-overview").innerHTML = `<nav class="sub" aria-label="On this page"><div class="wrap">${[["plan", "Timeline"], ["back", "Back after a break"], ["how", "How it works"], ["never", "Never do this"], ["why", "Why, and every battle"], ["builds", "Which build"]].map(([a, t]) => `<a href="#overview-${a}">${t}</a>`).join("")}</div></nav>
  <section class="console" id="overview-plan"><div class="wrap"><div class="topline"><div><h1 id="h-overview">${D.meta.lord}</h1><p>${D.meta.lead}</p></div><div class="steppers">${st("turn", "Turn")}${st("rank", "Rank")}</div></div></div>
  <div class="plan scroll" id="planbox"><div class="in" id="plan"></div></div><div class="planinfo"><div class="wrap"><p id="planinfo" aria-live="polite"></p></div></div>
  <div class="wrap statusbar"><div class="shelfrow"><div class="standing" id="standing"></div><div class="shelf" id="shelf"></div></div><div class="where" id="where"></div></div></section>`
  + band("overview-back", "Back after a long break", `Read these ${["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"][D.refresh.length]} lines, then set the turn and the rank above.`, `<div class="cols c2 tight">${half(D.refresh).map((h, k) => `<ol class="lines">${h.map((r, i) => `<li><span class="no">${i + 1 + k * Math.ceil(D.refresh.length / 2)}</span><div><h3>${r.h}</h3><p>${r.p}</p></div></li>`).join("")}</ol>`).join("")}</div>`)
  + band("overview-how", "How this faction works", "", `<div class="cycle">${D.cycle.nodes.map((n, i) => `<a class="nd n${i + 1}" href="#${n.go}"><h3>${n.h}</h3><p>${n.p}</p></a><div class="so s${i + 1}">${ARROW}<span>${n.to}</span></div>`).join("")}<div class="mid"><span>${D.cycle.mid}</span></div></div><div class="where goalrow">${D.goal.map(g => `<div><span class="lab">${g.h}</span><span>${g.p}</span></div>`).join("")}</div>${more(D.win, "How the faction wins, in full")}
  <div class="landline" id="overview-land"><b>Land to hold at any price</b><div class="pills">${hold.map(([p, i]) => `<button data-pin="${i}">${p.n.replace(/ \(.*/, "")}</button>`).join("")}</div><a class="btn" href="#empire-places">All ${D.places.length} places and ${traps} traps on the map</a></div>`, 1)
  + band("overview-never", "Never do this", "", `<div class="cols c2 tight">${half(D.never).map(h => lines(h, '<span class="xx" aria-hidden="true"></span>')).join("")}</div>`)
  + `<section class="band dark" id="overview-why"><div class="wrap cols c2"><div><header class="head"><h2>Why these choices</h2></header>${lines(D.why, ARROW)}</div><div><header class="head"><h2>Every battle in five beats</h2><p>Formation, ranges and what to do against each enemy are on the Battle page.</p></header><ol class="lines">${D.beats.map((b, i) => `<li><span class="no">${i + 1}</span><div><h3>${b.h}</h3><p>${b.p}</p></div></li>`).join("")}</ol>
  <h2 class="gap">Every turn</h2>${lines(D.turn, "", "plain")}</div></div></section>`
  + band("overview-builds", "Pick the build by what you need", "", `<ul class="lines plain pick3">${D.builds.map(b => `<li><h3><a href="#battle-army" data-pick="${b.id}||-">${b.n}</a></h3><p>${b.lord}. ${b.f || b.w}.</p></li>`).join("")}</ul><h3 class="gap">What ${D.meta.setting.split(" (")[0]} changes</h3><div class="facts">${D.hard.map(h => `<div><b>${h.n}</b>${h.p}</div>`).join("")}</div>`)
  + `<section class="band dark foot"><div class="wrap"><p class="soft sm">Turn, rank and badges are saved in this browser only.<span class="warn" data-savewarn hidden> This browser blocks saving, so they are lost when you close the page.</span><br>Patch ${D.meta.patch}. ${D.meta.setting}.</p><div class="seg"><a class="btn" href="./index.html">All playbooks</a><button data-act="backup">Copy my progress</button><button data-act="restore">Load progress</button><button data-act="reset">Clear all progress</button></div></div></section>`;
}

/* ---------- a map you can move: drag, wheel, two fingers, buttons, keys ---------- */
const cams = {};
let lastScroll = 0, dragged = false;
function camera(id, home, limit, minW, draw) {        // home() = the start view
  const el = document.getElementById(id), [x0, y0, x1, y1] = limit, ratio = () => el.clientWidth && el.clientHeight ? el.clientWidth / el.clientHeight : home()[2] / home()[3], maxW = () => Math.max(x1 - x0, (y1 - y0) * ratio());
  let b = [...home()], raf = 0, run = 0, from = null, pinch = 0, goal = home();        // goal = the view that was asked for, until a hand moves the map
  const pts = new Map(), clampB = v => { const q = ratio(), w = Math.min(maxW(), Math.max(minW, v[2], v[3] * q)), h = w / q, cx = Math.min(x1, Math.max(x0, v[0] + v[2] / 2)), cy = Math.min(y1, Math.max(y0, v[1] + v[3] / 2)); return [cx - w / 2, cy - h / 2, w, h]; };
  const set = v => { goal = null; b = clampB(v); if (!raf) raf = requestAnimationFrame(() => { raf = 0; draw(); }); };
  const zoomAt = (f, px = .5, py = .5) => { const w = Math.min(maxW(), Math.max(minW, b[2] * f)), h = w / ratio(); set([b[0] + (b[2] - w) * px, b[1] + (b[3] - h) * py, w, h]); };
  const at = e => { const r = el.getBoundingClientRect(); return [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height]; };
  const to = (v, asked = v) => { cancelAnimationFrame(run); goal = asked; const a = [...b], z = clampB(v); if (calm.matches || !el.clientWidth) { b = z; return draw(); } const t0 = performance.now(); (function step(t) { const k = Math.min(1, (t - t0) / 260), q = 1 - (1 - k) ** 3; b = k === 1 ? z : a.map((x, i) => x + (z[i] - x) * q); draw(); if (k < 1) run = requestAnimationFrame(step); })(t0); };
  el.addEventListener("pointerdown", e => { if (e.button) return; cancelAnimationFrame(run); pts.set(e.pointerId, [e.clientX, e.clientY]); from = { x: e.clientX, y: e.clientY, b: [...b] }; pinch = 0; dragged = false; });
  el.addEventListener("pointermove", e => { if (!pts.has(e.pointerId)) return; pts.set(e.pointerId, [e.clientX, e.clientY]);
    if (pts.size === 2) { const [p, q] = [...pts.values()], d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (pinch) { const [mx, my] = at({ clientX: (p[0] + q[0]) / 2, clientY: (p[1] + q[1]) / 2 }); zoomAt(pinch / d, mx, my); } pinch = d; dragged = true; from = null; return; }
    if (!from) return; const dx = e.clientX - from.x, dy = e.clientY - from.y; if (!dragged && Math.hypot(dx, dy) < 5) return;
    if (!dragged) { dragged = true; el.setPointerCapture(e.pointerId); el.classList.add("moving"); }
    const r = el.getBoundingClientRect(); set([from.b[0] - dx / r.width * from.b[2], from.b[1] - dy / r.height * from.b[3], from.b[2], from.b[3]]); });
  const end = e => { pts.delete(e.pointerId); pinch = 0; from = null; el.classList.remove("moving"); if (dragged) setTimeout(() => dragged = false, 60); };
  el.addEventListener("pointerup", end); el.addEventListener("pointercancel", end); addEventListener("pointerup", e => pts.has(e.pointerId) && end(e));
  /* the wheel belongs to the page while the page is moving, and to the map once the pointer rests on it */
  el.addEventListener("wheel", e => { if (performance.now() - lastScroll < 300) return; const out = e.deltaY > 0; if (out && b[2] >= maxW() - .5) return; e.preventDefault(); cancelAnimationFrame(run); const [px, py] = at(e); zoomAt(Math.exp(Math.max(-60, Math.min(60, e.deltaY * (e.deltaMode ? 24 : 1))) * (e.ctrlKey ? .012 : .0035)), px, py); }, { passive: false });
  el.addEventListener("keydown", e => { if (e.target !== el) return; const s = b[2] * .12, k = { ArrowLeft: [-s, 0], ArrowRight: [s, 0], ArrowUp: [0, -s], ArrowDown: [0, s] }[e.key]; if (k) set([b[0] + k[0], b[1] + k[1], b[2], b[3]]); else if (e.key === "+" || e.key === "=") zoomAt(.75); else if (e.key === "-") zoomAt(1 / .75); else return; e.preventDefault(); });
  const mid = (x, y, w) => [x - w / 2, y - w / ratio() / 2, w, w / ratio()];
  cams[id] = { get box() { return b; }, to, home: () => to(home()), is: v => !!goal && goal.every((x, i) => x === v[i]),
    zoom: f => to(mid(b[0] + b[2] / 2, b[1] + b[3] / 2, Math.min(maxW(), Math.max(minW, b[2] * f))), null),
    fit: () => { b = clampB(goal || mid(b[0] + b[2] / 2, b[1] + b[3] / 2, b[2])); draw(); },
    show: (x, y) => { if (x < b[0] + b[2] * .06 || x > b[0] + b[2] * .94 || y < b[1] + b[3] * .06 || y > b[1] + b[3] * .94) to(mid(x, y, b[2]), null); } };
}
/* the large map: the map and its card fill the window, Escape or the button closes it */
function large(id, on) {
  const f = $("#" + id).closest(".field"); on = on ?? !f.classList.contains("big");
  $$(".field.big").forEach(x => x.classList.remove("big")); f.classList.toggle("big", on); document.documentElement.classList.toggle("locked", on);
  $$('[data-do="big"]').forEach(b => { const o = on && b.dataset.cam === id; b.innerHTML = ic(o ? "small" : "big"); b.setAttribute("aria-label", o ? "Close the large map" : "Large map"); b.title = b.getAttribute("aria-label"); });
  cams[id].fit();
}
const small = () => { const f = $(".field.big .cammap"); if (f) large(f.id, false); return !!f; };
const camButtons = id => `<div class="cam"><button data-cam="${id}" data-do="big" aria-label="Large map" title="Large map">${ic("big")}</button><button data-cam="${id}" data-do="in" aria-label="Zoom in">+</button><button data-cam="${id}" data-do="out" aria-label="Zoom out">−</button><button data-cam="${id}" data-do="home" aria-label="Back to the start view">${ic("home")}</button></div>`;
/* names that never cover each other: put() draws a name on the first free side, or not at all */
function labeller(k, x0, y0, W, H) {
  const boxes = [[x0 + W - 52 * k, y0, x0 + W, y0 + 176 * k]], out = [], hit = b => boxes.some(c => b[0] < c[2] && b[2] > c[0] && b[1] < c[3] && b[3] > c[1]);
  return { out, block: (a, b, c, d) => boxes.push([a, b, c, d]), put(x, y, gx, gy, text, size, fill, sides) {
    const w = text.length * size * .5 * k, h = size * 1.1 * k;
    for (const s of sides) { const cx = s === "c" || s === "t" || s === "b" ? x - w / 2 : s === "r" ? x + gx : s === "l" ? x - gx - w : s[1] === "l" ? x - w : x, cy = s[0] === "t" ? y - gy - h : s[0] === "b" ? y + gy : y - h / 2, b = [cx, cy, cx + w, cy + h];
      if ((s !== "c" && hit(b)) || b[0] < x0 || b[2] > x0 + W || b[1] < y0 || b[3] > y0 + H) continue; boxes.push(b);
      out.push(`<text x="${(cx + w / 2).toFixed(1)}" y="${(cy + h * .82).toFixed(1)}" text-anchor="middle" font-size="${(size * k).toFixed(2)}" font-weight="600" fill="${fill}" stroke="var(--deep)" stroke-width="${(3 * k).toFixed(2)}" paint-order="stroke" font-family="var(--cond)" pointer-events="none">${text}</text>`); return true; }
    return false; } };
}

/* ---------- page 2: battle ---------- */
const KINDS = { lord: "Lord", hero: "Hero", line: "Front line", shot: "Missile infantry", gun: "Artillery", air: "Flying" };
const brief = n => Object.entries(D.w.slots).reduce((t, [a, b]) => t.replace(a, b), n);
/* the army on the page: the standard army, or the same with the two units swapped for the chosen enemy */
const standard = () => D.armies.find(a => a.id === army), swapOf = () => standard().swaps.find(s => s.r === facing), swapped = {}, race = n => n.replace(/ \(.*/, ""), faction = n => (n.match(/ \((.+)\)$/) || [])[1];
function A() {
  const a = standard(), s = swapOf(); if (!s) return a;
  return swapped[army + facing] ??= { ...a, u: a.u.map((u, i) => s.at[i] ? { ...u, at: s.at[i], c: s.at[i].length, nw: (s.i.find(x => x[0] === brief(u.n) || x[0] === u.n) || [0, 0])[1] } : u).concat(s.add.map(u => ({ ...u, nw: u.c }))), rows: s.rows, line: s.line, reach: s.reach, steps: s.steps.map(([k, d]) => ({ ...(a.steps[k] || {}), ...d })), forest: s.forest || a.forest, mv: new Set(s.mv) };
}
/* who stands where: [units, zone, how, why, source, job]. The same rows give the table, the quick selection and the new places in the steps */
const placeRows = () => A().rows.map(([us, z, h, w, s, j]) => ({ us, z, h: D.texts[h], w: D.texts[w], s, j: D.texts[j], ids: us.flatMap(([i, at]) => at.map(k => i + "-" + k)) }));
const placeOf = id => placeRows().find(r => r.ids.includes(id));
const unitList = r => r.us.map(([i, at]) => (at.length > 1 ? at.length + " x " : "") + A().u[i].n).join(", ");
const zones = () => placeRows().reduce((o, r) => ((o[cap(r.z)] ??= []).push(...r.ids), o), {});
/* the guns of the chosen enemy, or the longest of all enemies */
const foeGuns = () => facing ? D.guns[facing].map(([n, m]) => ({ n, m, x: 0, f: 1 })) : D.reach.filter(r => r.f);
const isMoved = id => !!A().mv && A().mv.has(id);
const isNew = id => { const { u, j } = unitOf(id); return j >= u.c - (u.nw || 0); };
const cap = t => t[0].toUpperCase() + t.slice(1);
const half = a => [a.slice(0, Math.ceil(a.length / 2)), a.slice(Math.ceil(a.length / 2))];
const FIELD = { arcs: "picked", auras: true, lines: true, foe: "", many: false, step: -1, aura: {} };
let picks = new Set(["0-0"]);
/* view 0 is the formation: just large enough for every unit of the army */
function fview(i) {
  if (+i) return D.fviews[i].slice(1);
  const at = A().u.flatMap(u => u.at.map(([x, y, r]) => { const t = (r || 0) * Math.PI / 180, c = Math.abs(Math.cos(t)), s = Math.abs(Math.sin(t)); return [x, y, c * u.w / 2 + s * u.d / 2 + 2, s * u.w / 2 + c * u.d / 2 + 2]; }));
  const x0 = Math.min(...at.map(a => a[0] - a[2])) - 7, x1 = Math.max(...at.map(a => a[0] + a[2])) + 7, y0 = Math.min(...at.map(a => a[1] - a[3])) - 16, y1 = Math.max(...at.map(a => a[1] + a[3])) + 12;
  /* the buttons of the map stand in the upper right corner */
  const room = at.some(a => a[0] + a[2] > x1 - 40 && a[1] - a[3] < y0 + (y1 - y0) * .4) ? (x1 - x0) * (innerWidth < 620 ? .15 : .07) : 0;
  return [x0, y0, x1 - x0 + room, y1 - y0];
}
const idsOf = i => A().u[i].at.map((_, j) => i + "-" + j);
const unitOf = id => { const [i, j] = id.split("-").map(Number), u = A().u[i]; return { id, i, j, u, at: u.at[j] }; };
const baseOf = n => n.replace(" (Malakai's Adventures)", "");
const auraOf = n => { const l = D.auras[n]; return l ? l[FIELD.aura[n] ?? 0] : null; };
function battle() {
  const chip = (d, v, t) => `<button data-${d}="${v}">${t}</button>`;
  $("#p-battle").innerHTML = title("battle", "Battle", "Choose a build, the stage of the campaign and the enemy. Everything below follows that choice.", [["battle-army", "Army"], ["battle-map", "Battle map"], ...(hasCtrl() ? [["battle-groups", "Control groups"]] : []), ...(D.abil.length ? [["battle-abilities", "Abilities and Runes"]] : []), ["battle-banners", "Banners"], ["battle-reach", "Ranges"], ["battle-drills", "What to do when"], ...(D.words.length ? [["battle-words", "Words"]] : [])])
  + `<section class="band" id="battle-army"><div class="wrap"><div class="choose" id="choose"></div><div id="armyhead"></div><div class="slots" id="slots"></div><div id="swapbox" aria-live="polite"></div><div class="facts" id="armyfacts"></div></div></section>
  <section class="band dark" id="battle-map"><div class="wrap"><header class="head"><h2>The battle, step by step</h2><p>Tap a step to see who acts and how far they reach, or tap units yourself. Drag to move the map. Zoom with the wheel, two fingers or the buttons.</p></header><ol class="steps" id="steps"></ol>
  <div class="field"><div><div class="mapbox"><svg id="map" class="cammap" viewBox="${fview(0).join(" ")}" tabindex="0" role="group" aria-label="Battle map from above. Arrow keys move it, plus and minus zoom."></svg>${camButtons("map")}</div>
  <div class="tools"><div><b>View</b><div class="pills">${D.fviews.map((v, i) => chip("fview", i, v[0])).join("")}</div></div><div><b>Firing arcs</b><div class="pills">${[["off", "Off"], ["picked", "Selected units"], ["all", "All"]].map(([v, t]) => chip("arcs", v, t)).join("")}</div></div>
  <div><b>Show</b><div class="pills">${chip("tog", "auras", "Auras")}${chip("tog", "lines", "Distances")}<label class="foe"><span class="sr">Enemy gun</span><select id="foe"></select></label></div></div>
  <div><b>Select</b><div class="pills" id="groups"></div></div></div>
  <div class="legend">${Object.entries(KINDS).map(([k, n]) => `<span style="--c:var(--k-${k})">${n}</span>`).join("")}<span id="edges"></span></div><p class="soft sm mapnote" id="mapnote"></p></div><aside class="insp" id="insp" aria-live="polite"></aside></div><div id="battle-line"><h3>Who stands where, and why</h3><p class="soft sm" id="whonote"></p><div class="scroll"><table class="tbl who" id="who"></table></div></div></div></section>`
  + (hasCtrl() ? band("battle-groups", "Control groups of this army", "Set them once, when the battle is loaded. Tap a group to see it on the map. The game files say which units have a skirmish mode. Guard mode and fire at will are advice, not a measurement.", `<div class="scroll"><table class="tbl" id="ctrl"></table></div><p class="soft sm" id="ctrlnew" style="margin-top:8px"></p>`, 1) : "")
  + (D.abil.length ? band("battle-abilities", "Abilities and Runes of this army", "What to press, when, and what to leave alone. The numbers come from the game files.", `<div class="pills" id="verdicts" style="margin-bottom:12px"></div><div class="cards" id="abil"></div>`) : "")
  + band("battle-banners", "Banners for the units of this army", "The cost is what you pay at the forge.", `<div id="banners"></div>`, 1)
  + band("battle-reach", "Who outranges whom", "Longest shot in metres. The striped part needs a skill, a trait or technologies.", `<div class="legend" style="margin-bottom:12px"><span style="--c:var(--own)">Ours</span><span style="--c:#c0605b">Enemy</span></div><div class="reach" id="reach"></div><p class="soft sm" id="reachnote" style="margin-top:8px"></p>`, 1)
  + band("battle-drills", "What to do when", "The decisions inside a battle, with the reason.", `<div id="drills"></div>`)
  + (D.words.length ? band("battle-words", "Words used here", "What this playbook means by them. The game does not explain them.", `<dl class="words">${D.words.map(([w, m]) => `<div id="word-${slug(w)}"><dt>${w}</dt><dd>${m}</dd></div>`).join("")}</dl>`, 1) : "");
  $("#p-battle .sub").insertAdjacentHTML("beforeend", `<div class="pickbar" id="pickbar"></div>`);
  camera("map", () => fview(0), [-500, -560, 500, 170], 50, drawField);
  drawArmy();
}
const hasCtrl = () => Object.keys(D.ctrl).length > 0;
/* a control group takes the first units of its kind that no group before it has taken */
function ctrlIds(k) { const used = {}; let out = []; (D.ctrl[army] || []).forEach((g, i) => { const ids = g.u.flatMap(([u, c]) => { const from = used[u] || 0, there = Math.max(0, Math.min(c, A().u[u].c - (A().u[u].nw || 0) - from)); used[u] = from + c; return Array.from({ length: there }, (_, j) => u + "-" + (from + j)); }); if (i === k) out = ids; }); return out; }
function drawCtrl() {
  const t = $("#ctrl"); if (!t) return; const on = v => `<span class="sw ${v}">${v === "none" ? "not there" : v}</span>`, there = i => Object.entries(ctrlIds(i).reduce((o, id) => (o[id.split("-")[0]] = (o[id.split("-")[0]] || 0) + 1, o), {}));
  const told = i => placeRows().filter(r => r.s === "foe" && r.ids.some(id => ctrlIds(i).includes(id))), moves = i => told(i).map(r => `<p class="np"><b>${unitList(r)}:</b> ${r.h}</p>`).join("");
  t.innerHTML = D.ctrl[army] ? rowsOf(["Group", "Units", "Guard mode", "Fire at will", "Skirmish", "Use", "Why"], D.ctrl[army].map((g, i) => [`<button class="plainlink" data-ctrl="${i}">${g.n}</button>`, there(i).map(([u, c]) => c + " " + brief(A().u[u].n)).join(", ") || "Nobody left after the swap", ...g.s.map(on), moves(i) + (told(i).some(r => A().u[r.us[0][0]].k === "line") ? `<p class="soft">Without this enemy: ${g.p}</p>` : g.p), g.w])) : `<tbody><tr><td>No control groups for this army yet.</td></tr></tbody>`;
  const nw = A().u.filter(u => u.nw); $("#ctrlnew").innerHTML = nw.length && D.ctrl[army] ? `New in the army and in no group yet: ${nw.map(u => u.nw + " " + brief(u.n)).join(", ")}.` : "";
}
let verdict = "", everyone = false;
const inA = who => who.split(", ").some(w => A().u.some(u => u.c && baseName(u.n) === baseName(w)));
function drawAbil() {
  const box = $("#abil"); if (!box) return; const V = { core: "Core", situational: "Situational", ignore: "Ignore" }, list = D.abil.filter(a => everyone || inA(a.who));
  $("#verdicts").innerHTML = Object.entries(V).map(([k, n]) => `<button data-verdict="${k}" aria-pressed="${verdict === k}">${n}, ${list.filter(a => a.v === k).length}</button>`).join("") + `<button data-verdict="*" aria-pressed="${everyone}">All armies, ${D.abil.length}</button>`;
  box.innerHTML = list.filter(a => !verdict || a.v === verdict).map(a => `<article class="item v-${a.v}"><h4>${a.n}<span class="tag">${V[a.v]}</span></h4><span class="lab">${a.who}. ${a.k}</span><p><b>When:</b> ${a.p}</p><p><b>When not:</b> ${a.x}</p><p class="soft">${a.w}</p><p class="sm num">${upper(a.u + ". " + a.d)}</p></article>`).join("") || `<p class="soft">Nothing of this kind in this army.</p>`;
}
/* b = build, st = stage, r = enemy, "-" for the standard army. What is not given stays as it is */
function pick(b, st, r) {
  if (b && bld(b)) { const x = bld(b); S.build = b; S[x.leg ? "legend" : "generic"] = b; if (x.lord === D.meta.lord) S.flexMode = b; }
  if (st) { wish = S.wish = st; S.wishAt = fitting(); }
  const x = bld(S.build), have = Object.keys(x.st), was = army + facing; stage = x.st[wish] ? wish : have[have.length - 1]; army = x.st[stage].a;
  if (r) S.foe = r === "-" ? "" : r;
  facing = foeHere();
  if (was !== army + facing) { picks = new Set(["0-0"]); FIELD.step = -1; FIELD.foe = ""; }
  save(); drawArmy(); if (was !== army + facing) cams.map.home(); drawBuild(true); drawBuild(false); shelf();
}
function chooseArmy(id) { const b = [bld(S.build), bld(S.legend), bld(S.generic), ...D.builds].find(b => b && stageOf(b, id)); pick(b.id, stageOf(b, id), "-"); }
/* the buttons of the builds, lord by lord */
const buildButtons = (list, on, bare) => [...new Set(list.map(b => b.lord))].map(l => `<div class="${bare ? "" : "lordrow"}">${bare ? "" : `<h3 class="lab">${l}</h3>`}<div class="seg">${list.filter(b => b.lord === l).map(b => `<button data-pick="${b.id}||" aria-pressed="${b.id === on}">${b.n}${b.label ? `<small>${b.label}</small>` : ""}</button>`).join("")}</div></div>`).join("");
const stageButtons = (b, on) => `<div class="seg">${Object.entries(STAGE).map(([k, n]) => b.st[k] ? `<button data-pick="${b.id}|${k}|" aria-pressed="${on === k}">${n}${k === fitting() ? `<em class="nowtag">Your turn</em>` : ""}${b.st[k].t ? `<small>${b.st[k].t}</small>` : ""}</button>` : `<button disabled>${n}<small>${b.no[k] ? "Left out" : b.open[k] ? "Being corrected" : "Not written yet"}</small></button>`).join("")}</div>`;
const signed = n => (n > 0 ? "+" : "") + n;
const sameAsMain = b => b.lord === D.meta.lord && b.id !== "main" && JSON.stringify(b.st) === JSON.stringify(bld("main").st);
const token = (n, c) => { const u = D.armies.flatMap(a => a.u.concat(a.swaps.flatMap(s => s.add))).find(u => u.n === n || brief(u.n) === n); return Array.from({ length: c }, () => `<span class="slot still" style="--c:var(--k-${u.k})">${ic("k-" + u.k)}<span>${brief(u.n)}</span></span>`).join(""); };
const VERDICT = { "no change": "No change", places: "New places", units: "Swap", both: "Swap and new places" };
/* one enemy: the verdict, the units out and in, the new places, and what he brings */
function foeBox(s) {
  const f = D.foes[s.r], best = f && D.builds.find(b => stageOf(b, f.a)), who = race(s.r) + (faction(s.r) ? ", " + faction(s.r) : ""), units = l => l.map(([n, c]) => c + " " + n).join(", ");
  return `<div class="foebox ${f ? "wide" : ""}"><div class="own">${s.v ? `<div class="told"><span class="tag v-${s.v.replace(" ", "")}">${VERDICT[s.v]}</span><p>${s.c}</p><p class="soft">${s.y}</p></div>` : s.o.length ? "" : `<div class="told"><span class="tag">No advice yet</span><p>The guide does not say what this army changes against ${who}.${f && f.a !== army ? ` It names ${D.armies.find(a => a.id === f.a).n} as the best army.` : ""}</p></div>`}
  ${s.o.length ? `<div class="swapin"><div><h3 class="lab">Out</h3><div>${s.o.map(x => token(...x)).join("")}</div></div>${ARROW}<div class="in"><h3 class="lab">In against ${who}</h3><div>${s.i.map(x => token(...x)).join("")}</div></div><div class="why"><b>${signed(s.up)} upkeep, ${signed(s.buy)} gold to recruit.</b>${s.f ? `<p><span class="warn">From the game files:</span> ${s.f}</p>` : ""}${s.v ? more(s.w, "Why these units") : `<p>${s.w}</p>`}</div></div>` : ""}
  ${s.m ? `<div class="moves"><h3 class="lab">New places</h3><p class="soft sm">On the battle map units with a new place or a new order have an orange edge, new units a green one and a plus.</p><ul>${s.m.map(m => `<li><b>${units(m.u)}<em>${cap(m.to)}</em></b><div><p>${m.h}</p><p class="soft sm">${m.w}</p></div></li>`).join("")}</ul></div>` : ""}</div>
  ${f ? `<div class="threat"><h3 class="lab">What to expect late from ${who}</h3><dl class="dw"><div><dt>Hurts you most</dt><dd>${f.h}</dd></div><div><dt>Kill first</dt><dd>${f.k}</dd></div><div class="y"><dt>Best army against it</dt><dd>${f.a === army ? "This one" : best ? `<button class="plainlink" data-pick="${best.id}|${stageOf(best, f.a)}|${s.r}">${D.armies.find(a => a.id === f.a).n}</button>` : ""}. ${f.w}</dd></div>${f.t ? `<div><dt>Remember</dt><dd>${f.t}</dd></div>` : ""}</dl>${f.f ? `<p class="sm"><span class="warn">From the game files:</span> ${f.f}</p>` : ""}${more(f.b, "What it can bring")}</div>` : ""}</div>`;
}
const LEG = c => `<span class="edge" style="--c:var(--${c === "new" ? "ok" : "hot"})">${c === "new" ? "New unit" : "New place"}</span>`;
function drawArmy() {
  const a = A(), b = bld(S.build), sw = swapOf(), can = D.races.filter(r => standard().swaps.some(s => race(s.r) === r)), kin = sw ? standard().swaps.filter(s => race(s.r) === race(facing)) : [];
  $("#choose").innerHTML = `<div class="ch"><h2><span class="no">1</span>Build</h2><div>${buildButtons(D.builds, b.id)}</div></div><div class="ch"><h2><span class="no">2</span>Stage</h2><div>${stageButtons(b, stage)}</div></div>
  <div class="ch"><h2><span class="no">3</span>Enemy</h2><div><div class="pills"><button data-pick="||-" aria-pressed="${!sw}">Anyone</button>${can.map(r => `<button data-pick="||${standard().swaps.find(s => race(s.r) === r).r}" aria-pressed="${!!sw && r === race(facing)}">${r}</button>`).join("")}</div>${kin.length > 1 ? `<div class="pills kin"><span class="lab">Which faction</span>${kin.map(s => `<button data-pick="||${s.r}" aria-pressed="${s.r === facing}">${faction(s.r) || "Any faction"}</button>`).join("")}</div>` : ""}${can.length && can.length < D.races.length ? `<p class="soft sm">No advice for this army against: ${D.races.filter(r => !can.includes(r)).join(", ")}.</p>` : ""}</div></div>`;
  $("#armyhead").innerHTML = `<div class="armyname"><h2>${a.n}</h2><a class="link" href="#${b.leg ? "lord" : "command"}-build">Levels, gear and heroes of this build</a></div>${sameAsMain(b) ? `<p class="soft sm">This build has no army of its own yet. It uses the armies of the main build, only the last skill points differ.</p>` : ""}<p class="intro">${a.p}</p>${a.fact ? `<p class="sm"><span class="warn">From the game files:</span> ${a.fact}</p>` : ""}${army === D.startarmy ? `<div class="start"><h3 class="lab">You start with, on turn 1</h3><div class="chips">${D.start.map(([n, c]) => `<span class="chip">${c > 1 ? c + " x " : ""}${n}</span>`).join("")}</div></div>` : ""}`;
  $("#swapbox").innerHTML = sw ? foeBox(sw) : can.length ? "" : `<p class="soft sm">Nothing for one enemy is written for this army.</p>`;
  const on = a.u.filter(u => u.c), buy = on.filter(u => u.k !== "lord" && u.k !== "hero"), sum = (l, f) => l.reduce((t, u) => t + f(u) * u.c, 0), shots = on.filter(u => u.r).sort((x, y) => y.r - x.r)[0];
  $("#armyfacts").innerHTML = [[sum(on, u => u.g[1]), "gold upkeep each turn, before any discount"], [sum(buy, u => u.g[0]), "gold to recruit the units, without lords and heroes"], [sum(on.filter(u => u.r), u => 1), `of ${sum(on, u => 1)} can shoot`], [shots.r + " m", "longest shot: " + brief(shots.n).replace("*", "")], ...(a.tier.length && !b.leg ? [["Tier " + a.tier[0], `settlement needed for ${a.tier[1]}`]] : [])].map(([n, t]) => `<div><b>${n}</b>${t}</div>`).join("");
  $("#banners").innerHTML = (l => l.length ? slots(l) : `<p class="soft">No banner is written for these units.</p>`)(D.gear.filter(g => g.n === "Banners for units").flatMap(g => g.s).filter(s => on.some(u => u.k !== "lord" && u.k !== "hero" && s.slot.includes(baseName(u.n)))));
  drawCtrl(); drawAbil();
  const rows = placeRows(), who = race(facing) + (faction(facing) ? ", " + faction(facing) : "");
  $("#steps").innerHTML = a.steps.map((s, i) => `<li><button data-bstep="${i}"><b><span class="no">${i + 1}</span>${s.h}</b><span>${s.p}${s.y ? ` <i>${s.y}</i>` : ""}</span>${s.n.map(k => `<span class="np"><b>${rows[k].us.map(([u]) => brief(a.u[u].n).replace("*", "")).join(", ")}:</b> ${rows[k].h}</span>`).join("")}</button></li>`).join("");
  $("#edges").innerHTML = (a.u.some(u => u.nw) ? LEG("new") : "") + (a.mv && [...a.mv].some(id => !isNew(id)) ? LEG("moved") : "");
  $("#whonote").innerHTML = (a.line ? `<b>Front line: ${a.line[0]}.</b>${D.words.some(w => w[0] === a.line[0]) ? ` <button class="u" data-w="${a.line[0]}">what is that?</button>` : ""} ${D.texts[a.line[1]]} ` : "") + (D.texts[a.reach] ? `<span class="warn">From the game files:</span> ${D.texts[a.reach]} ` : "") + (rows.some(r => r.s === "foe") ? `Rows with an orange edge are the new places against ${who}. ` : "") + (rows.some(r => r.s === "ours") ? `Where it says "Not written yet", the map shows our own place. ` : "") + "Tap a row's units to see them on the map.";
  $("#who").innerHTML = rowsOf(["Units", "Where", "Job and place", "Why"], rows.map((r, k) => [`<button class="plainlink" data-who="${k}">${unitList(r)}</button>${r.ids.some(isNew) ? `<span class="tag newtag">${r.ids.every(isNew) ? "New" : r.ids.filter(isNew).length + " new"}</span>` : ""}`, `<b class="z">${cap(r.z)}</b>`, r.s === "ours" ? `<span class="soft">Not written yet.</span> ${r.j}` : r.h, r.w ? `<span class="soft">${r.w}</span>` : ""]));
  $$("#who tbody tr").forEach((t, k) => t.classList.toggle("np", rows[k].s === "foe"));
  const guns = foeGuns(), mine = D.reach.filter(r => !r.f && a.u.some(u => u.c && baseOf(u.n) === r.u)), all = [...mine, ...guns].sort((x, y) => y.m - x.m || x.f - y.f);
  $("#foe").innerHTML = `<option value="">Enemy gun: none</option>` + guns.map(r => `<option value="${r.n}">${r.n}, ${r.m} m</option>`).join("");
  $("#reach").innerHTML = all.map(r => { const m = 500, long = Math.max(r.m, r.x); return `<div class="r ${r.f ? "foe" : ""}"><span>${r.n}</span><div class="tr" style="--v:${long / m}">${r.x ? `<i class="ext"></i>` : ""}<i style="--v:${r.m / m}"></i><em>${r.m}${r.x ? `, ${r.x} with ${r.xw.replace(/ (\+|x).*/, "")}` : ""}</em></div></div>`; }).join("");
  $("#reachnote").innerHTML = !facing ? "Your army against the longest guns of all enemies. Choose an enemy above to see only his." : guns.length ? `Your army against ${who}: up to ten units that shoot 100 m or further.` : `${who} has no unit that shoots 100 m or further.`;
  const fold = d => `<details class="fold" id="drill-${slug(d.h)}"><summary><h3>${d.h}</h3></summary><div class="in"><dl class="dw"><div><dt>Do</dt><dd>${d.p}</dd></div><div class="y"><dt>Why</dt><dd>${d.why}</dd></div></dl></div></details>`;
  const has_ = d => d.n.every(n => a.u.some(u => u.c && u.n === n)), here = d => has_(d) && (!d.r.length || !facing || d.r.includes(race(facing))), on1 = D.drills.filter(here).sort((x, y) => (facing ? (y.r.length > 0) - (x.r.length > 0) : 0)), off = D.drills.filter(d => !here(d));
  $("#drills").innerHTML = on1.map(fold).join("") + (off.length ? `<details class="fold" id="drills-off"><summary><div><h3>${off.length} cases for another battle</h3><small>For another enemy, or for units this army does not have.</small></div></summary><div class="in">${off.map(fold).join("")}</div></details>` : "");
  $("#groups").innerHTML = Object.keys(zones()).map(g => `<button data-group="${g}">${g}</button>`).join("") + `<button data-group="*">All who shoot</button><button data-tog="many">Several at once</button><button data-group="">None</button>`;
  $("#slots").innerHTML = a.u.flatMap((u, i) => idsOf(i).map(id => `<button class="slot ${isNew(id) ? "new" : ""}" style="--c:var(--k-${u.k})" data-unit="${id}" title="${u.n}">${ic("k-" + u.k)}<span>${brief(u.n)}</span></button>`)).join("");
  $("#mapnote").innerHTML = (a.u.some(u => brief(u.n).endsWith("*")) ? D.w.special + " " : "") + "Ranges, firing arcs and unit sizes are to scale and come from the game files. A size is the first line of a unit on Ultra unit size, and in the game you can drag it wider. Flying units are drawn in rows of four to save room. " + a.note.split(/(?<=\.) /).filter(t => !a.u.some(u => !u.c && t.includes(u.n))).join(" ") + (a.auto ? " The guide gives the places of this army in words, the exact metres are ours." : "") + (sw && rows.some(r => r.s !== "foe" && r.ids.some(isNew)) ? " A unit that is new against this enemy and has no place in words stands where the old one stood, or on the nearest free ground." : "") + (sw && sw.m ? " The new places against this enemy follow the words of the guide, the exact metres are ours." + (sw.far ? " Flyers and reserves that go further out are drawn closer to save room." : "") : "");
  drawField(); drawBar();
}
/* what is chosen, always in sight: on a phone above the tabs, on a wide screen beside the links of the page. While the choice is on the screen it leads to the result, further down it leads back */
let barUp = null;
function drawBar() {
  const box = $("#pickbar"); if (!box) return; const b = bld(S.build), s = swapOf(), who = facing ? "against " + race(facing) + (faction(facing) ? ", " + faction(facing) : "") : "any enemy";
  barUp = choosing(); box.classList.toggle("up", barUp);
  box.innerHTML = `<span><b>${b.n}</b><small>${STAGE[stage]}, ${who}${s && s.v ? ". " + VERDICT[s.v] : s && s.o.length ? ". Swap" : ""}</small></span><button data-act="${barUp ? "tores" : "tochoose"}">${barUp ? facing ? "See the advice" : "See the army" : "Change"}</button>`;
}
const choosing = () => { const r = $("#choose").getBoundingClientRect(); return r.bottom > 200; };
const arc = (x, y, r, deg, rot) => { if (deg >= 360) return `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0`; const p = t => [(x + r * Math.sin(t * Math.PI / 180)).toFixed(1), (y - r * Math.cos(t * Math.PI / 180)).toFixed(1)]; const [a, b] = [p(rot - deg / 2), p(rot + deg / 2)]; return `M${x} ${y}L${a}A${r} ${r} 0 ${deg > 180 ? 1 : 0} 1 ${b}Z`; };
/* does a circle touch the block of a unit? The block can stand at an angle */
const touches = (cx, cy, r, u, [x, y, rot]) => { const t = -(rot || 0) * Math.PI / 180, dx = cx - x, dy = cy - y, px = dx * Math.cos(t) - dy * Math.sin(t), py = dx * Math.sin(t) + dy * Math.cos(t); return Math.hypot(Math.max(0, Math.abs(px) - u.w / 2), Math.max(0, Math.abs(py) - u.d / 2)) <= r; };
function reached(au, n, at) { const l = []; A().u.forEach(u => { const c = u.at.filter(p => u.n !== n && touches(at[0], at[1], au.r, u, p)).length; if (c) l.push((c > 1 ? c + " x " : "") + brief(u.n)); }); return l; }
function drawField() {
  const svg = $("#map"); if (!svg || !cams.map) return;
  const a = A(), [x0, y0, W, H] = cams.map.box, px = svg.clientWidth || 700, k = W / px, g = [], lab = labeller(k, x0, y0, W, H), names = [], small = px < 520, n1 = v => +v.toFixed(2);
  svg.setAttribute("viewBox", [x0, y0, W, H].map(n1).join(" "));
  const all = a.u.flatMap((u, i) => idsOf(i)), ground = a.u.filter(u => ["line", "hero", "lord"].includes(u.k)), front = Math.min(...(standard().forest || !ground.some(u => u.at.length) ? a.u : ground).flatMap(u => u.at.map(p => p[1] - u.d / 2)));
  /* ground: a grid of 10 m, of 50 m when far out, and lines that count from your front */
  const cell = W < 560 ? 10 : 50, gx = Math.floor(x0 / cell) * cell, gy = Math.floor(y0 / cell) * cell; let grid = "";
  for (let x = gx; x < x0 + W; x += cell) grid += `M${x} ${n1(y0)}v${n1(H)}`; for (let y = gy; y < y0 + H; y += cell) grid += `M${n1(x0)} ${y}h${n1(W)}`;
  g.push(`<rect x="${x0}" y="${y0}" width="${W}" height="${H}" fill="var(--deepsheet)"/><path d="${grid}" stroke="var(--grid)" stroke-width="${n1(k)}" fill="none"/>`);
  const rule = (y, t, c, dash) => { if (y < y0 || y > y0 + H) return; g.push(`<path d="M${n1(x0)} ${n1(y)}h${n1(W)}" stroke="${c}" stroke-width="${n1(1.5 * k)}" stroke-dasharray="${n1(dash * k)} ${n1(5 * k)}" fill="none"/>`); names.push([x0 + 8 * k, y, 0, 4 * k, t, small ? 12 : 14, c, ["tr", "br"]]); };
  const foe = foeGuns().find(r => r.n === FIELD.foe); if (foe) { rule(front - foe.m, `${foe.n}: hits your front from here, ${foe.m} m`, "var(--bad)", 12); g.push(`<rect x="${n1(x0)}" y="${n1(Math.max(y0, front - foe.m))}" width="${n1(W)}" height="${n1(Math.max(0, y0 + H - Math.max(y0, front - foe.m)))}" fill="var(--bad)" opacity=".05"/>`); }
  if (FIELD.lines) for (const m of H < 330 ? [50, 100, 150, 200] : [100, 200, 300, 400, 500]) rule(front - m, m + " m from your front", "var(--mute)", 3);
  if (a.forest) { const [x, y, w, h] = a.forest; g.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="8" fill="rgba(99,216,162,.13)" stroke="var(--ok)" stroke-dasharray="${n1(6 * k)} ${n1(5 * k)}" stroke-width="${n1(1.5 * k)}"/>`); lab.put(x + w / 2, y + h, 0, 3 * k, "Forest", 14, "var(--ok)", ["b"]); }
  /* firing arcs. Their names wait until the units have their places */
  const late = [];
  if (FIELD.arcs !== "off") all.forEach(id => { const { u, at } = unitOf(id), on = picks.has(id); if (!u.r || (FIELD.arcs === "picked" && !on)) return;
    [...new Set(u.shots.map(s => s[1]))].forEach(r => { g.push(`<path d="${arc(at[0], at[1], r, u.arc || 60, at[2] || 0)}" fill="var(--k-${u.k})" fill-opacity="${on ? .1 : .03}" stroke="var(--k-${u.k})" stroke-opacity="${on ? .9 : .3}" stroke-width="${n1((on ? 1.8 : 1) * k)}"/>`); const t = (at[2] || 0) * Math.PI / 180, lx = at[0] + r * Math.sin(t), ly = at[1] - r * Math.cos(t); if (on && !late.some(l => l[4] === r + " m" && Math.hypot(l[0] - lx, l[1] - ly) < 80 * k)) late.push([lx, ly, 0, 3 * k, r + " m", small ? 12 : 14, `var(--k-${u.k})`, ["b", "t"]]); }); });
  /* auras: every passive one thin, those of selected units strong */
  if (FIELD.auras) all.forEach(id => { const { u, at } = unitOf(id), au = auraOf(u.n), on = picks.has(id); if (!au || (!on && !au.now)) return; g.push(`<circle cx="${at[0]}" cy="${at[1]}" r="${au.r}" fill="var(--hot)" fill-opacity="${on ? .1 : .02}" stroke="var(--hot)" stroke-opacity="${on ? 1 : .35}" stroke-width="${n1((on ? 2 : 1) * k)}" stroke-dasharray="${n1(7 * k)} ${n1(5 * k)}" pointer-events="none"/>`); const name = `${au.n}, ${au.r} m`; if (on && !late.some(l => l[4] === name)) late.push([at[0], at[1] - au.r, 0, 3 * k, name, small ? 12 : 14, "var(--hot)", ["t", "b"], [at[0], at[1] + au.r]]); });
  /* units */
  const dot = (small ? 7 : 9) * k, people = u => u.k === "lord" || u.k === "hero";
  all.forEach(id => { const { u, at: [x, y, r] } = unitOf(id), on = picks.has(id), st = `fill="var(--k-${u.k})" stroke="${on ? "var(--ink)" : isNew(id) ? "var(--ok)" : isMoved(id) ? "var(--hot)" : "var(--deep)"}" stroke-width="${n1((on || isNew(id) || isMoved(id) ? 3 : 1.2) * k)}"`;
    const plus = (px, py) => isNew(id) ? `<g class="plus" transform="translate(${n1(px)} ${n1(py)})" pointer-events="none"><circle r="${n1(7.5 * k)}" fill="var(--ink)" stroke="var(--deep)" stroke-width="${n1(1.5 * k)}"/><path d="M${n1(-4 * k)} 0h${n1(8 * k)}M0 ${n1(-4 * k)}v${n1(8 * k)}" stroke="var(--deep)" stroke-width="${n1(2.2 * k)}"/></g>` : "";
    if (people(u)) { g.push(`<g data-unit="${id}" class="tok"><title>${u.n}</title><circle cx="${x}" cy="${y}" r="${n1(dot * 1.7)}" fill="transparent"/><circle cx="${x}" cy="${y}" r="${n1(Math.max(1.5, dot))}" ${st}/>${plus(x + dot, y - dot)}</g>`); lab.block(x - dot, y - dot, x + dot, y + dot); }
    else { const w = Math.max(u.w, 10 * k), h = Math.max(u.d, 5 * k); g.push(`<g data-unit="${id}" class="tok" transform="translate(${x} ${y}) rotate(${r || 0})"><title>${u.n}</title><rect x="${n1(-w / 2 - 4 * k)}" y="${n1(-h / 2 - 4 * k)}" width="${n1(w + 8 * k)}" height="${n1(h + 8 * k)}" fill="transparent"/><rect x="${n1(-w / 2)}" y="${n1(-h / 2)}" width="${n1(w)}" height="${n1(h)}" rx="${n1(2 * k)}" ${st}/>${isNew(id) ? `<rect x="${n1(-w / 2 - 4 * k)}" y="${n1(-h / 2 - 4 * k)}" width="${n1(w + 8 * k)}" height="${n1(h + 8 * k)}" rx="${n1(4 * k)}" fill="none" stroke="var(--deep)" stroke-width="${n1(5 * k)}"/><rect x="${n1(-w / 2 - 5 * k)}" y="${n1(-h / 2 - 5 * k)}" width="${n1(w + 10 * k)}" height="${n1(h + 10 * k)}" rx="${n1(4 * k)}" fill="none" stroke="${on ? "var(--ink)" : "var(--ok)"}" stroke-width="${n1(2.5 * k)}"/>` : ""}${u.k === "gun" && k < .55 ? [0, 1, 2, 3].map(i => `<circle cx="${n1(-w / 2 + w * (i + .5) / 4)}" r="${n1(h * .22)}" fill="var(--deep)" opacity=".55"/>`).join("") : ""}${plus(w / 2 + 2 * k, -h / 2 - 2 * k)}</g>`); const t = (r || 0) * Math.PI / 180, bw = Math.abs(Math.cos(t)) * w / 2 + Math.abs(Math.sin(t)) * h / 2, bh = Math.abs(Math.sin(t)) * w / 2 + Math.abs(Math.cos(t)) * h / 2; if (Math.abs(Math.sin(2 * t)) < .1) lab.block(x - bw, y - bh, x + bw, y + bh); } });
  names.forEach(l => lab.put(...l) || lab.put(x0 + W * .3, ...l.slice(1)));
  late.forEach(l => lab.put(...l.slice(0, 8)) || (l[8] && lab.put(...l[8], ...l.slice(2, 7), ["b", "t"])));
  [...all].sort((p, q) => picks.has(q) - picks.has(p) || people(unitOf(q).u) - people(unitOf(p).u)).forEach(id => { const { u, at } = unitOf(id), on = picks.has(id), big = !people(u), t = (at[2] || 0) * Math.PI / 180, c = Math.abs(Math.cos(t)), s = Math.abs(Math.sin(t)), hh = big ? s * u.w / 2 + c * u.d / 2 : dot; lab.put(at[0], at[1], (big ? c * u.w / 2 + s * u.d / 2 : dot) + 3 * k, Math.max(hh, 4 * k) + 2 * k, brief(u.n).replace("*", ""), small ? 11 : 13, on ? "var(--ink)" : "var(--soft)", big ? at[0] < 0 ? ["b", "t", "l", "r"] : ["b", "t", "r", "l"] : ["r", "l", "t", "b"]); });
  lab.put(x0 + W / 2, y0 + 6 * k, 0, 0, "Enemy side", 15, "var(--bad)", ["b"]);
  svg.innerHTML = g.join("") + lab.out.join("");
  /* controls */
  const press = (q, f) => $$(q, $("#p-battle")).forEach(e => e.setAttribute("aria-pressed", !!f(e.dataset)));
  press("[data-unit].slot", d => picks.has(d.unit)); press("[data-fview]", d => cams.map.is(fview(d.fview))); press("[data-arcs]", d => FIELD.arcs === d.arcs); press("[data-tog]", d => FIELD[d.tog]); press("[data-bstep]", d => FIELD.step === +d.bstep);
  const same = l => l.length === picks.size && l.every(i => picks.has(i)); press("[data-group]", d => same(groupIds(d.group)));
  $("#foe").value = FIELD.foe;
  inspector();
}
function groupIds(g) { const a = A(); return !g ? [] : g === "*" ? a.u.flatMap((u, i) => u.r ? idsOf(i) : []) : zones()[g] || []; }
let shown = "";
function inspector() {
  const key = army + facing + [...picks].join() + JSON.stringify(FIELD.aura); if (key === shown) return; shown = key;
  const list = [...picks].map(unitOf), types = [...new Set(list.map(x => x.i))];
  if (!list.length) { $("#insp").innerHTML = `<div><h3>Nothing selected</h3><p class="soft">Tap a unit, a group or a step. With "Several at once", or with Shift held, every tap adds a unit.</p></div>`; return; }
  if (types.length > 1) {
    const r = list.filter(x => x.u.r).map(x => x.u.r), hp = list.reduce((t, x) => t + (parseInt(x.u.hp) || 0), 0), up = list.reduce((t, x) => t + x.u.g[1], 0);
    $("#insp").innerHTML = `<div><h3>${list.length} units selected</h3><dl class="kv"><dt>Can shoot</dt><dd>${r.length}${r.length ? `, ${Math.min(...r) === Math.max(...r) ? r[0] : Math.min(...r) + " to " + Math.max(...r)} m` : ""}</dd><dt>Health</dt><dd>${hp} together</dd><dt>Upkeep</dt><dd>${up} gold each turn, before discounts</dd></dl></div><div><ul class="lines plain">${types.map(i => { const u = A().u[i], c = list.filter(x => x.i === i).length; const r = placeOf(list.find(x => x.i === i).id); return `<li><h3><button class="plainlink" data-only="${i}">${c > 1 ? c + " x " : ""}${brief(u.n).replace("*", "")}</button></h3><p>${cap(r.z)}. ${r.h || r.j}</p></li>`; }).join("")}</ul></div>`; return; }
  const { u, at } = list[0], pl = placeOf(list[0].id), al = D.auras[u.n] || [], au = auraOf(u.n), st = (n, v) => `<div><dt>${n}</dt><dd>${v}</dd></div>`;
  $("#insp").innerHTML = `<div><h3>${u.n}</h3><p class="soft sm">${u.c > 1 ? `${u.c} in this army. ` : ""}${KINDS[u.k]}</p><p class="job ${pl.s === "foe" ? "np" : ""}"><b>${cap(pl.z)}.</b> ${pl.s === "ours" ? `Place not written yet. ${pl.j}` : pl.h}</p>${pl.s === "foe" ? `<p>${pl.w}</p>` : `<p>${u.why}</p>`}</div>
  <div><dl class="nums">${st("Health", u.hp)}${st("Armour", u.ar)}${st("Speed", u.sp)}${st("Upkeep", u.g[1])}${u.r && u.arc ? st("Firing arc", u.arc >= 360 ? "all around" : u.arc + "°") : ""}</dl>
  <dl class="kv">${u.shots.length ? `<dt>Range</dt><dd>${u.shots.map(s => `${s[1]} m${s[0] ? ", " + s[0] : ""}`).join("<br>")}</dd>` : ""}<dt>Resistance</dt><dd>${u.res}</dd>${u.room ? `<dt>Size</dt><dd>${u.room}</dd>` : ""}${u.g[2] && u.g[2] !== "-" ? `<dt>From</dt><dd>${u.g[2]}</dd>` : ""}</dl>`
  + (al.length ? `<div class="auras"><h4>Auras and abilities on the map</h4><div class="pills">${al.map((x, i) => `<button data-aura="${i}" data-of="${u.n}" aria-pressed="${x === au}">${x.n}</button>`).join("")}</div><p>${upper(au.p)}</p><p class="soft">${cap(au.u)}</p>${list.length === 1 && !/enemies/.test(au.p) && u.k !== "air" ? `<p>Inside or touching the circle here: ${reached(au, u.n, at).join(", ") || "nobody"}.${/^only on/i.test(au.p) ? " Only those that fit the rule above get it." : ""}</p>` : ""}</div>` : "") + "</div>";
}
function battleStep(i) {
  const s = A().steps[i]; if (FIELD.step === i) { FIELD.step = -1; FIELD.foe = ""; return drawField(); }
  FIELD.step = i; FIELD.foe = s.f; FIELD.arcs = "picked"; FIELD.auras = true; picks = new Set(s.u.flatMap(idsOf));
  s.a.forEach(n => { for (const o in D.auras) { const j = D.auras[o].findIndex(x => x.n === n); if (j >= 0) FIELD.aura[o] = j; } });
  cams.map.to(fview(s.v));
}

/* ---------- pages 3 and 4: the legendary lords and the generic lords. Both have the same parts in the same order, and all of it follows the chosen build ---------- */
const LC = l => ({ Blue: "var(--Blue)", Red: "var(--Red)", Yellow: "var(--Yellow)" })[l] || "var(--soft)";
const baseName = n => n.replace(/ \(.*/, "");
const slots = l => `<div class="slotsg">${l.map(s => `<div class="item"><span class="lab">${s.slot}</span><h4>${s.i}</h4><p>${s.w}</p><span class="cost">${s.c}</span>${s.u ? `<div class="until"><span class="lab">Until there is Wine</span><h4>${s.u[0]}</h4><p>${s.u[2]}</p><span class="cost">${s.u[1]}</span></div>` : ""}${D.once[s.i] ? `<span class="soft sm">The forge makes it once: ${D.once[s.i] > 1 ? D.once[s.i] + " copies" : "1 copy"}</span>` : ""}</div>`).join("")}</div>`;
const inBuild = (l, b) => l.in.includes("*") || l.in.includes(b.id) || Object.values(b.st).some(s => l.in.includes(s.a));
/* gear and skills of a character in a build. What is not split by build yet is the same in every build, and the page says so */
const kitOf = (n, b) => D.kit.filter(x => x.who === n && inBuild(x, b)), levelOf = (n, b) => D.levels.filter(x => x.who === n && inBuild(x, b));
const gearOf = (n, b) => { const k = kitOf(n, b), names = [...new Set(k.map(x => x.n))]; return k.length ? names.map(x => `${names.length > 1 ? `<h4>${x}</h4>` : ""}${slots(k.filter(y => y.n === x))}`).join("") : D.gear.some(g => g.n.split(" or ").includes(n)) ? slots(D.gear.filter(g => g.n.split(" or ").includes(n)).flatMap(g => g.s)) : ""; };
const pathKey = l => slug(l.n) + "." + (l.in[0] || "all").replace("*", "all"), pathRank = k => S.ranks[k] || 1;
const pathNote = (l, k = pathKey(l)) => { const nx = l.s.find(s => pathRank(k) < s.b); return `Rank ${pathRank(k)}. ${nx ? `Next: ${nx.n}.` : "All points spent."}`; };
const levelPath = l => `<h4>${l.n}, rank 2 to 50 <span class="soft sm" data-lvnote="${pathKey(l)}">${pathNote(l)}</span></h4><ol class="path">${l.s.map(s => `<li style="--c:${LC(s.l)}" class="${pathRank(pathKey(l)) >= s.b ? "dn" : ""}"><b>${s.a === s.b ? s.a : s.a + " to " + s.b}</b><input type="checkbox" class="check" data-lv="${pathKey(l)}" data-a="${s.a}" data-b="${s.b}" aria-label="${l.n}, rank ${s.a === s.b ? s.a : s.a + " to " + s.b}, ${s.n}" ${pathRank(pathKey(l)) >= s.b ? "checked" : ""}><div><h4>${s.n}<span class="br">${s.l} line, ${s.pt}</span></h4><p>${s.w}</p></div></li>`).join("")}</ol>`;
const skillChips = h => `<div class="chips">${h.s.map(s => `<span class="chip" style="--c:${LC(s[2])}">${s[0]}<em>${s[1]}${s[2] ? ", " + s[2] : ""}</em></span>`).join("")}</div>${h.alt ? `<p class="soft sm">${h.alt[0].toUpperCase() + h.alt.slice(1)}.</p>` : ""}<p class="soft">${h.why}</p>`;
const skillsOf = (n, b) => { const l = levelOf(n, b), h = D.heroes.find(h => baseName(h.n) === n); return l.length ? l.map(levelPath).join("") : h ? skillChips(h) : ""; };
/* a paragraph of the strategist that belongs to no table: a heading and his words */
const aside = (k, h = "h4") => { const a = (D.aside || {})[k]; return a ? `<${h} style="margin-top:22px">${a[0]}</${h}><p class="soft sm" style="margin-top:6px;max-width:120ch">${a[1]}</p>` : ""; };
const wait = t => `<p class="soft sm wait">${t}</p>`;
/* the heroes of a build, stage by stage. Job and reason come from the last army that has them */
function heroesOf(b) {
  const l = []; Object.entries(b.st).forEach(([k, s]) => D.armies.find(a => a.id === s.a).u.filter(u => u.k === "hero" || (u.k === "lord" && u.n !== b.lord)).forEach(u => { const h = l.find(h => h.n === u.n); if (h) { Object.assign(h, { c: Math.max(h.c, u.c), job: u.job, why: u.why }); h.in.push(k); } else l.push({ n: u.n, k: u.k, c: u.c, job: u.job, why: u.why, in: [k] }); }));
  return l;
}
const hero = (h, b, page) => { const g = gearOf(h.n, b), sk = skillsOf(h.n, b), some = Object.keys(b.st).length > 1; return `<details class="fold hero" id="${page}-hero-${slug(h.n)}"><summary>${ic("k-" + h.k)}<div><h3>${h.c > 1 ? h.c + " x " : ""}${h.n}</h3><small>${D.legendary.includes(h.n) ? "Legendary hero" : "Hero"}${some && h.in ? ", " + (h.in.length === Object.keys(b.st).length ? "every stage" : h.in.map(k => STAGE[k].toLowerCase()).join(" and ") + " only") : ""}. ${h.job}</small></div></summary><div class="in">${h.why ? `<p>${h.why}</p>` : ""}${sk ? `<h4>Skills, in this order</h4>${sk}` : wait("No skills are written for this hero yet.")}${g ? `<h4>Gear and Runes</h4>${g}` : ""}</div></details>`; };
const armyCard = (b, k) => { const s = b.st[k]; if (!s) return `<article class="item none"><span class="lab">${STAGE[k]}</span><h4>${b.no[k] ? "Left out on purpose" : b.open[k] ? "Being corrected" : "Not written yet"}</h4><p class="soft">${b.no[k] || b.open[k] || `The strategist has given no ${k} army for this build.`}</p></article>`;
  const a = D.armies.find(a => a.id === s.a), up = a.u.reduce((t, u) => t + u.g[1] * u.c, 0); return `<article class="item ${k === fitting() ? "fits" : ""}"><span class="lab">${STAGE[k]}${s.t ? ". " + s.t : ""}${k === fitting() ? `<em class="nowtag">Turn ${S.turn}</em>` : ""}</span><h4>${a.n}</h4><p>${a.u.filter(u => u.k !== "lord" && u.k !== "hero").map(u => u.c + " " + u.n).join(", ")}</p>${s.w ? `<p class="soft">${s.w}</p>` : ""}${a.tier.length && !b.leg ? `<p class="soft">Needs a settlement of tier ${a.tier[0]} for ${a.tier[1]}.</p>` : ""}<span class="cost">${up} gold upkeep, before discounts</span><a class="btn" href="#battle-army" data-pick="${b.id}|${k}|-">Open in Battle</a></article>`; };
/* one page: its fixed frame, and the parts that change with the build */
const SIDE = { lord: true, command: false }, sideOf = leg => leg ? "lord" : "command", chosen = leg => bld(leg ? S.legend : S.generic);
function lordPage(id, h, p, extra) {
  const parts = [["build", "Build and army"], ["skills", "Levels"], ["gear", "Gear"], ["traits", "Traits"], ["heroes", "Heroes"]].filter(([k]) => k !== "traits" || SIDE[id] || D.wish.some(w => D.builds.some(b => !b.leg && b.lord === w.who)));
  $("#p-" + id).innerHTML = title(id, h, p, [...parts.map(([a, t]) => [`${id}-${a}`, t]), ...extra.map(([a, t]) => [a, t])])
  + `<section class="band" id="${id}-build"><div class="wrap"><header class="head"><h2>Choose his build</h2><p>Levels, gear, ${SIDE[id] ? "traits, " : ""}heroes and army below follow this choice.</p></header><div id="${id}-pick"></div><div id="${id}-head"></div>${aside(id)}</div></section>`
  + band(id + "-skills", "How to level him", "", `<div id="${id}-lv"></div>`, 1) + band(id + "-gear", "What he wears", "The cost is what you pay at the forge.", `<div id="${id}-kit"></div>`)
  + (parts.some(x => x[0] === "traits") ? band(id + "-traits", "Lords worth beating for their trait", "The trait goes to the lord who wins the battle. Tick it when you have it.", `<div id="${id}-tr"></div>`, 1) : "")
  + band(id + "-heroes", "Heroes who go with him", "Tap a hero for his skills and his gear.", `<div id="${id}-with"></div>`, parts.length < 5) + extra.map(([a, , h, p, body]) => band(a, h, p, body, parts.length > 4)).join("");
  drawBuild(SIDE[id]);
}
function drawBuild(leg) {
  const id = sideOf(leg), b = chosen(leg); if (!b || !$(`#${id}-pick`)) return;
  const own = b.lord === D.meta.lord, open = $$(`#${id}-with details[open]`).map(d => d.id), runesOpen = !!$(`#${id}-runes[open]`);
  $(`#${id}-pick`).innerHTML = buildButtons(D.builds.filter(x => x.leg === leg), b.id, leg && D.builds.every(x => !x.leg || x.lord === b.lord));
  const facts = [[b.f, "Made for"], [b.t, "Raise it when"], [b.w, own ? "Why this one" : "Why"]].filter(x => x[0]);
  $(`#${id}-head`).innerHTML = `${facts.length ? `<dl class="dw buildfacts">${facts.map(([v, n], i) => `<div ${n.startsWith("Why") ? 'class="y"' : ""}><dt>${n}</dt><dd>${v}</dd></div>`).join("")}</dl>` : ""}<div class="stagecards">${Object.keys(STAGE).map(k => armyCard(b, k)).join("")}</div>${sameAsMain(b) ? wait("This build has no army of its own yet. It uses the armies of the main build, only the last skill points differ.") : ""}${!b.st.early && !b.st.mid && !b.st.late?.t && !own ? wait("The guide names no stage for this army. It stands under Late because of the settlement tier it needs.") : ""}`;
  if (own) { if (!$("#skills")) $(`#${id}-lv`).innerHTML = `<p class="soft" style="margin-bottom:12px">Rank 1 gives no point, so rank 2 is point 1. Tick a rank and everything before it is ticked too.</p><div class="ribbon" id="ribbon"></div><div class="legend" style="margin:10px 0 18px"><span style="--c:var(--Blue)">Blue line</span><span style="--c:var(--Red)">Red line</span><span style="--c:var(--Yellow)">Yellow line</span></div><p class="soft sm" id="varwhy" style="margin-bottom:12px"></p><div id="skills"></div>
  <div class="cols c2" style="margin-top:28px"><div><h3>Skills that come by themselves</h3><p class="soft sm" style="margin-top:6px">${D.skillnote}</p>${aside("start", "h3")}</div><div><h3>Skills to leave alone</h3><ul class="lines plain" style="margin-top:8px">${D.skip.map(s => `<li><p>${s}</p></li>`).join("")}</ul></div></div>`; drawSkills(); }
  else $(`#${id}-lv`).innerHTML = skillsOf(b.lord, b) + (levelOf(b.lord, b).length ? "" : wait(`So far the strategist gives ${b.lord} one list of skills without ranks, the same in every build.`)) || wait("No skills are written yet.");
  $(`#${id}-kit`).innerHTML = gearOf(b.lord, b) + (kitOf(b.lord, b).length ? "" : wait(`So far the strategist gives ${b.lord} one set of gear, the same in every build.`));
  if ($(`#${id}-tr`)) { const w = D.wish.filter(w => w.who === b.lord && inBuild(w, b)); $(`#${id}-tr`).innerHTML = (w.length ? w : own ? D.traits : []).map(t => `<label class="trait ${has("traitsDone", t.id) ? "dn" : ""}">${tick("traitsDone", t.id, t.n)}<div><h3>${t.n}: ${t.t}</h3><p>${t.e}</p><p class="soft sm">${t.w} ${t.where && t.where !== "-" ? "Turn 1: " + t.where + "." : ""}</p></div></label>`).join("") + (w.length ? "" : wait("So far the strategist gives one list of traits, the same in every build.")); }
  if (b.short.length) $(`#${id}-kit`).innerHTML += wait(`<span class="warn">Open:</span> lord and heroes of one army together are given ${b.short.map(([i, c, n]) => `${i} ${c} times, but the forge makes only ${n}`).join("; ")}. ${D.askrunes}`);
  const wears = new Set([b.lord, ...heroesOf(b).map(h => h.n)].flatMap(n => kitOf(n, b)).map(x => x.i)), share = D.prio.filter(r => wears.has(r.n));
  if (share.length) $(`#${id}-kit`).innerHTML += `<details class="fold" style="margin-top:18px" id="${id}-runes" ${runesOpen ? "open" : ""}><summary><div><h3>Who gets a Rune first</h3><small>All your armies share the same few copies. These are the Runes of this build, lord and heroes.</small></div></summary><div class="in">${table("", ["Rune", "Copies", "First", "Then", "Why"], share.map(r => [r.n, r.c, r.a, r.b, r.w]))}</div></details>`;
  const hs = heroesOf(b), one = hs.length && !hs.some(h => levelOf(h.n, b).length);
  $(`#${id}-with`).innerHTML = hs.map(h => hero(h, b, id)).join("") + (one ? wait("So far the strategist gives every hero one list of skills and one set of gear, the same in every build.") : "");
  open.forEach(o => { const d = document.getElementById(o); if (d) d.open = true; });
}
const lord = () => lordPage("lord", D.builds.some(b => b.leg && b.lord !== D.meta.lord) ? "Legendary lords" : D.meta.lord, "Choose the kind of army he leads. His levels, his gear, the traits he hunts and the heroes who go with him follow from it.", []);
function command() {
  const free = D.heroes.filter(h => !D.builds.some(b => b.lord === baseName(h.n) || heroesOf(b).some(x => x.n === baseName(h.n))));
  lordPage("command", "Generic lords", "The lords you can recruit. Each build has one speciality, and it decides his levels, his gear, his heroes and his army.", free.length ? [["command-reserve", "Not in an army", "Heroes no build uses yet", "The guide has skills and gear for them, but no army takes them along.", free.map(h => { const n = baseName(h.n), l = D.levels.find(l => l.who === n), b = l && D.builds.find(b => l.in.includes(b.id)); return hero({ n, c: 1, k: "hero", job: h.job, why: D.reserve[n] || "" }, b ? { ...b, st: {} } : { id: "", st: {} }, "command"); }).join("")]] : []);
}
function drawSkills() {
  const p = path(), nx = p.find(s => !has("checked", s.r));
  if (!$("#skills")) return; const alt = D.variants.find(v => v.id === S.flexMode).rows, main = D.variants.find(v => v.id === "main").rows, base = D.skills.map(s => main.find(r => r.r === s.r) || s), other = S.flexMode === "main" ? [] : alt.filter(r => !base.some(s => s.n === r.n && s.pt === r.pt)).map(r => r.r);
  $("#varwhy").innerHTML = S.flexMode === "main" || !alt.length ? "" : `${other.length} points go into skills the main build does not take. They are marked. ${alt.length < 49 ? `Up to rank ${alt[0].r - 1} both builds are the same.` : ""}`;
  $("#ribbon").innerHTML = p.map(s => `<button style="--c:${LC(s.l)}" class="${has("checked", s.r) ? "dn" : ""} ${s === nx ? "nx" : ""}" data-jump="sk-${s.r}" title="Rank ${s.r}: ${s.n}" aria-label="Rank ${s.r}: ${s.n}"></button>`).join("");
  const row = s => `<label class="sk ${has("checked", s.r) ? "dn" : ""} ${s === nx ? "nx" : ""} ${other.includes(s.r) ? "own" : ""}" id="sk-${s.r}"><span class="rk">${s.r}</span>${`<input type="checkbox" class="check" data-sk="${s.r}" aria-label="Rank ${s.r}, ${s.n}" ${has("checked", s.r) ? "checked" : ""}>`}<div><h4>${s.n}<span class="br" style="--c:${LC(s.l)}">${s.l} line, point ${s.pt}</span>${other.includes(s.r) ? `<span class="tag">Not in the main build</span>` : ""}</h4><p>${s.why}</p></div></label>`;
  const parts = [[2, 10], [11, 20], [21, 30], [31, 43], [44, 50]], open = $$("#skills details[open]").map(d => d.dataset.p);
  $("#skills").innerHTML = parts.map(([a, b]) => { const r = p.filter(s => s.r >= a && s.r <= b), n = r.filter(s => has("checked", s.r)).length; const names = r.map(s => s.n).filter((x, i, l) => l.indexOf(x) === i);
    const isOpen = open.length ? open.includes(String(a)) : nx && nx.r >= a && nx.r <= b;
    return `<details class="fold" data-p="${a}" ${isOpen ? "open" : ""}><summary><div><h3>Rank ${a} to ${b}</h3><small>${n} of ${r.length} spent. ${names.slice(0, 4).join(", ")}${names.length > 4 ? " and " + (names.length - 4) + " more" : ""}</small></div></summary><div>${r.map(row).join("")}</div></details>`; }).join("");
}

/* ---------- page 5: goals ---------- */
function goals() {
  $("#p-goals").innerHTML = title("goals", "Goals", "Tick a badge once it has happened in the game. The page then says what you gained and what comes next.", [["goals-badges", "Badges"], ...(D.first.length ? [["goals-first", "Missions from turn 1"]] : []), ...(D.adv.length ? [["goals-adventures", D.w.advtitle]] : [])])
  + `<section class="band" id="goals-badges"><div class="wrap"><div class="stages" id="stages"></div></div></section>`
  + (D.first.length ? band("goals-first", D.first.length > 1 ? "Missions from turn 1" : "A mission from turn 1", `The game starts ${D.first.length > 1 ? "them" : "it"} at the beginning of the campaign. There is no time limit.`, D.first.map(firstCard).join("")) : "")
  + (D.adv.length ? band("goals-adventures", D.w.advhead, D.w.advtext, `<div id="advs"></div>${`<details class="more"><summary>Rules from the campaign script</summary><ul class="lines plain">${D.advnote.map(a => `<li><p>${a}</p></li>`).join("")}</ul></details>`}`, 1) : "");
  drawGoals();
}
/* a mission that the game starts by itself: goal, reward and the facts of the place. When to go is strategy, so nobody has written it until the brief says so */
const inPlan = i => D.places.findIndex(p => p.pins.some(x => x[0] === i)), seeMap = i => inPlan(i) >= 0 ? `data-pin="${inPlan(i)}"` : `data-dot="${i}"`;
const firstCard = m => `<article class="firstm ${has("firstDone", m.id) ? "dn" : ""}" id="first-${m.id}"><div><label>${tick("firstDone", m.id, strip(m.n))}<h3>${m.n}</h3></label><dl class="dw"><div><dt>Goal</dt><dd>${m.g}</dd></div><div><dt>Reward</dt><dd>${m.r.join("<br>")}</dd></div>${m.a.length ? `<div><dt>The ability of the item</dt><dd>${m.a.join("<br>")}</dd></div>` : ""}${m.w ? `<div class="y"><dt>Plan</dt><dd>${m.w}</dd></div>` : `<div><dt>When to go</dt><dd>Not written yet. What stands here comes from the game files.</dd></div>`}${m.f ? `<div><dt>From the game files</dt><dd>${m.f}</dd></div>` : ""}</dl></div>${m.i >= 0 ? `<div><h4>${D.land[m.i][0]}</h4>${facts({ pins: [[m.i]] })}<button class="btn" ${seeMap(m.i)}>Show on the map</button></div>` : ""}</article>`;
function drawGoals() {
  $("#stages").innerHTML = Object.entries(D.stages).map(([k, name]) => { const bs = D.badges.filter(b => b.st === k), n = bs.filter(b => has("badges", b.id)).length;
    return `<section class="stage ${n === bs.length ? "full" : ""}"><header><h3>${name}</h3><span class="soft">${n} of ${bs.length}</span><div class="meter"><i style="width:${n / bs.length * 100}%"></i></div></header>${bs.map(b => { const g = has("badges", b.id); return `<article class="goal ${g ? "got" : ""}" id="goal-${b.id}"><div class="gl"><span class="medal ${g ? "got" : ""}">${ic(b.ic)}</span><h4>${b.n}</h4></div><p>${b.goal}</p><p class="w">${b.why}</p><p class="g"><b>${g ? "Gained: " : "You gain: "}</b>${b.gain}</p><button class="donebtn" data-badge="${b.id}" aria-pressed="${g}"><i aria-hidden="true"></i>${g ? "Done. Tap to undo" : "Mark as done"}</button></article>`; }).join("")}</section>`; }).join("");
  if (!D.adv.length) return;
  const open = $$("#advs details[open]").map(d => d.id), first = D.adv.find(a => !has("advDone", a.id));
  $("#advs").innerHTML = D.adv.map((a, i) => { const w = has("advDone", a.id), n = a.m.filter((_, j) => has("missions", a.id + "-" + j)).length;
    return `<details class="adv ${w ? "won" : ""}" id="${a.id}" ${open.includes(a.id) || (!open.length && a === first && booted === 0) ? "open" : ""}><summary>${ic(a.ic)}<div><h3>${i + 1}. ${a.n}</h3><small>${a.price} for ${a.units}</small></div><span class="tag">${w ? "Finished" : n + " of " + a.m.length + " missions"}</span></summary><div class="body"><ul class="mis">${a.m.map((m, j) => `<li><label>${tick("missions", a.id + "-" + j, m[0])}<span><b><em>${m[0]}:</em> ${m[1]}</b><span>${m[2] === "-" ? "No reward in the script." : "Gives: " + m[2]}</span></span></label></li>`).join("")}</ul></div></details>`; }).join("");
}

/* ---------- page 6: empire ---------- */
const tc = t => D.tiers[t].c;
let at = { place: 0 };
/* filters of the settlements: tier, reason, climate, walls. They work on the map and on the list */
const F = { t: "", k: "", c: "", w: "" }, filtering = () => !!(F.t || F.k || F.c || F.w);
const fitsLand = r => (!F.c || r[3] === +F.c) && (!F.w || (r[4] === "yes") === (F.w === "1"));
const fitsPin = (p, [i, t]) => (!F.t || F.t === t) && (!F.k || p.v.some(v => v[0] === F.k)) && fitsLand(D.land[i]);
const fitsPlace = p => p.pins.some(x => fitsPin(p, x));
const xs = D.land.map(r => r[1]), ys = D.land.map(r => r[2]);
const ways = r => r[10].split(":")[0] * 1;
const wall = r => r[4] === "yes" ? "Walls possible" : r[4].includes("minor") ? "No walls, minor settlement" : "No walls, " + r[4].slice(4);
const values = p => `<ul class="vals">${p.v.map(([k, t]) => `<li class="v-${k}"><b>${D.kinds[k]}</b>${t}</li>`).join("")}</ul>`;
function facts(p) {
  const rows = p.pins.map(([i]) => D.land[i]);
  if (rows.length === 1) { const r = rows[0]; return `<dl class="kv"><dt>Climate</dt><dd>${r[5]}</dd><dt>Defence</dt><dd>${wall(r)}, ${ways(r)} ways in</dd><dt>Borders</dt><dd>${r[10].split(": ")[1] || "none"}</dd>${r[6] !== "-" ? `<dt>Resource</dt><dd>${r[6]}</dd>` : ""}<dt>From ${D.home}</dt><dd>${r[8] === "start" ? "your capital" : r[8] + " on the map"}</dd><dt>Turn 1</dt><dd>${r[7]}</dd></dl>`; }
  return `<ul class="lines plain">${rows.map(r => `<li><h3>${r[0]}</h3><p>${r[5]}. ${wall(r)}, ${ways(r)} ways in. ${r[8]}. Turn 1: ${r[7]}.</p></li>`).join("")}</ul>`;
}
const placeWhy = p => `${values(p)}${p.note ? `<p class="warn sm">${p.note}</p>` : ""}<dl class="dw">${p.do ? `<div><dt>What to do</dt><dd>${p.do}</dd></div>` : ""}${p.b ? `<div><dt>Build</dt><dd>${p.b}</dd></div>` : ""}<div class="y"><dt>Why</dt><dd>${p.w}</dd></div>${p.r ? `<div class="y"><dt>Why this tier</dt><dd>${p.r}</dd></div>` : ""}${p.me ? `<div><dt>Decided from play</dt><dd>${p.me}</dd></div>` : ""}</dl>`;
const placeBody = p => placeWhy(p) + facts(p);
function landMap() {
  const svg = $("#land"); if (!svg || !cams.land) return;
  const [x0, y0, W, H] = cams.land.box, px = svg.clientWidth || 700, k = W / px, out = [], small = px < 520, lab = labeller(k, x0, y0, W, H);
  svg.setAttribute("viewBox", [x0, y0, W, H].map(v => v.toFixed(2)).join(" "));
  $("#views").innerHTML = D.views.map((v, i) => `<button data-view="${i}" aria-pressed="${cams.land.is(v.slice(1))}">${v[0]}</button>`).join("");
  const inside = r => r[1] > x0 && r[1] < x0 + W && r[2] > y0 && r[2] < y0 + H;
  out.push(`<rect x="${x0}" y="${y0}" width="${W}" height="${H}" fill="var(--deepsheet)"/><path d="${D.mesh.map(([a, b]) => `M${D.land[a][1]} ${D.land[a][2]}L${D.land[b][1]} ${D.land[b][2]}`).join("")}" stroke="var(--rule)" stroke-width="${k}" fill="none"/>`);
  D.land.forEach((r, i) => { if (inside(r)) out.push(`<circle cx="${r[1]}" cy="${r[2]}" r="${(small ? 2.6 : 3.4) * k}" fill="var(--fit${r[3]})" data-dot="${i}" style="cursor:pointer"${(F.c || F.w) && !fitsLand(r) ? ' opacity=".18"' : ""}><title>${r[0]}</title></circle>`); });
  if (at.dot >= 0) out.push(`<circle cx="${D.land[at.dot][1]}" cy="${D.land[at.dot][2]}" r="${8 * k}" fill="none" stroke="var(--hot)" stroke-width="${2.5 * k}"/>`);
  D.route.forEach(([a, b]) => { const [p, q] = [D.land[a], D.land[b]], dx = q[1] - p[1], dy = q[2] - p[2], l = Math.hypot(dx, dy), g = 15 * k, ux = dx / l, uy = dy / l; if (l < 2.6 * g) return;
    const x2 = q[1] - ux * g, y2 = q[2] - uy * g, s = 9 * k; out.push(`<path d="M${p[1] + ux * g} ${p[2] + uy * g}L${x2} ${y2}M${x2 - ux * s - uy * s * .6} ${y2 - uy * s + ux * s * .6}L${x2} ${y2}L${x2 - ux * s + uy * s * .6} ${y2 - uy * s - ux * s * .6}" stroke="var(--hot)" stroke-width="${3 * k}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`); });
  /* pins, then labels where they do not cover a pin or another label */
  const R = (small ? 10 : 12.5) * k, order = Object.keys(D.tiers), pinned = new Set(D.places.flatMap(p => p.pins.map(x => x[0])));
  D.places.map((p, i) => [p, i]).sort((a, b) => order.indexOf(b[0].t) - order.indexOf(a[0].t)).forEach(([p, i]) => p.pins.forEach(([li, t]) => { const r = D.land[li]; if (!inside(r)) return; const dim = !fitsPin(p, [li, t]), on = at.place === i;
    lab.block(r[1] - R, r[2] - R, r[1] + R, r[2] + R);
    out.push(`<g data-pin="${i}" tabindex="0" role="button" aria-label="${r[0]}, ${D.tiers[t].n}" style="cursor:pointer" opacity="${dim ? .2 : 1}"><title>${r[0]}</title><circle cx="${r[1]}" cy="${r[2]}" r="${R * 1.35}" fill="transparent"/><circle cx="${r[1]}" cy="${r[2]}" r="${R}" fill="${tc(t)}" stroke="${on ? "var(--hot)" : "var(--deep)"}" stroke-width="${(on ? 4 : 2) * k}"/><text x="${r[1]}" y="${r[2] + 5 * k}" text-anchor="middle" font-size="${15 * k}" font-weight="600" fill="var(--deep)" font-family="var(--cond)" pointer-events="none">${mark(t)}</text></g>`); }));
  const g = R + 4 * k;
  /* the goal of a mission from turn 1, if the plan has no pin there */
  D.first.forEach(m => { if (m.i < 0 || pinned.has(m.i)) return; const r = D.land[m.i]; if (!inside(r)) return; lab.block(r[1] - R, r[2] - R, r[1] + R, r[2] + R);
    out.push(`<g data-dot="${m.i}" tabindex="0" role="button" aria-label="${r[0]}, goal of a mission from turn 1" style="cursor:pointer"><title>${r[0]}: ${strip(m.n)}</title><circle cx="${r[1]}" cy="${r[2]}" r="${R * 1.35}" fill="transparent"/><circle cx="${r[1]}" cy="${r[2]}" r="${R * .9}" fill="var(--deep)" stroke="var(--hot)" stroke-width="${(at.dot === m.i ? 4 : 2.5) * k}"/><text x="${r[1]}" y="${r[2] + 5.5 * k}" text-anchor="middle" font-size="${16 * k}" font-weight="700" fill="var(--hot)" font-family="var(--cond)" pointer-events="none">!</text></g>`);
    if (at.dot !== m.i) lab.put(r[1], r[2], g, g, r[0], small ? 13 : 15, "var(--hot)", ["r", "b", "t", "l", "br", "tr"]); });
  D.places.map((p, i) => [p, i]).sort((a, b) => (at.place === b[1]) - (at.place === a[1]) || order.indexOf(a[0].t) - order.indexOf(b[0].t)).forEach(([p, i]) => p.pins.forEach(([li, t], n) => { const r = D.land[li]; if (!inside(r) || !fitsPin(p, [li, t]) || (n && at.place !== i && k > .75)) return;
    lab.put(r[1], r[2], g, g, r[0], small ? 13 : 15, "var(--ink)", [p.side, "r", "l", "t", "b", "tl", "tr", "bl", "br"]); }));
  D.areas.forEach(([n, x, y]) => { for (const d of [0, -1.3, 1.3, -2.6, 2.6]) if (lab.put(x, y + d * 20 * k, 0, 0, n, small ? 14 : 18, "var(--mute)", ["b"])) break; });
  if (at.dot >= 0) { const r = D.land[at.dot], w = D.first.some(m => m.i === at.dot) ? g : 10 * k; if (inside(r)) lab.put(r[1], r[2], w, w, r[0], 15, "var(--ink)", ["r", "l", "t", "b"]); }
  /* close up there is room for the name of every settlement */
  if (k < .62 && !F.t && !F.k) D.land.forEach((r, i) => { if (inside(r) && !pinned.has(i) && i !== at.dot && fitsLand(r)) lab.put(r[1], r[2], 6 * k, 6 * k, r[0], small ? 11 : 13, "var(--soft)", ["r", "l", "t", "b"]); });
  svg.innerHTML = out.join("") + lab.out.join("");
  const p = D.places[at.place], r = D.land[at.dot];
  $("#landcard").innerHTML = p ? `<div><div class="tierhead" style="--c:${tc(p.t)}"><span class="no">${mark(p.t)}</span><div><h3>${p.n.replace(/ \(.*/, "")}</h3><b>${D.tiers[p.t].n}</b></div></div>${placeWhy(p)}</div><div>${facts(p)}</div>` : `<div><h3>${r[0]}</h3><p class="soft">Not in the plan of this playbook. These are the facts from the game.</p>${D.first.filter(m => m.i === at.dot).map(m => `<dl class="dw"><div><dt>Mission from turn 1</dt><dd><a class="link" href="#first-${m.id}">${m.n}</a>. Reward: ${m.r.join(", ")}.</dd></div></dl>`).join("")}</div><div>${facts({ pins: [[at.dot]] })}<dl class="kv"><dt>Province</dt><dd>${r[9]}</dd></dl></div>`;
}
function drawFilters() {
  const b = (g, v, t, more = "") => `<button data-filter="${g}" data-v="${v}" aria-pressed="${F[g] === v}" ${more}>${t}</button>`, dot = c => `<i class="dot" style="--c:var(--fit${c})"></i>`;
  $("#filters").innerHTML = `<div><b>Tier</b><div class="pills" id="tierkey">${Object.entries(D.tiers).filter(([t]) => D.places.some(p => p.pins.some(x => x[1] === t))).map(([t, v]) => b("t", t, `<i>${mark(t)}</i>${v.n}`, `style="--c:${v.c}"`)).join("")}</div></div>
  <div><b>Reason</b><div class="pills">${Object.entries(D.kinds).filter(([k]) => D.places.some(p => p.v.some(v => v[0] === k))).map(([k, n]) => b("k", k, n)).join("")}</div></div>
  <div><b>Climate</b><div class="pills">${["Suitable", "Unsuitable", "Uninhabitable"].map((n, i) => b("c", String(i), dot(i) + n)).join("")}</div></div>
  <div><b>Walls</b><div class="pills">${b("w", "1", "Possible")}${b("w", "0", "Never")}</div></div>`;
  const n = D.places.filter(p => { const ok = fitsPlace(p); $("#place-" + D.places.indexOf(p)).hidden = !ok; return ok; }).length;
  $$("#places .tier").forEach(t => t.hidden = !$$(".fold", t).some(f => !f.hidden));
  $("#fitcount").innerHTML = filtering() ? `${n} of ${D.places.length} fit the filters. <button class="plainlink" data-filter="">Clear the filters</button>` : `${D.places.length} rows. The filters under the map work on this list too.`;
}
/* whole sentences: a full stop, a space and a capital. Brackets stay together */
const sentences = t => t.split(/(?<=\.) (?=[A-Z])/);
/* a risk and a "what if" look the same: the sign, what to do, what to give up, why */
const caseBox = (c, k, n) => `<div class="casebox" id="${k}-${slug(c.h)}"><h4>${c.h}</h4><dl class="dw"><div><dt>First sign</dt><dd>${c.sign}</dd></div><div><dt>Do</dt><dd>${c.p}</dd></div>${c.x ? `<div><dt>Give up</dt><dd>${c.x}</dd></div>` : ""}<div class="y"><dt>Why</dt><dd>${c.why || c.w}</dd></div>${c.f ? `<div><dt>From the game files</dt><dd>${c.f}</dd></div>` : ""}</dl></div>`;
/* the airship: five frames from left to right, and under each the compartments it opens. A row opens for what it does */
function shipPlan() {
  const f = D.air.f, end = f.length + 2;
  return `<p class="soft shipwhy"><b>${D.air.when}.</b> ${D.air.w}</p><div class="air"><div class="airhead"><span></span>${f.map(([n, g, p], i) => `<div><span class="no">${i + 1}</span><h3>${n}</h3><small>${g ? `${g} gold, ${p} growth points` : "You have it on turn 1"}</small></div>`).join("")}</div>
  ${D.air.r.map(r => `<details class="airrow"><summary><b>${r.l}</b>${r.c.map(([n, k, x, g], i) => `<span style="grid-column:${k + 2}/${i + 1 < r.c.length ? r.c[i + 1][1] + 2 : end}" data-l="${f[k][0]}"><i>${n}</i><small>${g} gold${x ? `, <em>${x}</em>` : ""}</small></span>`).join("")}</summary><p>${r.w}</p></details>`).join("")}</div><p class="soft sm shipnote">A box starts under the frame that opens it and ends where the next step replaces it. Tap a row to read what it does. Prices before any discount.</p>`;
}
function drawTech() {
  const n = D.tech.filter(t => has("techDone", slug(t.n))).length, nx = D.tech.find(t => !has("techDone", slug(t.n)));
  $("#techcount").innerHTML = `<b>${n} of ${D.tech.length} researched.</b> ${nx ? `Next: ${nx.n}.` : "The list is done."}`;
  D.tech.forEach(t => { const e = document.getElementById("tech-" + slug(t.n)); e.classList.toggle("dn", has("techDone", slug(t.n))); e.classList.toggle("nx", t === nx); $(".check", e).checked = has("techDone", slug(t.n)); });
}
function empire() {
  $("#p-empire").innerHTML = title("empire", "Empire", "What to take, what to sell, what to build, and why.", [["empire-places", "Map of the land"], ...(D.ship.length ? [["empire-airship", D.w.shiptab]] : []), ["empire-buildings", "Buildings"], ["empire-tech", "Technologies"], ["empire-mechanics", "Mechanics"], ["empire-defence", "When things go wrong"], ["empire-guard", "Who guards home"], ...(D.friends.length ? [["empire-friends", "Friends"]] : [])])
  + `<section class="band" id="empire-places"><div class="wrap"><header class="head"><h2>Which land to hold, and which to leave</h2><p>Real positions from the campaign map. Every dot is a settlement, a line means the two regions touch. Few lines means few ways in. The orange line is the way through the three acts. Drag to move the map. Zoom with the wheel, two fingers or the buttons.</p></header>
  <div class="seg views" id="views"></div><div class="field" id="empire-map"><div><div class="mapbox"><svg id="land" class="cammap" tabindex="0" role="group" aria-label="Map of the settlements. Arrow keys move it, plus and minus zoom."></svg>${camButtons("land")}</div><div class="tools" id="filters"></div><p class="soft sm mapnote">Climate, owners and walls: game files, patch ${D.meta.patch}. Positions, borders and resources: <a class="link" href="https://twdatabase.com/map" target="_blank" rel="noopener">TW Database</a>, patch 9.0.4. The tiers are a judgement, not a measurement.${D.first.some(m => m.i >= 0 && inPlan(m.i) < 0) ? " An orange circle with ! is the goal of a mission from turn 1." : ""}</p></div><aside class="insp" id="landcard" aria-live="polite"></aside></div>
  <div class="listhead"><h3>All of them, by value</h3><p class="soft" id="fitcount" aria-live="polite"></p></div><div id="places"></div></div></section>`
  + (D.ship.length ? band("empire-airship", D.w.ship, D.w.shiptext, D.air ? shipPlan() : `<div class="ladder">${D.ship.map(b => `<div class="rung"><div><h3>${b.n}</h3><small>${b.when}</small></div><p>${b.w}</p></div>`).join("")}</div>`, 1) : "")
  + band("empire-buildings", "Buildings on the ground", "", `<div class="ladder">${D.build.map(b => `<div class="rung"><div><h3>${b.n}</h3><small>${b.where}. ${b.when}</small></div><p>${b.w}</p></div>`).join("")}</div>`)
  + band("empire-tech", "Technologies, in order", "Tick a technology when it is researched. After the list, take what your enemies ask for.", `<p class="soft" id="techcount"></p>${aside("tech")}<div class="cols c2 tech" id="tech">${half(D.tech).map((h, k) => `<ol>${h.map((t, i) => `<li><label class="techrow" id="tech-${slug(t.n)}"><b>${i + 1 + k * Math.ceil(D.tech.length / 2)}</b>${tick("techDone", slug(t.n), strip(t.n))}<div>${t.g ? `<span class="lab">${t.g}</span>` : ""}<h4>${t.n}</h4>${t.w || t.g == null ? `<p>${t.w}</p>` : ""}</div></label></li>`).join("")}</ol>`).join("")}</div>`, 1)
  + band("empire-mechanics", "How the mechanics work", "", D.mech.map(m => fold("mech-" + slug(m.h), m.h, "", `<p>${m.p}</p>`)).join(""))
  + band("empire-defence", "When things go wrong", "Campaigns are random. Find the case that fits. The signs tell you early, the answers tell you what to do and what to give up.", D.trouble.map(t => { const n = t.r.length + t.c.length, one = t.r.length ? D.risks[t.r[0]] : D.whatif[t.c[0]];
    return fold("trouble-" + slug(t.h), t.h, `First sign: ${strip(one.sign)}`, t.r.map(i => caseBox(D.risks[i], "risk", n)).join("") + t.c.map(i => caseBox(D.whatif[i], "case", n)).join("")); }).join(""), 1)
  + band("empire-guard", "Who guards home", "", (D.holding.length ? `<div>${table("holding", ["Holding army", "When", "Where", "Units", "Recruitment", "Upkeep", "Job", "Why"], D.holding.map(h => [h.n, h.t, h.at, h.u, h.g[0], h.g[1], h.p, `${h.w}${h.f ? ` <span class="warn">From the game files: ${h.f}</span>` : ""}`]))}</div><p class="soft sm" style="margin-top:8px">Gold at base prices, before any discount.</p>` : "") + `<h3 class="gap">Walls and garrisons</h3><ul class="lines plain guard">${sentences(D.garrison).map(t => `<li><p>${t}</p></li>`).join("")}</ul>`)
  + (D.friends.length ? band("empire-friends", "Friends who can become enemies", "Lore makes them friends, a campaign can change that: a treaty breaks, an ally drags you into his war, or you want their land.", D.friends.map(c => `<details class="fold" id="friend-${slug(c.n)}"><summary><div><h3>${c.n}</h3><small>First sign: ${c.s}</small></div><span class="tag worth ${/^Never/.test(c.v) ? "never" : /^Yes/.test(c.v) ? "yes" : ""}">${/^Never/.test(c.v) ? "Never attack" : /^Yes/.test(c.v) ? "Worth attacking" : "Depends"}</span></summary><div class="in"><dl class="dw"><div><dt>How it happens</dt><dd>${c.h}</dd></div><div><dt>What to do</dt><dd>${c.p}</dd></div><div><dt>What you lose</dt><dd>${c.l}</dd></div><div><dt>What you gain</dt><dd>${c.g}</dd></div><div class="y"><dt>Is it worth it?</dt><dd>${c.v}. ${c.w}</dd></div>${c.f ? `<div><dt>From the game files</dt><dd>${c.f}</dd></div>` : ""}</dl></div></details>`).join("") + (D.friendnote ? `<p class="soft" style="margin-top:16px;max-width:150ch">${D.friendnote}</p>` : "")) : "");
  const row = p => { const i = D.places.indexOf(p); return `<details class="fold hold" id="place-${i}" style="--c:${tc(p.t)}"><summary><span class="no">${mark(p.t)}</span><div><h3>${p.n}</h3><small>${p.v[0][1]}</small></div></summary><div class="in">${placeBody(p)}<button class="btn" data-pin="${i}">Show on the map</button></div></details>`; };
  camera("land", () => D.views[innerWidth < 760 ? 1 : 0].slice(1), [Math.min(...xs) - 15, Math.min(...ys) - 15, Math.max(...xs) + 15, Math.max(...ys) + 15], 130, landMap);
  drawTech();
  $("#places").innerHTML = Object.entries(D.tiers).map(([k, t]) => { const ps = D.places.filter(p => p.t === k); return ps.length ? `<section class="tier" style="--c:${tc(k)}"><h4>${k === "-" ? "" : k + ": "}${t.n}</h4><div class="rowgrid">${ps.map(row).join("")}</div></section>` : ""; }).join("");
  drawFilters();
}

/* ---------- page 7: lore ---------- */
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
  ...D.armies.flatMap(a => a.u.map(u => [u.n, `${a.n}: ${u.job}`, "battle-army", a.id])), ...D.skills.concat(...D.variants.map(v => v.rows.map(r => ({ ...r, v: v.id })))).map(s => [s.n, `Skill, ${s.l} line, rank ${s.r}${s.v ? ", build " + bld(s.v).n : ""}. ${s.why}`, "sk-" + s.r, , s.v && s.v + "||"]),
  ...D.heroes.flatMap(h => [[h.n, h.job, "hero-" + slug(baseName(h.n))], ...h.s.map(s => [s[0], `Skill of ${h.n}, ${s[1]}`, "hero-" + slug(baseName(h.n))])]), ...D.gear.flatMap(g => g.s.map(s => [s.i, `${g.n}, ${s.slot}. ${s.w}`, g.n === D.meta.lord ? "lord-gear" : g.n === "Banners for units" ? "battle-banners" : "hero-" + slug(g.n.split(" or ")[0])])),
  ...D.kit.map(k => [k.i, `Gear of ${k.n}, ${k.slot}. ${k.w}`, "hero-" + slug(k.who)]),
  ...D.levels.flatMap(l => l.s.map(s => [s.n, `Skill of ${l.n}, rank ${s.a}. ${s.w}`, "hero-" + slug(l.who)])), ...D.traits.map(t => [t.t, `Trait for beating ${t.n}. ${t.e}`, "lord-traits"]), ...D.badges.map(b => [b.n, `Badge. ${b.goal}`, "goal-" + b.id]), ...D.adv.flatMap(a => [[a.n, `Adventure, ${a.price} for ${a.units}`, a.id], ...a.m.map(m => [m[1], `${a.n}. Gives: ${m[2]}`, a.id])]),
  ...D.places.map((p, i) => [p.n, `${D.tiers[p.t].n}. ${p.do ? p.do + ". " : ""}${p.w}`, "place-" + i]), ...D.ship.map(b => [b.n, `${D.w.shiptab}. ${b.w}`, "empire-airship"]), ...D.build.map(b => [b.n, `Building, ${b.where}. ${b.w}`, "empire-buildings"]), ...D.tech.map(t => [t.n, `Technology. ${t.w}`, "tech-" + slug(t.n)]),
  ...D.mech.map(m => [m.h, m.p, "mech-" + slug(m.h)]), ...D.risks.map(r => [r.h, r.p, "risk-" + slug(r.h)]), ...D.drills.map(d => [d.h, d.p, "drill-" + slug(d.h)]), ...D.abil.map(a => [a.n, `Ability, ${a.who}. ${a.p}`, "battle-abilities"]), ...D.armies.flatMap(a => a.swaps.map(x => { const b = D.builds.find(b => stageOf(b, a.id)), l = t => t.map(([n, c]) => c + " " + n).join(", "); return ["Against " + x.r, `${a.n}: ${x.v ? VERDICT[x.v] + ". " + x.c : x.o.length ? `out ${l(x.o)}, in ${l(x.i)}` : "no advice yet"}`, "battle-army", , `${b.id}|${stageOf(b, a.id)}|${x.r}`]; })), ...D.builds.map(b => [b.n, `Build of ${b.lord}. ${b.f || b.w}`, sideOf(b.leg) + "-build", , b.id + "||"]), ...D.holding.map(h => [h.n, `Holding army. ${h.p}`, "empire-guard"]), ...D.whatif.map(c => [c.h, c.p, "case-" + slug(c.h)]), ...D.friends.map(c => [c.n, `Friend who can become an enemy. ${c.p}`, "friend-" + slug(c.n)]), ...D.never.map(n => [n.h, n.p, "overview-never"]), ...D.bars.map(b => [b.s, b.p, "overview-plan"]),
  ...D.first.map(m => [m.n, `Mission from turn 1. ${m.g}. Reward: ${m.r.join(", ")}`, "first-" + m.id]), ...D.words.map(([w, m]) => [w, `Word. ${m}`, "word-" + slug(w)]), ...D.trouble.map(t => [t.h, "When things go wrong. " + [...t.r.map(i => D.risks[i].h), ...t.c.map(i => D.whatif[i].h)].join(". "), "trouble-" + slug(t.h)]),
  ...Object.entries(D.foes).map(([n, f]) => { const b = D.builds.find(b => stageOf(b, f.a)); return [n + ", late", `Enemy. Kill first: ${f.k}. Hurts you most: ${f.h} Can bring: ${f.b}. ${f.w}`, "battle-army", , `${b.id}|${stageOf(b, f.a)}|${n}`]; }),
  ...Object.entries(D.guns).filter(([n]) => !/ \(/.test(n)).flatMap(([n, l]) => l.map(([u, m]) => { const a = D.armies.filter(a => a.swaps.some(x => x.r === n)).pop(), b = D.builds.find(b => stageOf(b, a.id)); return [u, `Enemy unit of ${n}, shoots ${m} m.`, "battle-reach", , `${b.id}|${stageOf(b, a.id)}|${n}`]; }))
].map(r => ({ n: strip(r[0]), t: strip(r[1]), go: r[2], a: r[3], p: r[4] }));
/* a word also finds its other form: "tanks" finds "tank", "slayer" finds "Slayers" */
const stem = w => w.length > 3 ? w.replace(/(?<!s)s$/, "") : w;
/* the part of a text around the first word that was found, with the words marked */
function snippet(t, ws) {
  const low = t.toLowerCase(), i = Math.min(...ws.map(w => low.indexOf(w)).filter(i => i >= 0), t.length), from = i < 100 || i === t.length ? 0 : t.lastIndexOf(" ", i - 45) + 1, cut = t.slice(from, from + 150), e = x => x.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  return (from ? "... " : "") + e(cut).replace(new RegExp(ws.map(w => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/&/g, "&amp;")).join("|"), "gi"), m => `<mark>${m}</mark>`) + (from + 150 < t.length ? "..." : "");
}
function search() {
  const words = $("#q").value.toLowerCase().split(/\s+/).filter(Boolean).map(stem), seen = new Set();
  const hits = words.length ? INDEX.map(x => { const n = x.n.toLowerCase(), all = n + " " + x.t.toLowerCase(); return words.every(w => all.includes(w)) ? [words.every(w => n.includes(w)) ? (n.startsWith(words[0]) ? 0 : 1) : 2, x] : 0; }).filter(Boolean).sort((a, b) => a[0] - b[0]).filter(([, x]) => { const k = x.n + x.go + (x.p || ""); return !seen.has(k) && seen.add(k); }).slice(0, 40) : [];
  $("#res").innerHTML = hits.length ? hits.map(([, x]) => `<button data-go="${x.go}" ${x.a ? `data-army="${x.a}"` : ""} ${x.p ? `data-to="${x.p}"` : ""}><b>${x.n}</b><small>${snippet(x.t, words)}</small></button>`).join("") : `<p class="soft" style="padding:14px">${words.length ? "Nothing found. Try one word of the in-game name." : "Type a name from the game: a skill, a unit, an enemy, a building, a settlement, or a word such as Chevron."}</p>`;
}

/* ---------- moving around ---------- */
const PAGES = ["overview", "battle", "lord", "command", "goals", "empire", "lore"];
const OWN = [["sk-", "lord"], ["goal-", "goals"], ["adv", "goals"], ["place-", "empire"], ["mech-", "empire"], ["risk-", "empire"], ["drill-", "battle"], ["case-", "empire"], ["friend-", "empire"], ["trouble-", "empire"], ["tech-", "empire"], ["word-", "battle"], ["first-", "goals"]];
const MOVED = { "empire-whatif": "empire-defence" };      /* parts of an older page that now stand elsewhere */
let booted = 0, cur = "";
/* where a lord or hero stands: with the builds on the page now, or with another build, which is then chosen */
function heroId(s) {
  const l = [chosen(true), chosen(false), ...D.builds].filter(Boolean), b = l.find(b => heroesOf(b).some(h => slug(h.n) === s)) || l.find(b => slug(b.lord) === s);
  if (!b) return document.getElementById("command-hero-" + s) ? "command-hero-" + s : "command"; const page = sideOf(b.leg);
  if (chosen(b.leg) !== b) { S[b.leg ? "legend" : "generic"] = b.id; save(); drawBuild(b.leg); }
  return slug(b.lord) === s ? page + "-skills" : `${page}-hero-${s}`;
}
function go(id, push = true) {
  id = MOVED[id] || id || "overview";
  if (/^(lord-|command-)?hero-/.test(id) && !document.getElementById(id)) id = heroId(id.replace(/^(lord-|command-)?hero-/, ""));
  const page = PAGES.find(p => id === p || id.startsWith(p + "-")) || (OWN.find(o => id.startsWith(o[0])) || [])[1] || "overview";
  const fresh = page !== cur; cur = page; if (fresh || id !== "empire-map") small();
  $$(".page").forEach(p => p.classList.toggle("on", p.id === "p-" + page)); document.documentElement.dataset.page = page;
  $$(".nav a").forEach(a => a.hash === "#" + page ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current"));
  document.title = `${$("#h-" + page).textContent}: ${D.meta.lord} playbook`;
  try { if (push && location.hash !== "#" + id) history.pushState(null, "", "#" + id); } catch (e) { /* a preview inside another page has no address of its own */ }
  const el = id === page ? null : document.getElementById(id);
  if (page === "empire" && fresh) cams.land.fit();
  if (page === "battle" && fresh) cams.map.fit();
  if (!el) { if (fresh) scrollTo(0, 0); return spy(); }
  if (el.hidden && id.startsWith("place-")) { for (const x in F) F[x] = ""; drawFilters(); landMap(); }
  for (let d = el; d; d = d.parentElement) if (d.tagName === "DETAILS") d.open = true;
  const y = el.getBoundingClientRect().top + scrollY - 118;
  scrollTo({ top: Math.max(0, y), behavior: fresh || calm.matches ? "auto" : "smooth" });
  if (page === "empire") landMap();
  if (/^(sk|lord-hero|command-hero|goal|adv\d|place|mech|risk|drill|case|friend|trouble|tech|word|first)/.test(id)) { el.classList.remove("flash"); void el.offsetWidth; el.classList.add("flash"); }
  spy();
}
function spy() { const links = $$(".page.on .sub a"); let on = links[0]; links.forEach(a => { const e = document.getElementById(a.hash.slice(1)); if (e && e.getBoundingClientRect().top < 170) on = a; }); links.forEach(a => a === on ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current")); if (cur === "battle" && barUp !== null && barUp !== choosing()) drawBar(); }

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
function redraw() { status(); plan(); shelf(); lord(); command(); pick(S.build); drawGoals(); drawTech(); lore(); }

/* a drag on a map is not a tap on what lies under the pointer */
document.addEventListener("click", e => { if (dragged) { e.stopPropagation(); e.preventDefault(); dragged = false; } }, true);
document.addEventListener("click", e => {
  const t = e.target, q = s => t.closest(s), tip = $("#tip");
  const u = q("[data-u]");
  if (u) { e.preventDefault(); e.stopPropagation(); const r = u.getBoundingClientRect(), open = !tip.hidden && tip.dataset.for === u.dataset.u + r.top; tip.hidden = open; if (!open) { tip.dataset.for = u.dataset.u + r.top; tip.textContent = D.groups[u.dataset.u]; tip.style.top = r.bottom + scrollY + 6 + "px"; tip.style.left = Math.max(8, Math.min(r.left, innerWidth - 330)) + "px"; } return; }
  const wd = q("[data-w]");
  if (wd) { const r = wd.getBoundingClientRect(), open = !tip.hidden && tip.dataset.for === wd.dataset.w; tip.hidden = open; if (!open) { tip.dataset.for = wd.dataset.w; tip.textContent = D.words.find(w => w[0] === wd.dataset.w)[1]; tip.style.top = r.bottom + scrollY + 6 + "px"; tip.style.left = Math.max(8, Math.min(r.left, innerWidth - 330)) + "px"; } return; }
  tip.hidden = true;
  const st = q("[data-step]");
  if (st) { const up = !st.dataset.step.endsWith("-1"); if (st.dataset.step.startsWith("turn")) setTurn(S.turn + (up ? 1 : -1)); else { setRank(rank() + (up ? 1 : -1)); drawSkills(); picked = -1; save(); status(); plan(); shelf(); } centre(); return; }
  const bar = q("[data-bar]"); if (bar) { picked = picked === +bar.dataset.bar ? -1 : +bar.dataset.bar; plan(); return; }
  const sky = q("#sky"); if (sky) { const r = sky.getBoundingClientRect(); setTurn(Math.max(1, Math.min(D.meta.maxTurn, Math.round((e.clientX - r.left) / r.width * (D.meta.maxTurn - 1)) + 1))); return; }
  if (q(".stat[data-set]")) { e.preventDefault(); go("overview-plan"); const i = $("#turnout"); i.focus({ preventScroll: true }); i.select(); return; }
  const g = q("[data-goal]"); if (g) return go("goal-" + g.dataset.goal);
  const b = q("[data-badge]"); if (b) return setBadge(b.dataset.badge, !has("badges", b.dataset.badge));
  const go1 = q("[data-go]"); if (go1) { if (go1.dataset.army) chooseArmy(go1.dataset.army); if (go1.dataset.to) pick(...go1.dataset.to.split("|")); $("#find").close(); return go(go1.dataset.go); }
  const pk = q("[data-pick]"); if (pk) { pick(...pk.dataset.pick.split("|")); if (pk.hash) { e.preventDefault(); go(pk.hash.slice(1)); } else { const again = $(`${pk.closest("#choose") ? "#choose" : "#p-" + cur} [data-pick="${pk.dataset.pick}"]`); if (again) again.focus({ preventScroll: true }); } return; }
  const ar = q("[data-army]"); if (ar) { chooseArmy(ar.dataset.army); if (ar.hash) { e.preventDefault(); go(ar.hash.slice(1)); } return; }
  const cb = q("[data-cam]"); if (cb) { const c = cams[cb.dataset.cam], d = cb.dataset.do; d === "big" ? large(cb.dataset.cam) : d === "home" ? c.home() : c.zoom(d === "in" ? .65 : 1 / .65); return; }
  const un = q("[data-unit]"); if (un) { const id = un.dataset.unit, add = FIELD.many || e.shiftKey || e.ctrlKey || e.metaKey, on = picks.has(id); if (add) on ? picks.delete(id) : picks.add(id); else picks = new Set(on && picks.size === 1 ? [] : [id]); FIELD.step = -1; drawField(); return; }
  const wh = q("[data-who]"); if (wh) { picks = new Set(placeRows()[+wh.dataset.who].ids); FIELD.step = -1; drawField(); $("#map").scrollIntoView({ block: "center", behavior: calm.matches ? "auto" : "smooth" }); return; }
  const only1 = q("[data-only]"); if (only1) { picks = new Set(idsOf(+only1.dataset.only)); FIELD.step = -1; drawField(); return; }
  const gr = q("[data-group]"); if (gr) { const l = groupIds(gr.dataset.group); if (FIELD.many && l.length) { const full = l.every(i => picks.has(i)); l.forEach(i => full ? picks.delete(i) : picks.add(i)); } else picks = new Set(l); FIELD.step = -1; drawField(); return; }
  const cg = q("[data-ctrl]"); if (cg) { picks = new Set(ctrlIds(+cg.dataset.ctrl)); FIELD.step = -1; drawField(); $("#map").scrollIntoView({ block: "center", behavior: calm.matches ? "auto" : "smooth" }); return; }
  const vd = q("[data-verdict]"); if (vd) { if (vd.dataset.verdict === "*") everyone = !everyone; else verdict = verdict === vd.dataset.verdict ? "" : vd.dataset.verdict; return drawAbil(); }
  const bs = q("[data-bstep]"); if (bs) return battleStep(+bs.dataset.bstep);
  const fv = q("[data-fview]"); if (fv) return cams.map.to(fview(fv.dataset.fview));
  const ac = q("[data-arcs]"); if (ac) { FIELD.arcs = ac.dataset.arcs; return drawField(); }
  const tg = q("[data-tog]"); if (tg) { FIELD[tg.dataset.tog] = !FIELD[tg.dataset.tog]; return drawField(); }
  const av = q("[data-aura]"); if (av) { FIELD.aura[av.dataset.of] = +av.dataset.aura; FIELD.auras = true; return drawField(); }
  const j = q("[data-jump]"); if (j) return go(j.dataset.jump);
  const pin = q("[data-pin]"); if (pin) { at = { place: +pin.dataset.pin }; const r = D.land[D.places[at.place].pins[0][0]]; if (pin.tagName === "BUTTON") cams.land.show(r[1], r[2]); landMap(); if (pin.tagName !== "g" && !$(".field.big")) go("empire-map"); return; }
  const dot = q("[data-dot]"); if (dot) { at = { dot: +dot.dataset.dot }; if (dot.tagName === "BUTTON") { cams.land.show(D.land[at.dot][1], D.land[at.dot][2]); landMap(); go("empire-map"); } else landMap(); return; }
  const vw = q("[data-view]"); if (vw) { cams.land.to(D.views[vw.dataset.view].slice(1)); return; }
  const tr = q("[data-filter]"); if (tr) { const { filter: g, v } = tr.dataset; if (g) F[g] = F[g] === v ? "" : v; else for (const x in F) F[x] = ""; drawFilters(); landMap(); return; }
  const act = q("[data-act]");
  if (act) { const a = act.dataset.act;
    if (a === "hidetoast") $("#toast").hidden = true;
    if (a === "tores" || a === "tochoose") { const el = a === "tochoose" ? $("#battle-army") : facing ? $("#swapbox") : $("#armyhead"); scrollTo({ top: Math.max(0, el.getBoundingClientRect().top + scrollY - 118), behavior: calm.matches ? "auto" : "smooth" }); }
    if (a === "backup") { const text = JSON.stringify(S); ask(`<h2>Your progress</h2><p class="soft">Keep this text. On another device choose "Load progress" and paste it.</p><textarea readonly rows="5" style="width:100%;background:var(--deepsheet);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:10px">${text.replace(/</g, "&lt;")}</textarea><div class="seg"><button data-act="copy">Copy</button><button data-close>Close</button></div>`); }
    if (a === "copy") { const x = $("#askin textarea"); x.select(); (navigator.clipboard ? navigator.clipboard.writeText(x.value) : Promise.reject()).catch(() => document.execCommand("copy")).finally(() => act.textContent = "Copied"); }
    if (a === "restore") ask(`<h2>Load progress</h2><p class="soft">Paste the text you copied. It replaces the progress in this browser.</p><textarea rows="5" id="paste" style="width:100%;background:var(--deepsheet);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:10px"></textarea><p class="warn" id="pastebad" hidden>This is not a progress text from this page.</p><div class="seg"><button data-act="load">Load</button><button data-close>Close</button></div>`);
    if (a === "load") { try { const x = JSON.parse($("#paste").value); if (!x || !Array.isArray(x.checked)) throw 0; S = take(x); settle(); save(); $("#ask").close(); redraw(); } catch (x) { $("#pastebad").hidden = false; } }
    if (a === "reset") ask(`<h2>Clear all progress?</h2><p>Turn, ranks, badges, missions, technologies and traits go back to the start. This cannot be undone.</p><div class="seg"><button data-act="reallyreset">Clear everything</button><button data-close>Keep it</button></div>`);
    if (a === "reallyreset") { S = { ...take(), legend: "main", build: "main", generic: S.generic }; settle(); save(); $("#ask").close(); redraw(); centre(); }
    return; }
  if (q("#opensearch")) { $("#find").showModal(); $("#q").focus(); search(); return; }
  if (q("[data-close]")) return q("dialog").close();
  if (t.tagName === "DIALOG") return t.close();
  const a = q('a[href^="#"]'); if (a) { e.preventDefault(); go(a.hash.slice(1)); }
});
document.addEventListener("change", e => {
  if (e.target.id === "foe") { FIELD.foe = e.target.value; if (FIELD.foe && foeGuns().find(r => r.n === FIELD.foe).m > 200) return cams.map.to(fview(2)); return drawField(); }
  if (e.target.id === "turnout") { setTurn(e.target.value); centre(); return; }
  if (e.target.id === "rankout") { setRank(Math.max(1, Math.min(50, Math.round(+e.target.value) || 1))); save(); drawSkills(); status(); shelf(); return; }
  const c = e.target; if (!c.matches(".check")) return;
  if (c.dataset.lv) { const k = c.dataset.lv; S.ranks[k] = c.checked ? Math.max(pathRank(k), +c.dataset.b) : +c.dataset.a - 1; if (S.ranks[k] <= 1) delete S.ranks[k]; save();      /* a tick takes every rank before it along */
    $$(`[data-lv="${k}"]`).forEach(x => { x.checked = pathRank(k) >= +x.dataset.b; x.closest("li").classList.toggle("dn", x.checked); }); $$(`[data-lvnote="${k}"]`).forEach(x => x.innerHTML = pathNote(D.levels.find(l => pathKey(l) === k))); return; }
  if (c.dataset.sk) { const r = +c.dataset.sk; setRank(c.checked ? Math.max(rank(), r) : r - 1); save(); drawSkills(); status(); shelf(); return; }
  if (c.dataset.f === "badges") return setBadge(c.dataset.id, c.checked);
  flip(c.dataset.f, c.dataset.id, c.checked);
  if (c.dataset.f === "missions") { const a = D.adv.find(a => c.dataset.id.startsWith(a.id + "-")); flip("advDone", a.id, a.m.every((_, j) => has("missions", a.id + "-" + j))); save(); drawGoals(); const again = $(`[data-id="${c.dataset.id}"]`); if (again) again.focus({ preventScroll: true }); return; }
  save(); if (c.dataset.f === "techDone") drawTech(); const l = c.closest(".trait,.firstm"); if (l) l.classList.toggle("dn", c.checked);
});
/* the strip of the turns: a mouse can drag the airship, the arrow keys move it turn by turn */
document.addEventListener("pointerdown", e => { const sky = e.target.closest && e.target.closest("#sky"); if (!sky || e.pointerType !== "mouse" || e.button) return; const move = m => { const r = $("#sky").getBoundingClientRect(), t = Math.max(1, Math.min(D.meta.maxTurn, Math.round((m.clientX - r.left) / r.width * (D.meta.maxTurn - 1)) + 1)); if (t !== S.turn) setTurn(t); }; const end = () => { removeEventListener("pointermove", move); removeEventListener("pointerup", end); }; addEventListener("pointermove", move); addEventListener("pointerup", end); });
document.addEventListener("keydown", e => { if (e.target.id !== "sky") return; const d = { ArrowLeft: -1, ArrowDown: -1, ArrowRight: 1, ArrowUp: 1, PageDown: -10, PageUp: 10 }[e.key]; if (!d) return; e.preventDefault(); setTurn(Math.min(D.meta.maxTurn, S.turn + d)); centre(); $("#sky").focus({ preventScroll: true }); });
document.addEventListener("focusin", e => { if (e.target.matches("#turnout,#rankout")) e.target.select(); });
$("#q").addEventListener("input", search);
document.addEventListener("keydown", e => { if (e.key === "/" && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); $("#opensearch").click(); } if (e.key === "Escape") $("#tip").hidden = true; });
addEventListener("resize", () => { if (cur === "empire") cams.land.fit(); if (cur === "battle") cams.map.fit(); });
addEventListener("keydown", e => { if (e.key === "Escape" && !$("dialog[open]")) small(); });
document.addEventListener("keydown", e => { if ((e.key === "Enter" || e.key === " ") && e.target.matches && e.target.matches("g[data-pin],g[data-dot]")) { e.preventDefault(); const pin = "pin" in e.target.dataset, i = pin ? e.target.dataset.pin : e.target.dataset.dot; at = pin ? { place: +i } : { dot: +i }; landMap(); const n = $(`g[data-${pin ? "pin" : "dot"}="${i}"]`); if (n) n.focus(); } });
addEventListener("popstate", () => go(location.hash.slice(1), false));
addEventListener("scroll", () => { lastScroll = performance.now(); requestAnimationFrame(spy); }, { passive: true });

/* an older save knows finished adventures but no single missions */
D.adv.forEach(a => { if (has("advDone", a.id)) a.m.forEach((_, j) => flip("missions", a.id + "-" + j, true)); });
overview(); battle(); lord(); command(); goals(); empire(); lore(); status(); plan(); shelf(); booted = 1;
go(location.hash.slice(1), false); centre();
