// Documentary engine, second generation (case 002 onward). render(t) is a pure function of time.
// Evidence boards, night reconstructions, camera moves, varied transitions, highlighted subtitles.
// We never draw a face: people made here are blank silhouettes.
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
let ctx, main, ep, img = {}, src = {}, maps = {}, grain, cork, prevCanvas, prevKey = null;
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

async function init(canvas, data) {
  main = canvas; ctx = canvas.getContext('2d'); ep = data;
  for (const [k, p] of Object.entries(ep.images)) img[k] = await load(ep.base + p);
  for (const [k, p] of Object.entries(ep.maps || {})) maps[k] = { im: await load(ep.base + p + '.jpg'), xy: await (await fetch(ep.base + p + '.json')).json() };
  for (const s of ep.scenes) {
    if (s.k === 'source' && !src[s.id]) {
      const page = await load(`${ep.base}sources/${s.id}.png`), meta = await (await fetch(`${ep.base}sources/${s.id}.json`)).json();
      src[s.id] = { page, soft: blurred(page, 9), rows: rowsOf(meta.rects.map(r => r.map(v => v * meta.scale))) };
    }
    if (s.k === 'doc' && !s.soft) { const im = img[s.img]; s.soft = blurred(im, Math.max(5, im.width / 170)); }
  }
  grain = canv(256, 256);
  let g = grain.getContext('2d'); const d = g.createImageData(256, 256);
  let n = 7; for (let i = 0; i < d.data.length; i += 4) { n = (n * 16807) % 2147483647; d.data[i] = d.data[i + 1] = d.data[i + 2] = n % 255; d.data[i + 3] = 13; }
  g.putImageData(d, 0, 0);
  cork = canv(W * 1.2, H * 1.2); g = cork.getContext('2d');
  g.fillStyle = '#2c2119'; g.fillRect(0, 0, cork.width, cork.height);
  for (let i = 0; i < 26000; i++) { g.fillStyle = rnd(i) > 0.5 ? 'rgba(160,120,80,0.10)' : 'rgba(0,0,0,0.16)'; g.beginPath(); g.arc(rnd(i + 1) * cork.width, rnd(i + 2) * cork.height, 1 + rnd(i + 3) * 3.5, 0, TAU); g.fill(); }
  prevCanvas = canv(W, H);
}

// When each of n items appears: on its own narration line if there are enough lines, else spread over the scene.
const dueAt = (c, i, n, first, step) => c.at.length >= n ? c.at[i] : c.t0 + first + i * Math.min(step, Math.max(0.3, c.dur - first - 0.8) / n);
const CUES = { phone: 'ring', dog: 'dog', gavel: 'gavel', bars: 'cell', clock: 'clock', window: 'glass', car: 'engine', shoe: 'steps', camera: 'shutter', alert: null };
const cue = (name, t) => CUES[name] && sound(CUES[name], t);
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
  if (n < s.length + cps && Math.floor(t * 3) % 2 === 0) { ctx.fillStyle = RED; ctx.fillRect(x0 + ctx.measureText(part).width + 6, y - size * 0.44, size * 0.4, size * 0.88); }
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
const credit = s => s && text(s, W - 30, 24, 20, 'rgba(236,228,210,0.55)', SANS, 500, 'right');
function dark(t, tone = '#110f0e') {
  ctx.fillStyle = tone; ctx.fillRect(0, 0, W, H);
  const g = ctx.createRadialGradient(W / 2 + Math.sin(t * 0.3) * 260, 420, 80, W / 2, 500, 1100);
  g.addColorStop(0, 'rgba(120,60,40,0.28)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 46; i++) { const x = (rnd(i) * W + t * (8 + rnd(i + 9) * 16)) % W, y = (rnd(i + 3) * H - t * (6 + rnd(i + 5) * 10) + H * 40) % H; ctx.fillStyle = `rgba(236,228,210,${0.05 + rnd(i + 7) * 0.12})`; ctx.beginPath(); ctx.arc(x, y, 1.2 + rnd(i + 2) * 2.2, 0, TAU); ctx.fill(); }
}
function atmos(t, v) {
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  if (v % 3 === 0) for (let i = 0; i < 6; i++) { const r = ((t * 46 + i * 210) % 1260); ctx.strokeStyle = `rgba(208,60,40,${0.16 * (1 - r / 1260)})`; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(W / 2, H / 2, r, 0, TAU); ctx.stroke(); }
  else if (v % 3 === 1) { ctx.strokeStyle = 'rgba(208,60,40,0.14)'; ctx.lineWidth = 3; for (let i = 0; i < 12; i++) { ctx.beginPath(); ctx.moveTo(rnd(i) * W + Math.sin(t * 0.3 + i) * 90, 0); ctx.lineTo(rnd(i + 30) * W + Math.cos(t * 0.25 + i) * 90, H); ctx.stroke(); } }
  else { ctx.strokeStyle = 'rgba(150,170,220,0.09)'; ctx.lineWidth = 2; for (let x = -((t * 20) % 120); x < W; x += 120) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); } for (let y = 0; y < H; y += 120) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); } }
  const bx = ((t * 130) % 2900) - 500, g = ctx.createLinearGradient(bx, 0, bx + 460, 200); g.addColorStop(0, 'rgba(255,190,120,0)'); g.addColorStop(0.5, 'rgba(255,190,120,0.09)'); g.addColorStop(1, 'rgba(255,190,120,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.restore();
}
function living(s, c, shade) {
  Scenery.draw(ctx, s.paint, c.t, c.k); ctx.fillStyle = `rgba(10,8,9,${shade})`; ctx.fillRect(0, 0, W, H); sceneSound(s.paint, c);
}
const SOUNDS = { highway: [['crickets:0', 0]], river: [['crickets:0', 0]], pickup: [['door', 0.4]], polygraph: [['type:60', 0.3], ['gavel', 3.7]], freezer: [['door', 0.3], ['pin', 1.3]], lake: [['crickets:0', 0]], beetle: [['door', 0.4]], sling: [['steps', 0.5]], badge: [['pin', 0.9]], jump: [['glitch', 1.6], ['hit', 2.4]], ceiling: [['cell', 0.6]], lineup: [['marker', 2.6]], tv: [['click', 0.2]], forest: [['crickets:0', 0]], prison: [['heart', 1.0]], database: [['type:40', 0.3], ['pin', 3.4]], disk: [['click', 0.9], ['type:14', 2.6]], news: [['paper', 0.3], ['marker', 2.4]], diskinfo: [['click', 0.6], ['pin', 1.7], ['pin', 2.8], ['hit', 3.9]], web: [['type:28', 0.3], ['click', 2.2], ['hit', 3.3]], package: [['steps', 0.5], ['paper', 1.6]], cereal: [['steps', 0.4], ['click', 2.0]], church: [['crickets:0', 0]], letter: [['type:40', 0.3]], phone: [['ring', 0.3]], store: [['steps', 0.6], ['hit', 2.2]], court: [['gavel', 0.5]], cell: [['cell', 1.0]], arrest: [['siren', 0.3], ['steps', 1.2]],
  search: [['steps', 0.4], ['click', 1.0], ['glass', 0]], window: [['door', 1.3]], trash: [['paper', 1.2]], desk: [['paper', 0.3], ['paper', 1.2]], lab: [['pin', 0.6], ['pin', 1.4]],
  computer: [['type:40', 0.3]], garage: [['clink', 1.0], ['clink', 2.4]], car: [['click', 1.0]], suburb: [['crickets:0', 0]], coast: [['rain:0', 0]] };
