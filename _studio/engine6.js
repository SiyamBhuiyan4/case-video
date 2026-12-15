// Documentary engine v2: real photos, paper boards the camera travels across, satellite fly-ins, highlighted sources.
// No drawn people and no cartoon scenery. render(t) is a pure function of time.
(() => {
const W = 1920, H = 1080, TAU = Math.PI * 2;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k); return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const out = k => 1 - Math.pow(1 - clamp(k), 3);
const back = k => { k = clamp(k) - 1; return 1 + 2.7 * k * k * k + 1.7 * k * k; };
const rnd = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const RED = '#d0171f', PAPER = '#ece4d2', INK = '#141211', GOLD = '#ffc94d', DIM = 'rgba(236,228,210,0.62)', BLUE = '#6fa8ff';
const SANS = '"Avenir Next Condensed", "Helvetica Neue", sans-serif', SERIF = 'Georgia, serif', MONO = '"American Typewriter", "Courier New", monospace';
let ctx, main, ep, img = {}, soft = {}, src = {}, maps = {}, grain, wood, prevCanvas, prevKey = null;
const sfx = new Map();
const sound = (kind, t) => sfx.set(`${kind}@${t.toFixed(2)}`, [kind, t]);

const load = p => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('missing ' + p)); i.src = p; });
const canv = (w, h) => Object.assign(document.createElement('canvas'), { width: w, height: h });
const blurred = (im, px) => { const c = canv(im.width, im.height), g = c.getContext('2d'); g.filter = `blur(${px}px)`; g.drawImage(im, 0, 0); return c; };
function rowsOf(rects) {
  const rows = [];
  rects.forEach(([x, y, w, h]) => { const r = rows.find(q => Math.abs(q.y - y) < 14);
    if (r) { const x1 = Math.max(r.x + r.w, x + w); r.x = Math.min(r.x, x); r.w = x1 - r.x; } else rows.push({ x, y, w, h }); });
  return rows;
}

// ---------- basics ----------
function text(s, x, y, size, color, font = SANS, weight = 700, align = 'center') {
  ctx.font = `${weight} ${size}px ${font}`; ctx.textAlign = align; ctx.textBaseline = 'middle'; ctx.fillStyle = color; ctx.fillText(s, x, y);
}
const wrap = (s, size, font, weight, max) => { ctx.font = `${weight} ${size}px ${font}`; const lines = ['']; s.split(' ').forEach(w => { const c = (lines.at(-1) + ' ' + w).trim(); if (ctx.measureText(c).width > max && lines.at(-1)) lines.push(w); else lines[lines.length - 1] = c; }); return lines; };
function type(t, t0, s, x, y, size, color, o = {}) {
  const cps = o.cps || 26, n = Math.floor((t - t0) * cps);
  sound('type:' + Math.round(s.length / cps * 10), t0);
  if (n <= 0) return;
  ctx.font = `${o.weight || 400} ${size}px ${o.font || MONO}`;
  const max = o.max || W - 120; let w = ctx.measureText(s).width;
  if (w > max) { size *= max / w; ctx.font = `${o.weight || 400} ${size}px ${o.font || MONO}`; w = max; }
  ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  const x0 = o.left ? x : x - w / 2, part = s.slice(0, n);
  if (o.plate) { ctx.fillStyle = o.plate; ctx.fillRect(x0 - 22, y - size * 0.76, ctx.measureText(part).width + 48, size * 1.52); }
  ctx.fillStyle = color; ctx.fillText(part, x0, y);
  if (o.cur !== false && n < s.length + cps && Math.floor(t * 3) % 2 === 0) { ctx.fillStyle = RED; ctx.fillRect(x0 + ctx.measureText(part).width + 6, y - size * 0.44, size * 0.4, size * 0.88); }
}
function stamp(t, t0, s, x, y, size, rot = -0.1) {
  sound('hit', t0);
  const k = t - t0; if (k <= 0) return;
  const sc = 1 + (1 - out(k / 0.18)) * 1.5;
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc); ctx.globalAlpha = clamp(k / 0.1);
  ctx.font = `800 ${size}px ${SANS}`; const w = ctx.measureText(s).width + 56;
  ctx.fillStyle = 'rgba(236,228,210,0.95)'; ctx.fillRect(-w / 2, -size * 0.7, w, size * 1.4);
  ctx.strokeStyle = RED; ctx.lineWidth = 8; ctx.strokeRect(-w / 2, -size * 0.7, w, size * 1.4);
  text(s, 0, 4, size, RED, SANS, 800); ctx.restore();
}
const credit = () => {};
function dark(t, tone = '#110f0e') {
  ctx.fillStyle = tone; ctx.fillRect(0, 0, W, H);
  const g = ctx.createRadialGradient(W / 2 + Math.sin(t * 0.3) * 260, 420, 80, W / 2, 500, 1100);
  g.addColorStop(0, 'rgba(120,60,40,0.28)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 46; i++) { const x = (rnd(i) * W + t * (8 + rnd(i + 9) * 16)) % W, y = (rnd(i + 3) * H - t * (6 + rnd(i + 5) * 10) + H * 40) % H; ctx.fillStyle = `rgba(236,228,210,${0.05 + rnd(i + 7) * 0.12})`; ctx.beginPath(); ctx.arc(x, y, 1.2 + rnd(i + 2) * 2.2, 0, TAU); ctx.fill(); }
}
function drawPin(x, y) {
  ctx.fillStyle = 'rgba(0,0,0,0.35)'; ctx.beginPath(); ctx.arc(x + 5, y + 8, 13, 0, TAU); ctx.fill();
  ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(x, y, 14, 0, TAU); ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,0.6)'; ctx.beginPath(); ctx.arc(x - 4, y - 5, 4, 0, TAU); ctx.fill();
}
function underline(rows, p, lw) {
  let left = rows.reduce((n, r) => n + r.w, 0) * clamp(p);
  ctx.strokeStyle = RED; ctx.lineWidth = lw; ctx.lineCap = 'round';
  rows.forEach(r => { const w = Math.min(r.w, left); left -= w; if (w <= 0) return; ctx.beginPath();
    for (let x = 0; x <= w; x += 10) { const y = r.y + r.h + lw * 0.6 + Math.sin(x / (lw * 8)) * lw * 0.35; x ? ctx.lineTo(r.x + x, y) : ctx.moveTo(r.x, y); } ctx.stroke(); });
}
function focus(page, soft, rows, a, o) {
  const x0 = Math.min(...rows.map(r => r.x)), x1 = Math.max(...rows.map(r => r.x + r.w));
  const y0 = Math.min(...rows.map(r => r.y)), y1 = Math.max(...rows.map(r => r.y + r.h));
  const z = ease((a - o.zoomAt) / 1.3);
  const s = lerp(o.s0, Math.min(o.fill / (x1 - x0), 560 / (y1 - y0), o.sMax), z) * (1 + 0.015 * clamp(a / 8));
  const cx = lerp(o.cx0, (x0 + x1) / 2, z), cy = lerp(o.cy0, (y0 + y1) / 2, z);
  ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(s, s); ctx.translate(-cx, -cy);
  ctx.drawImage(page, 0, 0);
  const b = clamp((a - o.zoomAt - 0.7) / 0.8);
  if (b > 0) {
    ctx.globalAlpha = b; ctx.drawImage(soft, 0, 0); ctx.fillStyle = 'rgba(18,15,13,0.45)'; ctx.fillRect(0, 0, page.width, page.height); ctx.globalAlpha = 1;
    const pad = 12 / s;
    ctx.save(); ctx.beginPath(); rows.forEach(r => ctx.rect(r.x - pad, r.y - pad * 0.6, r.w + pad * 2, r.h + pad * 1.6)); ctx.clip(); ctx.drawImage(page, 0, 0); ctx.restore();
  }
  underline(rows, ease((a - o.zoomAt - 1.5) / 1.6), 7 / s);
  ctx.restore();
}
function header(t, t0, tag, s) {
  ctx.fillStyle = INK; ctx.fillRect(0, 0, W, 100); ctx.fillStyle = RED; ctx.fillRect(0, 100, W * ease((t - t0) / 0.9), 6);
  text(tag, 52, 52, 36, RED, SANS, 800, 'left');
  type(t, t0 + 0.2, s, 290, 52, 32, PAPER, { left: true, cps: 48, max: 1560 });
}

