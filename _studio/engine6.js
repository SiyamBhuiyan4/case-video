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
let ctx, main, ep, img = {}, soft = {}, src = {}, maps = {}, grain, wood, cork, concrete, snow, cur = null, prevCanvas, prevKey = null;
const sfx = new Map(), depthImg = {};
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
  if (ep.style >= 2) {                                 // style 2: a yellow marker sweeps across the quoted line
    let left = rows.reduce((n, r) => n + r.w, 0) * ease((a - o.zoomAt - 1.4) / 1.4), pad = 6 / s;
    ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgba(255,214,0,0.9)';
    rows.forEach(r => { const w = Math.min(r.w, left); left -= w; if (w > 0) ctx.fillRect(r.x - pad, r.y - pad * 0.5, w + pad * 2, r.h + pad); });
    ctx.globalCompositeOperation = 'source-over';
  } else underline(rows, ease((a - o.zoomAt - 1.5) / 1.6), 7 / s);
  ctx.restore();
}
function header(t, t0, tag, s) {
  ctx.fillStyle = INK; ctx.fillRect(0, 0, W, 100); ctx.fillStyle = RED; ctx.fillRect(0, 100, W * ease((t - t0) / 0.9), 6);
  text(tag, 52, 52, 36, RED, SANS, 800, 'left');
  type(t, t0 + 0.2, s, 290, 52, 32, PAPER, { left: true, cps: 48, max: 1560 });
}

const shotTimes = (s, c) => (s.shots || []).map(([i, off]) => (c.at[i] ?? c.t0) + off);

// ---------- style 2 (case 006 on, STYLE = 2 in the story file): fast cuts, labels, name behind the person, headline cards, light leaks ----------
// Cases 001-005 have no style in their episode file, so none of this changes them.
const S2 = () => (ep.style || 1) >= 2;
const YEL = '#ffd21f';
let SHOT = null, BETWEEN = null;                      // SHOT: the current cut inside a scene; BETWEEN: drawn between the far and near 2.5D layers
// framings a scene cuts through: wide, medium, close, detail (zoom, x, y: -1..1 = how far towards an edge)
const FRAMINGS = [[1.0, 0, 0], [1.3, -0.6, -0.25], [1.62, 0.55, -0.35], [1.95, -0.35, 0.45], [1.32, 0.7, 0.3], [1.55, -0.7, -0.5]];
const FACE_FRAMINGS = [[1.0, 0, 0], [1.14, 0, -0.15], [1.26, 0.12, -0.2], [1.08, -0.12, 0]];   // a person: stay on the upper part, never crop to a shirt
const CUT_KINDS = ['scene', 'big', 'points', 'counter', 'photo', 'quote', 'headline'];
const MONTHS = { JANUARY: 'JAN', FEBRUARY: 'FEB', MARCH: 'MAR', APRIL: 'APR', MAY: 'MAY', JUNE: 'JUN', JULY: 'JUL', AUGUST: 'AUG', SEPTEMBER: 'SEP', OCTOBER: 'OCT', NOVEMBER: 'NOV', DECEMBER: 'DEC' };
// "AUGUST 31, 1985  ·  AROUND 7:45 AM" -> day "31 AUG 1985", rest "AROUND 7:45 AM"
function parseDate(str) {
  const [a, ...r] = String(str || '').split('·').map(x => x.trim()), m = /^([A-Z]+)\s+(\d{1,2}),\s*(\d{4})$/i.exec(a);
  return { day: m && MONTHS[m[1].toUpperCase()] ? `${m[2]} ${MONTHS[m[1].toUpperCase()]} ${m[3]}` : a, rest: r.join(' · ') };
}
// date chip, top left: a red bar runs ahead and the date types in behind it
function dateChip(t, t0, s, y = 150) {
  const k = t - t0; if (k <= 0 || !s) return; sound('click', t0);
  ctx.font = `800 46px ${SANS}`; const w = ctx.measureText(s).width + 44, p = out(k / 0.45), x = 60;
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 20; ctx.fillStyle = 'rgba(14,12,11,0.92)'; ctx.fillRect(x, y - 36, w * p, 72); ctx.shadowColor = 'transparent';
  ctx.fillStyle = RED; ctx.fillRect(x + w * p - 10, y - 36, 10, 72);
  ctx.beginPath(); ctx.rect(x, y - 40, w * p - 10, 80); ctx.clip(); text(s, x + 22, y + 2, 46, '#fff', SANS, 800, 'left'); ctx.restore();
}
// place name, bottom left, typed letter by letter
function placeLabel(t, t0, s) {
  const k = t - t0; if (k <= 0 || !s) return; const n = Math.min(s.length, Math.floor(k * 34)); if (!n) return;
  ctx.save(); ctx.letterSpacing = '3px'; ctx.shadowColor = '#000'; ctx.shadowBlur = 14; ctx.fillStyle = RED; ctx.fillRect(60, 905, 6, 46);
  text(s.toUpperCase().slice(0, n), 82, 930, 38, '#fff', SANS, 800, 'left'); ctx.restore();
  if (k < s.length / 34 + 0.1) sound('type:' + Math.round(s.length / 34 * 10), t0);
}
// green digital clock under the date chip (the time keeps running)
function lcdClock(t, c, timeStr, y = 245) {
  const tm = /(\d{1,2}):(\d{2})\s*(AM|PM)/i.exec(timeStr || ''); if (!tm) return false;
  const m0 = (+tm[1] % 12 + (/p/i.test(tm[3]) ? 12 : 0)) * 60 + +tm[2], m = m0 + Math.floor(Math.max(0, c.k - 0.8) / 1.6), hh = Math.floor(m / 60) % 24, mm = m % 60;
  const a = out((c.k - 0.8) / 0.5); if (a <= 0) return true;
  ctx.save(); ctx.globalAlpha = a; ctx.shadowColor = '#39ff6a'; ctx.shadowBlur = 22;
  text('≈', 64, y + 2, 48, '#5dff86', SANS, 700, 'left'); text(`${(hh % 12) || 12}:${String(mm).padStart(2, '0')} ${hh < 12 ? 'AM' : 'PM'}`, 104, y, 52, '#5dff86', '"Courier New", monospace', 700, 'left'); ctx.restore();
  for (let j = 1; j * 1.6 < c.dur; j++) sound('click', c.t0 + 0.8 + j * 1.6);
  return true;
}
// a name tag: red plate with the name, a short yellow line under it (age, role)
function nameTag(t, t0, name, sub, x, y, align = 'left') {
  const k = t - t0; if (k <= 0) return; const p = out(k / 0.35); sound('whoosh', t0);
  ctx.save(); ctx.font = `800 40px ${SANS}`; const w = ctx.measureText(name.toUpperCase()).width + 36, x0 = align === 'left' ? x - (1 - p) * 60 : x - w + (1 - p) * 60;
  ctx.globalAlpha = clamp(k / 0.2); ctx.shadowColor = 'rgba(0,0,0,0.7)'; ctx.shadowBlur = 18; ctx.fillStyle = 'rgba(190,20,28,0.95)'; ctx.fillRect(x0, y - 30, w, 60); ctx.shadowColor = 'transparent';
  text(name.toUpperCase(), x0 + 18, y + 2, 40, '#fff', SANS, 800, 'left');
  if (sub) type(t, t0 + 0.3, sub, align === 'left' ? x0 + 4 : x0 + w - 4 - ctx.measureText(sub).width, y + 58, 32, YEL, { left: true, cps: 40, cur: false });
  ctx.restore();
}
// a key word that pops over the picture in big yellow letters
function wordPop(t, t0, word, dur = 2.2) {
  const k = t - t0; if (k <= 0 || k > dur) return; sound('hit', t0);
  const a = Math.min(clamp(k / 0.12), clamp((dur - k) / 0.3)), sc = 1.25 - 0.25 * back(k / 0.35) + 0.03 * k;
  let size = 170; ctx.font = `800 ${size}px ${SANS}`; const w = ctx.measureText(word).width; if (w > 1600) size *= 1600 / w;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(W / 2, 470); ctx.scale(sc, sc); ctx.letterSpacing = '4px'; ctx.shadowColor = 'rgba(0,0,0,0.9)'; ctx.shadowBlur = 40;
  text(word, 0, 0, size, YEL, SANS, 800); ctx.restore();
}
// a small "REAL PHOTO · ..." note, top right
function realTag(t, t0, s) {
  const a = out((t - t0) / 0.5); if (a <= 0 || !s) return;
  ctx.save(); ctx.globalAlpha = a * 0.92; ctx.letterSpacing = '2px'; ctx.font = `700 26px ${SANS}`; const w = ctx.measureText(s.toUpperCase()).width;
  ctx.fillStyle = 'rgba(10,9,8,0.75)'; ctx.fillRect(W - 76 - w, 96, w + 46, 44); ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(W - 58 - w, 118, 6, 0, TAU); ctx.fill();
  text(s.toUpperCase(), W - 44, 119, 26, '#fff', SANS, 700, 'right'); ctx.restore();
}

