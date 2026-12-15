// Case 001 sample. render(t) is a pure function of time. Faces only ever come from video/assets (already covered).
(() => {
const W = 1920, H = 1080, TAU = Math.PI * 2;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k); return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const out = k => 1 - Math.pow(1 - clamp(k), 3);
const RED = '#c8141c', PAPER = '#e9e1d0', INK = '#141211';
const SANS = '"Avenir Next Condensed", "Helvetica Neue", sans-serif', SERIF = 'Georgia, serif', MONO = '"American Typewriter", "Courier New", monospace';
const CASE = '../001_USA_Zodiac_Killer/video/';
let ctx, L, END, img = {}, src = {}, grain;
const typed = [];   // [startTime, chars, charsPerSecond] for the key clicks

const load = p => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error(p)); i.src = p; });
async function init(canvas, ep) {
  ctx = canvas.getContext('2d'); L = ep.lines; END = ep.t_end;
  for (const k of ['01', '03', '05', '06', '07', '10']) img[k] = await load(`${CASE}assets/${k}.jpg`);
  for (const k of ['cipher', 'fbi']) {
    const page = await load(`${CASE}sources/${k}.png`);
    const meta = await (await fetch(`${CASE}sources/${k}.json`)).json();
    const soft = document.createElement('canvas'); soft.width = page.width; soft.height = page.height;
    const g = soft.getContext('2d'); g.filter = 'blur(9px)'; g.drawImage(page, 0, 0);
    // one box per printed line
    const rows = [];
    meta.rects.forEach(([x, y, w, h]) => { const s = meta.scale, r = rows.find(q => Math.abs(q.y - y * s) < 10);
      if (r) { const x1 = Math.max(r.x + r.w, (x + w) * s); r.x = Math.min(r.x, x * s); r.w = x1 - r.x; } else rows.push({ x: x * s, y: y * s, w: w * s, h: h * s }); });
    src[k] = { page, soft, rows };
  }
  grain = document.createElement('canvas'); grain.width = grain.height = 256;
  const g = grain.getContext('2d'), d = g.createImageData(256, 256);
  let s = 7; for (let i = 0; i < d.data.length; i += 4) { s = (s * 16807) % 2147483647; d.data[i] = d.data[i + 1] = d.data[i + 2] = s % 255; d.data[i + 3] = 16; }
  g.putImageData(d, 0, 0);
}