const shotTimes = (s, c) => (s.shots || []).map(([i, off]) => (c.at[i] ?? c.t0) + off);

async function init(canvas, data) {
  main = canvas; ctx = canvas.getContext('2d'); ep = data;
  for (const [k, p] of Object.entries(ep.images)) img[k] = await load(ep.base + p);
  if (ep.scenes.some(s => s.k === 'map')) {
    ep.geo = await (await fetch('maps/index.json')).json();
    const need = new Set(ep.scenes.filter(s => s.k === 'map').flatMap(s => s.pins.map(p => p[0]).concat(s.from_ || [])));
    const layers = [ep.geo.base, ...[...need].flatMap(k => ep.geo.places[k].levels)];
    for (const l of layers) maps[l.file] = feather(await load('maps/' + l.file), l === ep.geo.base ? 0 : 90);
  }
  for (const s of ep.scenes) if (s.id && !src[s.id]) {
    const page = await load(`${ep.base}sources/${s.id}.png`), meta = await (await fetch(`${ep.base}sources/${s.id}.json`)).json();
    src[s.id] = { page, soft: blurred(page, 9), rows: rowsOf(meta.rects.map(r => r.map(v => v * meta.scale))) };
  }
  for (const s of ep.scenes) if (s.k === 'doc') { const im = img[s.img]; s.soft = blurred(im, Math.max(5, im.width / 170)); }
  for (const [k, im] of Object.entries(img)) { const c = canv(960, 540), g = c.getContext('2d'), s = Math.max(960 / im.width, 540 / im.height) * 1.08;
    g.filter = 'blur(3.5px) saturate(0.75)'; g.drawImage(im, 480 - im.width * s / 2, 270 - im.height * s / 2, im.width * s, im.height * s); soft[k] = c; }
  grain = canv(256, 256); let g = grain.getContext('2d'); const d = g.createImageData(256, 256);
  let n = 7; for (let i = 0; i < d.data.length; i += 4) { n = (n * 16807) % 2147483647; d.data[i] = d.data[i + 1] = d.data[i + 2] = n % 255; d.data[i + 3] = 11; }
  g.putImageData(d, 0, 0);
  wood = canv(2400, 1600); g = wood.getContext('2d'); g.fillStyle = '#1c140f'; g.fillRect(0, 0, 2400, 1600);
  for (let i = 0; i < 2600; i++) { g.strokeStyle = rnd(i) > 0.5 ? 'rgba(150,108,70,0.10)' : 'rgba(0,0,0,0.22)'; g.lineWidth = 1 + rnd(i + 3) * 4; const y = rnd(i + 1) * 1600, x = rnd(i + 2) * 2400; g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + 140, y + (rnd(i + 4) - 0.5) * 18, x + 280, y + (rnd(i + 5) - 0.5) * 18, x + 420, y); g.stroke(); }
  prevCanvas = canv(W, H);
}
function feather(im, m) {
  if (!m) return im;
  const c = canv(im.width, im.height), g = c.getContext('2d'); g.drawImage(im, 0, 0); g.globalCompositeOperation = 'destination-out';
  for (const [x0, y0, x1, y1, rx, ry, rw, rh] of [[0, 0, m, 0, 0, 0, m, im.height], [im.width, 0, im.width - m, 0, im.width - m, 0, m, im.height], [0, 0, 0, m, 0, 0, im.width, m], [0, im.height, 0, im.height - m, 0, im.height - m, im.width, m]]) {
    const gr = g.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, '#000'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(rx, ry, rw, rh); }
  return c;
}
const dueAt = (c, i, n, first, step) => c.at.length >= n ? c.at[i] : c.t0 + first + i * Math.min(step, Math.max(0.3, c.dur - first - 0.8) / n);
// a real photograph, slowly moving, graded and darkened so text reads on top of it
function backdrop(t, k, key, shade = 0.6, sharp = false) {
  ctx.fillStyle = '#0d0b0a'; ctx.fillRect(0, 0, W, H);
  if (!key) return;
  const im = sharp ? img[key] : soft[key], dir = (key.length % 2) ? 1 : -1, s = Math.max(W / im.width, H / im.height) * (1.08 + 0.011 * Math.min(k, 14));
  ctx.drawImage(im, W / 2 - im.width * s / 2 + dir * (k * 7 - 30), H / 2 - im.height * s / 2 - k * 2, im.width * s, im.height * s);
  ctx.fillStyle = `rgba(12,10,9,${shade})`; ctx.fillRect(0, 0, W, H);
  const bx = ((t * 60) % 3400) - 900, g = ctx.createLinearGradient(bx, 0, bx + 700, 300); g.addColorStop(0, 'rgba(255,190,120,0)'); g.addColorStop(0.5, 'rgba(255,190,120,0.07)'); g.addColorStop(1, 'rgba(255,190,120,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function frameBox(im, cx, cy, maxW, maxH, k) {
  const s = Math.min(maxW / im.width, maxH / im.height), w = im.width * s, h = im.height * s, a = out(k / 0.7);
  ctx.save(); ctx.globalAlpha = a; ctx.translate(cx, cy + (1 - a) * 50);
  ctx.shadowColor = 'rgba(0,0,0,0.75)'; ctx.shadowBlur = 60; ctx.shadowOffsetY = 26; ctx.fillStyle = PAPER; ctx.fillRect(-w / 2 - 10, -h / 2 - 10, w + 20, h + 20); ctx.shadowColor = 'transparent';
  ctx.drawImage(im, -w / 2, -h / 2, w, h); ctx.restore();
  return { x: cx - w / 2, y: cy - h / 2, w, h };
}

// ---------- the paper board ----------
const PW = 760, PH = 900;
const paperPos = i => [i * 1010, (i % 2 ? 95 : -60) + (rnd(i + 21) - 0.5) * 60];
function fit(label, max, maxH) { let size = 90, rows; do { rows = wrap(label, size, MONO, 400, max); size -= 2; } while ((rows.length * size * 1.28 > maxH || rows.some(r => (ctx.font = `400 ${size}px ${MONO}`, ctx.measureText(r).width > max))) && size > 30); return [rows, size]; }
function paper(it, i, t, due, ghost) {
  ctx.shadowColor = 'rgba(0,0,0,0.65)'; ctx.shadowBlur = 50; ctx.shadowOffsetY = 24; ctx.fillStyle = '#efe8d8'; ctx.fillRect(-PW / 2, -PH / 2, PW, PH); ctx.shadowColor = 'transparent';
  ctx.fillStyle = 'rgba(120,90,50,0.07)'; for (let j = 0; j < 60; j++) ctx.fillRect(-PW / 2 + rnd(i * 90 + j) * PW, -PH / 2 + rnd(i * 70 + j + 5) * PH, 2 + rnd(j) * 5, 2 + rnd(j + 1) * 5);
  if (ghost) { ctx.fillStyle = 'rgba(60,50,40,0.18)'; for (let j = 0; j < 15; j++) ctx.fillRect(-PW / 2 + 70, -PH / 2 + 110 + j * 48, (PW - 140) * (0.5 + rnd(i * 31 + j) * 0.5), 14); return; }
  ctx.fillStyle = RED; ctx.fillRect(-PW / 2 + 60, -PH / 2 + 62, 96, 8); text(String(i + 1 + (it.n0 || 0)).padStart(2, '0'), -PW / 2 + 60, -PH / 2 + 118, 56, '#7a1f1c', SANS, 800, 'left');
  const has = it.img && img[it.img];
  if (has) { const im = img[it.img], bw = PW - 120, bh = 420, s = Math.max(bw / im.width, bh / im.height); ctx.save(); ctx.beginPath(); ctx.rect(-bw / 2, -PH / 2 + 170, bw, bh); ctx.clip(); ctx.drawImage(im, -im.width * s / 2, -PH / 2 + 170 + bh / 2 - im.height * s / 2, im.width * s, im.height * s); ctx.restore(); }
  const [rows, size] = fit(it.label, PW - 130, has ? 200 : 470);
  const y0 = has ? 250 : -((rows.length - 1) * size * 1.28) / 2 + 40;
  let t0 = due + 0.45; const cps = Math.max(30, it.label.length / 1.4);
  rows.forEach((r, j) => { type(t, t0, r, -PW / 2 + 68, y0 + j * size * 1.28, size, INK, { left: true, cps, max: PW - 130, cur: false }); t0 += r.length / cps; });
  const u = ease((t - t0 - 0.1) / 0.7); if (u > 0) { ctx.strokeStyle = RED; ctx.lineWidth = 9; ctx.lineCap = 'round'; const yy = y0 + (rows.length - 1) * size * 1.28 + size * 0.75; ctx.beginPath(); ctx.moveTo(-PW / 2 + 68, yy); ctx.quadraticCurveTo(-PW / 2 + 68 + 180 * u, yy + 10, -PW / 2 + 68 + 420 * u, yy - 4); ctx.stroke(); }
}
function board(s, c) {
  s.items.forEach(it => it.n0 = s.n0 || 0);
  const n = s.items.length, due = s.items.map((_, i) => i ? dueAt(c, i, n, 0.5, 2.2) : c.t0 + 0.15);
  let cur = 0; due.forEach((d, i) => { if (c.t >= d) cur = i; });
  const m = ease((c.t - due[cur]) / 1.0), a = paperPos(Math.max(0, cur - 1)), b = paperPos(cur);
  const endAt = Math.max(due[n - 1] + 2.6, c.t0 + c.dur - 2.6), wide = n > 1 && c.dur - (due[n - 1] - c.t0) > 3.4 ? ease((c.t - endAt) / 1.4) : 0;
  const all = [(paperPos(0)[0] + paperPos(n - 1)[0]) / 2, 0], zAll = Math.min(0.92, 1780 / ((n - 1) * 1010 + PW + 120));
  const fx = lerp(lerp(a[0], b[0], m), all[0], wide), fy = lerp(lerp(a[1], b[1], m), all[1], wide);
  const hop = cur ? Math.sin(Math.PI * clamp((c.t - due[cur]) / 1.0)) * 0.22 : 0;
  const z = lerp(0.9 - hop * 0.7 + 0.01 * clamp(c.t - due[cur], 0, 8), zAll, wide);
  ctx.save(); ctx.translate(W / 2, H / 2 - 10); ctx.scale(z, z); ctx.rotate((rnd(cur + 2) - 0.5) * 0.018 * (1 - wide)); ctx.translate(-fx, -fy);
  for (let x = Math.floor((fx - 2400 / z) / 2400) * 2400; x < fx + 2400 / z; x += 2400) for (let y = -2400; y < 1700; y += 1600) ctx.drawImage(wood, x, y);
  for (let i = -2; i < n + 2; i++) { const [px] = paperPos(i); for (const d of [-1, 1]) { ctx.save(); ctx.translate(px + 500 + (rnd(i + d * 9) - 0.5) * 300, d * (760 + rnd(i * 3 + d) * 160)); ctx.rotate((rnd(i * 7 + d) - 0.5) * 0.5); paper({}, i * 2 + d + 9, c.t, 0, true); ctx.restore(); } }
  for (let i = 1; i < n; i++) { const p = ease((c.t - due[i]) / 0.8); if (p <= 0) continue; const u = paperPos(i - 1), v = paperPos(i);
    ctx.strokeStyle = 'rgba(196,22,30,0.9)'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(u[0], u[1] - PH / 2 + 28); ctx.quadraticCurveTo((u[0] + v[0]) / 2, Math.max(u[1], v[1]) - PH / 2 + 130, lerp(u[0], v[0], p), lerp(u[1], v[1], p) - PH / 2 + 28); ctx.stroke(); }
  s.items.forEach((it, i) => { const [x, y] = paperPos(i); ctx.save(); ctx.translate(x, y); ctx.rotate((rnd(i + 11) - 0.5) * 0.06);
    paper(it, i, c.t, due[i], c.t < due[i]); if (c.t >= due[i]) { drawPin(0, -PH / 2 + 28); sound(it.img ? 'shutter' : 'paper', due[i]); } ctx.restore(); });
  ctx.restore();
  const g = ctx.createRadialGradient(W / 2, H / 2, 360, W / 2, H / 2, 1180); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.66)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  if (s.title) { ctx.font = `800 40px ${SANS}`; const w = ctx.measureText(s.title.toUpperCase()).width, p = out((c.k - 0.2) / 0.5); ctx.fillStyle = RED; ctx.fillRect(0, 46, (w + 110) * p, 74); if (p > 0.9) text(s.title.toUpperCase(), 56, 85, 40, '#fff', SANS, 800, 'left'); }
}