async function init(canvas, data) {
  main = canvas; ctx = canvas.getContext('2d'); ep = data;
  for (const [k, p] of Object.entries(ep.images)) img[k] = await load(ep.base + p);
  for (const [k, p] of Object.entries(ep.depth || {})) if (img[k]) { try { depthImg[k] = await load(ep.base + p); } catch (e) { /* no depth: flat photo */ } }
  if (ep.scenes.some(s => s.k === 'map')) {
    ep.geo = await (await fetch('maps/index.json')).json();
    const need = new Set(ep.scenes.filter(s => s.k === 'map').flatMap(s => s.pins.map(p => p[0]).concat(s.from_ || [])));
    const layers = [ep.geo.base, ...[...need].flatMap(k => ep.geo.places[k].levels)];
    for (const l of layers) { let im = await load('maps/' + l.file);
      if (S2()) { let mk = null; try { mk = await load('maps/mask/' + l.file.replace(/\.jpg$/, '.png')); } catch (e) { /* no mask: only black is removed */ } im = unblack(im, mk); }
      maps[l.file] = feather(im, l === ep.geo.base ? 0 : 90); }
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
  cork = canv(W, H); g = cork.getContext('2d'); g.fillStyle = '#6b4a2c'; g.fillRect(0, 0, W, H); for (let i = 0; i < 9000; i++) { g.fillStyle = rnd(i) > 0.5 ? 'rgba(205,155,100,0.22)' : 'rgba(40,24,10,0.26)'; g.fillRect(rnd(i + 1) * W, rnd(i + 2) * H, 2 + rnd(i + 3) * 7, 2 + rnd(i + 4) * 6); }
  concrete = canv(W, H); g = concrete.getContext('2d'); const cg = g.createLinearGradient(0, 0, 0, H); cg.addColorStop(0, '#15181a'); cg.addColorStop(1, '#0b0c0d'); g.fillStyle = cg; g.fillRect(0, 0, W, H); for (let i = 0; i < 7000; i++) { g.fillStyle = rnd(i) > 0.5 ? 'rgba(255,255,255,0.035)' : 'rgba(0,0,0,0.12)'; g.fillRect(rnd(i + 1) * W, rnd(i + 2) * H, 2 + rnd(i + 3) * 6, 2 + rnd(i + 4) * 5); }
  snow = canv(256, 256); g = snow.getContext('2d'); const sd = g.createImageData(256, 256); let q = 11; for (let i = 0; i < sd.data.length; i += 4) { q = (q * 16807) % 2147483647; sd.data[i] = sd.data[i + 1] = sd.data[i + 2] = q % 255; sd.data[i + 3] = 255; } g.putImageData(sd, 0, 0);
  assignVariety();
}
// style 2: satellite tiles with no data come back pure black; make them see-through so the ocean colour shows instead of black blocks
// mk: maps/mask/<name>.png from clean_maps.py (white = real imagery, black = blank, flat or smeared tiles)
function unblack(im, mk) { const c = canv(im.width, im.height), g = c.getContext('2d'); g.drawImage(im, 0, 0); const d = g.getImageData(0, 0, c.width, c.height), p = d.data;
  let m = null; if (mk) { const mc = canv(im.width, im.height), mg = mc.getContext('2d'); mg.drawImage(mk, 0, 0, im.width, im.height); m = mg.getImageData(0, 0, im.width, im.height).data; }
  for (let i = 0; i < p.length; i += 4) { if (p[i] + p[i + 1] + p[i + 2] < 40) p[i + 3] = 0; else if (m) p[i + 3] = m[i]; } g.putImageData(d, 0, 0); return c; }
function feather(im, m) {
  if (!m) return im;
  const c = canv(im.width, im.height), g = c.getContext('2d'); g.drawImage(im, 0, 0); g.globalCompositeOperation = 'destination-out';
  for (const [x0, y0, x1, y1, rx, ry, rw, rh] of [[0, 0, m, 0, 0, 0, m, im.height], [im.width, 0, im.width - m, 0, im.width - m, 0, m, im.height], [0, 0, 0, m, 0, 0, im.width, m], [0, im.height, 0, im.height - m, 0, im.height - m, im.width, m]]) {
    const gr = g.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, '#000'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(rx, ry, rw, rh); }
  return c;
}
const dueAt = (c, i, n, first, step) => c.at.length >= n ? c.at[i] : c.t0 + first + i * Math.min(step, Math.max(0.3, c.dur - first - 0.8) / n);
// ---------- variety: every scene gets its own grade, camera move, effect, card style and transition; neighbours never share one ----------
const LOOKS = {
  noir: 'saturate(0.72) contrast(1.05)', cold: 'grayscale(1) sepia(1) hue-rotate(172deg) saturate(1.9) brightness(0.95)',
  warm: 'sepia(0.9) saturate(1.35) brightness(0.98)', blood: 'grayscale(1) sepia(1) hue-rotate(-32deg) saturate(3.4) brightness(0.92)',
  mono: 'grayscale(1) contrast(1.4) brightness(0.95)', teal: 'sepia(0.5) hue-rotate(112deg) saturate(1.5) brightness(0.98)', ink: 'grayscale(1) sepia(0.6) hue-rotate(205deg) saturate(2.4) contrast(1.15)' };
const LOOK_NAMES = Object.keys(LOOKS), MOVES = ['in', 'panL', 'out', 'panR', 'rise', 'drift'], FXS = ['beam', 'rain', 'dust', 'scan', 'flicker', 'fog', 'bokeh', 'none'];
const BOARDS = ['desk', 'cork', 'tags', 'crt', 'strips'], POINTS = ['left', 'right', 'center'], BIGS = ['slam', 'glitch', 'wipe'], FRAMES = ['plain', 'polaroid', 'clip', 'tape', 'film'];
const TRANS = ['fade', 'zoom', 'wipe', 'flash', 'slide', 'glitch', 'iris', 'static'], CRTS = ['green', 'amber'];
const TRANS2 = ['leak', 'whip', 'leak2', 'zoom', 'glitch', 'whip2'];   // style 2: light leaks and whip pans between scenes, hard cuts inside them
function assignVariety() {
  const bags = {};
  const pick = (cat, list) => { const b = bags[cat] = bags[cat] || { rest: [], last: null, round: 0 };
    if (!b.rest.length) { b.round++; b.rest = list.map((x, j) => [rnd(ep.seed * 31 + j * 17 + b.round * 101 + cat.length * 7), x]).sort((p, q) => p[0] - q[0]).map(p => p[1]); if (b.rest[0] === b.last && b.rest.length > 1) b.rest.push(b.rest.shift()); }
    return b.last = b.rest.shift(); };
  ep.scenes.forEach((s, i) => { const v = s._v = { look: pick('look', LOOK_NAMES), move: pick('move', MOVES), fx: pick('fx', FXS) };
    if (i) v.trans = pick('trans', S2() ? TRANS2 : TRANS);
    if (s.k === 'board') { v.board = s.style || pick('board', BOARDS); v.crt = pick('crt', CRTS); }
    if (s.k === 'points') v.points = pick('points', POINTS);
    if (s.k === 'big') v.big = pick('big', BIGS);
    if (s.k === 'photo' && S2()) v.look = 'noir';
    if (s.k === 'photo') { v.frame = pick('frame', FRAMES); v.deep = !s.circle && !s.side && hasDepth(s.img) && pick('deep', [true, true, false]); } });
}
const graded = {};
function gradedBg(key, look, sharp) {
  const id = key + '|' + look + '|' + (sharp ? 1 : 0); if (graded[id]) return graded[id];
  const im = sharp ? img[key] : soft[key], w = sharp ? 1440 : 960, h = sharp ? 810 : 540, c = canv(w, h), g = c.getContext('2d'), s = Math.max(w / im.width, h / im.height);
  const fy = (ep.focus || {})[key] ?? 0.5, ih = im.height * s, y = Math.min(0, Math.max(h - ih, h / 2 - ih * fy));
  g.filter = LOOKS[look] || 'none'; g.drawImage(im, w / 2 - im.width * s / 2, y, im.width * s, ih);
  const ks = Object.keys(graded); if (ks.length >= 24) { graded[ks[0]].width = graded[ks[0]].height = 0; delete graded[ks[0]]; }
  return graded[id] = c;
}
function camMove(m, k, im) {
  const base = Math.max(W / im.width, H / im.height), d = Math.min(k, 12) / 12;
  const [z, x, y] = { in: [1.08 + 0.17 * d, 0, 0], out: [1.26 - 0.16 * d, 0, 0], panL: [1.2, lerp(95, -95, d), 0], panR: [1.2, lerp(-95, 95, d), 0], rise: [1.2, 0, lerp(70, -70, d)], drift: [1.16 + 0.06 * d, lerp(-60, 60, d), lerp(40, -40, d)] }[m] || [1.1, 0, 0];
  return [base * z, x, y];
}
function overlay(name, t) {
  if (name === 'beam') { const bx = ((t * 60) % 3400) - 900, g = ctx.createLinearGradient(bx, 0, bx + 700, 300); g.addColorStop(0, 'rgba(255,190,120,0)'); g.addColorStop(0.5, 'rgba(255,190,120,0.07)'); g.addColorStop(1, 'rgba(255,190,120,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
  else if (name === 'rain') { ctx.strokeStyle = 'rgba(205,220,240,0.2)'; ctx.lineWidth = 1.6; ctx.beginPath(); for (let i = 0; i < 150; i++) { const x = (rnd(i) * (W + 300) + t * 150) % (W + 300) - 100, y = (rnd(i + 5) * (H + 200) + t * (1000 + rnd(i + 9) * 600)) % (H + 200) - 100; ctx.moveTo(x, y); ctx.lineTo(x - 22, y + 80); } ctx.stroke(); }
  else if (name === 'dust') { for (let i = 0; i < 60; i++) { const x = (rnd(i) * W + t * (8 + rnd(i + 9) * 16)) % W, y = (rnd(i + 3) * H - t * (6 + rnd(i + 5) * 10) + H * 40) % H; ctx.fillStyle = `rgba(236,228,210,${0.08 + rnd(i + 7) * 0.16})`; ctx.beginPath(); ctx.arc(x, y, 1.2 + rnd(i + 2) * 2.6, 0, TAU); ctx.fill(); } }
  else if (name === 'scan') { ctx.fillStyle = 'rgba(0,0,0,0.17)'; for (let y = 0; y < H; y += 4) ctx.fillRect(0, y, W, 2); const by = (t * 140) % (H + 300) - 150, g = ctx.createLinearGradient(0, by, 0, by + 150); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.5, 'rgba(255,255,255,0.07)'); g.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(0, by, W, 150); }
  else if (name === 'flicker') { const f = rnd(Math.floor(t * 24)); ctx.fillStyle = `rgba(0,0,0,${f > 0.86 ? 0.3 : f * 0.05})`; ctx.fillRect(0, 0, W, H); }
  else if (name === 'fog') { for (let i = 0; i < 5; i++) { const x = ((rnd(i) * W * 1.4 + t * (14 + i * 6)) % (W * 1.4)) - W * 0.2, y = 200 + rnd(i + 4) * 700, g = ctx.createRadialGradient(x, y, 0, x, y, 520); g.addColorStop(0, 'rgba(210,225,235,0.10)'); g.addColorStop(1, 'rgba(210,225,235,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); } }
  else if (name === 'bokeh') { for (let i = 0; i < 18; i++) { const x = (rnd(i) * W + t * (6 + rnd(i + 2) * 10)) % W, y = 80 + rnd(i + 3) * 900, r = 30 + rnd(i + 5) * 70, hue = [30, 18, 200, 350][i % 4], g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `hsla(${hue},90%,62%,0.20)`); g.addColorStop(1, `hsla(${hue},90%,62%,0)`); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); } }
}
// backgrounds drawn in code (no photograph): used between photographs so the same few pictures are not repeated
const GEN = {
  fog(t) { const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#060a10'); g.addColorStop(1, '#17262e'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); overlay('fog', t); overlay('fog', t + 40); overlay('beam', t); },
  rainglass(t) { const g = ctx.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#070c18'); g.addColorStop(1, '#1b1226'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); overlay('bokeh', t); overlay('bokeh', t + 17); overlay('rain', t); },
  radar(t) {
    ctx.fillStyle = '#03100b'; ctx.fillRect(0, 0, W, H); ctx.strokeStyle = 'rgba(80,255,150,0.16)'; ctx.lineWidth = 2;
    for (let r = 140; r < 1100; r += 140) { ctx.beginPath(); ctx.arc(W / 2, H / 2, r, 0, TAU); ctx.stroke(); }
    ctx.beginPath(); ctx.moveTo(W / 2, 0); ctx.lineTo(W / 2, H); ctx.moveTo(0, H / 2); ctx.lineTo(W, H / 2); ctx.stroke();
    const a = t * 1.1, sw = ctx.createConicGradient(a - 1.2, W / 2, H / 2); sw.addColorStop(0, 'rgba(80,255,150,0)'); sw.addColorStop(0.19, 'rgba(80,255,150,0.28)'); sw.addColorStop(0.1901, 'rgba(80,255,150,0)'); sw.addColorStop(1, 'rgba(80,255,150,0)');
    ctx.fillStyle = sw; ctx.beginPath(); ctx.arc(W / 2, H / 2, 1100, 0, TAU); ctx.fill();
    for (let i = 0; i < 8; i++) { const ang = rnd(i) * TAU, r = 150 + rnd(i + 3) * 650, d = (((a - ang) % TAU) + TAU) % TAU, al = Math.max(0, 1 - d / 3); ctx.fillStyle = `rgba(120,255,170,${al * 0.9})`; ctx.beginPath(); ctx.arc(W / 2 + Math.cos(ang) * r, H / 2 + Math.sin(ang) * r, 9, 0, TAU); ctx.fill(); }
  },
  blueprint(t) {
    ctx.fillStyle = '#071a2e'; ctx.fillRect(0, 0, W, H); const o = (t * 12) % 60; ctx.lineWidth = 1;
    for (let x = -o; x < W; x += 60) { ctx.strokeStyle = Math.round((x + o) / 60) % 5 ? 'rgba(120,180,255,0.07)' : 'rgba(120,180,255,0.17)'; ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
    for (let y = -o; y < H; y += 60) { ctx.strokeStyle = Math.round((y + o) / 60) % 5 ? 'rgba(120,180,255,0.07)' : 'rgba(120,180,255,0.17)'; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
    ctx.strokeStyle = 'rgba(120,180,255,0.16)'; ctx.lineWidth = 2; for (let j = 0; j < 5; j++) { ctx.beginPath(); for (let x = 0; x <= W; x += 24) { const y = 260 + j * 150 + Math.sin(x / 230 + j + t * 0.25) * 60; x ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke(); }
  },
  snow(t) {
    ctx.fillStyle = '#05070a'; ctx.fillRect(0, 0, W, H); const n = Math.floor(t * 24); ctx.save(); ctx.globalAlpha = 0.5; ctx.translate(-(n * 131) % 256, -(n * 71) % 256); ctx.fillStyle = ctx.createPattern(snow, 'repeat'); ctx.fillRect(0, 0, W + 256, H + 256); ctx.restore();
    const by = (t * 220) % (H + 400) - 200, g = ctx.createLinearGradient(0, by, 0, by + 200); g.addColorStop(0, 'rgba(200,220,255,0)'); g.addColorStop(0.5, 'rgba(200,220,255,0.12)'); g.addColorStop(1, 'rgba(200,220,255,0)'); ctx.fillStyle = g; ctx.fillRect(0, by, W, 200);
  },
  city(t) {
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#050912'); g.addColorStop(1, '#1e2a48'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    for (let i = 0; i < 70; i++) { ctx.fillStyle = `rgba(235,240,255,${0.25 + 0.5 * Math.abs(Math.sin(t * 0.7 + i))})`; ctx.fillRect(rnd(i) * W, rnd(i + 1) * H * 0.5, 2, 2); }
    const m = ctx.createRadialGradient(1480, 230, 20, 1480, 230, 320); m.addColorStop(0, 'rgba(230,238,255,0.35)'); m.addColorStop(1, 'rgba(230,238,255,0)'); ctx.fillStyle = m; ctx.fillRect(1100, 0, 800, 600); ctx.fillStyle = '#dfe7f5'; ctx.beginPath(); ctx.arc(1480, 230, 78, 0, TAU); ctx.fill();
    for (let i = 0; i < 30; i++) { const x = i * 66 - 30, w = 66, h = 180 + rnd(i) * 460; ctx.fillStyle = '#070a12'; ctx.fillRect(x, H - h, w - 4, h); for (let r = 0; r < h / 40; r++) for (let q = 0; q < 3; q++) if (rnd(i * 91 + r * 7 + q + Math.floor(t * 0.2 + rnd(r + q) * 5)) > 0.72) { ctx.fillStyle = 'rgba(255,205,120,0.5)'; ctx.fillRect(x + 8 + q * 18, H - h + 14 + r * 40, 10, 16); } }
  },
  highway(t) {
    ctx.fillStyle = '#03050a'; ctx.fillRect(0, 0, W, H); const vx = W / 2, vy = 470;
    for (let i = 0; i < 70; i++) { const ang = (rnd(i) - 0.5) * 2.5, d0 = Math.pow((t * (0.25 + rnd(i + 4) * 0.3) + rnd(i + 2)) % 1, 2.2), d1 = Math.min(1.3, d0 + 0.05 + d0 * 0.2), dx = Math.sin(ang) * 1500, dy = 560 + Math.abs(Math.cos(ang)) * 500;
      ctx.strokeStyle = i % 3 ? `rgba(255,70,60,${0.15 + d0 * 0.7})` : `rgba(255,245,225,${0.15 + d0 * 0.7})`; ctx.lineWidth = 1 + d0 * 7; ctx.beginPath(); ctx.moveTo(vx + dx * d0, vy + dy * d0 * 0.5); ctx.lineTo(vx + dx * d1, vy + dy * d1 * 0.5); ctx.stroke(); }
  },
};
// ---------- 2.5D: a photo cut into depth layers (from video/depth/<key>.png) that the camera moves past at different speeds ----------
const LW = 1600, LH = 900, layerCache = new Map();
let scratch = null;                                    // work canvases reused for every photo, so building layers makes no garbage
function depthLayers(key, look, sharp) {
  const id = key + '|' + look + '|' + (sharp ? 1 : 0);
  if (layerCache.has(id)) { const v = layerCache.get(id); layerCache.delete(id); layerCache.set(id, v); return v; }
  if (!scratch) scratch = { full: canv(LW, LH), dep: canv(LW, LH), smear: canv(LW, LH), mid: canv(LW, LH), near: canv(LW, LH), f: canv(LW, LH) };
  const X = scratch, src = img[key], D = depthImg[key], g2 = c => { const g = c.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.filter = 'none'; g.clearRect(0, 0, LW, LH); return g; };
  const fy = (ep.focus || {})[key] ?? 0.5;            // a tall photo: keep this height of it in frame (0 = top), e.g. the face in a mug shot
  const cover = (g, im, filter) => { const s = Math.max(LW / im.width, LH / im.height), h = im.height * s, y = Math.min(0, Math.max(LH - h, LH / 2 - h * fy)); g.filter = filter || 'none'; g.drawImage(im, LW / 2 - im.width * s / 2, y, im.width * s, h); g.filter = 'none'; };
  cover(g2(X.full), src, (LOOKS[look] || 'none') + (sharp ? '' : ' blur(2px)'));
  const dg = g2(X.dep); cover(dg, D, 'blur(2px)'); const dd = dg.getImageData(0, 0, LW, LH).data;
  { const g = g2(X.smear); g.filter = 'blur(26px)'; g.drawImage(X.full, 0, 0); g.filter = 'none'; }
  // a mask: white where depth is above t0 (soft edge up to t1)
  const mask = (c, t0, t1) => { const g = g2(c), im = g.createImageData(LW, LH), p = im.data; for (let i = 0; i < p.length; i += 4) { p[i] = p[i + 1] = p[i + 2] = 255; p[i + 3] = 255 * clamp((dd[i] / 255 - t0) / (t1 - t0)); } g.putImageData(im, 0, 0); return c; };
  const mNear = mask(X.near, 0.64, 0.76), mMid = mask(X.mid, 0.36, 0.48);
  // one layer: the photo inside mask m; what lies in front of it (front) is replaced by a smear, so moving layers never show a sharp double
  const layer = (m, front) => { const c = canv(LW, LH), g = c.getContext('2d'); g.drawImage(X.full, 0, 0);
    if (front) { const fg = g2(X.f); fg.filter = 'blur(14px)'; fg.drawImage(front, 0, 0); fg.filter = 'none'; fg.globalCompositeOperation = 'source-in'; fg.drawImage(X.smear, 0, 0); fg.globalCompositeOperation = 'source-over'; g.drawImage(X.f, 0, 0); }
    if (m) { g.globalCompositeOperation = 'destination-in'; g.drawImage(m, 0, 0); g.globalCompositeOperation = 'source-over'; } return c; };
  const res = [[layer(null, mMid), 0], [layer(mMid, mNear), 0.5], [layer(mNear, null), 1]];
  layerCache.set(id, res);
  while (layerCache.size > 8) { const k0 = layerCache.keys().next().value; layerCache.get(k0).forEach(([c]) => { c.width = c.height = 0; }); layerCache.delete(k0); }   // free the memory at once
  return res;
}
function drawDepth(key, look, move, k, sharp) {
  const L = depthLayers(key, look, sharp), d = Math.min(k, 12) / 12, [s, dx, dy] = camMove(move, k, { width: LW, height: LH });
  L.forEach(([c, p], j) => {
    const push = move === 'in' ? 0.09 * d : move === 'out' ? 0.09 * (1 - d) : move === 'drift' ? 0.05 * d : 0.03;
    const sc = s * (1 + p * push), ox = dx * (1 + p * 0.85), oy = dy * (1 + p * 0.45);
    if (j === 1 && BETWEEN) { const f = ctx.filter; ctx.filter = 'none'; BETWEEN(); ctx.filter = f; }   // e.g. a name behind the person
    ctx.drawImage(c, W / 2 - LW * sc / 2 + ox, H / 2 - LH * sc / 2 + oy, LW * sc, LH * sc);
  });
}
const hasDepth = key => !!(key && depthImg[key] && img[key]);
// a real photograph (graded, camera moving; in 2.5D when it has a depth map) or a drawn background, darkened so text reads on top of it
function backdrop(t, k, key, shade = 0.6, sharp = false) {
  const v = (cur && cur._v) || { look: 'noir', move: 'in', fx: 'beam' };
  ctx.fillStyle = '#0d0b0a'; ctx.fillRect(0, 0, W, H);
  if (!key) return;
  if (key.startsWith('gen:')) { GEN[key.slice(4)](t, k); ctx.fillStyle = `rgba(8,8,12,${shade * 0.35})`; ctx.fillRect(0, 0, W, H); overlay(v.fx === 'beam' ? 'dust' : v.fx, t); return; }
  ctx.save();
  if (SHOT) {                                         // style 2: a new framing (and maybe a new photo) every cut, a slow push inside the cut
    if (cur && cur.bgs && cur.bgs.length && key === cur.bg) key = cur.bgs[SHOT.n % cur.bgs.length];
    const [z0, fx, fy] = SHOT.f, z = z0 * (1 + 0.03 * SHOT.k);
    ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-W / 2 - fx * W / 2 * (1 - 1 / z) * 0.9, -H / 2 - fy * H / 2 * (1 - 1 / z) * 0.9);
    if (SHOT.pull && SHOT.k < 0.3) ctx.filter = `blur(${(1 - SHOT.k / 0.3) * 12}px)`;   // focus pull: blurred, then sharp
    k = SHOT.k * 1.6 + SHOT.n * 3;
  }
  if (hasDepth(key)) drawDepth(key, v.look, v.move, k, sharp);
  else { const im = gradedBg(key, v.look, sharp), [s, dx, dy] = camMove(v.move, k, im);
    if (BETWEEN) { ctx.drawImage(im, W / 2 - im.width * s / 2 + dx, H / 2 - im.height * s / 2 + dy, im.width * s, im.height * s); ctx.filter = 'none'; BETWEEN(); }
    else ctx.drawImage(im, W / 2 - im.width * s / 2 + dx, H / 2 - im.height * s / 2 + dy, im.width * s, im.height * s); }
  ctx.restore();
  ctx.fillStyle = `rgba(12,10,9,${shade})`; ctx.fillRect(0, 0, W, H);
  overlay(v.fx, t);
}
const grayCache = new Map();
const grayOf = im => { if (!grayCache.has(im)) { const c = canv(im.width, im.height), g = c.getContext('2d'); g.filter = 'grayscale(1) contrast(1.25) brightness(0.96)'; g.drawImage(im, 0, 0); grayCache.set(im, c); } return grayCache.get(im); };
// a photograph in one of several frames: plain, polaroid, newspaper clipping, taped print, film strip
function frameBox(im, cx, cy, maxW, maxH, k, style = 'plain') {
  const pad = { plain: [10, 10], polaroid: [26, 100], clip: [18, 18], tape: [16, 16], film: [38, 38] }[style] || [10, 10];
  const s = Math.min((maxW - pad[0] * 2) / im.width, (maxH - pad[1] - pad[0]) / im.height), w = im.width * s, h = im.height * s, a = out(k / 0.7);
  const tilt = { plain: 0, polaroid: -0.035, clip: 0.012, tape: 0.02, film: 0 }[style] || 0;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(cx, cy + (1 - a) * 50); ctx.rotate(tilt * a);
  ctx.shadowColor = 'rgba(0,0,0,0.75)'; ctx.shadowBlur = 60; ctx.shadowOffsetY = 26;
  const bx = -w / 2 - pad[0], by = -h / 2 - pad[0], bw = w + pad[0] * 2, bh = h + pad[0] + pad[1];
  ctx.fillStyle = style === 'film' ? '#0a0a0a' : style === 'clip' ? '#e4dcc6' : style === 'polaroid' ? '#f6f3ea' : PAPER; ctx.fillRect(bx, by, bw, bh); ctx.shadowColor = 'transparent';
  ctx.drawImage(style === 'clip' ? grayOf(im) : im, -w / 2, -h / 2, w, h);
  if (style === 'clip') { ctx.strokeStyle = 'rgba(20,18,16,0.7)'; ctx.lineWidth = 2; ctx.strokeRect(bx + 7, by + 7, bw - 14, bh - 14); ctx.fillStyle = 'rgba(120,100,70,0.07)'; for (let j = 0; j < 40; j++) ctx.fillRect(bx + rnd(j) * bw, by + rnd(j + 9) * bh, 3, 3); }
  if (style === 'film') { ctx.fillStyle = '#d9d4c4'; for (let x = bx + 14; x < bx + bw - 20; x += 34) { ctx.fillRect(x, by + 9, 16, 20); ctx.fillRect(x, by + bh - 29, 16, 20); } }
  if (style === 'tape') for (const d of [-1, 1]) { ctx.save(); ctx.translate(d * (w / 2 + 6), -h / 2 - 4); ctx.rotate(d * 0.7); ctx.fillStyle = 'rgba(235,225,170,0.78)'; ctx.fillRect(-60, -17, 120, 34); ctx.restore(); }
  ctx.restore();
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

// ---------- other boards, so the same paper desk is not used every time ----------
const boardDue = (s, c) => { const n = s.items.length; return s.items.map((_, i) => i ? dueAt(c, i, n, 0.5, 2.2) : c.t0 + 0.15); };
function titleChip(s, c) { if (!s.title) return; ctx.font = `800 40px ${SANS}`; const w = ctx.measureText(s.title.toUpperCase()).width, p = out((c.k - 0.2) / 0.5); ctx.fillStyle = RED; ctx.fillRect(0, 46, (w + 110) * p, 74); if (p > 0.9) text(s.title.toUpperCase(), 56, 85, 40, '#fff', SANS, 800, 'left'); }
function vignette(a = 0.6) { const g = ctx.createRadialGradient(W / 2, H / 2, 360, W / 2, H / 2, 1180); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
function typeRows(rows, t, t0, x, y0, size, color, lh, cps, max) { rows.forEach((r, j) => { type(t, t0, r, x, y0 + j * lh, size, color, { left: true, cps, max, cur: false }); t0 += r.length / cps; }); return t0; }

function boardCork(s, c) {
  s.items.forEach(it => it.n0 = s.n0 || 0);
  const n = s.items.length, due = boardDue(s, c); ctx.drawImage(cork, 0, 0);
  const cols = n <= 3 ? n : Math.ceil(n / 2), rows = Math.ceil(n / cols), cw = Math.min(520, (W - 260) / cols - 40), ch = Math.min(cw * 1.12, rows > 1 ? 430 : 640);
  const pos = i => { const col = i % cols, row = Math.floor(i / cols), inRow = Math.min(cols, n - row * cols); return [W / 2 + (col - (inRow - 1) / 2) * (cw + 60) + (rnd(i + 3) - 0.5) * 30, (rows > 1 ? 330 + row * 470 : 540) + (rnd(i + 8) - 0.5) * 40 + 30]; };
  const z = 1 + 0.008 * Math.min(c.k, 12); ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-W / 2, -H / 2);
  for (let i = 1; i < n; i++) { const p = ease((c.t - due[i]) / 0.8); if (p <= 0) continue; const [x0, y0] = pos(i - 1), [x1, y1] = pos(i); ctx.strokeStyle = 'rgba(196,22,30,0.92)'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(x0, y0 - ch / 2 + 16); ctx.lineTo(lerp(x0, x1, p), lerp(y0, y1, p) - ch / 2 + 16 + Math.sin(p * Math.PI) * 28); ctx.stroke(); }
  s.items.forEach((it, i) => { const k = c.t - due[i]; if (k < 0) return; const [x, y] = pos(i), a = back(k / 0.5), photo = it.img && img[it.img];
    sound(photo ? 'shutter' : 'paper', due[i]);
    ctx.save(); ctx.translate(x, y); ctx.rotate((rnd(i + 11) - 0.5) * 0.1); ctx.scale(a, a); ctx.globalAlpha = clamp(k / 0.2);
    ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 14; ctx.fillStyle = photo ? '#f4f1e8' : '#efe6cf'; ctx.fillRect(-cw / 2, -ch / 2, cw, ch); ctx.shadowColor = 'transparent';
    if (photo) { const bw = cw - 36, bh = ch - 130, sc = Math.max(bw / photo.width, bh / photo.height); ctx.save(); ctx.beginPath(); ctx.rect(-bw / 2, -ch / 2 + 22, bw, bh); ctx.clip(); ctx.drawImage(photo, -photo.width * sc / 2, -ch / 2 + 22 + bh / 2 - photo.height * sc / 2, photo.width * sc, photo.height * sc); ctx.restore();
      const [rs, sz] = fit(it.label, cw - 50, 90); typeRows(rs, c.t, due[i] + 0.4, -cw / 2 + 26, ch / 2 - 58 - (rs.length - 1) * sz * 0.6, Math.min(sz, 34), INK, sz * 1.15, 40, cw - 50); }
    else { ctx.strokeStyle = 'rgba(70,110,170,0.28)'; ctx.lineWidth = 2; for (let y2 = -ch / 2 + 110; y2 < ch / 2 - 20; y2 += 44) { ctx.beginPath(); ctx.moveTo(-cw / 2 + 16, y2); ctx.lineTo(cw / 2 - 16, y2); ctx.stroke(); }
      ctx.fillStyle = 'rgba(200,40,40,0.85)'; ctx.fillRect(-cw / 2, -ch / 2 + 62, cw, 4); text(String(i + 1 + (s.n0 || 0)).padStart(2, '0'), -cw / 2 + 24, -ch / 2 + 36, 40, '#7a1f1c', SANS, 800, 'left');
      const [rs, sz] = fit(it.label, cw - 56, ch - 150); typeRows(rs, c.t, due[i] + 0.4, -cw / 2 + 28, -ch / 2 + 118 + sz * 0.5, sz, INK, sz * 1.32, Math.max(30, it.label.length / 1.4), cw - 56); }
    ctx.restore(); ctx.save(); ctx.translate(x, y); ctx.rotate((rnd(i + 11) - 0.5) * 0.1); drawPin(0, -ch / 2 + 14); ctx.restore(); });
  ctx.restore(); vignette(0.55); titleChip(s, c);
}

function boardTags(s, c) {
  s.items.forEach(it => it.n0 = s.n0 || 0);
  const n = s.items.length, due = boardDue(s, c); ctx.drawImage(concrete, 0, 0);
  ctx.fillStyle = '#34383c'; ctx.fillRect(0, 112, W, 12); ctx.fillStyle = 'rgba(255,255,255,0.07)'; ctx.fillRect(0, 112, W, 3);
  const gap = Math.min(430, 1700 / n), tw = Math.min(370, gap - 30), th = 720;
  s.items.forEach((it, i) => { const k = c.t - due[i]; if (k < 0) return; const x = W / 2 + (i - (n - 1) / 2) * gap, drop = 1 - out(k / 0.7), photo = it.img && img[it.img];
    const sw = Math.sin(c.t * 1.3 + i * 1.7) * 0.04 * (0.4 + 0.6 * Math.exp(-k * 0.25)) + Math.sin(k * 9) * 0.07 * Math.exp(-k * 2.2); sound('paper', due[i]);
    ctx.save(); ctx.translate(x, 118); ctx.rotate(sw); ctx.translate(0, -drop * 760);
    ctx.shadowColor = 'rgba(0,0,0,0.7)'; ctx.shadowBlur = 36; ctx.shadowOffsetY = 20; ctx.fillStyle = '#d8bd86'; ctx.strokeStyle = '#8f7a47'; ctx.lineWidth = 4;
    ctx.beginPath(); ctx.moveTo(-tw / 2 + 56, 150); ctx.lineTo(tw / 2 - 56, 150); ctx.lineTo(tw / 2, 206); ctx.lineTo(tw / 2, 150 + th); ctx.lineTo(-tw / 2, 150 + th); ctx.lineTo(-tw / 2, 206); ctx.closePath(); ctx.fill(); ctx.shadowColor = 'transparent'; ctx.stroke();
    ctx.strokeStyle = '#cfcfcf'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, 190); ctx.stroke(); ctx.fillStyle = '#1b1b1b'; ctx.beginPath(); ctx.arc(0, 190, 14, 0, TAU); ctx.fill();
    text('EXHIBIT', 0, 262, 26, '#9b2420', SANS, 800); text(String(i + 1 + (s.n0 || 0)).padStart(2, '0'), 0, photo ? 318 : 350, photo ? 70 : 120, INK, SANS, 800);
    ctx.fillStyle = '#9b2420'; ctx.fillRect(-tw / 2 + 34, photo ? 352 : 424, tw - 68, 5);
    let y0 = photo ? 380 : 462;
    if (photo) { const bw = tw - 60, bh = 170, sc = Math.max(bw / photo.width, bh / photo.height); ctx.save(); ctx.beginPath(); ctx.rect(-bw / 2, y0, bw, bh); ctx.clip(); ctx.drawImage(photo, -photo.width * sc / 2, y0 + bh / 2 - photo.height * sc / 2, photo.width * sc, photo.height * sc); ctx.restore(); y0 += bh + 26; }
    const [rs, sz] = fit(it.label, tw - 60, 150 + th - y0 - 40); typeRows(rs, c.t, due[i] + 0.5, -tw / 2 + 30, y0 + sz * 0.6, sz, INK, sz * 1.3, Math.max(30, it.label.length / 1.4), tw - 60);
    ctx.restore(); });
  vignette(0.7); titleChip(s, c);
}

function boardCrt(s, c) {
  s.items.forEach(it => it.n0 = s.n0 || 0);
  const n = s.items.length, due = boardDue(s, c), col = s._v && s._v.crt === 'amber' ? [255, 176, 64] : [96, 255, 150], C = a => `rgba(${col[0]},${col[1]},${col[2]},${a})`;
  ctx.fillStyle = '#030806'; ctx.fillRect(0, 0, W, H); const gl = ctx.createRadialGradient(W / 2, H / 2, 200, W / 2, H / 2, 1100); gl.addColorStop(0, C(0.1)); gl.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gl; ctx.fillRect(0, 0, W, H);
  type(c.t, c.t0 + 0.1, 'SIGNAL LOG  //  ' + (s.title || 'FILE').toUpperCase(), 110, 110, 32, C(0.55), { left: true, cps: 50, max: 1500, cur: false });
  ctx.fillStyle = C(0.35); ctx.fillRect(110, 150, 1700 * ease((c.t - c.t0) / 1.0), 3);
  const size = n > 4 ? 52 : 60, lh = size * 1.3; let y = 235, cur = 0; due.forEach((d, i) => { if (c.t >= d) cur = i; });
  s.items.forEach((it, i) => { const k = c.t - due[i], rows = wrap(it.label, size, MONO, 400, it.img ? 1050 : 1380); if (k >= 0) {
      sound('click', due[i]); const on = i === cur; ctx.save(); ctx.shadowColor = C(0.9); ctx.shadowBlur = on ? 26 : 12; text('[' + String(i + 1 + (s.n0 || 0)).padStart(2, '0') + ']', 110, y + size * 0.5, size * 0.8, C(on ? 1 : 0.7), MONO, 700, 'left');
      const end = typeRows(rows, c.t, due[i] + 0.2, 300, y + size * 0.5, size, C(on ? 1 : 0.82), lh, Math.max(26, it.label.length / 1.6), 1380);
      if (on && Math.floor(c.t * 2.2) % 2 === 0) { ctx.fillStyle = C(1); ctx.fillRect(300 + Math.min(1380, rows.at(-1).length * size * 0.6) + 10, y + (rows.length - 1) * lh + size * 0.06, size * 0.5, size * 0.9); }
      ctx.restore();
      if (it.img && img[it.img]) { const im = img[it.img], bw = 400, bh = 260, sc = Math.max(bw / im.width, bh / im.height), a = out(k / 0.5); ctx.save(); ctx.globalAlpha = a; ctx.translate(1400, y - 6); ctx.beginPath(); ctx.rect(0, 0, bw, bh); ctx.clip(); ctx.filter = 'grayscale(1) contrast(1.3)'; ctx.drawImage(im, bw / 2 - im.width * sc / 2, bh / 2 - im.height * sc / 2, im.width * sc, im.height * sc); ctx.filter = 'none'; ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = C(0.95); ctx.fillRect(0, 0, bw, bh); ctx.restore(); ctx.strokeStyle = C(0.7); ctx.lineWidth = 3; ctx.strokeRect(1400, y - 6, bw, bh); }
    }
    y += Math.max(rows.length * lh, it.img ? 270 : 0) + size * 0.55; });
  overlay('scan', c.t); overlay('flicker', c.t); vignette(0.75);
}

function boardStrips(s, c) {
  s.items.forEach(it => it.n0 = s.n0 || 0);
  const n = s.items.length, due = boardDue(s, c); backdrop(c.t, c.k, s.bg, 0.5);
  const bh = Math.min(190, 760 / n), y0 = 560 - n * (bh + 14) / 2; ctx.save(); ctx.translate(W / 2, H / 2); ctx.rotate(-0.03); ctx.translate(-W / 2, -H / 2);
  s.items.forEach((it, i) => { const k = c.t - due[i]; if (k < 0) return; const a = out(k / 0.55), x = (i % 2 ? 1 : -1) * (1 - a) * W * 1.1, y = y0 + i * (bh + 14), pal = [['#0b0b0d', '#fff'], [RED, '#fff'], [PAPER, INK], [GOLD, INK]][i % 4];
    sound('whoosh', due[i]); ctx.save(); ctx.translate(x, 0); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.fillStyle = pal[0]; ctx.fillRect(-100, y, W + 200, bh); ctx.shadowColor = 'transparent';
    ctx.globalAlpha = 0.2; text(String(i + 1 + (s.n0 || 0)).padStart(2, '0'), 200, y + bh / 2 + 4, bh * 0.95, pal[1], SANS, 800); ctx.globalAlpha = 1;
    let size = Math.min(84, bh * 0.52); ctx.font = `800 ${size}px ${SANS}`; const w = ctx.measureText(it.label).width; if (w > 1400) size *= 1400 / w; text(it.label, 340, y + bh / 2 + 2, size, pal[1], SANS, 800, 'left'); ctx.restore(); });
  ctx.restore(); titleChip(s, c);
}
const boardAny = (s, c) => ({ desk: board, cork: boardCork, tags: boardTags, crt: boardCrt, strips: boardStrips }[(s._v && s._v.board) || 'desk'])(s, c);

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
  ctx.fillStyle = S2() ? '#16222b' : '#0a1018'; ctx.fillRect(0, 0, W, H);   // style 2: ocean colour, so sea with no satellite tiles does not show as black blocks
  const layers = [ep.geo.base, ...[...new Set([s.from_, ...s.pins.map(p => p[0])].filter(Boolean))].flatMap(k => P(k).levels)].sort((p, q) => p.z - q.z);
  for (const l of layers) { const k = 2 ** (Z - l.z), alpha = l.z === 5 ? 1 : clamp((Z - (l.z - 1.9)) / 0.8); if (alpha <= 0) continue;
    const x = sx(l.x0 * 256 / 2 ** l.z), y = sy(l.y0 * 256 / 2 ** l.z), w = l.w * k, h = l.h * k; if (x > W || y > H || x + w < 0 || y + h < 0) continue;
    ctx.globalAlpha = alpha; if (S2()) ctx.filter = 'saturate(0.45) brightness(0.6) contrast(1.2)'; ctx.drawImage(maps[l.file], x, y, w, h); ctx.filter = 'none'; ctx.globalAlpha = 1; }
  ctx.fillStyle = S2() ? 'rgba(10,26,48,0.38)' : 'rgba(8,14,26,0.30)'; ctx.fillRect(0, 0, W, H);   // style 2: a dark night map, the red pins and labels glow on it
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
    const L = left || (left === undefined && x + 90 + w > W - 20 && x - 90 - w > 20), x0 = Math.max(20, Math.min(W - 20 - w, L ? x - 90 - w : x + 90)), lx = L ? x0 + w : x0, y0 = y - 190;
    ctx.strokeStyle = '#fff'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(lerp(x, lx, p), lerp(y, y0 + 130, p)); ctx.stroke();
    ctx.fillStyle = 'rgba(12,10,9,0.92)'; ctx.fillRect(x0, y0, w * p, note ? 130 : 92); ctx.fillStyle = RED; ctx.fillRect(x0, y0, 8, note ? 130 : 92);
    if (p > 0.92) { text(label, x0 + 30, y0 + 46, 58, '#fff', SANS, 800, 'left'); if (note) text(note, x0 + 30, y0 + 101, 30, '#ffb3ad', MONO, 400, 'left'); } });
  if (s.date) type(c.t, c.t0 + 0.4, s.date, W / 2, 88, 54, PAPER, { plate: RED });
  text('Imagery: U.S. Geological Survey', W - 30, 24, 20, 'rgba(255,255,255,0.7)', SANS, 500, 'right');
}

const SCENES = {
  map, board: boardAny,
  // numbered points over a real photograph
  points(s, c) {
    const al = (s._v && s._v.points) || 'left';
    backdrop(c.t, c.k, s.bg, 0.3, true);
    const g = al === 'right' ? ctx.createLinearGradient(W, 0, 0, 0) : ctx.createLinearGradient(0, 0, W, 0);
    if (al === 'center') { g.addColorStop(0, 'rgba(10,8,7,0.82)'); g.addColorStop(0.5, 'rgba(10,8,7,0.7)'); g.addColorStop(1, 'rgba(10,8,7,0.82)'); } else { g.addColorStop(0, 'rgba(10,8,7,0.94)'); g.addColorStop(0.55, 'rgba(10,8,7,0.78)'); g.addColorStop(1, 'rgba(10,8,7,0.15)'); }
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    const n = s.items.length, gap = Math.min(178, 640 / n), y0 = 560 - (n - 1) * gap / 2, due = s.items.map((_, i) => i ? dueAt(c, i, n, 0.5, 2.0) : c.t0 + 0.2);
    let on0 = 0; due.forEach((d, i) => { if (c.t >= d) on0 = i; });
    const X = al === 'right' ? W - 130 : al === 'center' ? W / 2 : 130, ta = al === 'right' ? 'right' : al === 'center' ? 'center' : 'left';
    if (s.title) { const p = out(c.k / 0.6), bw = 110 * p; ctx.fillStyle = RED; ctx.fillRect(al === 'right' ? X - bw : al === 'center' ? X - bw / 2 : X, y0 - gap * 0.5 - 92, bw, 8); ctx.globalAlpha = p; text(s.title.toUpperCase(), X, y0 - gap * 0.5 - 46, 44, GOLD, SANS, 800, ta); ctx.globalAlpha = 1; }
    s.items.forEach((it, i) => { const k = c.t - due[i]; if (k < 0) return; sound('pin', due[i]);
      const a = out(k / 0.5), y = y0 + i * gap, on = i === on0, num = String(i + 1 + (s.n0 || 0)).padStart(2, '0');
      let size = 66; ctx.font = `800 ${size}px ${SANS}`; const w = ctx.measureText(it.label).width; if (w > 1250) size *= 1250 / w;
      ctx.save(); ctx.globalAlpha = a * (on ? 1 : 0.55); ctx.shadowColor = '#000'; ctx.shadowBlur = 18;
      if (al === 'left') { const x = 130 - (1 - a) * 90; ctx.fillStyle = on ? RED : 'rgba(236,228,210,0.35)'; ctx.fillRect(x, y - 44, 8, 88); text(num, x + 36, y, 48, on ? '#ff5248' : PAPER, SANS, 800, 'left'); text(it.label, x + 136, y + 2, size, '#fff', SANS, 800, 'left'); }
      else if (al === 'right') { const x = W - 138 + (1 - a) * 90; ctx.fillStyle = on ? RED : 'rgba(236,228,210,0.35)'; ctx.fillRect(x, y - 44, 8, 88); text(num, x - 28, y, 48, on ? '#ff5248' : PAPER, SANS, 800, 'right'); text(it.label, x - 128, y + 2, size, '#fff', SANS, 800, 'right'); }
      else { ctx.shadowBlur = 0; ctx.globalAlpha = a * 0.06; text(num, W / 2, y, gap * 1.25, '#fff', SANS, 800); ctx.globalAlpha = a * (on ? 1 : 0.6); ctx.shadowColor = '#000'; ctx.shadowBlur = 18; text(it.label, W / 2, y + 2 + (1 - a) * 30, size, on ? '#fff' : PAPER, SANS, 800); if (on) { ctx.fillStyle = RED; ctx.fillRect(W / 2 - 60, y + gap * 0.36, 120, 6); } }
      ctx.restore(); });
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
      const bv = (s._v && s._v.big) || 'slam', col = i === s.red ? '#ff5248' : '#fff', yy = y0 + i * gap;
      if (bv === 'glitch') { ctx.restore(); ctx.save(); const j = k < 0.45 ? (rnd(Math.floor(c.t * 30) + i) - 0.5) * 60 * (1 - k / 0.45) : (rnd(Math.floor(c.t * 12) + i) > 0.93 ? 14 : 0); ctx.globalAlpha = clamp(k / 0.12); ctx.globalCompositeOperation = 'lighter'; const ab = k < 0.45 || j ? 7 : 1.5; text(l, W / 2 + j - ab, yy, sz, 'rgba(255,40,60,0.9)', SANS, 800); text(l, W / 2 + j + ab, yy, sz, 'rgba(40,200,255,0.9)', SANS, 800); ctx.globalCompositeOperation = 'source-over'; text(l, W / 2 + j, yy, sz, col, SANS, 800); ctx.restore(); ctx.save(); }
      else if (bv === 'wipe') { const p = ease(k / 0.7); ctx.restore(); ctx.save(); ctx.beginPath(); ctx.rect(0, yy - sz, W * p, sz * 2); ctx.clip(); ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = 26; text(l, W / 2, yy, sz, col, SANS, 800); ctx.restore(); if (p < 1) { ctx.fillStyle = RED; ctx.fillRect(W * p - 6, yy - sz * 0.62, 12, sz * 1.24); } ctx.save(); }
      else text(l, W / 2, yy + (1 - a) * sz * 1.2, sz, col, SANS, 800);
      ctx.restore(); });
    if (s.sub) type(c.t, c.at[n] ?? c.t0 + Math.min(1 + n, c.dur * 0.6), s.sub, W / 2, y0 + n * gap + 10, 40, DIM, { cps: 40 });
  },
  // a place or a moment at night: real photograph, date, short lines; a gunshot is only a flash, darkness and the sound
  scene(s, c) {
    const deep = hasDepth(s.bg); backdrop(c.t, c.k, s.bg, deep ? 0.32 : 0.55, deep);
    ctx.fillStyle = deep ? 'rgba(10,18,40,0.38)' : 'rgba(10,18,40,0.5)'; ctx.fillRect(0, 0, W, H);
    const shots = shotTimes(s, c);
    if (S2()) {                                       // style 2: date chip, green clock, place typed bottom left, names as tags
      const d = parseDate(s.date); dateChip(c.t, c.t0 + 0.15, d.day);
      realTag(c.t, c.t0 + 0.6, s.tag);
      if (!lcdClock(c.t, c, d.rest) && d.rest) type(c.t, c.t0 + 0.7, d.rest, 64, 228, 32, YEL, { left: true, cps: 40, cur: false });
      const caps = s.cap || [], place = s.place || caps[0], names = s.place ? caps : caps.slice(1);
      placeLabel(c.t, c.t0 + 0.9, place);
      names.forEach((l, i) => { const [nm, ...rest] = l.split(/,\s*/), sub = rest.map(x => /^\d+$/.test(x) ? x + ' YEARS OLD' : x.toUpperCase()).join('  ·  ');   // "Peter Pan, 66, is killed" -> PETER PAN / 66 YEARS OLD · IS KILLED
        nameTag(c.t, dueAt(c, i, names.length, 1.8, 1.6), nm, sub, 60, 690 - (names.length - 1 - i) * 118); });
      shots.forEach(a => { sound('shot', a); const dd = c.t - a; if (dd < 0) return; if (dd < 0.07) { ctx.fillStyle = 'rgba(255,240,215,0.9)'; ctx.fillRect(0, 0, W, H); } else if (dd < 1.1) { ctx.fillStyle = `rgba(0,0,0,${0.92 * (1 - Math.max(0, dd - 0.55) / 0.55)})`; ctx.fillRect(0, 0, W, H); } });
      return;
    }
    if (s.date) type(c.t, c.t0 + 0.3, s.date, W / 2, 130, 58, PAPER, { plate: RED });
    const tm = /(\d{1,2}):(\d{2})\s*(AM|PM)/i.exec(s.date || '');   // a time of night in the date: a clock in the corner keeps running
    if (tm) { const m0 = (+tm[1] % 12 + (/p/i.test(tm[3]) ? 12 : 0)) * 60 + +tm[2] - 4, m = m0 + Math.floor(Math.max(0, c.k) / 1.6), hh = Math.floor(m / 60) % 24, mm = m % 60;
      const str = `${(hh % 12) || 12}:${String(mm).padStart(2, '0')} ${hh < 12 ? 'AM' : 'PM'}`, a = out(c.k / 0.6);
      ctx.save(); ctx.globalAlpha = a; ctx.fillStyle = 'rgba(8,6,6,0.85)'; ctx.fillRect(W - 420, 210, 330, 96); ctx.fillStyle = RED; ctx.fillRect(W - 420, 210, 8, 96);
      ctx.shadowColor = '#ff3b30'; ctx.shadowBlur = 18; text(str, W - 250, 260, 58, '#ff5248', MONO, 700); ctx.restore();
      for (let j = 1; j * 1.6 < c.dur; j++) sound('click', c.t0 + j * 1.6); }
    (s.cap || []).forEach((l, i) => { const due = dueAt(c, i, s.cap.length, 1, 2), next = s.cap[i + 1] ? dueAt(c, i + 1, s.cap.length, 1, 2) : 1e9; if (c.t >= due && c.t < next) type(c.t, due, l, W / 2, 540, 62, PAPER, { plate: 'rgba(12,10,9,0.9)' }); });
    shots.forEach(a => { sound('shot', a); const d = c.t - a; if (d < 0) return; if (d < 0.07) { ctx.fillStyle = 'rgba(255,240,215,0.9)'; ctx.fillRect(0, 0, W, H); } else if (d < 1.1) { ctx.fillStyle = `rgba(0,0,0,${0.92 * (1 - Math.max(0, d - 0.55) / 0.55)})`; ctx.fillRect(0, 0, W, H); } });
  },
  counter(s, c) {
    backdrop(c.t, c.k, s.bg, 0.76);
    const n = s.items.length;
    s.items.forEach(([num, label, fmt], i) => { const t0 = dueAt(c, i, n, 0.3, 1.2), k = c.t - t0; if (k < 0) return; sound('hit', t0);
      const f = fmt || {}, x = W / 2 + (i - (n - 1) / 2) * (1700 / n), v = (num * out(k / 1.1)).toFixed(f.dec || 0);   // fmt: {pre: '$', suf: 'M', dec: 1}
      ctx.save(); ctx.globalAlpha = out(k / 0.3); ctx.shadowColor = '#000'; ctx.shadowBlur = 30; text((f.pre || '') + v + (f.suf || '') + (s.plus && i === s.plus - 1 ? '+' : ''), x, 480, 250, i % 2 ? '#fff' : '#ff5248', SANS, 800);
      ctx.fillStyle = GOLD; ctx.fillRect(x - 100 * out(k / 0.6), 630, 200 * out(k / 0.6), 6);
      wrap(label, 44, SANS, 700, 1500 / n).forEach((r, j) => text(r, x, 696 + j * 52, 44, '#fff', SANS, 700)); ctx.restore(); });
    if (s.title) type(c.t, c.t0 + 0.2, s.title, W / 2, 200, 54, GOLD);
  },
  photo(s, c) {
    if (S2() && hasDepth(s.img)) {   // style 2: full screen 2.5D, the name fades in BEHIND the person, a name tag and a REAL PHOTO note
      if (s.name) BETWEEN = () => { const a = clamp((c.k - 0.3) / 1.0); if (a <= 0) return; ctx.save(); ctx.globalAlpha = a * 0.96; ctx.letterSpacing = '6px';
        let size = 190; ctx.font = `800 ${size}px ${SANS}`; const nm = s.name.toUpperCase(), w = ctx.measureText(nm).width + 6 * nm.length; if (w > 1600) size *= 1600 / w;
        ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 30; text(s.name.toUpperCase(), W / 2, 300, size, '#fff', SANS, 800); ctx.restore(); };
      backdrop(c.t, c.k, s.img, 0.1, true); BETWEEN = null; sound('shutter', c.t0 + 0.05);
      const g = ctx.createLinearGradient(0, H * 0.5, 0, H); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.8)'); ctx.fillStyle = g; ctx.fillRect(0, H * 0.5, W, H * 0.5);
      realTag(c.t, c.t0 + 0.4, s.tag);
      const lines = s.side || s.cap || [];
      if (lines.length) nameTag(c.t, c.t0 + 1.2, lines[0], lines.slice(1, 2).join(''), 60, 760);
      const more = lines.slice(2);                     // further facts: one at a time on the same line
      more.forEach((l, i) => { const d0 = dueAt(c, i, more.length, 2.4, 1.6), d1 = i + 1 < more.length ? dueAt(c, i + 1, more.length, 2.4, 1.6) : 1e9;
        if (c.t >= d0 && c.t < d1) type(c.t, d0, l, 64, 880, 34, PAPER, { left: true, cps: 40, plate: 'rgba(12,10,9,0.85)', max: 1100 }); });
      (s.stamps || []).forEach((l, i) => stamp(c.t, dueAt(c, i, s.stamps.length, 1.6, 1.2), l, i % 2 ? 1580 : 1500, 230 + i * 120, 58, i % 2 ? 0.07 : -0.06));
      return;
    }
    if (s._v && s._v.deep) {      // 2.5D: the photo itself fills the screen and the camera moves through it
      backdrop(c.t, c.k, s.img, 0.12, true); sound('shutter', c.t0 + 0.05); sound('whoosh', c.t0 + 0.1);
      const g = ctx.createLinearGradient(0, H * 0.55, 0, H); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.78)'); ctx.fillStyle = g; ctx.fillRect(0, H * 0.55, W, H * 0.45);
      const lines = s.cap || (s.side ? [s.side.join('  ·  ')] : []);
      lines.forEach((l, i) => type(c.t, dueAt(c, i, lines.length, 0.6, 1.6), l, 110, 820 + i * 66, i ? 36 : 44, i ? GOLD : '#fff', { left: true, plate: i ? null : 'rgba(208,23,31,0.92)', cps: 40, max: 1600 }));
      (s.stamps || []).forEach((l, i) => stamp(c.t, dueAt(c, i, s.stamps.length, 1.6, 1.2), l, i % 2 ? 1580 : 1500, 170 + i * 120, 58, i % 2 ? 0.07 : -0.06));
      return;
    }
    backdrop(c.t, c.k, s.bg || s.img, 0.72);
    const side = !!s.side, z = 1 + 0.022 * Math.min(c.k, 12);
    ctx.save(); ctx.translate(side ? 640 : W / 2, 500); ctx.scale(z, z); ctx.translate(side ? -640 : -W / 2, -500);
    const box = frameBox(img[s.img], side ? 640 : W / 2, s.cap ? 450 : 500, side ? 820 : 1440, s.cap ? 700 : 820, c.k, s.circle ? 'plain' : (s._v && s._v.frame) || 'plain');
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
  clip(s, c) {
    if (s.audio) {                                     // a real recording with no picture: the place photo, a live waveform of the real sound, the words below
      const at = ep.lines[s.to - 1]; backdrop(c.t, c.k, s.bg, 0.62, true);
      ctx.fillStyle = 'rgba(6,6,8,0.55)'; ctx.fillRect(0, 300, W, 420);
      const f = (c.t - at) * s.fps, n = 96, bw = 1400 / n;
      for (let j = 0; j < n; j++) { const idx = Math.floor(f - (n - 1 - j) * 1.5), v = c.t >= at && idx >= 0 && idx < s.env.length ? s.env[idx] : 0.03;
        const h = 8 + v * 240; ctx.fillStyle = j > n - 6 ? RED : 'rgba(255,255,255,0.85)'; ctx.fillRect(260 + j * bw, 510 - h / 2, bw * 0.6, h); }
      ctx.fillStyle = RED; ctx.fillRect(W / 2 - 250, 330, 500, 64); text(c.t < at ? 'REAL RECORDING' : '● REAL RECORDING', W / 2, 363, 40, '#fff', SANS, 800, 'center');
      if (s.who) text(s.who, W / 2, 670, 34, YEL, SERIF, 400, 'center');
      if (s.tag) realTag(c.t, c.t0, s.tag); return;
    }
    const at = ep.lines[s.to - 1], im = clipCache.get(s.dir + 'f_' + String(clipIndex(s, c.t) + 1).padStart(5, '0') + '.jpg');
    ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
    if (im) {
      const pre = c.t < at, z = pre ? 1.0 + 0.04 * clamp(c.k / Math.max(0.5, at - c.t0)) : 1.0;
      const sc = Math.max(W / im.width, H / im.height), fit = Math.min(W / im.width, H / im.height);
      if (fit < sc * 0.86) { ctx.save(); ctx.filter = 'blur(28px) brightness(0.45)'; ctx.drawImage(im, 0, 0, im.width, im.height, -60, -60, W + 120, H + 120); ctx.restore(); }
      const k = fit < sc * 0.86 ? fit : sc, w = im.width * k * z, h = im.height * k * z;
      ctx.save(); if (pre) ctx.filter = 'grayscale(0.6) brightness(0.5)'; ctx.drawImage(im, (W - w) / 2, (H - h) / 2, w, h); ctx.restore();
    }
    if (c.t < at) { const a = clamp((c.t - c.t0 - 0.3) / 0.5);
      ctx.globalAlpha = a; ctx.fillStyle = RED; ctx.fillRect(W / 2 - 230, 470, 460, 74); text('REAL FOOTAGE', W / 2, 509, 46, '#fff', SANS, 800, 'center');
      if (s.who) text(s.who, W / 2, 590, 34, YEL, SERIF, 400, 'center'); ctx.globalAlpha = 1; }
    else { ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(70, 120, 11, 0, TAU); ctx.globalAlpha = 0.5 + 0.5 * Math.round((Math.sin(c.t * 5) + 1) / 2); ctx.fill(); ctx.globalAlpha = 1;
      text('REAL FOOTAGE', 94, 121, 28, '#fff', SANS, 800, 'left'); }
    if (s.tag) realTag(c.t, c.t0, s.tag);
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
  // style 2: a real headline as a card (publisher, the headline word for word, key words marked in yellow), optionally a real photo beside it
  headline(s, c) {
    backdrop(c.t, c.k, s.bg, 0.8); vignette(0.6);
    sound('paper', c.t0 + 0.05); sound('marker', c.t0 + 1.1);
    const im = s.img && img[s.img], cw = im ? 1040 : 1260, cx = im ? 640 : W / 2, a = out(c.k / 0.5), z = 1 + 0.012 * Math.min(c.k, 10);
    let size = 76, rows = wrap(s.title, size, SERIF, 700, cw - 120); while (rows.length > 4 && size > 50) rows = wrap(s.title, size -= 4, SERIF, 700, cw - 120);
    const lh = size * 1.22, ch = 190 + rows.length * lh + 70;
    ctx.save(); ctx.translate(cx, 500 + (1 - a) * 80); ctx.scale(z, z); ctx.rotate(-0.018); ctx.globalAlpha = a;
    ctx.shadowColor = 'rgba(0,0,0,0.75)'; ctx.shadowBlur = 60; ctx.shadowOffsetY = 26; ctx.fillStyle = '#f5f2ea'; ctx.fillRect(-cw / 2, -ch / 2, cw, ch); ctx.shadowColor = 'transparent';
    ctx.letterSpacing = '3px'; text(s.pub.toUpperCase(), -cw / 2 + 60, -ch / 2 + 70, 30, '#b3121b', SANS, 800, 'left'); ctx.letterSpacing = '0px';
    ctx.fillStyle = 'rgba(20,18,16,0.18)'; ctx.fillRect(-cw / 2 + 60, -ch / 2 + 108, cw - 120, 2);
    const mark = new Set((s.mark || []).map(w => w.toLowerCase())), y0 = -ch / 2 + 170 + size * 0.5, hp = ease((c.k - 1.1) / 0.9);
    rows.forEach((r, j) => { const y = y0 + j * lh; let x = -cw / 2 + 60; ctx.font = `700 ${size}px ${SERIF}`; const sp = ctx.measureText(' ').width;
      r.split(' ').forEach(wd => { const w = ctx.measureText(wd).width, bare = wd.replace(/[^A-Za-z0-9’'-]/g, '').toLowerCase();
        if (mark.has(bare) && hp > 0) { ctx.fillStyle = 'rgba(255,214,0,0.85)'; ctx.fillRect(x - 6, y - size * 0.52, (w + 12) * hp, size * 1.02); }
        text(wd, x, y, size, '#151311', SERIF, 700, 'left'); x += w + sp; }); });
    if (s.date) text(s.date, -cw / 2 + 60, ch / 2 - 48, 26, 'rgba(20,18,16,0.6)', MONO, 400, 'left');
    ctx.restore();
    if (im) { const k2 = c.k - 0.5; if (k2 > 0) { frameBox(im, 1500, 470, 560, 640, k2, 'polaroid'); if (s.who) nameTag(c.t, c.t0 + 1.4, s.who, s.whoSub || '', 1240, 840); } }
    text('COURTESY: ' + s.pub.toUpperCase(), W - 36, H - 128, 22, 'rgba(255,255,255,0.75)', SANS, 600, 'right');
  },
  // words from the record heard as a phone call (re-enacted in a second voice with a telephone sound; always labelled, never a face)
  call(s, c) {
    backdrop(c.t, c.k, s.bg, 0.88); ctx.fillStyle = 'rgba(3,5,9,0.6)'; ctx.fillRect(0, 0, W, H);
    sound('pickup', c.t0 + 0.02); sound('hangup', c.t0 + Math.max(0.5, c.dur - 1.0));
    const a = out(c.k / 0.5), live = c.k < c.dur - 1.0, sec = Math.floor(Math.max(0, c.k));
    ctx.save(); ctx.globalAlpha = a;
    ctx.fillStyle = 'rgba(10,10,12,0.9)'; ctx.beginPath(); ctx.roundRect(W / 2 - 560, 150, 1120, 700, 36); ctx.fill();
    ctx.strokeStyle = 'rgba(236,228,210,0.18)'; ctx.lineWidth = 2; ctx.stroke();
    if (!live || Math.floor(c.t * 2) % 2 === 0) { ctx.fillStyle = live ? '#ff3b30' : '#777'; ctx.beginPath(); ctx.arc(W / 2 - 250, 232, 13, 0, TAU); ctx.fill(); }
    text(live ? 'CALL CONNECTED' : 'CALL ENDED', W / 2 - 220, 233, 34, live ? '#ff5248' : '#999', MONO, 700, 'left');
    text(`${String(Math.floor(sec / 60)).padStart(2, '0')}:${String(sec % 60).padStart(2, '0')}`, W / 2 + 440, 233, 40, PAPER, MONO, 700, 'right');
    ctx.fillStyle = 'rgba(236,228,210,0.12)'; ctx.fillRect(W / 2 - 480, 285, 960, 2);
    let sz = 76; ctx.font = `800 ${sz}px ${SANS}`; const w = ctx.measureText(s.who).width; if (w > 960) sz *= 960 / w;
    text(s.who, W / 2, 380, sz, '#fff', SANS, 800);
    if (s.when) text(s.when, W / 2, 458, 36, GOLD, MONO, 400);
    const n = 56, bw = 12, gap = 6, x0 = W / 2 - n * (bw + gap) / 2;
    for (let i = 0; i < n; i++) { const env = live ? 0.25 + 0.75 * Math.abs(Math.sin(c.t * 7.3 + i * 0.5) * Math.sin(c.t * 2.1 + i * 0.23)) : 0.04, h = 10 + 150 * env * (0.5 + 0.5 * rnd(i + Math.floor(c.t * 12) * 57));
      ctx.fillStyle = i % 9 === 4 ? '#ff5248' : 'rgba(236,228,210,0.85)'; ctx.fillRect(x0 + i * (bw + gap), 610 - h / 2, bw, h); }
    ctx.restore();
    type(c.t, c.t0 + 0.4, s.note || 'RE-ENACTED  ·  WORDS FROM THE RECORD', W / 2, 800, 30, GOLD, { plate: 'rgba(0,0,0,0.6)', cps: 50 });
  },
  // teaser before the opening: the strongest pictures of the case in hard cuts, then the case name
  montage(s, c) {
    const keys = s.imgs.filter(k => img[k]), seg = s.seg || 0.5, n = keys.length, endCuts = n * seg, k = c.k;
    sound('riser', c.t0 + Math.max(0, endCuts - 1.0));
    if (k < endCuts) {
      const i = Math.floor(k / seg), kk = k - i * seg, key = keys[i], im = hasDepth(key) ? null : gradedBg(key, i % 2 ? 'mono' : 'blood', true);
      sound(i % 3 === 2 ? 'glitch' : 'whoosh', c.t0 + i * seg); if (i % 2 === 0) sound('hit', c.t0 + i * seg);
      const keep = cur; cur = { _v: { look: i % 2 ? 'mono' : 'blood', move: ['in', 'panL', 'out', 'panR', 'rise', 'drift'][i % 6], fx: 'none' } };
      ctx.save(); const z = 1.1 - 0.1 * out(kk / seg); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-W / 2, -H / 2);
      if (im) { const sc = Math.max(W / im.width, H / im.height) * 1.08; ctx.drawImage(im, W / 2 - im.width * sc / 2, H / 2 - im.height * sc / 2, im.width * sc, im.height * sc); } else drawDepth(key, cur._v.look, cur._v.move, kk * 6, true);
      ctx.restore(); cur = keep;
      if (kk < 0.09) { ctx.fillStyle = `rgba(255,250,240,${0.55 * (1 - kk / 0.09)})`; ctx.fillRect(0, 0, W, H); }
      overlay('scan', c.t); vignette(0.75);
      const fr = Math.floor(c.t * 30); if (rnd(fr) > 0.8) { ctx.save(); ctx.globalAlpha = 0.25; ctx.translate(-(fr * 131) % 256, -(fr * 71) % 256); ctx.fillStyle = ctx.createPattern(snow, 'repeat'); ctx.fillRect(0, 0, W + 256, H + 256); ctx.restore(); }
      ctx.fillStyle = RED; ctx.fillRect(60, 60, 18, 18); text('REC', 92, 70, 30, '#ff5248', MONO, 700, 'left');
      return;
    }
    const k2 = k - endCuts; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H); sound('hit', c.t0 + endCuts + 0.25);
    if (k2 > 0.25) { const p = out((k2 - 0.25) / 0.5), j = k2 < 0.6 ? (rnd(Math.floor(c.t * 30)) - 0.5) * 40 : 0;
      ctx.save(); ctx.globalAlpha = p; ctx.letterSpacing = '10px'; ctx.shadowColor = 'rgba(255,82,72,0.5)'; ctx.shadowBlur = 30;
      ctx.font = `800 120px ${SANS}`; const tw = ctx.measureText(s.title.toUpperCase()).width, ts = Math.min(120, Math.floor(120 * 1700 / Math.max(1, tw))); ctx.globalCompositeOperation = 'lighter'; text(s.title.toUpperCase(), W / 2 + j - 6, 520, ts, 'rgba(255,40,60,0.8)', SANS, 800); text(s.title.toUpperCase(), W / 2 + j + 6, 520, ts, 'rgba(40,200,255,0.8)', SANS, 800);
      ctx.globalCompositeOperation = 'source-over'; text(s.title.toUpperCase(), W / 2 + j, 520, ts, '#fff', SANS, 800); ctx.restore();
      if (s.sub) type(c.t, c.t0 + endCuts + 0.7, s.sub, W / 2, 640, 38, DIM, { cps: 40, cur: false }); }
  },
  // end of a chapter: what comes next, so the viewer stays
  next(s, c) {
    dark(c.t, '#0b0909'); overlay('scan', c.t); const k = c.k;
    sound('riser', c.t0); sound('hit', c.t0 + 0.9);
    type(c.t, c.t0 + 0.15, 'UP NEXT', W / 2, 330, 40, '#fff', { plate: RED, cps: 24, cur: false });
    const p = out((k - 0.9) / 0.5); if (p > 0) { ctx.save(); ctx.globalAlpha = p; const z = 1.08 - 0.08 * p; ctx.translate(W / 2, 500); ctx.scale(z, z); ctx.shadowColor = '#000'; ctx.shadowBlur = 30;
      let size = 112; ctx.font = `800 ${size}px ${SANS}`; const w = ctx.measureText(s.title.toUpperCase()).width; if (w > 1700) size *= 1700 / w; text(s.title.toUpperCase(), 0, 0, size, '#fff', SANS, 800); ctx.restore(); }
    if (s.sub) type(c.t, c.t0 + 1.5, s.sub, W / 2, 620, 38, GOLD, { cps: 36 });
    const wp = out((k - 1.2) / 0.8); if (wp > 0) { ctx.save(); ctx.strokeStyle = 'rgba(255,82,72,0.9)'; ctx.shadowColor = '#ff5248'; ctx.shadowBlur = 14; ctx.lineWidth = 4; ctx.beginPath();
      for (let x = -460 * wp; x <= 460 * wp; x += 6) { const e = 1 - Math.abs(x) / 470, y = 740 + Math.sin(x * 0.05 - c.t * 8) * 22 * e * (0.4 + 0.6 * Math.abs(Math.sin(c.t * 2))); x <= -460 * wp + 1 ? ctx.moveTo(W / 2 + x, y) : ctx.lineTo(W / 2 + x, y); } ctx.stroke(); ctx.restore(); }
    const end = clamp((k - (c.dur - 0.5)) / 0.5); if (end > 0) { ctx.fillStyle = `rgba(0,0,0,${end})`; ctx.fillRect(0, 0, W, H); }
  },
  // the closing card: the page name, over a midnight sky with a radio tower sending out a signal
  outro(s, c) {
    const k = c.k, t = c.t; let g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#03050c'); g.addColorStop(0.62, '#0c1730'); g.addColorStop(1, '#16294a'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    const fade = out(k / 1.6); ctx.save(); ctx.globalAlpha = fade;
    for (let i = 0; i < 130; i++) { const tw = 0.3 + 0.7 * Math.abs(Math.sin(t * (0.5 + rnd(i + 2) * 1.4) + i)); ctx.fillStyle = `rgba(235,240,255,${tw * 0.85})`; ctx.beginPath(); ctx.arc(rnd(i) * W, rnd(i + 1) * H * 0.62, 0.7 + rnd(i + 3) * 1.5, 0, TAU); ctx.fill(); }
    const m = ctx.createRadialGradient(1500, 240, 30, 1500, 240, 360); m.addColorStop(0, 'rgba(225,235,255,0.30)'); m.addColorStop(1, 'rgba(225,235,255,0)'); ctx.fillStyle = m; ctx.fillRect(1100, 0, 820, 640);
    const md = ctx.createRadialGradient(1480, 220, 10, 1500, 240, 100); md.addColorStop(0, '#f4f7ff'); md.addColorStop(1, '#bcc7e0'); ctx.fillStyle = md; ctx.beginPath(); ctx.arc(1500, 240, 94, 0, TAU); ctx.fill();
    ctx.fillStyle = '#09111f'; ctx.beginPath(); ctx.moveTo(0, 820); for (let x = 0; x <= W; x += 40) ctx.lineTo(x, 790 + Math.sin(x / 310) * 36 + Math.sin(x / 90) * 8); ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.fill();
    ctx.fillStyle = '#04070e'; ctx.beginPath(); ctx.moveTo(0, 930); for (let x = 0; x <= W; x += 40) ctx.lineTo(x, 900 + Math.sin(x / 240 + 2) * 30); ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.fill();
    const bx = 330, by = 330, base = 810; ctx.strokeStyle = '#04070e'; ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(bx - 78, base); ctx.lineTo(bx, by); ctx.lineTo(bx + 78, base); ctx.stroke(); ctx.lineWidth = 4;
    for (let j = 0; j < 9; j++) { const y1 = by + (base - by) * (j + 1) / 9.5, w1 = 78 * (y1 - by) / (base - by); ctx.beginPath(); ctx.moveTo(bx - w1, y1); ctx.lineTo(bx + w1, y1); ctx.stroke(); if (j) { const y0 = by + (base - by) * j / 9.5, w0 = 78 * (y0 - by) / (base - by); ctx.beginPath(); ctx.moveTo(bx - w0, y0); ctx.lineTo(bx + w1, y1); ctx.moveTo(bx + w0, y0); ctx.lineTo(bx - w1, y1); ctx.stroke(); } }
    const on = 0.55 + 0.45 * Math.sin(t * 5), bg2 = ctx.createRadialGradient(bx, by, 0, bx, by, 70); bg2.addColorStop(0, `rgba(255,80,70,${0.9 * on})`); bg2.addColorStop(1, 'rgba(255,80,70,0)'); ctx.fillStyle = bg2; ctx.fillRect(bx - 80, by - 80, 160, 160); ctx.fillStyle = '#ff5248'; ctx.beginPath(); ctx.arc(bx, by, 7, 0, TAU); ctx.fill();
    for (let j = 0; j < 4; j++) { const age = k - 1.0 - j * 1.35; if (age > 0 && age < 4.4) { ctx.strokeStyle = `rgba(255,96,86,${(1 - age / 4.4) * 0.5})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(bx, by, age * 330, 0, TAU); ctx.stroke(); ctx.lineWidth = 1.5; ctx.beginPath(); ctx.arc(bx, by, age * 330 + 16, 0, TAU); ctx.stroke(); } sound('ping', c.t0 + 1.0 + j * 1.35); }
    ctx.restore();
    const cx = W / 2 + 150, p = out((k - 2.0) / 1.2);
    if (p > 0) { ctx.save(); ctx.globalAlpha = p; ctx.translate(cx, 470 + (1 - p) * 26); ctx.letterSpacing = '16px'; ctx.font = `800 132px ${SANS}`; const w1 = ctx.measureText('MIDNIGHT ').width, w2 = ctx.measureText('SIGNAL').width, x0 = -(w1 + w2) / 2;
      ctx.shadowColor = 'rgba(255,82,72,0.55)'; ctx.shadowBlur = 40; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#f4f1ea'; ctx.fillText('MIDNIGHT', x0, 0); ctx.fillStyle = '#ff5248'; ctx.fillText('SIGNAL', x0 + w1, 0); ctx.restore(); sound('hit', c.t0 + 2.0); }
    const wp = out((k - 2.8) / 1.0); if (wp > 0) { const half = 520 * wp, amp = 30 * (0.35 + 0.65 * Math.pow(Math.sin(t * 2.2), 2)); ctx.save(); ctx.strokeStyle = 'rgba(255,82,72,0.95)'; ctx.shadowColor = '#ff5248'; ctx.shadowBlur = 16; ctx.lineWidth = 4; ctx.beginPath();
      for (let x = -half; x <= half; x += 6) { const e = Math.pow(1 - Math.abs(x) / 540, 0.8), y = 600 + (Math.sin(x * 0.045 - t * 7) * 0.7 + Math.sin(x * 0.12 + t * 3) * 0.3) * amp * e; x === -half ? ctx.moveTo(cx + x, y) : ctx.lineTo(cx + x, y); } ctx.stroke(); ctx.restore(); }
    type(t, c.t0 + 3.5, 'TRUE CRIME  ·  TOLD AFTER DARK', cx, 700, 36, 'rgba(236,228,210,0.85)', { cps: 28, cur: false, plate: null });
    if (k > 5.4) { ctx.save(); ctx.globalAlpha = out((k - 5.4) / 0.8) * (0.75 + 0.25 * Math.sin(t * 3)); ctx.letterSpacing = '9px'; text('FOLLOW FOR THE NEXT CASE', cx, 820, 34, GOLD, SANS, 700); ctx.restore(); }
    if (k < 1.4) { const a = 1 - k / 1.4; ctx.save(); ctx.globalAlpha = a * 0.8; const n = Math.floor(t * 24); ctx.translate(-(n * 131) % 256, -(n * 71) % 256); ctx.fillStyle = ctx.createPattern(snow, 'repeat'); ctx.fillRect(0, 0, W + 256, H + 256); ctx.restore(); }
    sound('static', c.t0); sound('riser', c.t0 + 0.4);
    const end = clamp((k - (c.dur - 1.0)) / 1.0); if (end > 0) { ctx.fillStyle = `rgba(0,0,0,${end})`; ctx.fillRect(0, 0, W, H); }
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
  const span = (part.join(' ').length + 1) / (total + 1) * (end - start), chars = part.map(w => w.length + 1), sum = chars.reduce((a, b) => a + b, 0);
  let on = part.length - 1, run = acc; for (let j = 0; j < part.length; j++) { run += chars[j] / sum * span; if (t < run) { on = j; break; } }
  let x = x0; part.forEach((word, j) => { ctx.font = `700 42px ${SANS}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    if (j === on) { ctx.fillStyle = RED; ctx.beginPath(); ctx.roundRect(x - 8, y - 27, widths[j] + 16, 54, 6); ctx.fill(); }
    ctx.globalAlpha = j > on ? 0.55 : 1; ctx.fillStyle = j === on ? '#fff' : isKey(word) ? GOLD : '#fff'; ctx.fillText(word, x, y); ctx.globalAlpha = 1; x += widths[j] + sp; });
}

const sceneAt = t => { let i = 0; while (i + 1 < ep.scenes.length && t >= ep.lines[ep.scenes[i + 1].from]) i++; return i; };
const bounds = i => [i ? ep.lines[ep.scenes[i].from] : 0, i + 1 < ep.scenes.length ? ep.lines[ep.scenes[i + 1].from] : ep.t_end];
function drawScene(i, t) {
  const s = ep.scenes[i], [t0, t1] = bounds(i), at = ep.lines.slice(s.from, s.to).map(x => x + 0.2);
  cur = s; ctx.save(); SHOT = null;
  if (S2() && CUT_KINDS.includes(s.k)) {               // style 2: the picture cuts to a new framing every 1.9 s (opening) or 2.7 s, like a real edit
    const len = s.shot || (ep.seed === 1 && t0 < 75 ? 1.9 : 2.7), k = t - t0, n = Math.floor(k / len), face = s.k === 'photo';
    const list = face ? FACE_FRAMINGS : FRAMINGS, off = Math.floor(rnd(i * 13 + ep.seed) * list.length);
    SHOT = { n, k: k - n * len, f: list[(n + (n ? off : 0)) % list.length], pull: n === 0 ? i < 4 : n % 3 === 1 };
    for (let j = 1; j * len < t1 - t0 - 0.6; j++) if (j % 4 === 0) sound('whoosh', t0 + j * len);   // a whoosh on about one cut in four, not every cut
  }
  if (S2() && s.word) { const [wd, li] = Array.isArray(s.word) ? s.word : [s.word, 0]; SCENES[s.k](s, { t, k: t - t0, dur: t1 - t0, t0, at }); SHOT = null;
    wordPop(t, (at[li] ?? t0) + 0.6, wd); ctx.restore(); return; }
  if (!S2() && t1 - t0 > 7 && !NO_PUNCH.includes(s.k)) { const k = t - t0, seg = Math.floor(k / 4), z = seg % 2 ? 1 + 0.045 * out((k - seg * 4) / 0.14) : 1 + 0.045 * (1 - out((k - seg * 4) / 0.14)) * (seg > 0);
    ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-W / 2, -H / 2); }
  SCENES[s.k](s, { t, k: t - t0, dur: t1 - t0, t0, at }); SHOT = null; ctx.restore();
}
// style 2 transitions: a light-leak burn (orange, or red-pink) and a whip pan with motion blur
function leak(p, warm) {
  const a = clamp(1 - Math.abs(p - 0.45) * 2.3); if (a <= 0) return;
  const x = lerp(-W * 0.6, W * 1.2, p), g = ctx.createLinearGradient(x - 900, 0, x + 900, H * 0.4);
  const c1 = warm ? '255,120,20' : '255,50,90', c2 = warm ? '255,226,90' : '255,160,90';
  g.addColorStop(0, `rgba(${c1},0)`); g.addColorStop(0.4, `rgba(${c1},${0.85 * a})`); g.addColorStop(0.6, `rgba(${c2},${0.95 * a})`); g.addColorStop(1, `rgba(${c2},0)`);
  ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = `rgba(255,240,210,${0.55 * a * a})`; ctx.fillRect(0, 0, W, H); ctx.restore();
}
const TR = 0.5, NO_PUNCH = ['map', 'source', 'doc', 'hook', 'outro', 'montage', 'next', 'title', 'call'];
function frame(t) {
  const i = sceneAt(t), [t0] = bounds(i), k = t - t0, now = ep.scenes[i].k;
  if (i > 0 && k < TR) {
    if (prevKey !== i) { const keep = ctx; ctx = prevCanvas.getContext('2d'); ctx.clearRect(0, 0, W, H); drawScene(i - 1, t0 - 0.02); ctx = keep; prevKey = i; }
    const p = ease(k / TR), kind = ['hook', 'montage'].includes(ep.scenes[i - 1].k) ? 'flash' : (ep.scenes[i]._v && ep.scenes[i]._v.trans) || 'fade';
    if (kind !== 'fade') sound(kind === 'flash' ? 'shutter' : kind === 'glitch' || kind === 'static' ? 'glitch' : 'whoosh', t0);
    ctx.drawImage(prevCanvas, 0, 0); ctx.save();
    if (kind === 'leak' || kind === 'leak2') { if (p > 0.42) layer(i, t); leak(p, kind === 'leak'); }
    else if (kind === 'whip' || kind === 'whip2') { const d = kind === 'whip' ? 1 : -1, b = Math.sin(Math.PI * p) * 26; ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
      ctx.filter = `blur(${b}px)`; ctx.drawImage(prevCanvas, -d * p * W, 0); ctx.translate(d * (1 - p) * W, 0); layer(i, t); ctx.filter = 'none'; }
    else if (kind === 'fade') { ctx.globalAlpha = p; layer(i, t); }
    else if (kind === 'zoom') { ctx.globalAlpha = p; ctx.translate(W / 2, H / 2); ctx.scale(1.12 - 0.12 * p, 1.12 - 0.12 * p); ctx.translate(-W / 2, -H / 2); layer(i, t); }
    else if (kind === 'wipe') { ctx.beginPath(); ctx.moveTo(-300, 0); ctx.lineTo(p * (W + 600) - 300, 0); ctx.lineTo(p * (W + 600) - 600, H); ctx.lineTo(-300, H); ctx.clip(); layer(i, t); ctx.restore(); ctx.save(); ctx.strokeStyle = RED; ctx.lineWidth = 10; ctx.beginPath(); ctx.moveTo(p * (W + 600) - 300, 0); ctx.lineTo(p * (W + 600) - 600, H); ctx.stroke(); }
    else if (kind === 'slide') { ctx.drawImage(prevCanvas, -p * W * 0.25, 0); ctx.translate((1 - p) * W, 0); layer(i, t); ctx.restore(); ctx.save(); ctx.fillStyle = `rgba(0,0,0,${0.5 * (1 - p)})`; ctx.fillRect((1 - p) * W - 40, 0, 40, H); }
    else if (kind === 'glitch') { const L = layerCanvas(i, t), sh = H / 16, fr = Math.floor(t * 30), amt = 1 - Math.abs(2 * p - 1); for (let j = 0; j < 16; j++) ctx.drawImage(rnd(j * 3 + fr) < p ? L : prevCanvas, 0, j * sh, W, sh, (rnd(j * 7 + fr) - 0.5) * 220 * amt, j * sh, W, sh); }
    else if (kind === 'iris') { ctx.beginPath(); ctx.arc(W / 2, H / 2, p * 1300, 0, TAU); ctx.clip(); layer(i, t); ctx.restore(); ctx.save(); ctx.strokeStyle = `rgba(255,255,255,${0.7 * (1 - p)})`; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(W / 2, H / 2, p * 1300, 0, TAU); ctx.stroke(); }
    else if (kind === 'static') { if (p > 0.5) ctx.drawImage(layerCanvas(i, t), 0, 0); const fr = Math.floor(t * 30); ctx.globalAlpha = Math.sin(p * Math.PI) * 0.9; ctx.translate(-(fr * 131) % 256, -(fr * 71) % 256); ctx.fillStyle = ctx.createPattern(snow, 'repeat'); ctx.fillRect(0, 0, W + 256, H + 256); }
    else { if (p > 0.45) layer(i, t); ctx.fillStyle = `rgba(255,250,235,${1 - Math.abs(p - 0.45) * 2.2})`; ctx.fillRect(0, 0, W, H); }
    ctx.restore();
  } else drawScene(i, t);
  if (ep.tag && !['map', 'source', 'doc', 'board', 'points', 'hook', 'title', 'outro', 'montage', 'next'].includes(now)) { ctx.fillStyle = RED; ctx.fillRect(34, 30, 10, 40); text(ep.tag.toUpperCase(), 58, 51, 26, 'rgba(236,228,210,0.85)', SANS, 700, 'left'); }
  if (now !== 'montage') { ctx.fillStyle = RED; ctx.fillRect(0, 0, W * clamp(t / ep.t_end), 5); }
  const v = ctx.createRadialGradient(W / 2, H / 2, 640, W / 2, H / 2, 1240); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.4)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  const n = Math.floor(t * 30); ctx.save(); ctx.translate(-(n * 97) % 256, -(n * 53) % 256); ctx.fillStyle = ctx.createPattern(grain, 'repeat'); ctx.fillRect(0, 0, W + 256, H + 256); ctx.restore();
  subtitles(t);
}
let zoomLayer;
function layerCanvas(i, t) { zoomLayer = zoomLayer || canv(W, H); const keep = ctx; ctx = zoomLayer.getContext('2d'); ctx.clearRect(0, 0, W, H); drawScene(i, t); ctx = keep; return zoomLayer; }
function layer(i, t) { ctx.drawImage(layerCanvas(i, t), 0, 0); }
function sounds() { sfx.clear(); for (let t = 0; t < ep.t_end; t += 0.2) frame(t); prevKey = null; return { sfx: [...sfx.values()] }; }
// real footage (scene kind "clip"): pictures cut by build3.py, loaded just before the frame that needs them
const clipCache = new Map();
function clipIndex(s, t) { const at = ep.lines[s.to - 1]; return Math.max(0, Math.min(s.nf - 1, Math.floor((t - at) * s.fps))); }
async function prepare(t) {
  const i = sceneAt(t), want = [];
  for (const j of [i - 1, i]) { const s = ep.scenes[j]; if (!s || s.k !== 'clip' || s.audio) continue; const [, t1] = bounds(j); want.push(s.dir + 'f_' + String(clipIndex(s, Math.min(t, t1 - 0.02)) + 1).padStart(5, '0') + '.jpg'); }
  for (const f of want) if (!clipCache.has(f)) { try { clipCache.set(f, await load(ep.base + f)); } catch (e) { clipCache.set(f, null); } }
  if (clipCache.size > 40) for (const k of [...clipCache.keys()].slice(0, clipCache.size - 40)) if (!want.includes(k)) clipCache.delete(k);
}
window.Scene = { init, render: frame, sounds, prepare };
})();