function text(s, x, y, size, color, font = SANS, weight = 700, align = 'center') {
  ctx.font = `${weight} ${size}px ${font}`; ctx.textAlign = align; ctx.textBaseline = 'middle'; ctx.fillStyle = color; ctx.fillText(s, x, y);
}
// typewriter: the string types itself from time t0; it stays centred on its final width
function type(t, t0, s, x, y, size, color, o = {}) {
  const cps = o.cps || 22, n = Math.floor((t - t0) * cps);
  if (!typed.some(q => q[0] === t0 && q[3] === s)) typed.push([t0, s.length, cps, s]);
  if (n <= 0) return;
  ctx.font = `${o.weight || 400} ${size}px ${o.font || MONO}`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  const w = ctx.measureText(s).width, x0 = o.left ? x : x - w / 2, part = s.slice(0, n);
  if (o.plate) { ctx.fillStyle = o.plate; ctx.fillRect(x0 - 24, y - size * 0.78, ctx.measureText(part).width + 52, size * 1.56); }
  ctx.fillStyle = color; ctx.fillText(part, x0, y);
  if (n < s.length + cps && Math.floor(t * 3) % 2 === 0) { ctx.fillStyle = RED; ctx.fillRect(x0 + ctx.measureText(part).width + 6, y - size * 0.45, size * 0.42, size * 0.9); }
}
function bg(t, tone = '#14110f') {
  ctx.fillStyle = tone; ctx.fillRect(0, 0, W, H);
  ctx.strokeStyle = 'rgba(233,225,208,0.05)'; ctx.lineWidth = 1;
  const off = (t * 6) % 80;
  for (let x = -off; x < W; x += 80) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
  for (let y = off - 80; y < H; y += 80) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
}
function symbol(x, y, r, k, color = RED, lw = 16) {
  ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.arc(x, y, r, -Math.PI / 2, -Math.PI / 2 + TAU * clamp(k * 1.6)); ctx.stroke();
  const a = clamp((k - 0.5) * 3), b = clamp((k - 0.7) * 3);
  if (a > 0) { ctx.beginPath(); ctx.moveTo(x, y - r * 1.45); ctx.lineTo(x, y - r * 1.45 + r * 2.9 * a); ctx.stroke(); }
  if (b > 0) { ctx.beginPath(); ctx.moveTo(x - r * 1.45, y); ctx.lineTo(x - r * 1.45 + r * 2.9 * b, y); ctx.stroke(); }
}
// a printed photo on the desk, slowly pushing in
function photo(im, cx, cy, maxW, maxH, k, rot = 0, zoom = 0.07) {
  const s = Math.min(maxW / im.width, maxH / im.height) * (1 + zoom * clamp(k / 6)), w = im.width * s, h = im.height * s, a = out(k / 0.6);
  ctx.save(); ctx.globalAlpha = a; ctx.translate(cx, cy + (1 - a) * 60); ctx.rotate(rot);
  ctx.shadowColor = 'rgba(0,0,0,0.65)'; ctx.shadowBlur = 50; ctx.shadowOffsetY = 20;
  ctx.fillStyle = PAPER; ctx.fillRect(-w / 2 - 18, -h / 2 - 18, w + 36, h + 36); ctx.shadowColor = 'transparent';
  ctx.drawImage(im, -w / 2, -h / 2, w, h); ctx.restore();
}
const credit = s => text(s, W - 40, H - 34, 24, 'rgba(233,225,208,0.6)', SANS, 500, 'right');
function stamp(s, x, y, size, k, rot = -0.12) {
  if (k <= 0) return;
  const sc = 1 + (1 - out(k / 0.18)) * 1.4;
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc); ctx.globalAlpha = clamp(k / 0.1);
  ctx.font = `800 ${size}px ${SANS}`; const w = ctx.measureText(s).width + 60;
  ctx.fillStyle = 'rgba(233,225,208,0.93)'; ctx.fillRect(-w / 2, -size * 0.7, w, size * 1.4);
  ctx.strokeStyle = RED; ctx.lineWidth = 9; ctx.strokeRect(-w / 2, -size * 0.7, w, size * 1.4);
  text(s, 0, 4, size, RED, SANS, 800); ctx.restore();
}