function sceneSound(mode, c) {
  for (const [kind, off] of SOUNDS[mode] || []) { if (mode === 'search' && kind === 'glass') continue; if (kind.endsWith(':0')) sound(kind.replace(':0', ':' + Math.round(c.dur)), c.t0); else if (off < c.dur) sound(kind, c.t0 + off); }
}
function backdrop(t, k, key, shade = 0.62) {
  if (!key) return dark(t);
  const im = img[key], s = Math.max(W / im.width, H / im.height) * (1.06 + 0.012 * k);
  ctx.drawImage(im, W / 2 - im.width * s / 2 - k * 6, H / 2 - im.height * s / 2 - k * 2, im.width * s, im.height * s);
  ctx.fillStyle = `rgba(12,9,8,${shade})`; ctx.fillRect(0, 0, W, H);
}
function photo(im, cx, cy, maxW, maxH, k, rot = 0, pin = false) {
  const s = Math.min(maxW / im.width, maxH / im.height), w = im.width * s, h = im.height * s, a = out(k / 0.6);
  ctx.save(); ctx.globalAlpha = a; ctx.translate(cx, cy + (1 - a) * 70); ctx.rotate(rot * (1 + (1 - a) * 3));
  ctx.shadowColor = 'rgba(0,0,0,0.7)'; ctx.shadowBlur = 46; ctx.shadowOffsetY = 22;
  ctx.fillStyle = PAPER; ctx.fillRect(-w / 2 - 14, -h / 2 - 14, w + 28, h + 28); ctx.shadowColor = 'transparent';
  ctx.drawImage(im, -w / 2, -h / 2, w, h);
  if (pin) drawPin(0, -h / 2 - 6);
  ctx.restore();
  return { x: cx - w / 2, y: cy - h / 2, w, h };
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

// ---------- icons (simple line drawings, centred on 0,0, about 150 wide) ----------
function icon(name, x, y, s, color = PAPER, k = 1) {
  ctx.save(); ctx.translate(x, y); const sc = back(clamp(k / 0.5)) * s; ctx.scale(sc, sc);
  ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  if (k < 1.3) ctx.setLineDash([Math.max(1, k * 620), 4000]);
  if (color !== '#7a1f1c') { ctx.shadowColor = color; ctx.shadowBlur = 26; }
  const P = pts => { ctx.beginPath(); pts.forEach(([a, b], i) => i ? ctx.lineTo(a, b) : ctx.moveTo(a, b)); ctx.stroke(); };
  const C = (a, b, r, fill) => { ctx.beginPath(); ctx.arc(a, b, r, 0, TAU); fill ? ctx.fill() : ctx.stroke(); };
  const R = (a, b, w, h, r = 8) => { ctx.beginPath(); ctx.roundRect(a, b, w, h, r); ctx.stroke(); };
  switch (name) {
    case 'fingerprint': for (let i = 1; i <= 6; i++) { ctx.beginPath(); ctx.ellipse(0, 6, i * 10, i * 12.5, 0, Math.PI * (0.85 + rnd(i) * 0.2), Math.PI * (2.2 + rnd(i + 1) * 0.5)); ctx.stroke(); } break;
    case 'dna': for (const d of [1, -1]) { ctx.beginPath(); for (let i = -70; i <= 70; i += 5) { const a = d * Math.sin(i / 22) * 34; i === -70 ? ctx.moveTo(a, i) : ctx.lineTo(a, i); } ctx.stroke(); } for (let i = -60; i <= 60; i += 17) P([[Math.sin(i / 22) * 30, i], [-Math.sin(i / 22) * 30, i]]); break;
    case 'window': R(-62, -62, 124, 124); P([[0, -62], [0, 62]]); P([[-62, 0], [62, 0]]); break;
    case 'phone': R(-34, -66, 68, 132, 16); P([[-10, 46], [10, 46]]); ctx.lineWidth = 6; for (const d of [-1, 1]) for (const r of [24, 40]) { ctx.beginPath(); ctx.arc(d * 40, -20, r, d > 0 ? -0.7 : Math.PI - 0.7, d > 0 ? 0.7 : Math.PI + 0.7); ctx.stroke(); } break;
    case 'badge': P([[0, -70], [56, -44], [46, 30], [0, 70], [-46, 30], [-56, -44], [0, -70]]); P([[0, -30], [9, -6], [34, -6], [14, 10], [22, 34], [0, 20], [-22, 34], [-14, 10], [-34, -6], [-9, -6], [0, -30]]); break;
    case 'car': P([[-70, 20], [-60, -6], [-36, -10], [-20, -38], [28, -38], [50, -10], [70, -4], [70, 20], [-70, 20]]); C(-42, 26, 16); C(42, 26, 16); break;
    case 'bike': C(-48, 22, 34); C(48, 22, 34); P([[-48, 22], [-14, -28], [30, -28], [2, 22], [-48, 22]]); P([[30, -28], [48, 22]]); P([[-14, -28], [2, 22]]); P([[24, -46], [44, -46]]); break;
    case 'shoe': P([[-66, -10], [-44, -18], [-18, -44], [6, -42], [10, -16], [58, 6], [68, 26], [-66, 26], [-66, -10]]); P([[-66, 40], [68, 40]]); break;
    case 'knot': ctx.beginPath(); ctx.ellipse(-24, 0, 34, 22, 0.5, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.ellipse(24, 0, 34, 22, -0.5, 0, TAU); ctx.stroke(); P([[-56, 40], [-24, 14]]); P([[56, 40], [24, 14]]); break;
    case 'plate': ctx.beginPath(); ctx.ellipse(0, 18, 68, 22, 0, 0, TAU); ctx.stroke(); ctx.beginPath(); ctx.ellipse(0, -6, 52, 17, 0, 0, TAU); ctx.stroke(); P([[-20, -30], [-28, -52]]); P([[20, -30], [28, -52]]); break;
    case 'flashlight': P([[-66, 30], [6, -12], [22, 14], [-50, 56], [-66, 30]]); P([[6, -12], [24, -36], [52, 12], [22, 14]]); P([[48, -30], [70, -48]]); P([[58, -6], [82, -10]]); break;
    case 'clock': C(0, 0, 64); P([[0, 0], [0, -38]]); P([[0, 0], [28, 14]]); break;
    case 'house': P([[-68, -4], [0, -62], [68, -4]]); P([[-52, -14], [-52, 58], [52, 58], [52, -14]]); R(-14, 12, 28, 46, 3); break;
    case 'file': P([[-48, -66], [22, -66], [50, -38], [50, 66], [-48, 66], [-48, -66]]); P([[22, -66], [22, -38], [50, -38]]); for (let i = 0; i < 4; i++) P([[-28, -10 + i * 20], [30, -10 + i * 20]]); break;
    case 'search': C(-12, -12, 44); P([[20, 20], [62, 62]]); break;
    case 'gavel': ctx.save(); ctx.translate(-8, -20); ctx.rotate(-0.78); R(-50, -24, 100, 48, 10); P([[0, 24], [0, 100]]); ctx.restore(); R(2, 48, 72, 18, 6); break;
    case 'key': C(-36, 0, 28); P([[-8, 0], [66, 0]]); P([[44, 0], [44, 24]]); P([[62, 0], [62, 20]]); break;
    case 'dog': P([[-58, 40], [-58, -4], [-20, -10], [8, -48], [22, -24], [50, -16], [46, 4], [16, 8], [10, 40]]); P([[-58, -4], [-74, -30]]); break;
    case 'hammer': P([[-44, -40], [20, -40], [44, -20], [20, -10], [-44, -10], [-44, -40]]); P([[-14, -10], [-14, 66]]); break;
    case 'coin': C(0, 0, 58); C(0, 0, 40); text('¢', 0, 4, 60, color, SERIF, 700); break;
    case 'ring': C(0, 16, 40); P([[-20, -30], [0, -56], [20, -30], [0, -16], [-20, -30]]); break;
    case 'camera': R(-66, -30, 132, 84); P([[-30, -30], [-18, -52], [18, -52], [30, -30]]); C(0, 12, 26); break;
    case 'letter': R(-66, -42, 132, 88); P([[-66, -40], [0, 10], [66, -40]]); break;
    case 'person': C(0, -34, 26); ctx.beginPath(); ctx.roundRect(-36, 0, 72, 66, 26); ctx.stroke(); break;
    case 'tree': C(0, -52, 14, true); for (const d of [-1, 1]) { P([[0, -52], [d * 40, -4]]); C(d * 40, -4, 14, true); for (const e of [-1, 1]) { P([[d * 40, -4], [d * 40 + e * 22, 48]]); C(d * 40 + e * 22, 48, 11, true); } } break;
    case 'bars': R(-60, -60, 120, 120); for (let i = -30; i <= 30; i += 30) P([[i, -60], [i, 60]]); break;
    case 'alert': P([[0, -62], [68, 54], [-68, 54], [0, -62]]); P([[0, -16], [0, 16]]); C(0, 34, 5, true); break;
    default: C(0, 0, 50);
  }
  ctx.restore();
}

// ---------- impact effects (stylised: no wounds, no bodies) ----------
function splat(x, y, size, k, seed, alpha = 0.92) {
  if (k <= 0) return;
  const g = out(k / 0.16);
  ctx.save(); ctx.translate(x, y); ctx.globalAlpha = alpha; ctx.fillStyle = '#8f0b10';
  ctx.beginPath();
  for (let i = 0; i <= 44; i++) { const a = i / 44 * TAU, r = size * g * (0.55 + rnd(seed + i % 44) * 0.45 + (rnd(seed + 90 + i % 44) > 0.82 ? 0.6 : 0)); i ? ctx.lineTo(Math.cos(a) * r, Math.sin(a) * r) : ctx.moveTo(Math.cos(a) * r, Math.sin(a) * r); }
  ctx.fill();
  for (let i = 0; i < 46; i++) { const a = rnd(seed + i * 3) * TAU, d = size * (1 + rnd(seed + i) * 2.1) * g, r = size * 0.02 + rnd(seed + i * 7) * size * 0.11 * (1 - rnd(seed + i) * 0.6);
    ctx.beginPath(); ctx.arc(Math.cos(a) * d, Math.sin(a) * d, r, 0, TAU); ctx.fill(); }
  for (let i = 0; i < 7; i++) { const dx = (rnd(seed + i + 200) - 0.5) * size * 1.3, w = 6 + rnd(seed + i + 300) * size * 0.07, len = size * (0.5 + rnd(seed + i + 400) * 1.6) * out(k / (1.4 + rnd(seed + i) * 1.6));
    ctx.beginPath(); ctx.roundRect(dx - w / 2, size * 0.2, w, len, w / 2); ctx.fill(); ctx.beginPath(); ctx.arc(dx, size * 0.2 + len, w * 0.72, 0, TAU); ctx.fill(); }
  ctx.restore();
}
function muzzle(x, y, k, ang = 0) {
  if (k < 0 || k > 0.22) return;
  const a = 1 - k / 0.22;
  ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.globalCompositeOperation = 'lighter';
  const g = ctx.createRadialGradient(40, 0, 5, 40, 0, 380); g.addColorStop(0, `rgba(255,245,200,${a})`); g.addColorStop(0.3, `rgba(255,150,40,${0.6 * a})`); g.addColorStop(1, 'rgba(255,90,0,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(40, 0, 380, 0, TAU); ctx.fill();
  ctx.fillStyle = `rgba(255,236,170,${a})`; ctx.beginPath(); ctx.moveTo(0, -18); ctx.lineTo(260, -10); ctx.lineTo(120, 0); ctx.lineTo(300, 24); ctx.lineTo(110, 22); ctx.lineTo(170, 90); ctx.lineTo(40, 26); ctx.lineTo(0, 20); ctx.fill();
  ctx.restore();
}
function smoke(x, y, k) {
  if (k < 0) return;
  for (let i = 0; i < 14; i++) { const q = k - i * 0.05; if (q <= 0) continue; const a = 0.2 * (1 - q / 2.6); if (a <= 0) continue;
    ctx.fillStyle = `rgba(190,190,200,${a})`; ctx.beginPath(); ctx.arc(x + q * 46 + Math.sin(i * 2 + q * 3) * 22, y - q * 80 - i * 3, 16 + q * 46, 0, TAU); ctx.fill(); }
}
// a gloved hand holding a revolver, pointing right; (x, y) is the wrist
function gunHand(x, y, sc, kick) {
  ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.rotate(-kick * 0.3); ctx.translate(-kick * 28, 0);
  const skin = ctx.createLinearGradient(0, -120, 0, 130); skin.addColorStop(0, '#8d7f86'); skin.addColorStop(0.45, '#4b4252'); skin.addColorStop(1, '#1d1a28');
  const metal = ctx.createLinearGradient(0, -120, 0, 0); metal.addColorStop(0, '#8d93a6'); metal.addColorStop(0.35, '#454a5c'); metal.addColorStop(1, '#14161f');
  ctx.fillStyle = skin; ctx.beginPath(); ctx.moveTo(-900, -20); ctx.quadraticCurveTo(-420, -70, -10, -46); ctx.lineTo(10, 84); ctx.quadraticCurveTo(-420, 120, -900, 240); ctx.fill();       // sleeve
  ctx.fillStyle = metal; ctx.fillRect(130, -106, 300, 40); ctx.fillRect(130, -68, 250, 16); ctx.fillRect(408, -122, 14, 18);                       // barrel and sight
  ctx.beginPath(); ctx.roundRect(36, -112, 112, 86, 20); ctx.fill(); ctx.fillRect(-6, -104, 50, 66);                                                // cylinder, frame
  ctx.strokeStyle = '#0a0b11'; ctx.lineWidth = 6; for (const yy of [-94, -70, -46]) { ctx.beginPath(); ctx.moveTo(48, yy); ctx.lineTo(136, yy); ctx.stroke(); }
  ctx.strokeStyle = '#2c3042'; ctx.lineWidth = 11; ctx.beginPath(); ctx.arc(92, -6, 36, -0.2, Math.PI * 1.05); ctx.stroke();                        // trigger guard
  ctx.fillStyle = skin;
  ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = 16; ctx.beginPath(); ctx.moveTo(-14, -62); ctx.quadraticCurveTo(40, -96, 46, -34); ctx.lineTo(70, -14); ctx.lineTo(34, 108); ctx.quadraticCurveTo(-22, 132, -40, 86); ctx.lineTo(-18, -20); ctx.fill();   // palm and grip
  for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.roundRect(8 - i * 8, 6 + i * 36, 100 - i * 8, 32, 16); ctx.fill(); }                              // curled fingers
  ctx.beginPath(); ctx.roundRect(28, -40, 82, 26, 13); ctx.fill();                                                                                  // trigger finger
  ctx.strokeStyle = 'rgba(215,225,255,0.75)'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(-900, -20); ctx.quadraticCurveTo(-420, -70, -10, -48); ctx.stroke();
  for (let i = 0; i < 3; i++) { ctx.beginPath(); ctx.moveTo(24 - i * 8, 8 + i * 36); ctx.lineTo(92 - i * 16, 8 + i * 36); ctx.stroke(); }
  ctx.restore();
}
// times (seconds from the start of the video) at which this scene fires, from s.shots = [[line, seconds after it], ...]
const shotTimes = (s, c) => (s.shots || []).map(([i, off]) => (c.at[i] ?? c.t0) + off);

// ---------- night scenery ----------
function rain(t, a = 0.35, n = 220) {
  ctx.strokeStyle = `rgba(170,200,255,${a})`; ctx.lineWidth = 2; ctx.beginPath();
  for (let i = 0; i < n; i++) { const x = (rnd(i) * 2200 - t * 220) % 2200, y = (rnd(i + 7) * H + t * (900 + rnd(i) * 500)) % H; const xx = (x + 2200) % 2200 - 140; ctx.moveTo(xx, y); ctx.lineTo(xx - 9, y + 38); }
  ctx.stroke();
}
function sky(t, moon = true) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#070b18'); g.addColorStop(0.7, '#1a2140'); g.addColorStop(1, '#0a0a10'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 120; i++) { ctx.fillStyle = `rgba(230,235,255,${0.15 + 0.35 * Math.abs(Math.sin(t * 1.2 + i))})`; ctx.fillRect(rnd(i) * W, rnd(i + 3) * 500, 2.4, 2.4); }
  if (moon) { ctx.shadowColor = '#cfe0ff'; ctx.shadowBlur = 60; ctx.fillStyle = '#e8efff'; ctx.beginPath(); ctx.arc(1620, 190, 62, 0, TAU); ctx.fill(); ctx.shadowBlur = 0; }
  ctx.fillStyle = '#0d1124'; ctx.beginPath(); ctx.moveTo(-200, H);
  for (let i = 0; i <= 60; i++) { const x = -200 + i * 40 - (t * 3) % 40; ctx.lineTo(x, 640 - rnd(i + Math.floor(t * 3 / 40)) * 130); ctx.lineTo(x + 20, 700); }
  ctx.lineTo(W + 200, H); ctx.fill();
}
function house(x, y, s, lit, t) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.fillStyle = '#10121c'; ctx.beginPath(); ctx.moveTo(-360, -150); ctx.lineTo(-240, -270); ctx.lineTo(260, -270); ctx.lineTo(380, -150); ctx.fill();
  ctx.fillStyle = '#181b2a'; ctx.fillRect(-330, -150, 680, 260);
  [[-260, -90], [-90, -90], [180, -90]].forEach(([a, b], i) => { const on = lit === i; ctx.fillStyle = on ? `rgba(255,214,128,${0.92 + 0.08 * Math.sin(t * 13)})` : '#0a0c14'; if (on) { ctx.shadowColor = '#ffd680'; ctx.shadowBlur = 50; } ctx.fillRect(a, b, 100, 90); ctx.shadowBlur = 0; ctx.strokeStyle = '#2b3048'; ctx.lineWidth = 6; ctx.strokeRect(a, b, 100, 90); ctx.beginPath(); ctx.moveTo(a + 50, b); ctx.lineTo(a + 50, b + 90); ctx.stroke(); });
  ctx.fillStyle = '#0c0e17'; ctx.fillRect(56, -60, 80, 170);
  ctx.restore();
}
function figure(x, y, s, color = '#03040a', walk = 0, t = 0) {      // blank silhouette, no face
  Scenery.person(ctx, x, y + 170 * s, 340 * s, walk ? 'walk' : 'stand', t, color);
  return;
  const a = walk ? Math.sin(t * 7) * 0.45 : 0;
  ctx.lineWidth = 34; for (const d of [-1, 1]) { ctx.beginPath(); ctx.moveTo(d * 16, 40); ctx.lineTo(d * 16 + Math.sin(a * d) * 70, 170); ctx.stroke(); }
  ctx.beginPath(); ctx.roundRect(-52, -90, 104, 150, 44); ctx.fill();
  ctx.lineWidth = 26; for (const d of [-1, 1]) { ctx.beginPath(); ctx.moveTo(d * 46, -60); ctx.lineTo(d * 66 - Math.sin(a * d) * 40, 30); ctx.stroke(); }
  ctx.beginPath(); ctx.arc(0, -132, 40, 0, TAU); ctx.fill();
  ctx.restore();
}
function fog(t, y, a) {
  for (let i = 0; i < 9; i++) { const x = ((rnd(i) * 2600 + t * (14 + i * 3)) % 2600) - 340, r = 220 + rnd(i + 4) * 260;
    const g = ctx.createRadialGradient(x, y + rnd(i + 2) * 90, 10, x, y + rnd(i + 2) * 90, r); g.addColorStop(0, `rgba(150,165,205,${a})`); g.addColorStop(1, 'rgba(150,165,205,0)'); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2.4); }
}
function lamp(x, y, t) {
  const on = 0.85 + 0.15 * (rnd(Math.floor(t * 9)) > 0.08);
  const g = ctx.createLinearGradient(0, y - 430, 0, y); g.addColorStop(0, `rgba(255,214,140,${0.3 * on})`); g.addColorStop(1, 'rgba(255,214,140,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x - 30, y - 430); ctx.lineTo(x + 30, y - 430); ctx.lineTo(x + 250, y); ctx.lineTo(x - 250, y); ctx.fill();
  ctx.fillStyle = '#05060b'; ctx.fillRect(x - 8, y - 440, 16, 440); ctx.fillStyle = `rgba(255,232,180,${on})`; ctx.shadowColor = '#ffd680'; ctx.shadowBlur = 40; ctx.fillRect(x - 34, y - 448, 68, 16); ctx.shadowBlur = 0;
}
function fence(y, t) { ctx.fillStyle = '#07080f'; for (let x = -40; x < W + 40; x += 44) { ctx.fillRect(x, y - 90 - rnd(x) * 8, 34, H - y + 100); } ctx.fillRect(0, y - 50, W, 16); }
function beam(x, y, ang, len, spread, a) {
  const g = ctx.createRadialGradient(x, y, 10, x, y, len); g.addColorStop(0, `rgba(255,240,190,${a})`); g.addColorStop(1, 'rgba(255,240,190,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x, y); ctx.arc(x, y, len, ang - spread, ang + spread); ctx.fill();
}

// ---------- scenes. c = {t, k: seconds in scene, dur, at: line start times, t0} ----------
const SCENES = {
  chapter(s, c) {
    backdrop(c.t, c.k, s.bg, 0.72);
    const p = ease(c.k / 0.9);
    ctx.fillStyle = RED; ctx.fillRect(0, 372, 26 + 150 * p, 340);
    if (typeof s.n === 'number') { ctx.save(); ctx.globalAlpha = 0.13; text(String(s.n), 1540, 560, 760, PAPER, SANS, 800); ctx.restore(); }
    text(typeof s.n === 'number' ? `PART ${s.n}` : s.n, 260, 430, 46, GOLD, SANS, 800, 'left');
    type(c.t, c.t0 + 0.4, s.title, 260, 560, 96, PAPER, { left: true, cps: 22, max: 1500 });
    type(c.t, c.t0 + 1.7, s.sub || '', 260, 672, 38, DIM, { left: true, cps: 36 });
    ctx.fillStyle = RED; ctx.fillRect(260, 628, 640 * ease((c.k - 0.6) / 1.2), 5);
    sound('riser', c.t0 - 0.9); sound('hit', c.t0 + 0.05);
  },
  // big kinetic statement over a picture, with an optional animated icon
  big(s, c) {
    if (s.paint) living(s, c, 0.62); else { backdrop(c.t, c.k, s.bg); atmos(c.t, s.from); }
    const n = s.lines.length, size = s.size || 96, gap = size * 1.45, y0 = (s.icon ? 620 : 500) - (n - 1) * gap / 2;
    if (s.icon) { icon(s.icon, W / 2, y0 - 250, 1.55, GOLD, c.k - 0.2); cue(s.icon, c.t0 + 0.5); }
    s.lines.forEach((l, i) => {
      const t0 = dueAt(c, i, n, 0.3, 1.3), k = c.t - t0; if (k < -0.01) return; sound(i === s.red ? 'hit' : 'whoosh', t0);
      const a = out(k / 0.45), words = l.split(' ');
      let sz = size; ctx.font = `800 ${sz}px ${SANS}`; const full = ctx.measureText(l).width; if (full > 1680) { sz *= 1680 / full; ctx.font = `800 ${sz}px ${SANS}`; }
      let x = W / 2 - ctx.measureText(l).width / 2; const sp = ctx.measureText(' ').width;
      if (i === s.red) { const lw = ctx.measureText(l).width; ctx.fillStyle = 'rgba(208,23,31,0.3)'; ctx.fillRect(x - 24, y0 + i * gap - sz * 0.1, (lw + 48) * ease((k - 0.25) / 0.6), sz * 0.62); }
      words.forEach((w, j) => { const wk = out((k - j * 0.09) / 0.35), ww = (ctx.font = `800 ${sz}px ${SANS}`, ctx.measureText(w).width);
        ctx.save(); ctx.globalAlpha = wk; ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = 24; text(w, x, y0 + i * gap + (1 - wk) * 46, sz, i === s.red ? '#ff5a52' : PAPER, SANS, 800, 'left'); ctx.restore(); x += ww + sp; });
    });
    if (s.sub) type(c.t, c.at[n] ?? c.t0 + Math.min(1 + n, c.dur * 0.6), s.sub, W / 2, y0 + n * gap + 10, 40, DIM, { cps: 40 });
    credit(s.credit);
  },
  // evidence board: cards are pinned one by one, red string joins them, the camera follows
  board(s, c) {
    const n = s.items.length, cols = n <= 3 ? n : Math.ceil(n / 2), rows = n <= 3 ? 1 : 2, cw = Math.min(520, 1660 / cols - 40), ch = rows === 1 ? 470 : 318;
    const pos = i => [W / 2 + ((i % cols) - (Math.min(cols, n - Math.floor(i / cols) * cols) - 1) / 2) * (cw + 60) + (rnd(i + 3) - 0.5) * 30, rows === 1 ? 560 : 408 + Math.floor(i / cols) * 362];
    const due = s.items.map((_, i) => dueAt(c, i, n, 0.5, 1.6));
    let cur = 0; due.forEach((d, i) => { if (c.t >= d) cur = i; });
    const m = ease((c.t - due[cur]) / 0.9), a = pos(Math.max(0, cur - 1)), b = pos(cur), settle = ease((c.t - due[n - 1] - 1.4) / 1.6);
    const fx = lerp(lerp(a[0], b[0], m), W / 2, settle), fy = lerp(lerp(a[1], b[1], m), 540, settle), z = lerp(1.07, 1.0, settle) + 0.008 * Math.sin(c.k * 0.5);
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-lerp(W / 2, fx, 0.18), -lerp(H / 2, fy, 0.14));
    ctx.drawImage(cork, -W * 0.1, -H * 0.1);
    for (let i = 1; i < n; i++) { const p = ease((c.t - due[i]) / 0.7); if (p <= 0) continue; const u = pos(i - 1), v = pos(i);
      ctx.strokeStyle = 'rgba(208,23,31,0.85)'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(u[0], u[1] - ch / 2 + 16);
      ctx.quadraticCurveTo((u[0] + v[0]) / 2, (u[1] + v[1]) / 2 - ch / 2 + 70, lerp(u[0], v[0], p), lerp(u[1], v[1], p) - ch / 2 + 16); ctx.stroke(); }
    s.items.forEach((it, i) => {
      const k = c.t - due[i]; if (k < 0) { return; } const [x, y] = pos(i), a1 = out(k / 0.4);
      sound(it.img ? 'shutter' : 'paper', due[i]); cue(it.icon, due[i] + 0.25);
      ctx.save(); ctx.translate(x, y); ctx.rotate((rnd(i + 11) - 0.5) * 0.07); ctx.scale(1 + (1 - a1) * 0.5, 1 + (1 - a1) * 0.5); ctx.globalAlpha = a1;
      ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 16; ctx.fillStyle = PAPER; ctx.fillRect(-cw / 2, -ch / 2, cw, ch); ctx.shadowColor = 'transparent';
      const rowsTxt = wrap(it.label, 38, MONO, 400, cw - 50);
      const art = ch - 64 - rowsTxt.length * 46;
      if (it.img) { const im = img[it.img], sc = Math.max((cw - 40) / im.width, art / im.height); ctx.save(); ctx.beginPath(); ctx.rect(-cw / 2 + 20, -ch / 2 + 34, cw - 40, art); ctx.clip(); ctx.drawImage(im, -im.width * sc / 2, -ch / 2 + 34, im.width * sc, im.height * sc); ctx.restore(); }
      else if (it.icon) icon(it.icon, 0, -ch / 2 + 34 + art / 2, Math.min(1.35, art / 150), '#7a1f1c', k - 0.15);
      else if (it.num) text(it.num, 0, -ch / 2 + 34 + art / 2, Math.min(130, art * 0.8), RED, SANS, 800);
      rowsTxt.forEach((r, j) => text(r, 0, ch / 2 - 30 - (rowsTxt.length - 1 - j) * 46, 38, INK, MONO, 400));
      drawPin(0, -ch / 2 + 16);
      ctx.restore();
    });
    ctx.restore();
    const g = ctx.createRadialGradient(b[0], b[1], 250, W / 2, 540, 1250); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.62)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    if (s.title) type(c.t, c.t0 + 0.2, s.title.toUpperCase(), W / 2, rows === 1 ? 170 : 108, 46, PAPER, { plate: RED, cps: 40 });
  },
  counter(s, c) {
    if (s.paint) living(s, c, 0.55); else backdrop(c.t, c.k, s.bg, 0.74);
    const n = s.items.length;
    s.items.forEach(([num, label], i) => { const t0 = dueAt(c, i, n, 0.4, 1.2), k = c.t - t0; if (k < 0) return; sound('hit', t0);
      const x = W / 2 + (i - (n - 1) / 2) * (1700 / n), v = Math.round(num * out(k / 1.1));
      ctx.save(); ctx.globalAlpha = out(k / 0.3); text(String(v) + (s.plus && i === s.plus - 1 ? '+' : ''), x, 470, 230, i % 2 ? PAPER : '#ff5a52', SANS, 800);
      ctx.strokeStyle = 'rgba(255,201,77,0.45)'; ctx.lineWidth = 9; ctx.beginPath(); ctx.arc(x, 470, 185, -Math.PI / 2, -Math.PI / 2 + TAU * ease(k / 1.1)); ctx.stroke();
      ctx.fillStyle = GOLD; ctx.fillRect(x - 90 * out(k / 0.6), 610, 180 * out(k / 0.6), 6);
      wrap(label, 40, SANS, 700, 1500 / n).forEach((r, j) => text(r, x, 674 + j * 48, 40, PAPER, SANS, 700)); ctx.restore(); });
    if (s.title) type(c.t, c.t0 + 0.2, s.title, W / 2, 200, 54, GOLD);
  },
  photo(s, c) {
    backdrop(c.t, c.k, s.bg || s.img, 0.78);
    const side = !!s.side, z = 1 + 0.018 * c.k;
    ctx.save(); ctx.translate(side ? 600 : W / 2, 480); ctx.scale(z, z); ctx.translate(side ? -600 : -W / 2, -480);
    const box = photo(img[s.img], side ? 600 : W / 2, s.cap ? 450 : 490, side ? 760 : 1400, s.cap ? 690 : 800, c.k, s.rot ?? -0.012, true);
    if (s.circle) { const p = ease((c.k - 1.2) / 1.4), [fx, fy, rx, ry] = s.circle;
      if (p > 0) { ctx.strokeStyle = RED; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.ellipse(box.x + fx * box.w, box.y + fy * box.h, rx * box.w, ry * box.h, -0.06, -1.2, -1.2 + TAU * 1.04 * p); ctx.stroke(); sound('marker', c.t0 + 1.2); } }
    { const p = out((c.k - 0.5) / 0.6), m = 40 + (1 - p) * 90; ctx.strokeStyle = GOLD; ctx.lineWidth = 6; ctx.globalAlpha = p;
      for (const [cx, cy, dx, dy] of [[box.x - m, box.y - m, 1, 1], [box.x + box.w + m, box.y - m, -1, 1], [box.x - m, box.y + box.h + m, 1, -1], [box.x + box.w + m, box.y + box.h + m, -1, -1]]) { ctx.beginPath(); ctx.moveTo(cx + dx * 70, cy); ctx.lineTo(cx, cy); ctx.lineTo(cx, cy + dy * 70); ctx.stroke(); } ctx.globalAlpha = 1;
      const sc = (c.k - 0.9) / 1.1; if (sc > 0 && sc < 1) { const sy = box.y + box.h * sc, g = ctx.createLinearGradient(0, sy - 60, 0, sy); g.addColorStop(0, 'rgba(255,201,77,0)'); g.addColorStop(1, 'rgba(255,201,77,0.4)'); ctx.fillStyle = g; ctx.fillRect(box.x, sy - 60, box.w, 60); } }
    ctx.restore(); sound('shutter', c.t0 + 0.05);
    if (side) s.side.forEach((l, i) => type(c.t, dueAt(c, i, s.side.length, 0.8, 1.4), l, 1420, 300 + i * 125, i ? 48 : 64, i ? PAPER : '#ff5a52', { max: 780 }));
    (s.cap || []).forEach((l, i) => type(c.t, dueAt(c, i, s.cap.length, 0.8, 1.6), l, W / 2, 860 + i * 74, 40, PAPER, { plate: i ? RED : INK, cps: 36 }));
    (s.stamps || []).forEach((l, i) => stamp(c.t, dueAt(c, i, s.stamps.length, 1.6, 1.2), l, i % 2 ? 1580 : 350, 170 + i * 120, 58, i % 2 ? 0.07 : -0.08));
    credit(s.credit);
  },
  doc(s, c) {
    const im = img[s.img]; dark(c.t);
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
    if (s.paint) living(s, c, 0.55); else backdrop(c.t, c.k, s.bg, 0.76);
    let size = 60, rows = wrap(s.text, size, MONO, 400, 1500); while (rows.length * size * 1.5 > 520) rows = wrap(s.text, --size, MONO, 400, 1500);
    text('“', 170, 260, 260, RED, SERIF, 700);
    let t0 = c.t0 + 0.4; const cps = Math.max(22, s.text.length / Math.max(2, c.dur - 2.2));
    rows.forEach((r, i) => { type(c.t, t0, r, 220, 470 - (rows.length - 1) * size * 0.75 + i * size * 1.5, size, PAPER, { left: true, cps, max: 1600 }); t0 += r.length / cps; });
    type(c.t, c.t0 + 1.2, s.who, 220, 850, 34, GOLD, { left: true, cps: 44 });
  },
  map(s, c) {
    const M = maps[s.map], z0 = s.zoom0 ?? s.zoom * 0.8, a = ease(c.k / Math.min(5, c.dur)), z = lerp(z0, s.zoom, a) * (1 + 0.004 * c.k);
    const from = M.xy[s.from_ || s.focus], to = M.xy[s.focus], half = [W / 2 / z, H / 2 / z];
    const cam = [clamp(lerp(from[0], to[0], a), half[0], Math.max(half[0], M.im.width - half[0])), clamp(lerp(from[1], to[1], a), half[1], Math.max(half[1], M.im.height - half[1]))];
    const at = k => [W / 2 + (M.xy[k][0] - cam[0]) * z, H / 2 + (M.xy[k][1] - cam[1]) * z];
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1]); ctx.drawImage(M.im, 0, 0); ctx.restore();
    ctx.fillStyle = 'rgba(16,14,30,0.52)'; ctx.fillRect(0, 0, W, H); ctx.fillStyle = 'rgba(150,110,70,0.14)'; ctx.fillRect(0, 0, W, H);
    if (s.route) { const p = ease((c.k - 1.3) / Math.max(2.5, c.dur * 0.5)), pts = s.route.map(at); ctx.strokeStyle = RED; ctx.lineWidth = 8; ctx.setLineDash([24, 16]); ctx.lineDashOffset = -c.t * 34; ctx.shadowColor = RED; ctx.shadowBlur = 18;
      ctx.beginPath(); ctx.moveTo(...pts[0]); for (let i = 1; i < pts.length; i++) { const q = clamp(p * (pts.length - 1) - i + 1); if (q > 0) ctx.lineTo(lerp(pts[i - 1][0], pts[i][0], q), lerp(pts[i - 1][1], pts[i][1], q)); } ctx.stroke(); ctx.setLineDash([]); ctx.shadowBlur = 0; }
    s.pins.forEach(([key, label, date, left], i) => {
      const t0 = s.still ? (i < s.pins.length - 1 ? c.t0 - 9 : c.t0 + 0.8) : dueAt(c, i, s.pins.length, 0.8, 1.1), k = c.t - t0; if (k <= 0) return; if (!(s.still && i < s.pins.length - 1)) sound('pin', t0);
      const [x, y] = at(key), drop = (1 - out(k / 0.35)) * 240;
      for (let r = 0; r < 2; r++) { const ring = (k * 0.7 + r * 0.5) % 1; ctx.strokeStyle = `rgba(255,70,60,${0.85 * (1 - ring)})`; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(x, y, 12 + ring * 100, 0, TAU); ctx.stroke(); }
      ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(x, y - 56 - drop, 30, Math.PI * 0.82, Math.PI * 0.18); ctx.lineTo(x, y - drop); ctx.fill();
      ctx.fillStyle = PAPER; ctx.beginPath(); ctx.arc(x, y - 58 - drop, 11, 0, TAU); ctx.fill();
      if (k > 0.35 && label) { ctx.font = `700 40px ${SANS}`; const a1 = ctx.measureText(label).width; ctx.font = `400 26px ${MONO}`; const w = Math.max(a1, ctx.measureText(date).width) + 38, x0 = left ? x - 44 - w : x + 44, p = out((k - 0.35) / 0.4);
        ctx.fillStyle = 'rgba(16,13,12,0.93)'; ctx.fillRect(x0, y - 106, w * p, 94); ctx.fillStyle = RED; ctx.fillRect(left ? x0 + w - 6 : x0, y - 106, 6, 94);
        if (p > 0.9) { text(label, x0 + 19, y - 76, 40, PAPER, SANS, 700, 'left'); text(date, x0 + 19, y - 36, 26, '#f3b3ad', MONO, 400, 'left'); } }
    });
    if (s.date) type(c.t, c.t0 + 0.5, s.date, W / 2, 86, 58, PAPER, { plate: RED });
    credit('Map: U.S. Geological Survey');
  },
  timeline(s, c) {
    dark(c.t); type(c.t, c.t0 + 0.2, s.title, W / 2, 130, 58, GOLD);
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
  // night reconstructions: prowl (stalking a house), beam (torch in a room), chase (streets), dishes, ride (bicycle)
  night(s, c) {
    const m = s.mode, z = 1 + 0.02 * c.k;
    ctx.save(); ctx.translate(W / 2, 560); ctx.scale(z, z); ctx.translate(-W / 2, -560);
    sky(c.t);
    if (m === 'prowl') {
      house(760, 760, 1.15, c.k > 2.2 ? (s.lit ?? 1) : -1, c.t); ctx.fillStyle = '#0b0d14'; ctx.fillRect(-100, 880, W + 200, 300);
      const p = ease(c.k / Math.max(4, c.dur - 1)); figure(lerp(1800, 1180, p), 800, 0.95, '#02030a', p < 1, c.t); fence(1010, c.t);
    } else if (m === 'room') {
      ctx.fillStyle = '#0a0b12'; ctx.fillRect(-100, -100, W + 200, H + 200);
      ctx.fillStyle = '#131726'; ctx.fillRect(180, 180, 420, 440); ctx.strokeStyle = '#2b3048'; ctx.lineWidth = 16; ctx.strokeRect(180, 180, 420, 440); ctx.beginPath(); ctx.moveTo(390, 180); ctx.lineTo(390, 620); ctx.stroke();
      ctx.fillStyle = '#161a27'; ctx.fillRect(760, 660, 760, 170); ctx.fillStyle = '#1f2436'; ctx.fillRect(800, 620, 190, 60);
      const sw = Math.sin(c.k * 1.1) * 0.16; figure(1700, 640, 1.5, '#262d45'); beam(1640, 610, Math.PI + 0.06 + sw, 1250, 0.17, 0.75 * clamp((c.k - 0.6) / 0.3)); sound('click', c.t0 + 0.6);
    } else if (m === 'chase') {
      house(330, 720, 0.6, -1, c.t); house(1500, 700, 0.7, 0, c.t); ctx.fillStyle = '#15161d'; ctx.fillRect(-100, 820, W + 200, 400);
      const p = c.k / Math.max(3, c.dur); figure(lerp(520, 1500, p), 830, 0.62, '#05060c', 1, c.t); figure(lerp(330, 1300, p), 840, 0.62, '#05060c', 1, c.t + 0.4); figure(lerp(-150, 780, p), 840, 0.78, '#000', 1, c.t * 1.3);
      shotTimes(s, c).forEach(a => muzzle(lerp(-150, 780, p) + 70, 800, c.t - a)); sound('steps', c.t0 + 0.4);
    } else if (m === 'ride') {
      house(420, 720, 0.7, -1, c.t); house(1350, 720, 0.7, 1, c.t); ctx.fillStyle = '#15161d'; ctx.fillRect(-100, 850, W + 200, 400);
      const x = lerp(120, 1780, c.k / Math.max(4, c.dur)); ctx.strokeStyle = '#000'; ctx.lineWidth = 12;
      [x - 70, x + 70].forEach(w => { ctx.beginPath(); ctx.arc(w, 880, 52, 0, TAU); ctx.stroke(); for (let i = 0; i < 4; i++) { const g = c.t * 9 + i * Math.PI / 4; ctx.beginPath(); ctx.moveTo(w - Math.cos(g) * 50, 880 - Math.sin(g) * 50); ctx.lineTo(w + Math.cos(g) * 50, 880 + Math.sin(g) * 50); ctx.stroke(); } });
      ctx.beginPath(); ctx.moveTo(x - 70, 880); ctx.lineTo(x - 10, 800); ctx.lineTo(x + 50, 800); ctx.lineTo(x + 70, 880); ctx.moveTo(x - 10, 800); ctx.lineTo(x + 10, 880); ctx.stroke(); figure(x, 720, 0.55, '#000');
    } else if (m === 'gunhand') {
      house(1380, 700, 0.8, 1, c.t); ctx.fillStyle = '#10111a'; ctx.fillRect(-100, 820, W + 200, 400); fog(c.t, 760, 0.12);
      ctx.fillStyle = 'rgba(4,5,10,0.5)'; ctx.fillRect(-200, -200, W + 400, H + 400);
      const shots = shotTimes(s, c), kick = Math.max(0, ...shots.map(a => c.t >= a ? Math.max(0, 1 - (c.t - a) / 0.3) : 0)), inK = out((c.k - 0.3) / 1.4);
      figure(1500, 690, 1.5, '#04050b');
      gunHand(lerp(-200, 560, inK), 640 + Math.sin(c.t * 2.2) * 5, 1.5, kick);
      shots.forEach(a => { muzzle(1200, 500, c.t - a); smoke(1210, 500, c.t - a); });
    } else if (m === 'stakeout') {
      ctx.fillStyle = '#0b0c12'; ctx.fillRect(-100, 820, W + 200, 400); house(1200, 720, 1, 2, c.t);
      ctx.fillStyle = '#12141f'; ctx.fillRect(80, 420, 560, 420); ctx.fillStyle = '#05060a'; ctx.fillRect(200, 520, 320, 320); figure(300, 690, 0.75, '#1a2036');
      const p = ease((c.k - 0.5) / Math.max(3, c.dur - 2)); figure(lerp(1750, 900, p), 780, 0.85, '#000', p < 1, c.t);
      beam(330, 640, 0.14, 900, 0.14, 0.7 * clamp((c.k - c.dur * 0.45) / 0.2)); sound('click', c.t0 + c.dur * 0.45);
      const sh = shotTimes(s, c); muzzle(975, 735, c.t - (sh[0] ?? 1e9), Math.PI); muzzle(430, 640, c.t - (sh[1] ?? 1e9), 0); smoke(975, 735, c.t - (sh[0] ?? 1e9)); if (sh[1]) sound('glass', sh[1] + 0.12);
    }
    if (m !== 'room') { fog(c.t, 900, 0.07); if (m !== 'gunhand') lamp(1760, 1000, c.t); }
    ctx.restore();
    const bars = 74 * ease(c.k / 0.8); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, bars); ctx.fillRect(0, H - bars, W, bars);
    rain(c.t, s.rain === false ? 0 : 0.2);
    sound('crickets:' + Math.round(c.dur), c.t0); sound('rain:' + Math.round(c.dur), c.t0);
    shotTimes(s, c).forEach((a, i) => { sound('shot', a); const d = c.t - a; if (d >= 0 && d < 0.18) { ctx.fillStyle = `rgba(255,235,200,${0.6 * (1 - d / 0.18)})`; ctx.fillRect(0, 0, W, H); }
      if (s.blood) { if (d >= 0) { ctx.fillStyle = `rgba(150,0,8,${0.3 * Math.max(0, 1 - d / 0.9)})`; ctx.fillRect(0, 0, W, H); }
        splat(i % 2 ? 1700 : 210, i % 2 ? 220 : 300, 150 + i * 20, d, i * 71 + 5); } });
    if (s.date) type(c.t, c.t0 + 0.4, s.date, W / 2, 96, 56, PAPER, { plate: RED });
    (s.cap || []).forEach((l, i) => { const due = dueAt(c, i, s.cap.length, 1, 2), next = s.cap[i + 1] ? dueAt(c, i + 1, s.cap.length, 1, 2) : 1e9; if (c.t >= due && c.t < next) type(c.t, due, l, W / 2, s.date ? 205 : 130, 42, PAPER, { plate: INK }); });
    credit('Illustration'); sound('heart', c.t0 + 0.3);
  },
  dishes(s, c) {
    dark(c.t, '#0b0a10');
    ctx.fillStyle = '#1b1f30'; ctx.fillRect(360, 760, 1200, 130);
    const shake = c.k > c.dur * 0.55 ? Math.sin(c.t * 55) * 2.5 : 0;
    for (let i = 0; i < 6; i++) { const k = c.k - 0.5 - i * 0.45; if (k < 0) continue; sound('clink', c.t0 + 0.5 + i * 0.45);
      const y = 730 - i * 34 - (1 - out(k / 0.3)) * 300, x = W / 2 + Math.sin(i * 2.1) * 12 + shake * i;
      ctx.fillStyle = '#d9d6cc'; ctx.beginPath(); ctx.ellipse(x, y, 230 - i * 14, 26, 0, 0, TAU); ctx.fill(); ctx.strokeStyle = '#6b6a66'; ctx.lineWidth = 4; ctx.stroke(); }
    (s.cap || []).forEach((l, i) => type(c.t, dueAt(c, i, s.cap.length, 0.8, 2), l, W / 2, 200 + i * 90, 52, i ? '#ff7b74' : PAPER, { cps: 30 }));
    credit('Illustration');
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
    credit('Illustration');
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
  stage(s, c) {
    living(s, c, 0.04);
    const bars = 62 * ease(c.k / 0.8); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, bars); ctx.fillRect(0, H - bars, W, bars);
    if (s.title) type(c.t, c.t0 + 0.3, s.title, W / 2, 130, 54, PAPER, { plate: RED, cps: 36 });
    const chips = s.chips || [], n = chips.length;
    chips.forEach((label, i) => {
      const t0 = dueAt(c, i, n, 0.9, 1.6), k = c.t - t0; if (k <= 0) return; sound('pin', t0);
      const a = back(clamp(k / 0.45)); ctx.font = `700 36px ${SANS}`; const w = ctx.measureText(label).width + 76, y = 226 + i * 82, x = lerp(-w, 46, a);
      ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 22; ctx.fillStyle = 'rgba(14,11,11,0.88)'; ctx.fillRect(x, y - 33, w, 66); ctx.restore();
      ctx.fillStyle = RED; ctx.fillRect(x, y - 33, 10, 66); text(label, x + 40, y + 2, 36, PAPER, SANS, 700, 'left');
      ctx.fillStyle = GOLD; ctx.fillRect(x + 10, y + 29, (w - 10) * ease((k - 0.2) / 0.7), 4);
    });
    credit('Illustration');
  },
  symbol(s, c) {
    if (s.paint) living(s, c, 0.55); else { backdrop(c.t, c.k, s.bg, 0.75); atmos(c.t, s.from + 1); }
    if (s.icon) { icon(s.icon, W / 2, 330, 2.2, '#ff5a52', c.k); cue(s.icon, c.t0 + 0.4); }
    type(c.t, c.t0 + 0.8, s.label, W / 2, 620, s.size || 110, PAPER, { cps: 16, weight: 700 });
    if (s.sub) type(c.t, c.at[1] ?? c.t0 + 2.6, s.sub, W / 2, 770, 44, DIM, { cps: 30 });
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
  if (t < start || t > end) return;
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
const TR = 0.55;
function frame(t) {
  const i = sceneAt(t), [t0] = bounds(i), k = t - t0;
  if (i > 0 && k < TR) {
    if (prevKey !== i) { const keep = ctx; ctx = prevCanvas.getContext('2d'); ctx.clearRect(0, 0, W, H); drawScene(i - 1, t0 - 0.02); ctx = keep; prevKey = i; }
    const p = ease(k / TR), kind = ep.scenes[i - 1].blood ? 'blood' : ['slide', 'glitch', 'zoom', 'wipe', 'flash', 'push'][(i + (ep.seed || 0)) % 6];
    sound(kind === 'flash' ? 'shutter' : kind === 'glitch' ? 'glitch' : kind === 'blood' ? 'splash' : 'whoosh', t0);
    ctx.drawImage(prevCanvas, 0, 0);
    ctx.save();
    if (kind === 'slide') { ctx.translate(W * (1 - p), 0); ctx.shadowColor = 'rgba(0,0,0,0.8)'; ctx.shadowBlur = 60; ctx.fillRect(0, 0, W, H); ctx.shadowBlur = 0; drawScene(i, t); }
    else if (kind === 'zoom') { ctx.globalAlpha = p; ctx.translate(W / 2, H / 2); ctx.scale(1.18 - 0.18 * p, 1.18 - 0.18 * p); ctx.translate(-W / 2, -H / 2); layer(i, t); }
    else if (kind === 'wipe') { ctx.beginPath(); ctx.moveTo(-300, 0); ctx.lineTo(p * (W + 600) - 300, 0); ctx.lineTo(p * (W + 600) - 600, H); ctx.lineTo(-300, H); ctx.clip(); drawScene(i, t); ctx.restore(); ctx.save(); ctx.strokeStyle = RED; ctx.lineWidth = 14; ctx.beginPath(); ctx.moveTo(p * (W + 600) - 300, 0); ctx.lineTo(p * (W + 600) - 600, H); ctx.stroke(); }
    else if (kind === 'push') { ctx.translate(0, H * (1 - p)); drawScene(i, t); }
    else if (kind === 'glitch') { layer(i, t); if (p < 0.85) { const n = Math.floor(t * 30); ctx.globalAlpha = 1 - p;
        for (let j = 0; j < 16; j++) { const h = 20 + rnd(n + j) * 90, y = rnd(n * 3 + j) * (H - h); ctx.drawImage(prevCanvas, 0, y, W, h, (rnd(n + j * 5) - 0.5) * 260 * (1 - p), y, W, h); }
        ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = `rgba(${rnd(n) > 0.5 ? '200,0,40' : '0,120,200'},0.16)`; ctx.fillRect(0, rnd(n + 9) * H, W, 120); } }
    else if (kind === 'blood') { const cover = p < 0.5 ? p * 2 : 2 - p * 2; if (p >= 0.5) drawScene(i, t);
        for (let j = 0; j < 9; j++) splat(rnd(j + 3) * W, rnd(j + 13) * H, 120 + rnd(j + 23) * 260, cover * 0.3, j * 53, cover);
        ctx.fillStyle = `rgba(105,6,12,${Math.pow(cover, 1.6)})`; ctx.fillRect(0, 0, W, H); }
    else { if (p > 0.45) drawScene(i, t); ctx.fillStyle = `rgba(255,250,235,${1 - Math.abs(p - 0.45) * 2.2})`; ctx.fillRect(0, 0, W, H); }
    ctx.restore();
  } else {
    const hit = impacts.find(a => t >= a && t < a + 0.3);
    if (hit !== undefined) { const f = 1 - (t - hit) / 0.3, n = Math.floor(t * 30); ctx.save(); ctx.translate(W / 2 + (rnd(n) - 0.5) * 34 * f, H / 2 + (rnd(n + 7) - 0.5) * 34 * f); ctx.scale(1 + 0.04 * f, 1 + 0.04 * f); ctx.translate(-W / 2, -H / 2); layer(i, t); ctx.restore(); }
    else drawScene(i, t);
  }
  const now = ep.scenes[i].k;
  if (ep.tag && !['chapter', 'doc', 'source', 'night', 'map', 'stage'].includes(now)) {
    ctx.fillStyle = 'rgba(8,7,6,0.6)'; ctx.fillRect(34, 30, 10, 40); ctx.fillStyle = RED; ctx.fillRect(34, 30, 10, 40);
    text(ep.tag.toUpperCase(), 58, 51, 26, 'rgba(236,228,210,0.85)', SANS, 700, 'left');
  }
  ctx.fillStyle = RED; ctx.fillRect(0, 0, W * clamp(t / ep.t_end), 5);
  const v = ctx.createRadialGradient(W / 2, H / 2, 620, W / 2, H / 2, 1220); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.42)');
  ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  const n = Math.floor(t * 30);
  ctx.save(); ctx.translate(-(n * 97) % 256, -(n * 53) % 256); ctx.fillStyle = ctx.createPattern(grain, 'repeat'); ctx.fillRect(0, 0, W + 256, H + 256); ctx.restore();
  subtitles(t);
}
let impacts = [], zoomLayer;
function layer(i, t) {      // scenes reset the transform, so draw to a layer before scaling it
  zoomLayer = zoomLayer || canv(W, H); const keep = ctx; ctx = zoomLayer.getContext('2d'); drawScene(i, t); ctx = keep; ctx.drawImage(zoomLayer, 0, 0);
}
// Walk the whole episode once so every sound effect is known before the sound track is mixed.
function sounds() { sfx.clear(); impacts = []; for (let t = 0; t < ep.t_end; t += 0.25) frame(t); prevKey = null; const all = [...sfx.values()]; impacts = all.filter(([k]) => k === 'shot' || k === 'hit').map(([, a]) => a); return { sfx: all }; }
window.Scene = { init, render: frame, sounds };
})();