// ---------- satellite fly-in ----------
const merc = (lat, lon) => [(lon + 180) / 360 * 256, (1 - Math.asinh(Math.tan(lat * Math.PI / 180)) / Math.PI) / 2 * 256];
function map(s, c) {
  const P = k => ep.geo.places[k], W0 = k => merc(P(k).lat, P(k).lon);
  const focus = s.focus, to = W0(focus), from = s.from_ && s.from_ !== focus ? W0(s.from_) : null;
  const flight = Math.min(4.2, Math.max(2.2, c.dur * 0.55)), a = ease(c.k / flight), zEnd = s.zoom || 10.6;
  let cam, Z;
  if (from) { const dist = Math.hypot(to[0] - from[0], to[1] - from[1]), zMid = Math.min(zEnd - 0.6, Math.log2(900 / Math.max(0.2, dist)));
    cam = [lerp(from[0], to[0], ease((a - 0.12) / 0.76)), lerp(from[1], to[1], ease((a - 0.12) / 0.76))];
    Z = a < 0.5 ? lerp(zEnd, zMid, ease(a * 2)) : lerp(zMid, zEnd, ease(a * 2 - 1)); }
  else { const start = merc(39.5, -98); const b = 1 - Math.pow(1 - a, 2.2); Z = lerp(4.35, zEnd, a); cam = [lerp(start[0], to[0], b), lerp(start[1], to[1], b)]; }
  Z += 0.035 * Math.max(0, c.k - flight);
  const S = 2 ** Z, sx = x => W / 2 + (x - cam[0]) * S, sy = y => H / 2 + (y - cam[1]) * S;
  ctx.fillStyle = '#0a1018'; ctx.fillRect(0, 0, W, H);
  const layers = [ep.geo.base, ...[...new Set([s.from_, ...s.pins.map(p => p[0])].filter(Boolean))].flatMap(k => P(k).levels)].sort((p, q) => p.z - q.z);
  for (const l of layers) { const k = 2 ** (Z - l.z), alpha = l.z === 5 ? 1 : clamp((Z - (l.z - 1.9)) / 0.8); if (alpha <= 0) continue;
    const x = sx(l.x0 * 256 / 2 ** l.z), y = sy(l.y0 * 256 / 2 ** l.z), w = l.w * k, h = l.h * k; if (x > W || y > H || x + w < 0 || y + h < 0) continue;
    ctx.globalAlpha = alpha; ctx.drawImage(maps[l.file], x, y, w, h); ctx.globalAlpha = 1; }
  ctx.fillStyle = 'rgba(8,14,26,0.30)'; ctx.fillRect(0, 0, W, H);
  if (from) { const p = ease((a - 0.1) / 0.8), mx = (from[0] + to[0]) / 2, my = (from[1] + to[1]) / 2 - Math.hypot(to[0] - from[0], to[1] - from[1]) * 0.22;
    ctx.strokeStyle = '#ff3b30'; ctx.lineWidth = 7; ctx.setLineDash([22, 14]); ctx.lineDashOffset = -c.t * 30; ctx.shadowColor = '#ff3b30'; ctx.shadowBlur = 16; ctx.beginPath();
    for (let q = 0; q <= p + 0.001; q += 0.02) { const u = 1 - q, x = u * u * from[0] + 2 * u * q * mx + q * q * to[0], y = u * u * from[1] + 2 * u * q * my + q * q * to[1]; q ? ctx.lineTo(sx(x), sy(y)) : ctx.moveTo(sx(x), sy(y)); } ctx.stroke(); ctx.setLineDash([]); ctx.shadowBlur = 0; }
  sound('whoosh', c.t0 + 0.2);
  s.pins.forEach(([key, label, note, left]) => {
    const main_ = key === focus, t0 = main_ ? c.t0 + flight - 0.5 : c.t0 + 0.2, k = c.t - t0; if (k <= 0) return; if (main_) sound('pin', t0);
    const [wx, wy] = W0(key), x = sx(wx), y = sy(wy); if (x < -200 || x > W + 200 || y < -100 || y > H + 100) return;
    for (let r = 0; r < 2; r++) { const ring = (k * 0.6 + r * 0.5) % 1; ctx.strokeStyle = `rgba(255,70,60,${0.9 * (1 - ring)})`; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(x, y, 12 + ring * 90, 0, TAU); ctx.stroke(); }
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(x, y, 14, 0, TAU); ctx.fill(); ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(x, y, 9, 0, TAU); ctx.fill();
    const p = out((k - 0.25) / 0.5); if (!label || p <= 0) return;
    ctx.font = `800 58px ${SANS}`; const w1 = ctx.measureText(label).width; ctx.font = `400 30px ${MONO}`; const w = Math.max(w1, ctx.measureText(note || '').width) + 56;
    const lx = left ? x - 90 : x + 90, x0 = left ? lx - w : lx, y0 = y - 190;
    ctx.strokeStyle = '#fff'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(lerp(x, lx, p), lerp(y, y0 + 130, p)); ctx.stroke();
    ctx.fillStyle = 'rgba(12,10,9,0.92)'; ctx.fillRect(x0, y0, w * p, note ? 130 : 92); ctx.fillStyle = RED; ctx.fillRect(x0, y0, 8, note ? 130 : 92);
    if (p > 0.92) { text(label, x0 + 30, y0 + 46, 58, '#fff', SANS, 800, 'left'); if (note) text(note, x0 + 30, y0 + 101, 30, '#ffb3ad', MONO, 400, 'left'); } });
  if (s.date) type(c.t, c.t0 + 0.4, s.date, W / 2, 88, 54, PAPER, { plate: RED });
  text('Imagery: U.S. Geological Survey', W - 30, 24, 20, 'rgba(255,255,255,0.7)', SANS, 500, 'right');
}