// ---------- schematic map ----------
const P = { vallejo: [800, 560], benicia: [960, 620], lake: [770, 200], sf: [520, 840] };
function map(t, camX, camY, zoom) {
  ctx.fillStyle = '#1c1a17'; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(zoom, zoom); ctx.translate(-camX, -camY);
  const blob = (pts, c) => { ctx.fillStyle = c; ctx.beginPath(); ctx.moveTo(...pts[0]); pts.slice(1).forEach(p => ctx.lineTo(...p)); ctx.closePath(); ctx.fill(); };
  blob([[-400, -300], [2400, -300], [2400, 1500], [-400, 1500]], '#2b2721');
  blob([[-400, 520], [330, 640], [420, 760], [380, 900], [470, 1500], [-400, 1500]], '#10222b');           // ocean
  blob([[560, 640], [720, 590], [860, 650], [1180, 640], [1180, 690], [880, 710], [800, 690], [700, 780], [690, 930], [820, 1100], [760, 1120], [610, 940], [590, 800], [520, 760], [430, 770], [420, 740], [540, 720]], '#10222b'); // bays
  blob([[730, 130], [800, 110], [830, 190], [790, 290], [720, 240]], '#14303b');                             // Lake Berryessa
  ctx.strokeStyle = 'rgba(233,225,208,0.16)'; ctx.lineWidth = 5;
  [[[520, 840], [820, 760], [800, 560], [900, 380], [770, 200]], [[800, 560], [960, 620], [1300, 500]], [[800, 560], [640, 420], [560, 100]]].forEach(r => { ctx.beginPath(); r.forEach((p, i) => i ? ctx.lineTo(...p) : ctx.moveTo(...p)); ctx.stroke(); });
  ctx.restore();
  return ([x, y]) => [W / 2 + (x - camX) * zoom, H / 2 + (y - camY) * zoom];
}
function pin(t, to, at, label, date, k) {
  if (k <= 0) return;
  const [x, y] = to(at), drop = (1 - out(k / 0.35)) * 220, ring = (k * 0.8) % 1;
  ctx.strokeStyle = `rgba(200,20,28,${1 - ring})`; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(x, y, 14 + ring * 90, 0, TAU); ctx.stroke();
  ctx.fillStyle = RED; ctx.beginPath(); ctx.arc(x, y - 58 - drop, 30, Math.PI * 0.82, Math.PI * 0.18); ctx.lineTo(x, y - drop); ctx.fill();
  ctx.fillStyle = PAPER; ctx.beginPath(); ctx.arc(x, y - 60 - drop, 11, 0, TAU); ctx.fill();
  if (k > 0.35) { text(label, x + 48, y - 70, 40, PAPER, SANS, 700, 'left'); text(date, x + 48, y - 28, 28, '#e0a5a0', MONO, 400, 'left'); }
}
const mapNote = () => text('Schematic map, not to scale', 40, H - 34, 24, 'rgba(233,225,208,0.6)', SANS, 500, 'left');

