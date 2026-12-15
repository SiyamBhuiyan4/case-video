// Reusable documentary engine. An episode is a list of scenes; each scene covers some narration lines.
// render(t) is a pure function of time. We never draw faces: figures made here are blank.
(() => {
const W = 1920, H = 1080, TAU = Math.PI * 2;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k); return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const out = k => 1 - Math.pow(1 - clamp(k), 3);
const RED = '#c8141c', PAPER = '#e9e1d0', INK = '#141211', GOLD = '#d9a441', DIM = 'rgba(233,225,208,0.6)';
const SANS = '"Avenir Next Condensed", "Helvetica Neue", sans-serif', SERIF = 'Georgia, serif', MONO = '"American Typewriter", "Courier New", monospace';
let ctx, ep, img = {}, src = {}, grain, mapXY;
const typed = new Map(), hits = new Map();   // for the sound track: key clicks and stamp thuds

const load = p => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('missing ' + p)); i.src = p; });
const canv = (w, h) => Object.assign(document.createElement('canvas'), { width: w, height: h });
const blurred = (im, px) => { const c = canv(im.width, im.height), g = c.getContext('2d'); g.filter = `blur(${px}px)`; g.drawImage(im, 0, 0); return c; };

async function init(canvas, data) {
  ctx = canvas.getContext('2d'); ep = data;
  for (const [k, p] of Object.entries(ep.images)) img[k] = await load(ep.base + p);
  mapXY = await (await fetch(ep.base + 'extra/map.json')).json();
  for (const s of ep.scenes) {
    if (s.k === 'source' && !src[s.id]) {
      const page = await load(`${ep.base}sources/${s.id}.png`), meta = await (await fetch(`${ep.base}sources/${s.id}.json`)).json();
      src[s.id] = { page, soft: blurred(page, 9), rows: rowsOf(meta.rects.map(r => r.map(v => v * meta.scale))) };
    }
    if (s.k === 'doc' && !s.soft) { const im = img[s.img]; s.soft = blurred(im, Math.max(6, im.width / 160)); }
  }
  grain = canv(256, 256);
  const g = grain.getContext('2d'), d = g.createImageData(256, 256);
  let n = 7; for (let i = 0; i < d.data.length; i += 4) { n = (n * 16807) % 2147483647; d.data[i] = d.data[i + 1] = d.data[i + 2] = n % 255; d.data[i + 3] = 14; }
  g.putImageData(d, 0, 0);
}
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
function type(t, t0, s, x, y, size, color, o = {}) {
  const cps = o.cps || 24, n = Math.floor((t - t0) * cps);
  typed.set(`${t0.toFixed(2)}|${s}`, [t0, s.length, cps]);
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
function bg(t, tone = '#14110f') {
  ctx.fillStyle = tone; ctx.fillRect(0, 0, W, H);
  ctx.strokeStyle = 'rgba(233,225,208,0.05)'; ctx.lineWidth = 1;
  const off = (t * 6) % 80;
  for (let x = -off; x < W; x += 80) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
  for (let y = off - 80; y < H; y += 80) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
}
function backdrop(t, k, key) {          // real picture, darkened, slow drift
  const im = img[key], s = Math.max(W / im.width, H / im.height) * (1.04 + 0.05 * clamp(k / 14));
  ctx.drawImage(im, W / 2 - im.width * s / 2 - k * 4, H / 2 - im.height * s / 2, im.width * s, im.height * s);
  ctx.fillStyle = 'rgba(12,9,8,0.58)'; ctx.fillRect(0, 0, W, H);
}
function symbol(x, y, r, k, color = RED, lw = 16) {
  ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.arc(x, y, r, -Math.PI / 2, -Math.PI / 2 + TAU * clamp(k * 1.6)); ctx.stroke();
  const a = clamp((k - 0.5) * 3), b = clamp((k - 0.7) * 3);
  if (a > 0) { ctx.beginPath(); ctx.moveTo(x, y - r * 1.45); ctx.lineTo(x, y - r * 1.45 + r * 2.9 * a); ctx.stroke(); }
  if (b > 0) { ctx.beginPath(); ctx.moveTo(x - r * 1.45, y); ctx.lineTo(x - r * 1.45 + r * 2.9 * b, y); ctx.stroke(); }
}
function stamp(t, t0, s, x, y, size, rot = -0.1) {
  hits.set(`${t0.toFixed(2)}|${s}`, t0);
  const k = t - t0; if (k <= 0) return;
  const sc = 1 + (1 - out(k / 0.18)) * 1.4;
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc); ctx.globalAlpha = clamp(k / 0.1);
  ctx.font = `800 ${size}px ${SANS}`; const w = ctx.measureText(s).width + 56;
  ctx.fillStyle = 'rgba(233,225,208,0.94)'; ctx.fillRect(-w / 2, -size * 0.7, w, size * 1.4);
  ctx.strokeStyle = RED; ctx.lineWidth = 8; ctx.strokeRect(-w / 2, -size * 0.7, w, size * 1.4);
  text(s, 0, 4, size, RED, SANS, 800); ctx.restore();
}
const credit = s => s && text(s, W - 40, H - 30, 22, DIM, SANS, 500, 'right');
function photo(im, cx, cy, maxW, maxH, k, rot = 0, zoom = 0.07) {
  const s = Math.min(maxW / im.width, maxH / im.height) * (1 + zoom * clamp(k / 10)), w = im.width * s, h = im.height * s, a = out(k / 0.6);
  ctx.save(); ctx.globalAlpha = a; ctx.translate(cx, cy + (1 - a) * 60); ctx.rotate(rot);
  ctx.shadowColor = 'rgba(0,0,0,0.65)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18;
  ctx.fillStyle = PAPER; ctx.fillRect(-w / 2 - 16, -h / 2 - 16, w + 32, h + 32); ctx.shadowColor = 'transparent';
  ctx.drawImage(im, -w / 2, -h / 2, w, h); ctx.restore();
  return { x: cx - w / 2, y: cy - h / 2, w, h };
}
function underline(rows, p, lw) {
  let left = rows.reduce((n, r) => n + r.w, 0) * clamp(p);
  ctx.strokeStyle = RED; ctx.lineWidth = lw; ctx.lineCap = 'round';
  rows.forEach(r => { const w = Math.min(r.w, left); left -= w; if (w <= 0) return; ctx.beginPath();
    for (let x = 0; x <= w; x += 10) { const y = r.y + r.h + lw * 0.6 + Math.sin(x / (lw * 8)) * lw * 0.35; x ? ctx.lineTo(r.x + x, y) : ctx.moveTo(r.x, y); } ctx.stroke(); });
}
// show a page or a letter, zoom to the line, blur the rest, mark it in red
function focus(page, soft, rows, a, o) {
  const x0 = Math.min(...rows.map(r => r.x)), x1 = Math.max(...rows.map(r => r.x + r.w));
  const y0 = Math.min(...rows.map(r => r.y)), y1 = Math.max(...rows.map(r => r.y + r.h));
  const z = ease((a - o.zoomAt) / 1.3);
  const s = lerp(o.s0, Math.min(o.fill / (x1 - x0), 620 / (y1 - y0), o.sMax), z) * (1 + 0.02 * clamp(a / 12));
  const cx = lerp(o.cx0, (x0 + x1) / 2, z), cy = lerp(o.cy0, (y0 + y1) / 2, z);
  ctx.save(); ctx.translate(W / 2, H / 2 + 40); ctx.scale(s, s); ctx.translate(-cx, -cy);
  ctx.drawImage(page, 0, 0);
  const b = clamp((a - o.zoomAt - 0.7) / 0.8);
  if (b > 0) {
    ctx.globalAlpha = b; ctx.drawImage(soft, 0, 0); ctx.fillStyle = 'rgba(20,17,15,0.42)'; ctx.fillRect(0, 0, page.width, page.height); ctx.globalAlpha = 1;
    const pad = 9 / s * 1.5;
    ctx.save(); ctx.beginPath(); rows.forEach(r => ctx.rect(r.x - pad, r.y - pad * 0.6, r.w + pad * 2, r.h + pad * 1.6)); ctx.clip(); ctx.drawImage(page, 0, 0); ctx.restore();
  }
  underline(rows, ease((a - o.zoomAt - 1.5) / 1.7), 7 / s);
  ctx.restore();
}
function header(t, t0, tag, s) {
  ctx.fillStyle = INK; ctx.fillRect(0, 0, W, 108); ctx.fillStyle = RED; ctx.fillRect(0, 108, W, 6);
  text(tag, 56, 56, 38, RED, SANS, 800, 'left');
  type(t, t0 + 0.2, s, 300, 56, 34, PAPER, { left: true, cps: 45, max: 1540 });
}
function car(x, y, color, lights, angle = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(angle);
  if (lights > 0) { const g = ctx.createLinearGradient(150, 0, 600, 0); g.addColorStop(0, `rgba(255,236,170,${0.45 * lights})`); g.addColorStop(1, 'rgba(255,236,170,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(150, -48); ctx.lineTo(600, -160); ctx.lineTo(600, 160); ctx.lineTo(150, 48); ctx.fill(); }
  ctx.fillStyle = color; ctx.beginPath(); ctx.roundRect(-165, -75, 330, 150, 46); ctx.fill();
  ctx.fillStyle = '#0d1418'; ctx.beginPath(); ctx.roundRect(20, -60, 60, 120, 14); ctx.fill(); ctx.beginPath(); ctx.roundRect(-100, -60, 42, 120, 12); ctx.fill();
  ctx.restore();
}
function person(x, y, s, color, hood) {      // blank silhouette, never a face
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = color;
  ctx.beginPath(); ctx.roundRect(-70, -40, 140, 250, 60); ctx.fill();
  if (hood) { ctx.beginPath(); ctx.moveTo(-62, -30); ctx.lineTo(-58, -175); ctx.quadraticCurveTo(0, -200, 58, -175); ctx.lineTo(62, -30); ctx.fill(); symbol(0, 60, 30, 1, PAPER, 7); }
  else { ctx.beginPath(); ctx.arc(0, -100, 52, 0, TAU); ctx.fill(); }
  ctx.restore();
}
const wrap = (s, size, font, weight, max) => { ctx.font = `${weight} ${size}px ${font}`; const lines = ['']; s.split(' ').forEach(w => { const c = (lines.at(-1) + ' ' + w).trim(); if (ctx.measureText(c).width > max && lines.at(-1)) lines.push(w); else lines[lines.length - 1] = c; }); return lines; };

// ---------- scenes. c = {t, k: seconds in scene, dur, at: line start times, t0} ----------
const SCENES = {
  chapter(s, c) {
    bg(c.t); symbol(1600, 540, 260, c.k / 2, 'rgba(200,20,28,0.22)', 22);
    text(typeof s.n === 'number' ? `PART ${s.n}` : s.n, 200, 440, 44, RED, SANS, 800, 'left');
    ctx.fillStyle = RED; ctx.fillRect(200, 486, 520 * ease(c.k / 1.2), 6);
    type(c.t, c.t0 + 0.4, s.title, 200, 580, 92, PAPER, { left: true, cps: 22, max: 1400 });
    type(c.t, c.t0 + 1.8, s.sub || '', 200, 690, 38, DIM, { left: true, cps: 34 });
  },
  type(s, c) {
    s.bg ? backdrop(c.t, c.k, s.bg) : bg(c.t);
    const n = s.lines.length, gap = s.gap || 150;
    s.lines.forEach((l, i) => type(c.t, c.at[i] ?? c.t0 + 0.4 + i * 1.4, l, W / 2, H / 2 - (n - 1) * gap / 2 + i * gap, s.size || 74, i === s.red ? '#ff6a63' : PAPER, { cps: 22 }));
    credit(s.credit);
  },
  symbol(s, c) {
    bg(c.t); symbol(W / 2, 420, 200, c.k / 1.6);
    type(c.t, c.t0 + (s.delay ?? 1.2), s.label, W / 2, 850, s.size || 110, PAPER, { cps: 16, weight: 700 });
    if (s.sub) type(c.t, c.at[1] ?? c.t0 + 2.6, s.sub, W / 2, 980, 44, DIM, { cps: 30 });
  },
  envelope(s, c) {
    bg(c.t);
    type(c.t, c.t0 + 0.3, s.date, W / 2, 130, 56, PAPER);
    const a = out((c.k - 0.6) / 0.9), open = ease((c.k - 2.2) / 0.8), pull = ease((c.k - 3.2) / 1.1);
    ctx.save(); ctx.translate(W / 2, 690 + (1 - a) * 700); ctx.rotate(-0.04);
    ctx.fillStyle = '#cbbb98'; ctx.fillRect(-430, -250, 860, 500);
    ctx.save(); ctx.translate(60, 40 - pull * 300); ctx.rotate(0.14 * pull);
    ctx.fillStyle = '#8b8f95'; ctx.beginPath();
    [[-190, -110], [-60, -130], [40, -105], [180, -125], [165, -20], [195, 90], [70, 120], [-40, 95], [-185, 125], [-165, 10]].forEach((p, j) => j ? ctx.lineTo(...p) : ctx.moveTo(...p)); ctx.fill();
    ctx.fillStyle = 'rgba(122,20,18,0.85)'; [[-60, -20, 62, 46], [30, 30, 80, 52], [90, -40, 30, 36]].forEach(([x, y, rx, ry]) => { ctx.beginPath(); ctx.ellipse(x, y, rx, ry, 0.5, 0, TAU); ctx.fill(); });
    ctx.restore();
    ctx.fillStyle = '#d9caa6'; ctx.beginPath(); ctx.moveTo(-430, -100); ctx.lineTo(0, 120); ctx.lineTo(430, -100); ctx.lineTo(430, 250); ctx.lineTo(-430, 250); ctx.fill();
    ctx.fillStyle = '#bfae88'; ctx.beginPath(); ctx.moveTo(-430, -250); ctx.lineTo(430, -250); ctx.lineTo(0, -250 + 270 * (1 - 1.7 * open)); ctx.globalAlpha = 1 - open * 0.85; ctx.fill(); ctx.globalAlpha = 1;
    text('San Francisco Chronicle', 0, 190, 44, INK, SERIF, 700); ctx.restore();
    if (s.stamp) stamp(c.t, c.at[1] ?? c.t0 + 4.5, s.stamp, 480, 990, 52);
    credit('Illustration');
  },
  photo(s, c) {
    s.bg ? backdrop(c.t, c.k, s.bg) : bg(c.t);
    const side = !!s.side;
    const box = photo(img[s.img], side ? 600 : W / 2, s.cap ? 490 : 530, side ? 800 : 1520, s.cap ? 760 : 880, c.k, s.rot || -0.01);
    if (s.circle) { const p = ease((c.k - 1.2) / 1.4), [fx, fy, rx, ry] = s.circle;
      if (p > 0) { ctx.strokeStyle = RED; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.ellipse(box.x + fx * box.w, box.y + fy * box.h, rx * box.w, ry * box.h, -0.06, -1.2, -1.2 + TAU * 1.04 * p); ctx.stroke(); } }
    if (side) s.side.forEach((l, i) => type(c.t, c.at[i] ?? c.t0 + 0.8 + i * 1.5, l, 1420, 360 + i * 130, i ? 46 : 64, i ? PAPER : '#ff6a63', { max: 800 }));
    (s.cap || []).forEach((l, i) => type(c.t, c.at[i] ?? c.t0 + 0.8 + i * 1.6, l, W / 2, 935 + i * 84, 42, PAPER, { plate: i ? RED : INK, cps: 34 }));
    (s.stamps || []).forEach((l, i) => stamp(c.t, c.at[i + 1] ?? c.t0 + 2 + i * 1.3, l, i % 2 ? 1560 : 360, 190 + i * 150, 58, i % 2 ? 0.07 : -0.08));
    credit(s.credit);
  },
  doc(s, c) {
    const im = img[s.img];
    bg(c.t);
    const rows = rowsOf(s.marks.map(([x0, y0, x1, y1]) => [x0 * im.width, y0 * im.height, (x1 - x0) * im.width, (y1 - y0) * im.height]));
    const s0 = Math.min(1500 / im.width, 900 / im.height);
    focus(im, s.soft, rows, c.k, { zoomAt: s.zoomAt ?? Math.min(2.2, c.dur * 0.25), s0, cx0: im.width / 2, cy0: im.height / 2, fill: 1500, sMax: s0 * 2.4 });
    header(c.t, c.t0, 'EVIDENCE', s.title);
  },
  source(s, c) {
    const q = src[s.id];
    ctx.fillStyle = '#14110f'; ctx.fillRect(0, 0, W, H);
    const speed = Math.max(1, 4.8 / c.dur);
    focus(q.page, q.soft, q.rows, c.k * speed, { zoomAt: 0.7, s0: 0.72, cx0: 760, cy0: Math.max(560, q.rows[0].y - 180), fill: 1500, sMax: 2.3 });
    header(c.t, c.t0, 'SOURCE', s.pub);
  },
  map(s, c) {
    const z0 = s.zoom0 ?? s.zoom * 0.82, a = ease(c.k / Math.min(5, c.dur)), z = lerp(z0, s.zoom, a);
    const from = mapXY[s.from_ || s.focus], to = mapXY[s.focus];
    const half = [W / 2 / z, H / 2 / z];
    const cam = [clamp(lerp(from[0], to[0], a), half[0], 3840 - half[0]), clamp(lerp(from[1], to[1], a), half[1], 2160 - half[1])];
    const at = k => [W / 2 + (mapXY[k][0] - cam[0]) * z, H / 2 + (mapXY[k][1] - cam[1]) * z];
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cam[0], -cam[1]); ctx.drawImage(img.map, 0, 0); ctx.restore();
    ctx.fillStyle = 'rgba(28,18,8,0.34)'; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = 'rgba(150,120,80,0.16)'; ctx.fillRect(0, 0, W, H);
    if (s.route) { const p = ease((c.k - 1.5) / 2.5), pts = s.route.map(at); ctx.strokeStyle = RED; ctx.lineWidth = 7; ctx.setLineDash([22, 16]); ctx.lineDashOffset = -c.t * 30;
      ctx.beginPath(); ctx.moveTo(...pts[0]); for (let i = 1; i < pts.length; i++) { const q = clamp(p * (pts.length - 1) - i + 1); if (q > 0) ctx.lineTo(lerp(pts[i - 1][0], pts[i][0], q), lerp(pts[i - 1][1], pts[i][1], q)); } ctx.stroke(); ctx.setLineDash([]); }
    s.pins.forEach(([key, label, date, left], i) => {
      const k = c.t - (s.still && i < s.pins.length - 1 ? c.t0 - 9 : (c.at[i] ?? c.t0 + 0.8 + i * 1.3)); if (k <= 0) return;
      const [x, y] = at(key), drop = (1 - out(k / 0.35)) * 220, ring = (k * 0.8) % 1;
      ctx.strokeStyle = `rgba(200,20,28,${1 - ring})`; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(x, y, 14 + ring * 90, 0, TAU); ctx.stroke();
      ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(x, y - 56 - drop, 30, Math.PI * 0.82, Math.PI * 0.18); ctx.lineTo(x, y - drop); ctx.fill();
      ctx.fillStyle = PAPER; ctx.beginPath(); ctx.arc(x, y - 58 - drop, 11, 0, TAU); ctx.fill();
      if (k > 0.35 && label) { ctx.font = `700 38px ${SANS}`; const a1 = ctx.measureText(label).width; ctx.font = `400 26px ${MONO}`; const w = Math.max(a1, ctx.measureText(date).width) + 36, x0 = left ? x - 44 - w : x + 44;
        ctx.fillStyle = 'rgba(20,17,15,0.92)'; ctx.fillRect(x0, y - 104, w, 90); ctx.fillStyle = RED; ctx.fillRect(left ? x0 + w - 6 : x0, y - 104, 6, 90);
        text(label, x0 + 18, y - 76, 38, PAPER, SANS, 700, 'left'); text(date, x0 + 18, y - 38, 26, '#f0b0aa', MONO, 400, 'left'); }
    });
    if (s.date) type(c.t, c.t0 + 0.5, s.date, W / 2, 90, 58, PAPER, { plate: RED });
    text('Map: U.S. Geological Survey', 40, H - 30, 22, PAPER, SANS, 500, 'left');
  },
  timeline(s, c) {
    bg(c.t); type(c.t, c.t0 + 0.2, s.title, W / 2, 130, 56, PAPER);
    const n = s.items.length, y = 560, x = i => 180 + i * (1560 / Math.max(1, n - 1));
    ctx.fillStyle = 'rgba(233,225,208,0.3)'; ctx.fillRect(120, y - 3, 1680 * ease(c.k / 2), 6);
    s.items.forEach(([d, l], i) => { const t0 = c.at[i] ?? c.t0 + 0.8 + i * Math.min(1.4, (c.dur - 2) / n), k = c.t - t0; if (k <= 0) return;
      const up = i % 2 === 0, a = out(k / 0.4);
      ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(x(i), y, 18 * a, 0, TAU); ctx.fill();
      ctx.fillRect(x(i) - 2, up ? y - 110 * a : y, 4, 110 * a);
      type(c.t, t0 + 0.1, d, x(i), up ? y - 230 : y + 160, 40, '#ff6a63', { max: 420, cps: 34 });
      wrap(l, 32, SANS, 600, 340).forEach((row, j) => { ctx.globalAlpha = a; text(row, x(i), (up ? y - 180 : y + 212) + j * 40, 32, PAPER, SANS, 600); ctx.globalAlpha = 1; }); });
  },
  list(s, c) {
    s.bg ? backdrop(c.t, c.k, s.bg) : bg(c.t);
    type(c.t, c.t0 + 0.2, s.title, 200, 170, 60, '#ff6a63', { left: true });
    ctx.fillStyle = RED; ctx.fillRect(200, 225, 420 * ease(c.k / 1.2), 6);
    s.items.forEach((l, i) => { const t0 = c.at[i] ?? c.t0 + 0.9 + i * Math.min(1.6, (c.dur - 2.5) / s.items.length), y = 330 + i * Math.min(120, 660 / s.items.length); if (c.t < t0) return;
      ctx.fillStyle = RED; ctx.fillRect(200, y - 14, 28, 28); type(c.t, t0, l, 262, y, 44, PAPER, { left: true, cps: 40, max: 1500 }); });
    credit(s.credit);
  },
  quote(s, c) {
    s.bg ? backdrop(c.t, c.k, s.bg) : bg(c.t);
    let size = 62, rows = wrap(s.text, size, MONO, 400, 1500); while (rows.length * size * 1.5 > 620) rows = wrap(s.text, --size, MONO, 400, 1500);
    text('“', 170, 300, 260, RED, SERIF, 700);
    let t0 = c.t0 + 0.4; const cps = Math.max(20, s.text.length / Math.max(2, c.dur - 2.2));
    rows.forEach((r, i) => { type(c.t, t0, r, 220, 540 - (rows.length - 1) * size * 0.75 + i * size * 1.5, size, PAPER, { left: true, cps, max: 1600 }); t0 += r.length / cps; });
    type(c.t, c.t0 + 1.2, s.who, 220, 940, 36, DIM, { left: true, cps: 40 });
  },
  cipher(s, c) {
    bg(c.t);
    const G = '⊕⊖⊗◐◑◒◓▲△■□◆◇●○ABCDEFHIJKLNPQRSTUVWXYZ⊥⊤∧<>/\\+', cols = s.cols || 17, rows = 9, cw = 82, ch = 82, x0 = W / 2 - (cols - 1) * cw / 2;
    const solved = s.solve ? ease((c.k - 1.5) / Math.max(2, c.dur - 3)) : 0, plain = (s.plain || '').replace(/[^A-Z0-9]/g, '');
    for (let r = 0; r < rows; r++) for (let q = 0; q < cols; q++) { const i = r * cols + q, show = c.k > i * 0.008, done = i < solved * cols * rows;
      if (!show) continue;
      if (done) { ctx.fillStyle = RED; ctx.fillRect(x0 + q * cw - 34, 190 + r * ch - 36, 68, 72); }
      text(done ? (plain[i] || '·') : G[(i * 37 + 11) % G.length], x0 + q * cw, 190 + r * ch, 48, PAPER, MONO, 400); }
    type(c.t, c.t0 + 0.4, s.title, W / 2, 90, 50, '#ff6a63');
    type(c.t, c.at[1] ?? c.t0 + 2, s.note || '', W / 2, 990, 44, PAPER, { plate: INK });
    text('Illustration of a symbol cipher', 40, H - 30, 22, DIM, SANS, 500, 'left');
  },
  cars(s, c) {
    bg(c.t, '#080a0e');
    ctx.fillStyle = '#23211d'; ctx.fillRect(0, 380, W, 420); ctx.fillStyle = '#17150f'; ctx.fillRect(0, 800, W, 40);
    car(1000, 480, s.color || '#6d5f4c', 0);
    let x;
    if (s.mode === 'return') x = c.k < 1.6 ? lerp(-500, 560, out(c.k / 1.6)) : c.k < 3.6 ? lerp(560, -700, ease((c.k - 1.8) / 1.4)) : lerp(-700, 960, out((c.k - 3.8) / 1.8));
    else x = lerp(-500, 990, out((c.k - 0.2) / 2));
    car(x, 690, '#3b4252', 1);
    const flash = s.flash === undefined ? -9 : (c.at[s.flash] ?? c.t0 + 4) + 0.6;
    [0, 0.45, 0.8].forEach(f => { const d = c.t - flash - f; if (d > 0 && d < 0.22) { ctx.fillStyle = `rgba(255,240,200,${0.5 * (1 - d / 0.22)})`; ctx.fillRect(0, 0, W, H); } });
    type(c.t, c.t0 + 1.2, s.a, 1000, 330, 34, PAPER, { cps: 30 }); type(c.t, c.t0 + 1.8, s.b, 990, 870, 34, PAPER, { cps: 30 });
    if (s.clock) type(c.t, c.t0 + 0.4, s.clock, W / 2, 110, 56, PAPER, { plate: RED });
    credit('Illustration, not to scale');
  },
  lake(s, c) {
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#2a2118'); g.addColorStop(0.55, '#6b4a2a'); g.addColorStop(1, '#14110f'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#c9893f'; ctx.beginPath(); ctx.arc(1500, 330, 90, 0, TAU); ctx.fill();
    ctx.fillStyle = '#1d242a'; ctx.fillRect(0, 560, W, 200);
    ctx.fillStyle = '#2a2218'; ctx.beginPath(); ctx.moveTo(0, 620); ctx.quadraticCurveTo(350, 520, 700, 680); ctx.lineTo(1300, 700); ctx.quadraticCurveTo(1650, 560, W, 640); ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.fill();
    ctx.fillStyle = '#15110c'; ctx.fillRect(560, 850, 620, 26);
    person(720, 760, 0.62, '#0c0a08'); person(980, 760, 0.62, '#0c0a08');
    const walk = ease((c.k - 1) / Math.min(7, c.dur - 1));
    person(lerp(1840, 1330, walk), lerp(640, 730, walk) + Math.abs(Math.sin(c.k * 3)) * 6 * (walk < 1), lerp(0.55, 0.95, walk), '#050404', c.k > (s.hood ?? 3));
    if (s.date) type(c.t, c.t0 + 0.4, s.date, W / 2, 110, 56, PAPER, { plate: RED });
    const due = (s.cap || []).map((l, i) => [c.at[i] ?? c.t0 + 1 + i * 2, l]), now = due.filter(d => c.t >= d[0]).at(-1) || due[0];
    if (now) type(c.t, now[0], now[1], W / 2, 970, 40, PAPER, { plate: INK });
    credit('Illustration');
  },
  cab(s, c) {
    bg(c.t, '#0b0d11');
    ctx.fillStyle = '#26262a'; ctx.fillRect(0, 430, W, 230); ctx.fillRect(330, 0, 210, H); ctx.fillRect(1320, 0, 210, H);
    ctx.strokeStyle = 'rgba(233,225,208,0.35)'; ctx.lineWidth = 4; ctx.setLineDash([30, 26]); ctx.beginPath(); ctx.moveTo(0, 545); ctx.lineTo(W, 545); ctx.moveTo(435, 0); ctx.lineTo(435, H); ctx.moveTo(1425, 0); ctx.lineTo(1425, H); ctx.stroke(); ctx.setLineDash([]);
    text('WASHINGTON STREET', 930, 690, 30, DIM); text('MAPLE', 260, 90, 30, DIM); text('CHERRY', 1610, 90, 30, DIM);
    const stage = s.stage;
    const drive = stage === 'arrive' ? ease((c.k - 0.5) / Math.max(3, c.dur - 2)) : 1;
    ctx.fillStyle = '#4a4033'; ctx.fillRect(1080, 150, 210, 250); ctx.fillStyle = c.k > 1 && stage !== 'arrive' ? '#ffd87a' : '#1a1712'; ctx.fillRect(1120, 320, 130, 50);
    car(lerp(-220, 1150, drive), 590, '#c9a227', stage === 'arrive' ? 0.7 : 0);
    if (stage === 'witness') { ctx.strokeStyle = 'rgba(255,216,122,0.6)'; ctx.setLineDash([12, 14]); ctx.beginPath(); ctx.moveTo(1185, 380); ctx.lineTo(1150, 520); ctx.stroke(); ctx.setLineDash([]); type(c.t, c.t0 + 1, 'Witnesses at a window', 1185, 110, 34, PAPER, { cps: 30 }); }
    if (stage === 'patrol') {
      const p = ease((c.k - 0.6) / Math.max(3, c.dur - 1.5)), man = lerp(1100, 560, p);
      person(man, 340, 0.4, '#000'); car(lerp(-200, 730, p), 500, '#1c2430', 1);
      type(c.t, c.t0 + 1.2, 'Patrol car', lerp(-200, 730, p), 400, 30, PAPER, { cps: 30 }); type(c.t, c.t0 + 2, 'Man walking toward the Presidio', 520, 210, 30, '#ff8a84', { cps: 34 });
    }
    if (s.date) type(c.t, c.t0 + 0.4, s.date, 930, 870, 54, PAPER, { plate: RED });
    (s.stamps || []).forEach((l, i) => stamp(c.t, c.at[i] ?? c.t0 + 2 + i, l, 930, 970 - i * 110, 54));
    credit('Illustration, not to scale');
  },
  score(s, c) {
    bg(c.t); symbol(W / 2, 300, 110, c.k / 1.4);
    type(c.t, c.t0 + 1.2, s.a, W / 2, 620, 130, PAPER, { cps: 9 });
    type(c.t, c.at[1] ?? c.t0 + 3, s.b, W / 2, 840, 44, DIM, { cps: 34 });
  },
};

function frame(t) {
  let i = 0; while (i + 1 < ep.scenes.length && t >= ep.lines[ep.scenes[i + 1].from]) i++;
  const s = ep.scenes[i], t0 = i ? ep.lines[s.from] : 0, t1 = i + 1 < ep.scenes.length ? ep.lines[ep.scenes[i + 1].from] : ep.t_end;
  const at = ep.lines.slice(s.from, s.to).map(x => x + 0.25);
  SCENES[s.k](s, { t, k: t - t0, dur: t1 - t0, t0, at });
  const cut = Math.min(t - t0, t1 - t);
  if (cut < 0.2) { ctx.fillStyle = `rgba(10,8,7,${1 - cut / 0.2})`; ctx.fillRect(0, 0, W, H); }
  const v = ctx.createRadialGradient(W / 2, H / 2, 600, W / 2, H / 2, 1220); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.45)');
  ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  const n = Math.floor(t * 30);
  ctx.save(); ctx.translate(-(n * 97) % 256, -(n * 53) % 256); ctx.fillStyle = ctx.createPattern(grain, 'repeat'); ctx.fillRect(0, 0, W + 256, H + 256); ctx.restore();
}
// Walk the whole episode once, without keeping pictures, so every click and thud is known.
function sounds() { typed.clear(); hits.clear(); for (let t = 0; t < ep.t_end; t += 0.5) frame(t); return { typed: [...typed.values()], hits: [...hits.values()] }; }
window.Scene = { init, render: frame, sounds };
})();