const SCENES = {
  map, board,
  // numbered points over a real photograph
  points(s, c) {
    backdrop(c.t, c.k, s.bg, 0.3, true);
    const g = ctx.createLinearGradient(0, 0, W, 0); g.addColorStop(0, 'rgba(10,8,7,0.94)'); g.addColorStop(0.55, 'rgba(10,8,7,0.78)'); g.addColorStop(1, 'rgba(10,8,7,0.15)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    const n = s.items.length, gap = Math.min(178, 640 / n), y0 = 560 - (n - 1) * gap / 2, due = s.items.map((_, i) => i ? dueAt(c, i, n, 0.5, 2.0) : c.t0 + 0.2);
    let cur = 0; due.forEach((d, i) => { if (c.t >= d) cur = i; });
    if (s.title) { const p = out(c.k / 0.6); ctx.fillStyle = RED; ctx.fillRect(130, y0 - gap * 0.5 - 92, 110 * p, 8); ctx.globalAlpha = p; text(s.title.toUpperCase(), 130, y0 - gap * 0.5 - 46, 44, GOLD, SANS, 800, 'left'); ctx.globalAlpha = 1; }
    s.items.forEach((it, i) => { const k = c.t - due[i]; if (k < 0) return; sound('pin', due[i]);
      const a = out(k / 0.5), y = y0 + i * gap, on = i === cur, x = 130 - (1 - a) * 90;
      ctx.save(); ctx.globalAlpha = a * (on ? 1 : 0.55); ctx.fillStyle = on ? RED : 'rgba(236,228,210,0.35)'; ctx.fillRect(x, y - 44, 8, 88);
      text(String(i + 1 + (s.n0 || 0)).padStart(2, '0'), x + 36, y, 48, on ? '#ff5248' : PAPER, SANS, 800, 'left');
      let size = 66; ctx.font = `800 ${size}px ${SANS}`; const w = ctx.measureText(it.label).width; if (w > 1320) size *= 1320 / w;
      ctx.shadowColor = '#000'; ctx.shadowBlur = 18; text(it.label, x + 136, y + 2, size, '#fff', SANS, 800, 'left'); ctx.restore(); });
  },
  // the opening line, taken from a source
  hook(s, c) {
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
    const q = src[s.id], cut = s.len * 0.56;
    if (c.k < cut) {
      ctx.save(); ctx.globalAlpha = out(c.k / 0.35);
      focus(q.page, q.soft, q.rows, c.k * 1.55, { zoomAt: 0.25, s0: 1.0, cx0: (q.rows[0].x + q.rows[0].w / 2), cy0: q.rows[0].y - 60, fill: 1650, sMax: 3.0 }); ctx.restore();
      ctx.fillStyle = 'rgba(0,0,0,0.92)'; ctx.fillRect(0, 0, W, 110); ctx.fillRect(0, H - 110, W, 110);
      type(c.t, c.t0 + 0.2, s.pub, W / 2, 58, 34, GOLD, { cps: 60 });
      sound('hit', c.t0 + 0.02); sound('marker', c.t0 + 1.2);
    } else {
      const k = c.k - cut, t0 = c.t0 + cut; backdrop(c.t, k, s.bg, 0.8); sound('hit', t0 + 0.02);
      const rows = wrap(s.quote, 96, SANS, 800, 1560), gap = 122, y0 = 500 - (rows.length - 1) * gap / 2;
      rows.forEach((r, i) => { const a = out((k - i * 0.22) / 0.4); ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, y0 + i * gap + (1 - a) * 40); ctx.scale(1 + 0.012 * k, 1 + 0.012 * k); ctx.shadowColor = '#000'; ctx.shadowBlur = 30; text(r, 0, 0, 96, i === rows.length - 1 ? '#ff5248' : '#fff', SANS, 800); ctx.restore(); });
      type(c.t, t0 + 0.9, s.who, W / 2, y0 + rows.length * gap + 30, 36, DIM, { cps: 60 });
    }
    sound('heart', c.t0 + 0.6); sound('riser', c.t0 + s.len - 1.0);
  },
  title(s, c) {
    backdrop(c.t, c.k, s.bg, 0.7); const p = ease(c.k / 1.0);
    ctx.fillStyle = RED; ctx.fillRect(W / 2 - 340 * p, 640, 680 * p, 7);
    ctx.save(); ctx.globalAlpha = out(c.k / 0.7); const z = 1.06 - 0.06 * out(c.k / 2.5); ctx.translate(W / 2, 520); ctx.scale(z, z); ctx.shadowColor = '#000'; ctx.shadowBlur = 36; text(s.title.toUpperCase(), 0, 0, 120, '#fff', SANS, 800); ctx.restore();
    type(c.t, c.t0 + 0.9, s.sub || '', W / 2, 730, 36, DIM, { cps: 46 });
    sound('hit', c.t0 + 0.05);
  },
  big(s, c) {
    backdrop(c.t, c.k, s.bg, 0.68);
    const n = s.lines.length, size = Math.min(s.size || 104, 120), gap = size * 1.34, y0 = 520 - (n - 1) * gap / 2;
    s.lines.forEach((l, i) => { const t0 = dueAt(c, i, n, 0.25, 1.1), k = c.t - t0; if (k < 0) return; sound(i === s.red ? 'hit' : 'whoosh', t0);
      const a = out(k / 0.5); let sz = size; ctx.font = `800 ${sz}px ${SANS}`; const w = ctx.measureText(l).width; if (w > 1700) sz *= 1700 / w;
      ctx.save(); ctx.beginPath(); ctx.rect(0, y0 + i * gap - sz * 0.75, W, sz * 1.5); ctx.clip(); ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = 26;
      text(l, W / 2, y0 + i * gap + (1 - a) * sz * 1.2, sz, i === s.red ? '#ff5248' : '#fff', SANS, 800); ctx.restore(); });
    if (s.sub) type(c.t, c.at[n] ?? c.t0 + Math.min(1 + n, c.dur * 0.6), s.sub, W / 2, y0 + n * gap + 10, 40, DIM, { cps: 40 });
  },
  // a place or a moment at night: real photograph, date, short lines; a gunshot is only a flash, darkness and the sound
  scene(s, c) {
    backdrop(c.t, c.k, s.bg, 0.55);
    ctx.fillStyle = 'rgba(10,18,40,0.5)'; ctx.fillRect(0, 0, W, H);
    const shots = shotTimes(s, c);
    if (s.date) type(c.t, c.t0 + 0.3, s.date, W / 2, 130, 58, PAPER, { plate: RED });
    (s.cap || []).forEach((l, i) => { const due = dueAt(c, i, s.cap.length, 1, 2), next = s.cap[i + 1] ? dueAt(c, i + 1, s.cap.length, 1, 2) : 1e9; if (c.t >= due && c.t < next) type(c.t, due, l, W / 2, 540, 62, PAPER, { plate: 'rgba(12,10,9,0.9)' }); });
    shots.forEach(a => { sound('shot', a); const d = c.t - a; if (d < 0) return; if (d < 0.07) { ctx.fillStyle = 'rgba(255,240,215,0.9)'; ctx.fillRect(0, 0, W, H); } else if (d < 1.1) { ctx.fillStyle = `rgba(0,0,0,${0.92 * (1 - Math.max(0, d - 0.55) / 0.55)})`; ctx.fillRect(0, 0, W, H); } });
  },
  counter(s, c) {
    backdrop(c.t, c.k, s.bg, 0.76);
    const n = s.items.length;
    s.items.forEach(([num, label], i) => { const t0 = dueAt(c, i, n, 0.3, 1.2), k = c.t - t0; if (k < 0) return; sound('hit', t0);
      const x = W / 2 + (i - (n - 1) / 2) * (1700 / n), v = Math.round(num * out(k / 1.1));
      ctx.save(); ctx.globalAlpha = out(k / 0.3); ctx.shadowColor = '#000'; ctx.shadowBlur = 30; text(String(v) + (s.plus && i === s.plus - 1 ? '+' : ''), x, 480, 250, i % 2 ? '#fff' : '#ff5248', SANS, 800);
      ctx.fillStyle = GOLD; ctx.fillRect(x - 100 * out(k / 0.6), 630, 200 * out(k / 0.6), 6);
      wrap(label, 44, SANS, 700, 1500 / n).forEach((r, j) => text(r, x, 696 + j * 52, 44, '#fff', SANS, 700)); ctx.restore(); });
    if (s.title) type(c.t, c.t0 + 0.2, s.title, W / 2, 200, 54, GOLD);
  },
  photo(s, c) {
    backdrop(c.t, c.k, s.bg || s.img, 0.72);
    const side = !!s.side, z = 1 + 0.022 * Math.min(c.k, 12);
    ctx.save(); ctx.translate(side ? 640 : W / 2, 500); ctx.scale(z, z); ctx.translate(side ? -640 : -W / 2, -500);
    const box = frameBox(img[s.img], side ? 640 : W / 2, s.cap ? 450 : 500, side ? 820 : 1440, s.cap ? 700 : 820, c.k);
    if (s.circle) { const p = ease((c.k - 1.2) / 1.4), [fx, fy, rx, ry] = s.circle;
      if (p > 0) { ctx.strokeStyle = RED; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.ellipse(box.x + fx * box.w, box.y + fy * box.h, rx * box.w, ry * box.h, -0.06, -1.2, -1.2 + TAU * 1.04 * p); ctx.stroke(); sound('marker', c.t0 + 1.2); } }
    ctx.restore(); sound('shutter', c.t0 + 0.05);
    if (side) s.side.forEach((l, i) => type(c.t, dueAt(c, i, s.side.length, 0.8, 1.4), l, 1220, 380 + i * 110, i ? 46 : 62, i ? PAPER : '#ff5248', { left: true, max: 640 }));
    (s.cap || []).forEach((l, i) => type(c.t, dueAt(c, i, s.cap.length, 0.8, 1.6), l, W / 2, 864 + i * 70, 38, PAPER, { plate: i ? RED : INK, cps: 36 }));
    (s.stamps || []).forEach((l, i) => stamp(c.t, dueAt(c, i, s.stamps.length, 1.6, 1.2), l, i % 2 ? 1580 : 350, 170 + i * 120, 58, i % 2 ? 0.07 : -0.08));
  },
  doc(s, c) {
    const im = img[s.img]; backdrop(c.t, c.k, null);
    const rows = rowsOf(s.marks.map(([x0, y0, x1, y1]) => [x0 * im.width, y0 * im.height, (x1 - x0) * im.width, (y1 - y0) * im.height]));
    const s0 = Math.min(1500 / im.width, 860 / im.height), z = s.zoomAt ?? Math.min(2.2, c.dur * 0.25);
    focus(im, s.soft, rows, c.k, { zoomAt: z, s0, cx0: im.width / 2, cy0: im.height / 2, fill: 1500, sMax: s0 * 2.6 });
    header(c.t, c.t0, 'EVIDENCE', s.title); sound('paper', c.t0 + 0.05); sound('marker', c.t0 + z + 1.5);
  },
  source(s, c) {
    const q = src[s.id];
    ctx.fillStyle = '#14110f'; ctx.fillRect(0, 0, W, H);
    focus(q.page, q.soft, q.rows, c.k * Math.max(1, 4.8 / c.dur), { zoomAt: 0.7, s0: 0.74, cx0: 760, cy0: Math.max(520, q.rows[0].y - 160), fill: 1500, sMax: 2.3 });
    header(c.t, c.t0, 'SOURCE', s.pub); sound('paper', c.t0 + 0.05); sound('marker', c.t0 + 2.2 / Math.max(1, 4.8 / c.dur));
  },
  quote(s, c) {
    backdrop(c.t, c.k, s.bg, 0.78);
    let size = 66, rows = wrap(s.text, size, MONO, 400, 1500); while (rows.length * size * 1.5 > 520) rows = wrap(s.text, --size, MONO, 400, 1500);
    text('“', 170, 280, 260, RED, SERIF, 700);
    let t0 = c.t0 + 0.4; const cps = Math.max(22, s.text.length / Math.max(2, c.dur - 2.2));
    rows.forEach((r, i) => { type(c.t, t0, r, 220, 490 - (rows.length - 1) * size * 0.75 + i * size * 1.5, size, PAPER, { left: true, cps, max: 1600 }); t0 += r.length / cps; });
    type(c.t, c.t0 + 1.2, s.who, 220, 850, 34, GOLD, { left: true, cps: 44 });
  },
  timeline(s, c) {
    backdrop(c.t, c.k, s.bg, 0.82); type(c.t, c.t0 + 0.2, s.title, W / 2, 130, 58, GOLD);
    const n = s.items.length, y = 520, gapx = 1540 / Math.max(1, n - 1), x = i => 190 + i * gapx;
    const due = s.items.map((_, i) => dueAt(c, i, n, 0.8, 1.4));
    let cur = 0; due.forEach((d, i) => { if (c.t >= d) cur = i; });
    ctx.fillStyle = 'rgba(236,228,210,0.25)'; ctx.fillRect(130, y - 3, 1660, 6);
    const head = lerp(x(Math.max(0, cur - 1)), x(cur), ease((c.t - due[cur]) / 0.7)); ctx.fillStyle = RED; ctx.shadowColor = RED; ctx.shadowBlur = 20; ctx.fillRect(130, y - 5, head - 130, 10); ctx.shadowBlur = 0;
    s.items.forEach(([d, l], i) => { const k = c.t - due[i]; if (k <= 0) return; sound('pin', due[i]); const up = i % 2 === 0, a = out(k / 0.4);
      ctx.fillStyle = i === cur ? GOLD : RED; ctx.beginPath(); ctx.arc(x(i), y, 20 * back(a), 0, TAU); ctx.fill(); ctx.fillRect(x(i) - 2, up ? y - 110 * a : y, 4, 110 * a);
      type(c.t, due[i] + 0.1, d, x(i), up ? y - 240 : y + 160, 42, '#ff7b74', { max: Math.min(420, gapx * 1.8), cps: 36 });
      wrap(l, 32, SANS, 600, Math.min(360, gapx * 1.7)).forEach((row, j) => { ctx.globalAlpha = a; text(row, x(i), (up ? y - 188 : y + 214) + j * 40, 32, PAPER, SANS, 600); ctx.globalAlpha = 1; }); });
  },
  dna(s, c) {
    dark(c.t, '#07101a');
    const spin = c.t * 1.4, match = s.match ? ease((c.k - 1) / Math.max(2, c.dur - 2.5)) : 0;
    for (const [cx, col] of s.match ? [[620, BLUE], [1300, GOLD]] : [[W / 2, BLUE]]) {
      const x0 = s.match ? lerp(cx, W / 2 + (cx < W / 2 ? -70 : 70), ease((match - 0.55) / 0.45)) : cx;
      for (let i = 0; i < 22; i++) { const y = 170 + i * 34, p = spin + i * 0.42, a = Math.sin(p) * 130, depth = Math.cos(p);
        const lit = s.match && i / 22 < match;
        ctx.strokeStyle = lit ? 'rgba(80,230,140,0.9)' : 'rgba(236,228,210,0.3)'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(x0 - a, y); ctx.lineTo(x0 + a, y); ctx.stroke();
        for (const [d, r] of [[-1, 14 - depth * 6], [1, 14 + depth * 6]]) { ctx.fillStyle = col; ctx.globalAlpha = 0.6 + 0.4 * (d * depth > 0 ? 1 : 0.2); ctx.beginPath(); ctx.arc(x0 + d * a, y, Math.max(5, r), 0, TAU); ctx.fill(); ctx.globalAlpha = 1; } }
    }
    if (s.left) type(c.t, c.t0 + 0.6, s.left, s.match ? 330 : W / 2, s.match ? 120 : 100, 40, BLUE, { cps: 34 });
    if (s.right) type(c.t, c.t0 + 1.2, s.right, 1590, 120, 40, GOLD, { cps: 34 });
    if (s.match) stamp(c.t, c.t0 + c.dur * 0.8, s.stamp || 'MATCH', W / 2, 540, 130);
    (s.cap || []).forEach((l, i) => { const due = dueAt(c, i, s.cap.length, 1, 2), next = s.cap[i + 1] ? dueAt(c, i + 1, s.cap.length, 1, 2) : 1e9; if (c.t >= due && c.t < next) type(c.t, due, l, W / 2, 940, 42, PAPER, { plate: INK }); });
    
  },
  tree(s, c) {
    dark(c.t, '#0c0f14');
    const levels = [1, 2, 4, 8, 16, 32], grow = ease(c.k / Math.max(4, c.dur * 0.6)) * 6, prune = ease((c.k - c.dur * 0.6) / Math.max(1.5, c.dur * 0.3));
    const pos = (l, i) => [W / 2 + (i - (levels[l] - 1) / 2) * (1720 / levels[l]), 170 + l * 132];
    for (let l = 0; l < 6; l++) for (let i = 0; i < levels[l]; i++) {
      const a = clamp(grow - l); if (a <= 0) continue;
      const path = Math.floor(21 / Math.pow(2, 5 - l)) === i, off = !path && rnd(l * 40 + i) < prune * 1.2;
      const [x, y] = pos(l, i);
      if (l) { const [px, py] = pos(l - 1, Math.floor(i / 2)); ctx.strokeStyle = path && prune > 0.3 ? RED : `rgba(236,228,210,${off ? 0.06 : 0.28})`; ctx.lineWidth = path && prune > 0.3 ? 7 : 3; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(lerp(px, x, a), lerp(py, y, a)); ctx.stroke(); }
      ctx.fillStyle = path && prune > 0.3 ? RED : off ? 'rgba(236,228,210,0.1)' : l === 0 ? GOLD : PAPER; ctx.beginPath(); ctx.arc(x, y, (l > 3 ? 11 : 20) * a, 0, TAU); ctx.fill();
    }
    for (let l = 1; l < 6; l++) sound('pin', c.t0 + l * Math.max(4, c.dur * 0.6) / 6);
    (s.cap || []).forEach((l, i) => { const due = dueAt(c, i, s.cap.length, 1, 2.5), next = s.cap[i + 1] ? dueAt(c, i + 1, s.cap.length, 1, 2.5) : 1e9; if (c.t >= due && c.t < next) type(c.t, due, l, W / 2, 950, 42, PAPER, { plate: INK }); });
    type(c.t, c.t0 + 0.3, s.title, W / 2, 72, 48, GOLD);
  },
};
// ---------- subtitles: a few words at a time, the key words in gold ----------
function chunks(line) {
  const words = line.split(' '), res = [];
  let cur = [];
  words.forEach(w => { cur.push(w); if (cur.length >= 9 || /[.?!:]$/.test(w) || (/,$/.test(w) && cur.length >= 5)) { res.push(cur); cur = []; } });
  if (cur.length) res.length && cur.length < 3 ? res[res.length - 1].push(...cur) : res.push(cur);
  return res;
}
function subtitles(t) {
  let i = 0; while (i + 1 < ep.lines.length && t >= ep.lines[i + 1]) i++;
  const start = ep.lines[i] + (i ? 0 : 0.5), end = i + 1 < ep.lines.length ? ep.lines[i + 1] - 0.15 : ep.t_end - (ep.tail || 0.9);
  if (t < start || t > end || !ep.text[i]) return;
  const cs = chunks(ep.text[i]), total = ep.text[i].length; let acc = start, part = cs[0];
  for (const c of cs) { const d = (c.join(' ').length + 1) / (total + 1) * (end - start); part = c; if (t < acc + d) break; acc += d; }
  const keys = ep.keys || [];
  const isKey = w => { const bare = w.replace(/[^A-Za-z0-9’']/g, ''); return /^\d/.test(bare) || keys.includes(bare); };
  ctx.font = `700 42px ${SANS}`; const sp = ctx.measureText(' ').width, widths = part.map(w => ctx.measureText(w).width), w = widths.reduce((a, b) => a + b, 0) + sp * (part.length - 1);
  const x0 = W / 2 - Math.min(w, 1760) / 2, y = 1022;
  ctx.fillStyle = 'rgba(8,7,6,0.82)'; ctx.beginPath(); ctx.roundRect(x0 - 24, y - 34, Math.min(w, 1760) + 48, 68, 10); ctx.fill();
  let x = x0; part.forEach((word, j) => { ctx.font = `700 42px ${SANS}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = isKey(word) ? GOLD : '#fff'; ctx.fillText(word, x, y); x += widths[j] + sp; });
}

const sceneAt = t => { let i = 0; while (i + 1 < ep.scenes.length && t >= ep.lines[ep.scenes[i + 1].from]) i++; return i; };
const bounds = i => [i ? ep.lines[ep.scenes[i].from] : 0, i + 1 < ep.scenes.length ? ep.lines[ep.scenes[i + 1].from] : ep.t_end];
function drawScene(i, t) {
  const s = ep.scenes[i], [t0, t1] = bounds(i), at = ep.lines.slice(s.from, s.to).map(x => x + 0.2);
  ctx.save(); SCENES[s.k](s, { t, k: t - t0, dur: t1 - t0, t0, at }); ctx.restore();
}
const TR = 0.5;
function frame(t) {
  const i = sceneAt(t), [t0] = bounds(i), k = t - t0, now = ep.scenes[i].k;
  if (i > 0 && k < TR) {
    if (prevKey !== i) { const keep = ctx; ctx = prevCanvas.getContext('2d'); ctx.clearRect(0, 0, W, H); drawScene(i - 1, t0 - 0.02); ctx = keep; prevKey = i; }
    const p = ease(k / TR), kind = ep.scenes[i - 1].k === 'hook' ? 'flash' : ['fade', 'zoom', 'fade', 'wipe'][i % 4];
    if (kind !== 'fade') sound(kind === 'flash' ? 'shutter' : 'whoosh', t0);
    ctx.drawImage(prevCanvas, 0, 0); ctx.save();
    if (kind === 'fade') { ctx.globalAlpha = p; layer(i, t); }
    else if (kind === 'zoom') { ctx.globalAlpha = p; ctx.translate(W / 2, H / 2); ctx.scale(1.12 - 0.12 * p, 1.12 - 0.12 * p); ctx.translate(-W / 2, -H / 2); layer(i, t); }
    else if (kind === 'wipe') { ctx.beginPath(); ctx.moveTo(-300, 0); ctx.lineTo(p * (W + 600) - 300, 0); ctx.lineTo(p * (W + 600) - 600, H); ctx.lineTo(-300, H); ctx.clip(); layer(i, t); ctx.restore(); ctx.save(); ctx.strokeStyle = RED; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(p * (W + 600) - 300, 0); ctx.lineTo(p * (W + 600) - 600, H); ctx.stroke(); }
    else { if (p > 0.45) layer(i, t); ctx.fillStyle = `rgba(255,250,235,${1 - Math.abs(p - 0.45) * 2.2})`; ctx.fillRect(0, 0, W, H); }
    ctx.restore();
  } else drawScene(i, t);
  if (ep.tag && !['map', 'source', 'doc', 'board', 'points', 'hook', 'title'].includes(now)) { ctx.fillStyle = RED; ctx.fillRect(34, 30, 10, 40); text(ep.tag.toUpperCase(), 58, 51, 26, 'rgba(236,228,210,0.85)', SANS, 700, 'left'); }
  ctx.fillStyle = RED; ctx.fillRect(0, 0, W * clamp(t / ep.t_end), 5);
  const v = ctx.createRadialGradient(W / 2, H / 2, 640, W / 2, H / 2, 1240); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.4)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  const n = Math.floor(t * 30); ctx.save(); ctx.translate(-(n * 97) % 256, -(n * 53) % 256); ctx.fillStyle = ctx.createPattern(grain, 'repeat'); ctx.fillRect(0, 0, W + 256, H + 256); ctx.restore();
  subtitles(t);
}
let zoomLayer;
function layer(i, t) { zoomLayer = zoomLayer || canv(W, H); const keep = ctx; ctx = zoomLayer.getContext('2d'); ctx.clearRect(0, 0, W, H); drawScene(i, t); ctx = keep; ctx.drawImage(zoomLayer, 0, 0); }
function sounds() { sfx.clear(); for (let t = 0; t < ep.t_end; t += 0.2) frame(t); prevKey = null; return { sfx: [...sfx.values()] }; }
window.Scene = { init, render: frame, sounds };
})();