function car(x, y, color, lights) {
  ctx.save(); ctx.translate(x, y);
  if (lights > 0) { const g = ctx.createLinearGradient(150, 0, 620, 0); g.addColorStop(0, `rgba(255,236,170,${0.5 * lights})`); g.addColorStop(1, 'rgba(255,236,170,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(150, -50); ctx.lineTo(620, -170); ctx.lineTo(620, 170); ctx.lineTo(150, 50); ctx.fill(); }
  ctx.fillStyle = color; ctx.beginPath(); ctx.roundRect(-165, -75, 330, 150, 46); ctx.fill();
  ctx.fillStyle = '#0d1418'; ctx.beginPath(); ctx.roundRect(20, -60, 60, 120, 14); ctx.fill(); ctx.beginPath(); ctx.roundRect(-100, -60, 42, 120, 12); ctx.fill();
  ctx.restore();
}

// ---------- real source page: show, zoom to the line, blur the rest, mark in red ----------
function source(k, t0, t1, t, publisher) {
  const { page, soft, rows } = src[k], a = (t - t0) * Math.max(1, 4.6 / (t1 - t0));
  const x0 = Math.min(...rows.map(r => r.x)), x1 = Math.max(...rows.map(r => r.x + r.w)), y0 = rows[0].y, y1 = rows.at(-1).y + rows.at(-1).h;
  const z = ease((a - 0.7) / 1.3);
  const s = lerp(0.72, Math.min(1500 / (x1 - x0), 2.3), z) * (1 + 0.015 * clamp(a / (t1 - t0)));
  const cx = lerp(760, (x0 + x1) / 2, z), cy = lerp(720, (y0 + y1) / 2, z);
  ctx.fillStyle = '#14110f'; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.translate(W / 2, H / 2 + 40); ctx.scale(s, s); ctx.translate(-cx, -cy);
  ctx.drawImage(page, 0, 0);
  const b = clamp((a - 1.4) / 0.8);
  if (b > 0) {
    ctx.globalAlpha = b; ctx.drawImage(soft, 0, 0); ctx.fillStyle = 'rgba(20,17,15,0.42)'; ctx.fillRect(0, 0, page.width, page.height); ctx.globalAlpha = 1;
    ctx.save(); ctx.beginPath(); rows.forEach(r => ctx.rect(r.x - 10, r.y - 6, r.w + 20, r.h + 12)); ctx.clip(); ctx.drawImage(page, 0, 0); ctx.restore();
  }
  const total = rows.reduce((n, r) => n + r.w, 0); let left = total * ease((a - 2.2) / 1.5);
  ctx.strokeStyle = RED; ctx.lineWidth = 6; ctx.lineCap = 'round';
  rows.forEach(r => { const w = Math.min(r.w, left); left -= w; if (w <= 0) return; ctx.beginPath();
    for (let x = 0; x <= w; x += 12) { const y = r.y + r.h + 4 + Math.sin(x / 47) * 2.2; x ? ctx.lineTo(r.x + x, y) : ctx.moveTo(r.x, y); } ctx.stroke(); });
  ctx.restore();
  ctx.fillStyle = INK; ctx.fillRect(0, 0, W, 112); ctx.fillStyle = RED; ctx.fillRect(0, 112, W, 6);
  text('SOURCE', 60, 58, 40, RED, SANS, 800, 'left');
  type(t, t0 + 0.2, publisher, 260, 58, 36, PAPER, { left: true, cps: 40 });
}

// ---------- scenes, one per narration line (some lines share) ----------
function frame(t) {
  const i = Math.max(0, L.findLastIndex(s => t >= s)), k = t - L[i], next = i + 1 < L.length ? L[i + 1] : END;
  if (i === 0) {
    bg(t);
    type(t, 0.3, 'SAN FRANCISCO  ·  OCTOBER 1969', W / 2, 150, 58, PAPER);
    const a = out((t - 1.2) / 0.9), open = ease((t - 3.2) / 0.8), pull = ease((t - 4.2) / 1.1);
    ctx.save(); ctx.translate(W / 2, 690 + (1 - a) * 700); ctx.rotate(-0.04);
    ctx.fillStyle = '#cbbb98'; ctx.fillRect(-430, -250, 860, 500);
    // the cloth swatch rises out of the envelope
    ctx.save(); ctx.translate(60, 40 - pull * 300); ctx.rotate(0.14 * pull);
    ctx.fillStyle = '#8b8f95'; ctx.beginPath();
    [[-190, -110], [-60, -130], [40, -105], [180, -125], [165, -20], [195, 90], [70, 120], [-40, 95], [-185, 125], [-165, 10]].forEach((p, j) => j ? ctx.lineTo(...p) : ctx.moveTo(...p)); ctx.fill();
    ctx.strokeStyle = 'rgba(20,20,25,0.18)'; ctx.lineWidth = 3; for (let x = -150; x < 170; x += 22) { ctx.beginPath(); ctx.moveTo(x, -100); ctx.lineTo(x, 100); ctx.stroke(); }
    ctx.fillStyle = 'rgba(122,20,18,0.85)'; [[-60, -20, 62, 46], [30, 30, 80, 52], [90, -40, 30, 36]].forEach(([x, y, rx, ry]) => { ctx.beginPath(); ctx.ellipse(x, y, rx, ry, 0.5, 0, TAU); ctx.fill(); });
    ctx.restore();
    ctx.fillStyle = '#d9caa6'; ctx.beginPath(); ctx.moveTo(-430, -100); ctx.lineTo(0, 120); ctx.lineTo(430, -100); ctx.lineTo(430, 250); ctx.lineTo(-430, 250); ctx.fill();
    ctx.fillStyle = '#bfae88'; ctx.beginPath(); ctx.moveTo(-430, -250); ctx.lineTo(430, -250); ctx.lineTo(0, -250 + 270 * (1 - 1.7 * open)); ctx.globalAlpha = 1 - open * 0.85; ctx.fill(); ctx.globalAlpha = 1;
    text('San Francisco Chronicle', 0, 190, 44, INK, SERIF, 700); ctx.restore();
    stamp('PART OF A VICTIM’S SHIRT', W / 2 - 470, 1000, 56, t - 5.6);
    credit('Illustration');
  } else if (i === 1) {
    bg(t); symbol(W / 2, 440, 210, k / 1.6);
    type(t, L[1] + 2.0, 'THE ZODIAC', W / 2, 890, 130, PAPER, { cps: 14, weight: 700 });
  } else if (i === 2) {
    bg(t); photo(img['01'], 560, 560, 640, 840, k, -0.035);
    text('POLICE SKETCH (face covered)', 560, 1038, 26, 'rgba(233,225,208,0.6)', SANS, 500);
    type(t, L[2] + 0.5, 'IDENTITY:', 1340, 420, 80, PAPER, { cps: 14 });
    stamp('UNKNOWN', 1340, 610, 150, k - 1.8);
    credit('Sketch: San Francisco Police Department, public domain');
  } else if (i === 3) {
    const z = ease(k / 4.5), to = map(t, lerp(900, 1010, z), lerp(560, 610, z), lerp(1.05, 1.75, z));
    pin(t, to, P.benicia, 'Lake Herman Road', 'near Benicia', k - 2.2);
    type(t, L[3] + 0.4, 'DECEMBER 20, 1968', W / 2, 110, 68, PAPER, { plate: RED });
    mapNote();
  } else if (i === 4) {
    bg(t); photo(img['05'], W / 2, 470, 1320, 700, k, 0.012);
    type(t, L[4] + 0.3, 'DAVID FARADAY, 17', 660, 920, 54, PAPER);
    type(t, L[4] + 2.4, 'BETTY LOU JENSEN, 16', 1320, 920, 54, PAPER);
    credit('1968 portraits, public domain. Faces covered.');
  } else if (i === 5) {
    bg(t, '#080a0e');
    ctx.fillStyle = '#23211d'; ctx.fillRect(0, 380, W, 420); ctx.fillStyle = '#17150f'; ctx.fillRect(0, 800, W, 40);
    car(1000, 480, '#6d5f4c', 0);
    const arrive = out((k - 0.2) / 2.0);
    car(lerp(-500, 990, arrive), 690, '#3b4252', 1);
    // muzzle flashes as light only
    for (const f of [2.9, 3.35, 3.7]) { const d = k - f; if (d > 0 && d < 0.22) { ctx.fillStyle = `rgba(255,240,200,${0.55 * (1 - d / 0.22)})`; ctx.fillRect(0, 0, W, H); } }
    if (k > 1.6) { type(t, L[5] + 1.6, 'Station wagon', 1000, 330, 34, PAPER, { cps: 30 }); type(t, L[5] + 2.0, 'Unknown car', 990, 860, 34, PAPER, { cps: 30 }); }
    stamp('NO ROBBERY', 520, 180, 64, k - 5.0, -0.08); stamp('NO CLEAR MOTIVE', 1380, 180, 64, k - 6.0, 0.06);
    credit('Illustration, not to scale');
  } else if (i === 6) {
    const z = ease(k / 2.5), to = map(t, lerp(1010, 1010, z), lerp(610, 570, z), lerp(1.75, 1.5, z));
    pin(t, to, P.benicia, 'Lake Herman Road', 'Dec 20, 1968', 3);
    pin(t, to, P.vallejo, '', '', k - 0.8);
    if (k > 1.2) { const [x, y] = to(P.vallejo); text('Blue Rock Springs Park', x - 50, y - 70, 40, PAPER, SANS, 700, 'right'); text('July 4–5, 1969', x - 50, y - 28, 28, '#e0a5a0', MONO, 400, 'right'); }
    const c = out((k - 2.6) / 0.6);
    if (c > 0) { photo(img['06'], 1600, 700, 380, 500, k - 2.6, 0.03, 0.03); type(t, L[6] + 3.2, 'Darlene Ferrin, 22', 1600, 1000, 40, PAPER, { plate: INK }); }
    type(t, L[6] + 5.0, 'Michael Mageau, 19: survived', 560, 940, 44, PAPER, { plate: INK });
    mapNote();
  } else if (i === 7 && k < 2.8) {
    const z = ease(k / 3), to = map(t, lerp(1010, 850, z), lerp(570, 300, z), 1.5);
    pin(t, to, P.lake, 'Lake Berryessa', 'September 27, 1969', k - 0.6);
    mapNote();
  } else if (i === 7 || i === 8) {
    const a = t - L[7] - 2.8;
    bg(t); photo(img['07'], W / 2, 500, 1350, 860, a, -0.008, 0.1);
    const c = ease((a - 0.6) / 1.2);
    if (c > 0 && i === 7) { ctx.strokeStyle = RED; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.beginPath(); ctx.ellipse(W / 2 - 190, 540, 410, 400, -0.06, -1.2, -1.2 + TAU * 1.04 * c); ctx.stroke(); }
    if (i === 8) {
      type(t, L[8] + 0.1, 'Bryan Hartnell, 20: survived', W / 2, 920, 48, PAPER, { plate: INK, cps: 30 });
      type(t, L[8] + 1.7, 'Cecelia Shepard, 22: died two days later', W / 2, 1000, 48, PAPER, { plate: RED, cps: 34 });
    } else credit('Writing on Hartnell’s car door. FBI photo, public domain');
  } else if (i === 9) {
    bg(t); photo(img['10'], W / 2, 520, 1560, 920, k, 0.006, 0.12);
    type(t, L[9] + 1.2, 'A real Zodiac letter and map, June 1970', W / 2, 1020, 40, PAPER, { plate: INK, cps: 34 });
  } else if (i === 10 && k < 1.8) {
    bg(t); photo(img['03'], 640, 540, 700, 940, k, -0.02, 0.18);
    type(t, L[10] + 0.3, '340', 1400, 430, 220, PAPER, { cps: 6 });
    type(t, L[10] + 1.0, 'CHARACTERS', 1400, 640, 70, PAPER, { cps: 18 });
    credit('The Z340 cipher, mailed November 1969, public domain');
  } else if (i === 10) {
    source('cipher', L[10] + 1.8, L[11], t, 'The Guardian  ·  December 11, 2020');
  } else if (i === 11) {
    source('fbi', L[11], L[12], t, 'The Guardian  ·  December 11, 2020');
  } else {
    bg(t); symbol(W / 2, 400, 170, k / 1.2);
    type(t, L[12] + 0.2, 'WHO WAS THE ZODIAC?', W / 2, 800, 110, PAPER, { cps: 16, weight: 700 });
  }
  // short dip between scenes, vignette, film grain
  const cut = Math.min(k, next - t);
  if (i > 0 && i !== 8 && i !== 7 && cut < 0.18) { ctx.fillStyle = `rgba(10,8,7,${1 - cut / 0.18})`; ctx.fillRect(0, 0, W, H); }
  const v = ctx.createRadialGradient(W / 2, H / 2, 560, W / 2, H / 2, 1200); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.55)');
  ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  const gx = (Math.floor(t * 30) * 97) % 256, gy = (Math.floor(t * 30) * 53) % 256;
  ctx.save(); ctx.translate(-gx, -gy); ctx.fillStyle = ctx.createPattern(grain, 'repeat'); ctx.fillRect(0, 0, W + 256, H + 256); ctx.restore();
  if (t > END - 0.7) { ctx.fillStyle = `rgba(0,0,0,${clamp((t - END + 0.7) / 0.7)})`; ctx.fillRect(0, 0, W, H); }
}
window.Scene = { init, render: frame, typed };
})();
