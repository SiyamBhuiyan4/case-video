// Animated scenery drawn in code: PAINT.<mode>(ctx, t, k, c) fills the frame. People are blank silhouettes, never faces.
(() => {
const W = 1920, H = 1080, TAU = Math.PI * 2;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k); return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const rnd = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
let g;
const rect = (x, y, w, h, col, r = 0) => { g.fillStyle = col; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); };
const disc = (x, y, r, col) => { g.fillStyle = col; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); };
const poly = (pts, col) => { g.fillStyle = col; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); g.fill(); };
const line = (pts, col, w) => { g.strokeStyle = col; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke(); };
const wall = (top, bottom) => { const l = g.createLinearGradient(0, 0, 0, H); l.addColorStop(0, top); l.addColorStop(1, bottom); g.fillStyle = l; g.fillRect(-200, -200, W + 400, H + 400); };
const glow = (x, y, r, rgb, a) => { const l = g.createRadialGradient(x, y, 5, x, y, r); l.addColorStop(0, `rgba(${rgb},${a})`); l.addColorStop(1, `rgba(${rgb},0)`); g.fillStyle = l; g.fillRect(x - r, y - r, r * 2, r * 2); };

// A jointed figure. (x, y) = feet, h = height. pose: stand, walk, sit, reach, crouch, phone, wheel, work
function person(x, y, h, pose, t, o = {}) {
  const u = h / 100, col = o.col || '#07080e', dir = o.dir || 1, ph = t * 5.2 + (o.seed || 0);
  g.save(); g.translate(x, y); g.scale(dir * u, u);
  g.shadowColor = o.rim || 'rgba(140,175,255,0.6)'; g.shadowBlur = 14;
  const walk = pose === 'walk', sit = pose === 'sit' || pose === 'wheel', crouch = pose === 'crouch';
  const bob = walk ? Math.abs(Math.sin(ph)) * 2 : Math.sin(t * 1.7 + (o.seed || 0)) * 0.5;
  const hip = [0, (sit ? -30 : crouch ? -30 : -47) - bob], neck = [crouch ? 14 : walk ? 3 : 0, hip[1] - (crouch ? 24 : 32)];
  const leg = i => {
    if (sit) return [[hip[0], hip[1]], [20 + i * 4, hip[1] + 2], [22 + i * 4, 0]];
    if (crouch) return [[hip[0], hip[1]], [16 + i * 6, -16], [-4 + i * 12, 0]];
    const a = walk ? Math.sin(ph + i * Math.PI) : 0, knee = [a * 13 + (walk ? 0 : (i ? 5 : -5)), -24 - (walk ? Math.max(0, Math.cos(ph + i * Math.PI)) * 4 : 0)];
    return [hip, knee, [a * 24 + (walk ? 0 : (i ? 8 : -8)) - (walk ? Math.max(0, Math.cos(ph + i * Math.PI)) * 7 : 0), walk ? -Math.max(0, Math.cos(ph + i * Math.PI)) * 8 : 0]];
  };
  const arm = i => {
    const s = [neck[0] + (i ? 4 : -4), neck[1] + 5];
    if (pose === 'reach' && i) return [s, [s[0] + 16, s[1] + 8], [s[0] + 32, s[1] + 2 + Math.sin(t * 2.3) * 3]];
    if (pose === 'phone' && i) return [s, [s[0] + 12, s[1] + 16], [neck[0] + 7, neck[1] - 8]];
    if (pose === 'work') return [s, [s[0] + 14, s[1] + 12 + Math.sin(t * 6 + i) * 3], [s[0] + 28, s[1] + 8 + Math.sin(t * 6 + i * 2) * 5]];
    if (sit) return [s, [s[0] + 6, s[1] + 17], [s[0] + 19, s[1] + 22]];
    if (crouch) return [s, [s[0] + 12, s[1] + 12], [s[0] + 26, s[1] + 14 + Math.sin(t * 3 + i * 2) * 5]];
    const a = walk ? -Math.sin(ph + i * Math.PI) : 0;
    return [s, [s[0] + a * 9 + (i ? 6 : -6), s[1] + 16], [s[0] + a * 17 + (i ? 7 : -7), s[1] + 31]];
  };
  const limb = (p, w) => { line([p[0], p[1]], col, w); line([p[1], p[2]], col, w * 0.82); };
  limb(arm(0), 7); limb(leg(0), 10.5);
  line([hip, neck], col, 19);
  limb(leg(1), 10.5);
  disc(neck[0] + (crouch ? 6 : 0), neck[1] - 11, 9.5, col);
  if (o.cap) { rect(neck[0] - 10, neck[1] - 23, 20, 7, col, 3); rect(neck[0] + 6, neck[1] - 18, 9, 3, col, 1); }
  if (o.hood) poly([[neck[0] - 13, neck[1] - 2], [neck[0] - 9, neck[1] - 21], [neck[0] + 6, neck[1] - 23], [neck[0] + 13, neck[1] - 4]], col);
  limb(arm(1), 7);
  if (pose === 'wheel') { g.strokeStyle = col; g.lineWidth = 3; g.beginPath(); g.arc(-4, -18, 18, 0, TAU); g.stroke(); line([[-18, -30], [20, -30], [24, -4]], col, 3); }
  g.restore();
}
const house = (x, y, s, lit, t) => { g.save(); g.translate(x, y); g.scale(s, s);
  poly([[-270, -170], [-170, -270], [200, -270], [300, -170]], '#141726'); rect(-240, -170, 510, 190, '#1c2033'); rect(-240, -170, 510, 10, '#2b3150');
  [-200, -80, 150].forEach((a, i) => { const on = lit === i; rect(a, -120, 80, 70, on ? `rgba(255,212,130,${0.9 + 0.1 * Math.sin(t * 11)})` : '#0b0d17'); if (on) glow(a + 40, -85, 150, '255,212,130', 0.35); line([[a + 40, -120], [a + 40, -50]], '#2b3150', 5); });
  rect(40, -90, 66, 110, '#0d0f1a'); g.restore(); };
const night = (t, moon = true) => { wall('#070b19', '#1b2342'); for (let i = 0; i < 90; i++) rect(rnd(i) * W, rnd(i + 3) * 480, 2.4, 2.4, `rgba(230,235,255,${0.15 + 0.35 * Math.abs(Math.sin(t + i))})`);
  if (moon) { glow(1600, 180, 190, '205,220,255', 0.35); disc(1600, 180, 56, '#e8efff'); } };
const room = (top, bottom, floorY, floor) => { wall(top, bottom); rect(-200, floorY, W + 400, H, floor); line([[-200, floorY], [W + 200, floorY]], 'rgba(255,255,255,0.07)', 4); };
const rain = (t, a) => { g.strokeStyle = `rgba(170,200,255,${a})`; g.lineWidth = 2; g.beginPath(); for (let i = 0; i < 170; i++) { const x = ((rnd(i) * 2200 - t * 220) % 2200 + 2200) % 2200 - 140, y = (rnd(i + 7) * H + t * (900 + rnd(i) * 500)) % H; g.moveTo(x, y); g.lineTo(x - 9, y + 36); } g.stroke(); };
const lampCone = (x, y, len, spread, a, rgb = '255,220,160') => { const l = g.createLinearGradient(0, y, 0, y + len); l.addColorStop(0, `rgba(${rgb},${a})`); l.addColorStop(1, `rgba(${rgb},0)`); g.fillStyle = l; g.beginPath(); g.moveTo(x - 24, y); g.lineTo(x + 24, y); g.lineTo(x + spread, y + len); g.lineTo(x - spread, y + len); g.fill(); };

const back01 = k => { k = clamp(k); return 1 + 2.7 * Math.pow(k - 1, 3) + 1.7 * Math.pow(k - 1, 2); };
const lerpc = k => `rgb(${Math.round(70 + 170 * k)},${Math.round(60 + 90 * k)},${Math.round(90 + 10 * k)})`;
const PAINT = {
  search(t, k) {                                   // a burglar going through a bedroom
    room('#101426', '#1c2033', 880, '#12131d');
    rect(150, 170, 340, 330, '#0a1024'); line([[320, 170], [320, 500]], '#2b3150', 10); line([[150, 335], [490, 335]], '#2b3150', 10); glow(320, 300, 330, '120,160,255', 0.16);
    rect(1040, 520, 620, 360, '#232840', 8); for (let i = 0; i < 3; i++) { const open = i === 1 ? 60 + 40 * ease((k - 1) / 1.5) : i === 2 ? 30 : 0; rect(1070 - open, 550 + i * 108, 560, 90, '#2d3350', 6); disc(1350 - open, 595 + i * 108, 9, '#8d93a6'); if (open) rect(1070 - open + 20, 540 + i * 108, 160, 20, '#b7bdd0', 6); }
    for (let i = 0; i < 4; i++) { g.save(); g.translate(1100 + i * 150, 330 + (i % 2) * 34); g.rotate((rnd(i) - 0.5) * 0.3); rect(-52, -66, 104, 132, '#6b7085'); rect(-42, -56, 84, 112, '#171b2c'); g.restore(); }
    disc(1610, 488, 46, '#8a5a62'); rect(1560, 470, 30, 36, '#8a5a62', 8); rect(1592, 440, 36, 8, '#05060b');
    for (let i = 0; i < 9; i++) { const p = ((k * 0.8 + rnd(i)) % 1.6) / 1.6; disc(1560 - i * 26 - p * 60, 500 + p * p * 400, 11, '#c9a44c'); }
    person(760 + Math.sin(t * 0.7) * 24, 905, 520, 'crouch', t, { hood: true });
    g.save(); g.globalCompositeOperation = 'lighter'; const a = -0.12 + Math.sin(t * 1.1) * 0.16; g.translate(930, 690); g.rotate(a); const l = g.createLinearGradient(0, 0, 900, 0); l.addColorStop(0, 'rgba(255,240,190,0.55)'); l.addColorStop(1, 'rgba(255,240,190,0)'); poly([[0, -10], [950, -190], [950, 190], [0, 10]], l); g.restore();
  },
  window(t, k) {                                   // a gloved hand sliding a window open
    wall('#0a0e1d', '#181d33'); for (let y = 40; y < H; y += 70) rect(-100, y, W + 200, 6, '#0d1122');
    const lift = 230 * ease((k - 1.2) / 2.4);
    rect(520, 120, 880, 800, '#3a4160', 10); rect(560, 160, 800, 720, '#05070f'); glow(960, 420, 420, '255,205,120', 0.18);
    rect(560, 160, 800, 360, 'rgba(120,150,220,0.16)'); line([[960, 160], [960, 520]], '#3a4160', 22);
    rect(560, 520 - lift, 800, 360, 'rgba(120,150,220,0.2)'); g.strokeStyle = '#59628a'; g.lineWidth = 26; g.strokeRect(573, 533 - lift, 774, 334); line([[960, 533 - lift], [960, 867 - lift]], '#59628a', 18);
    const hy = 885 - lift; g.save(); g.shadowColor = 'rgba(170,190,255,0.8)'; g.shadowBlur = 18;
    poly([[1060, hy + 40], [1180, hy + 46], [1420, H + 100], [1180, H + 100]], '#1b1e2e'); rect(1020, hy - 14, 170, 84, '#3f3a4c', 34); for (let i = 0; i < 4; i++) rect(1022 + i * 42, hy - 62, 36, 72, '#4a4458', 18); g.restore();
    rect(500, 920, 920, 34, '#4b5478', 6);
  },
  phone(t, k) {                                    // a telephone ringing on a side table
    room('#160f16', '#261a22', 800, '#120d12'); lampCone(520, 150, 760, 520, 0.28, '255,190,110'); poly([[430, 160], [610, 160], [650, 260], [390, 260]], '#5a3a32'); rect(510, 260, 20, 540, '#0a070a');
    rect(640, 780, 660, 46, '#4a2f26', 8); rect(700, 826, 30, 260, '#33211c'); rect(1210, 826, 30, 260, '#33211c');
    const ringing = k < 3.2 && Math.sin(t * 16) > -0.2, dx = ringing ? Math.sin(t * 70) * 6 : 0, up = ease((k - 3.2) / 0.9);
    g.save(); g.translate(970 + dx, 700); poly([[-200, 80], [-150, -60], [150, -60], [200, 80]], '#14151d'); rect(-210, 66, 420, 22, '#0b0c12', 8);
    disc(0, 12, 62, '#d8d4c6'); disc(0, 12, 26, '#14151d'); for (let i = 0; i < 10; i++) { const a = i / 10 * TAU * 0.86 + 0.6; disc(Math.cos(a) * 44, 12 + Math.sin(a) * 44, 8, '#14151d'); }
    g.translate(-up * 240, -up * 300); g.rotate(-up * 0.7); line([[-170, -92], [-90, -128], [90, -128], [170, -92]], '#1d1f2b', 40); rect(-214, -112, 84, 62, '#1d1f2b', 22); rect(130, -112, 84, 62, '#1d1f2b', 22);
    g.restore(); line([[775, 770], [720, 850], [800, 900], [700, 960]], '#14151d', 8);
    if (ringing) for (let r = 0; r < 3; r++) { const p = (t * 1.6 + r / 3) % 1; g.strokeStyle = `rgba(255,110,90,${1 - p})`; g.lineWidth = 8; for (const s of [0, Math.PI]) { g.beginPath(); g.arc(970, 660, 250 + p * 200, s - 0.55, s + 0.55); g.stroke(); } }
    if (up > 0.6) { g.beginPath(); g.strokeStyle = '#ff6a5e'; g.lineWidth = 6; for (let x = 1100; x < 1800; x += 8) { const y = 420 + Math.sin(x * 0.05 + t * 12) * 60 * Math.sin((x - 1100) / 700 * Math.PI) * Math.abs(Math.sin(x * 0.013 - t * 5)); x === 1100 ? g.moveTo(x, y) : g.lineTo(x, y); } g.stroke(); }
  },
  desk(t, k) {                                     // a detective's desk: lamp, files, magnifier
    wall('#1b130e', '#2a1d14'); for (let y = 0; y < H; y += 90) line([[0, y], [W, y + 26]], 'rgba(0,0,0,0.25)', 5);
    glow(560, 260, 900, '255,206,130', 0.3);
    for (let i = 0; i < 4; i++) { const p = ease((k - 0.2 - i * 0.45) / 0.8), x = lerp(2300, 640 + i * 230, p), y = 600 + (i % 2) * 90 - i * 20; g.save(); g.translate(x, y); g.rotate((rnd(i + 2) - 0.5) * 0.35);
      rect(-190, -250, 380, 500, '#c9a86a', 10); rect(-170, -225, 340, 450, '#e9e2cd', 4); rect(-140, -190, 130, 160, '#77716a'); disc(-75, -135, 34, '#3c3935'); rect(-120, -100, 90, 60, '#3c3935', 26);
      for (let j = 0; j < 9; j++) rect(j < 4 ? 14 : -140, j < 4 ? -184 + j * 38 : -10 + (j - 4) * 40, j < 4 ? 130 : 270 - rnd(i + j) * 60, 9, '#8b857a', 4); g.restore(); }
    const mx = 960 + Math.sin(t * 0.55) * 520, my = 640 + Math.cos(t * 0.8) * 120; g.strokeStyle = '#20232e'; g.lineWidth = 26; g.beginPath(); g.arc(mx, my, 130, 0, TAU); g.stroke(); disc(mx, my, 118, 'rgba(190,220,255,0.16)'); line([[mx + 96, my + 96], [mx + 260, my + 260]], '#20232e', 46);
    disc(1700, 220, 70, '#e8e2d4'); disc(1700, 220, 52, '#3a2416'); for (let i = 0; i < 3; i++) { const p = (t * 0.3 + i / 3) % 1; glow(1700 + Math.sin(p * 9) * 20, 200 - p * 150, 50 + p * 40, '220,220,220', 0.12 * (1 - p)); }
  },
  wall(t, k) {                                     // detectives in front of an evidence wall
    room('#141722', '#222737', 930, '#10121b');
    rect(240, 90, 1440, 690, '#3a2b20', 8); const pins = [[420, 250], [720, 190], [1010, 330], [1330, 220], [1520, 420], [560, 560], [900, 600], [1260, 570]];
    pins.forEach(([x, y], i) => { const p = ease((k - i * 0.25) / 0.4); if (!p) return; g.save(); g.translate(x, y); g.rotate((rnd(i) - 0.5) * 0.25); g.scale(p, p); rect(-90, -70, 180, 140, '#e6dfca'); rect(-70, -52, 140, 70, i % 3 ? '#7d776d' : '#44506b'); for (let j = 0; j < 2; j++) rect(-70, 30 + j * 18, 120 - j * 30, 8, '#99927f'); disc(0, -66, 10, '#d0171f'); g.restore(); });
    for (let i = 1; i < pins.length; i++) { const p = ease((k - 0.6 - i * 0.3) / 0.6); if (p) line([pins[i - 1], [lerp(pins[i - 1][0], pins[i][0], p), lerp(pins[i - 1][1], pins[i][1], p)]], 'rgba(208,23,31,0.85)', 5); }
    person(330, 1060, 620, 'reach', t, { seed: 1 }); person(1640, 1060, 600, 'stand', t, { dir: -1, seed: 4 });
  },
  store(t, k) {                                    // the arrest in a shop
    room('#232a2e', '#39434a', 900, '#1a1f23');
    for (let c = 0; c < 2; c++) for (let r = 0; r < 4; r++) { const x = c ? 1310 : 90; rect(x, 170 + r * 170, 520, 16, '#11151a'); for (let i = 0; i < 8; i++) rect(x + 16 + i * 62, 170 + r * 170 - 60 - rnd(i + r * 9 + c) * 40, 46, 60 + rnd(i + r * 9 + c) * 40, ['#6b4a3a', '#3f5a6b', '#6b663a', '#54406b'][(i + r + c) % 4], 5); }
    lampCone(960, -20, 940, 520, 0.2, '220,240,255');
    const sway = Math.sin(t * 6) * 14 * clamp(1 - (k - 4) / 3, 0.15, 1);
    person(960 + sway, 960, 560, 'reach', t, {}); person(700 + sway * 0.5, 970, 540, 'reach', t, { seed: 2 }); person(1220 - sway * 0.5, 970, 540, 'reach', t, { dir: -1, seed: 5 });
    rect(860, 985, 130, 26, '#8d93a6', 6); rect(850, 965, 36, 66, '#8d93a6', 6); rect(1050, 940, 74, 90, '#b8462f', 10); rect(1068, 918, 38, 24, '#d9d6cc', 4);
  },
  court(t, k) {                                    // the courtroom
    room('#2a1f17', '#3d2d20', 860, '#1b130e'); for (let x = 120; x < W; x += 300) rect(x, 40, 200, 560, 'rgba(0,0,0,0.18)', 6);
    disc(960, 200, 96, '#b79b52'); disc(960, 200, 74, '#2a1f17'); disc(960, 200, 40, '#b79b52');
    rect(620, 440, 680, 250, '#5a3b28', 10); rect(590, 420, 740, 36, '#74503a', 8); person(960, 560, 330, 'stand', t, {});
    rect(620, 520, 680, 170, '#5a3b28', 6); for (let x = 660; x < 1280; x += 130) rect(x, 545, 90, 120, '#4a3021', 6);
    const hit = (k % 3), a = hit < 0.25 ? 0.5 : -0.7 + clamp((hit - 2.6) / 0.4) * 1.2; g.save(); g.translate(1180, 405); g.rotate(a); line([[0, 0], [110, 0]], '#c9955f', 14); rect(95, -36, 52, 72, '#a9784a', 10); g.restore(); rect(1268, 418, 90, 18, '#2a1c13', 4);
    person(430, 900, 480, 'stand', t, { seed: 3 }); person(1640, 900, 480, 'stand', t, { dir: -1, seed: 6 });
    for (let i = 0; i < 9; i++) { const x = 90 + i * 220; disc(x, 990, 54, '#0b0807'); rect(x - 84, 1036, 168, 90, '#0b0807', 44); }
  },
  cell(t, k) {                                     // the cell door sliding shut
    room('#1b222b', '#2b343f', 900, '#141a21'); for (let y = 80; y < 900; y += 90) for (let x = (y / 90) % 2 ? 0 : -80; x < W; x += 180) { g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 3; g.strokeRect(x, y, 180, 90); }
    rect(1500, 130, 180, 200, '#9fb8d8'); for (let i = 1; i < 4; i++) rect(1500 + i * 45 - 5, 130, 10, 200, '#10141a'); lampCone(1590, 330, 620, 340, 0.16, '190,215,255');
    rect(1060, 700, 640, 60, '#12161c', 8); rect(1080, 760, 30, 140, '#12161c'); rect(1650, 760, 30, 140, '#12161c'); person(1260, 900, 500, 'sit', t, { seed: 2 });
    const shut = ease((k - 0.6) / 1.6), x = lerp(-W, 0, shut); for (let i = 0; i < 17; i++) { rect(x + 60 + i * 120, 0, 30, H, '#0b0d11'); rect(x + 66 + i * 120, 0, 6, H, 'rgba(255,255,255,0.14)'); } rect(x, 180, W, 34, '#0b0d11'); rect(x, 860, W, 34, '#0b0d11');
  },
  arrest(t, k) {                                   // officers at the house, police lights
    night(t, false); house(1350, 830, 1.5, 1, t); rect(-200, 830, W + 400, 300, '#14161f');
    const blue = Math.sin(t * 9) > 0; glow(330, 700, 700, blue ? '60,120,255' : '255,50,50', 0.35);
    g.save(); g.translate(330, 900); poly([[-270, 0], [-240, -90], [-130, -100], [-70, -180], [110, -180], [180, -100], [270, -80], [270, 0]], '#0b0d14'); rect(-40, -210, 45, 30, blue ? '#3f7dff' : '#222a44', 6); rect(10, -210, 45, 30, blue ? '#44222a' : '#ff3a3a', 6);
    poly([[-60, -162], [-112, -104], [20, -104], [20, -162]], '#2b3350'); poly([[40, -162], [40, -104], [150, -104], [104, -162]], '#2b3350'); for (const w of [-165, 170]) { disc(w, 0, 56, '#05060a'); disc(w, 0, 22, '#4a4f60'); } g.restore();
    const p = ease((k - 0.8) / 4), x = lerp(1180, 800, p); person(x - 190, 960, 430, p < 1 ? 'walk' : 'stand', t, { dir: -1, cap: true }); person(x, 960, 420, p < 1 ? 'walk' : 'stand', t, { dir: -1, seed: 2 }); person(x + 190, 960, 430, p < 1 ? 'walk' : 'stand', t, { dir: -1, cap: true, seed: 4 });
  },
  car(t, k) {                                      // collecting DNA from a car door handle
    wall('#232c3a', '#46536a'); rect(-200, 880, W + 400, 300, '#20242c');
    rect(120, 260, 1700, 660, '#1e3050', 60); rect(200, 200, 1300, 330, '#1e3050', 90); rect(280, 250, 520, 250, '#0b1322', 40); rect(860, 250, 560, 250, '#0b1322', 40); line([[830, 250], [830, 920]], '#0d1830', 12);
    glow(520, 330, 420, '190,215,255', 0.16); rect(1010, 640, 240, 74, '#0d1830', 37); rect(1030, 656, 200, 30, '#8d93a6', 15);
    const sw = Math.sin(t * 4) * 70 * clamp((k - 1.2) / 0.4), inK = ease((k - 0.3) / 1); g.save(); g.translate(lerp(900, 0, inK) + sw, lerp(400, 0, inK)); g.shadowColor = 'rgba(200,220,255,0.8)'; g.shadowBlur = 18;
    line([[1132, 672], [1300, 800]], '#e8ecf5', 12); disc(1132, 672, 18, '#ffffff'); rect(1270, 780, 200, 130, '#5d7fb8', 56); for (let i = 0; i < 3; i++) rect(1250 + i * 16, 760 + i * 40, 110, 36, '#6b8fcb', 18); poly([[1420, 800], [1500, 790], [1900, 1180], [1640, 1200]], '#161a26'); g.restore();
  },
  trash(t, k) {                                    // a tissue lifted from a bin at the kerb
    night(t); house(1450, 760, 1.05, 2, t); rect(-200, 760, W + 400, 80, '#262a36'); rect(-200, 840, W + 400, 300, '#14161e'); lampCone(560, 130, 800, 460, 0.3);
    poly([[640, 520], [1090, 520], [1040, 960], [690, 960]], '#2f4a3a'); rect(610, 490, 510, 46, '#3d5f4a', 14); for (let i = 1; i < 5; i++) line([[660 + i * 80, 560], [690 + i * 68, 930]], '#24382c', 10); g.save(); g.translate(1150, 470); g.rotate(0.9); rect(-30, -20, 480, 36, '#3d5f4a', 10); g.restore();
    const up = ease((k - 1) / 2), ty = lerp(500, 300, up) + Math.sin(t * 2) * 6; poly([[800, ty], [860, ty - 40], [930, ty - 10], [950, ty + 60], [890, ty + 90], [820, ty + 60]], '#f4f2ea');
    line([[885, ty - 30], [1060, ty - 210]], '#c7ccd8', 14); line([[915, ty - 20], [1090, ty - 196]], '#c7ccd8', 14); g.save(); g.shadowColor = 'rgba(190,210,255,0.8)'; g.shadowBlur = 18; rect(1040, ty - 300, 170, 140, '#5d7fb8', 60); poly([[1150, ty - 300], [1230, ty - 240], [1700, -100], [1450, -160]], '#161a26'); g.restore();
    person(230, 1010, 560, 'crouch', t, {});
  },
  lab(t, k) {                                      // the DNA laboratory
    room('#0d1b26', '#163043', 760, '#0b141c'); rect(-200, 760, W + 400, 50, '#3b5266');
    rect(1040, 170, 700, 430, '#05090f', 16); rect(1070, 200, 640, 370, '#082033'); for (let i = 0; i < 40; i++) { const h = 40 + Math.abs(Math.sin(i * 1.7 + Math.floor(t * 3 + i) * 0.4)) * 250 * clamp(k / 2 - i / 60); rect(1090 + i * 15.4, 550 - h, 9, h, i % 4 ? '#3fd08c' : '#ffc94d'); } rect(1350, 600, 80, 110, '#05090f'); rect(1240, 700, 300, 26, '#05090f', 8);
    for (let i = 0; i < 6; i++) { const x = 130 + i * 90, fill = clamp((k - i * 0.4) / 1.4); rect(x, 520, 56, 240, 'rgba(200,230,255,0.18)', 28); rect(x + 6, 750 - 190 * fill, 44, 190 * fill, i % 2 ? '#3fa9d0' : '#c0455c', 20); rect(x - 4, 506, 64, 22, '#d9d6cc', 6); }
    const drop = (t * 0.9) % 1; rect(300, 180 , 34, 190, '#d9d6cc', 10); poly([[300, 370], [334, 370], [317, 430]], '#d9d6cc'); disc(317, 430 + drop * 90, 8 * (1 - drop) + 3, '#c0455c');
    person(820, 1050, 620, 'work', t, {});
  },
  computer(t, k) {                                 // uploading the profile, matches appear
    room('#0c1016', '#161d28', 900, '#0a0d12'); glow(960, 460, 900, '90,200,160', 0.16);
    rect(430, 110, 1060, 700, '#c9c2ae', 34); rect(490, 165, 940, 560, '#06140f', 10); rect(850, 810, 220, 90, '#a9a292'); rect(700, 890, 520, 34, '#c9c2ae', 10);
    g.font = '700 34px "Courier New", monospace'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillStyle = '#6dffb0';
    g.fillText('> UPLOADING DNA PROFILE', 540, 230); const p = clamp(k / 3); g.strokeStyle = '#6dffb0'; g.lineWidth = 3; g.strokeRect(540, 270, 840, 40); g.fillRect(546, 276, 828 * p, 28); g.fillText(Math.round(p * 100) + '%', 1290, 342);
    if (p >= 1) { g.fillText('> SEARCHING FOR RELATIVES', 540, 380); const n = Math.floor((k - 3) * 2.5); for (let i = 0; i < Math.min(7, n); i++) { g.fillText(`> MATCH ${i + 1}`, 540, 436 + i * 40); g.fillStyle = 'rgba(109,255,176,0.35)'; g.fillRect(780, 424 + i * 40, 120 + rnd(i) * 420, 20); g.fillStyle = '#6dffb0'; } }
    for (let y = 170; y < 720; y += 7) rect(490, y, 940, 2, 'rgba(0,0,0,0.28)'); rect(490, 165 + (t * 170) % 540, 940, 26, 'rgba(120,255,190,0.07)');
    person(200, 1080, 640, 'sit', t, {});
  },
  garage(t, k) {                                   // an ordinary working life: the truck mechanic
    room('#242a31', '#39424c', 880, '#1a1e23'); for (let y = 90; y < 460; y += 46) rect(-100, y, W + 200, 4, '#1c2127');
    lampCone(1000, 0, 900, 620, 0.2); g.save(); g.translate(1180, 760); rect(-420, -420, 520, 420, '#7a3a30', 18); rect(100, -330, 300, 330, '#8a453a', 40); rect(180, -290, 170, 130, '#0f1622', 18); for (const w of [-280, -80, 270]) { disc(w, 40, 92, '#07080b'); disc(w, 40, 38, '#6a7080'); } g.restore();
    person(520, 960, 560, 'work', t, {}); rect(120, 730, 250, 160, '#30566b', 10); for (let i = 0; i < 4; i++) rect(150 + i * 52, 690, 22, 60, '#8d93a6', 6);
    const s = (t * 3) % 1; for (let i = 0; i < 9; i++) if (s < 0.5) disc(760 + Math.cos(i) * s * 180, 690 + Math.sin(i * 2) * s * 160 + s * s * 200, 4, '#ffd27a');
  },
  suburb(t, k) {                                   // a quiet street; someone walks by
    night(t); for (let i = 0; i < 5; i++) house(((i * 520 - t * 16) % 2600 + 2600) % 2600 - 300, 800, 0.72, i % 3 === 0 ? 1 : -1, t);
    rect(-200, 800, W + 400, 90, '#242837'); rect(-200, 890, W + 400, 300, '#12141c'); for (let x = -((t * 60) % 240); x < W; x += 240) rect(x, 980, 120, 12, '#8a8468');
    rect(1500, 470, 14, 340, '#05060b'); lampCone(1507, 470, 420, 260, 0.34);
  },
  disk(t, k) {                                     // the purple floppy disk going into a drive
    room('#140f1f', '#241b33', 860, '#100c18'); glow(1100, 500, 800, '150,110,255', 0.2);
    rect(620, 640, 960, 260, '#b9b3a2', 24); rect(680, 700, 560, 34, '#1b1a22', 10); disc(1430, 760, 14, k > 3 ? '#6dffb0' : '#54514a'); rect(1300, 800, 200, 40, '#8f897a', 8);
    const p = ease((k - 0.8) / 2.2), y = lerp(170, 560, p); g.save(); g.beginPath(); g.rect(0, 0, W, 718); g.clip(); g.translate(960, y + Math.sin(t * 2) * 6 * (1 - p)); g.rotate((1 - p) * -0.12);
    rect(-190, -190, 380, 400, '#6b3fb0', 18); rect(-120, -190, 240, 130, '#c9ccd6', 6); rect(20, -172, 56, 96, '#3a2a5e', 4); rect(-150, 0, 300, 180, '#efeae0', 8);
    for (let i = 0; i < 4; i++) rect(-124, 34 + i * 36, 248 - rnd(i) * 70, 8, '#9a9488', 4); g.restore();
  },
  news(t, k) {                                     // the classified advertisement in the newspaper
    room('#1d150f', '#2c2117', 880, '#150f0a'); glow(1050, 420, 850, '255,214,150', 0.25);
    g.save(); g.translate(1120, 610); g.rotate(-0.04); const z = 1 + 0.18 * ease((k - 1) / 2.5); g.scale(z, z); rect(-460, -340, 920, 680, '#e6e0cf', 6);
    g.fillStyle = '#26221c'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '700 54px "Times New Roman", serif'; g.fillText('CLASSIFIEDS', 0, -280); rect(-420, -245, 840, 6, '#26221c');
    for (let c = 0; c < 3; c++) for (let i = 0; i < 17; i++) { const x = -420 + c * 290, y = -215 + i * 31; if (c === 1 && i > 5 && i < 11) continue; rect(x, y, 260 - rnd(c * 20 + i) * 90, 9, '#a59f90', 3); }
    g.strokeStyle = '#26221c'; g.lineWidth = 3; g.strokeRect(-140, -32, 280, 140); g.fillStyle = '#14110d'; g.font = '700 33px "Times New Roman", serif'; g.fillText('Rex, it will', 0, 16); g.fillText('be ok.', 0, 60);
    const m = ease((k - 2.4) / 0.8); if (m) { g.strokeStyle = '#d0171f'; g.lineWidth = 9; g.beginPath(); g.ellipse(0, 38, 175, 98, -0.06, -0.4, -0.4 + TAU * m); g.stroke(); } g.restore();
  },
  diskinfo(t, k) {                                 // the hidden properties of the deleted file (illustrated)
    room('#0b1018', '#141d2b', 900, '#090c12'); rect(560, 190, 1160, 660, '#d5d9e2', 14); rect(560, 190, 1160, 70, '#2c3e66', 14);
    g.textAlign = 'left'; g.textBaseline = 'middle'; g.font = '700 32px "Helvetica Neue", Arial'; g.fillStyle = '#fff'; g.fillText('Deleted document: recovered properties', 590, 227);
    [['Type', 'Church meeting agenda'], ['Status', 'Deleted, then recovered'], ['Organization', 'Christ Lutheran Church'], ['Last modified by', 'Dennis']].forEach(([a, b], i) => {
      const t0 = 0.6 + i * 1.1, p = ease((k - t0) / 0.5); if (!p) return; const y = 350 + i * 120; g.globalAlpha = p;
      if (i > 1) rect(590, y - 46, 1100 * ease((k - t0 - 0.4) / 0.6), 92, 'rgba(255,205,60,0.55)', 6);
      g.fillStyle = '#4a5266'; g.font = '400 36px "Helvetica Neue", Arial'; g.fillText(a, 620, y); g.fillStyle = '#10141c'; g.font = '700 46px "Courier New", monospace'; g.fillText(b, 1010, y); g.globalAlpha = 1; });
  },
  web(t, k) {                                      // the search that named him (illustrated)
    room('#0c1016', '#161d28', 900, '#0a0d12'); glow(1100, 480, 800, '120,170,255', 0.18); rect(560, 180, 1180, 700, '#eef0f4', 18);
    rect(640, 250, 1020, 80, '#fff', 40); g.strokeStyle = '#aab0bd'; g.lineWidth = 3; g.beginPath(); g.roundRect(640, 250, 1020, 80, 40); g.stroke();
    const q = 'Christ Lutheran Church Wichita', n = Math.floor(clamp((k - 0.3) / 1.6) * q.length); g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillStyle = '#1c222e'; g.font = '400 40px "Helvetica Neue", Arial'; g.fillText(q.slice(0, n) + (k % 0.8 < 0.4 ? '|' : ''), 690, 292);
    if (k > 2.3) { g.fillStyle = '#1a47b8'; g.font = '700 42px "Helvetica Neue", Arial'; g.fillText('Christ Lutheran Church: our congregation', 660, 420); for (let i = 0; i < 2; i++) rect(660, 468 + i * 34, 900 - i * 200, 12, '#c3c8d2', 6); }
    if (k > 3.2) { rect(660, 560, 960 * ease((k - 3.4) / 0.7), 90, 'rgba(255,205,60,0.6)', 6); g.fillStyle = '#10141c'; g.font = '700 46px "Helvetica Neue", Arial'; g.fillText('Council president: Dennis Rader', 680, 606); for (let i = 0; i < 3; i++) rect(660, 700 + i * 34, 940 - i * 170, 12, '#c3c8d2', 6); }
  },
  package(t, k) {                                  // an envelope taped to a stop sign
    night(t); house(1650, 860, 0.8, 1, t); rect(-200, 860, W + 400, 300, '#171a24'); lampCone(1000, -60, 960, 520, 0.22);
    rect(1085, 420, 34, 640, '#70778a'); const oct = []; for (let i = 0; i < 8; i++) { const a = Math.PI / 8 + i * Math.PI / 4; oct.push([1100 + Math.cos(a) * 230, 330 + Math.sin(a) * 230]); } poly(oct, '#a5161d');
    g.strokeStyle = '#f2ede2'; g.lineWidth = 9; g.beginPath(); oct.forEach(([x, y], i) => { const X = 1100 + (x - 1100) * 0.9, Y = 330 + (y - 330) * 0.9; i ? g.lineTo(X, Y) : g.moveTo(X, Y); }); g.closePath(); g.stroke();
    g.fillStyle = '#f2ede2'; g.font = '800 120px "Helvetica Neue", Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('STOP', 1100, 335);
    const p = ease((k - 0.8) / 1); g.save(); g.translate(lerp(600, 1102, p), lerp(900, 690, p)); g.rotate(-0.1); rect(-140, -90, 280, 180, '#c9a86a', 8); line([[-140, -90], [0, 10], [140, -90]], '#9c814c', 6); rect(-160, -104, 90, 34, 'rgba(230,230,210,0.8)'); rect(70, -104, 90, 34, 'rgba(230,230,210,0.8)'); g.restore();
    person(420, 1010, 580, k < 2.4 ? 'walk' : 'stand', t, { hood: true });
  },
  cereal(t, k) {                                   // a cereal box dropped into a pickup bed, seen by a store camera
    night(t, false); rect(-200, 700, W + 400, 400, '#1b1e28'); for (let x = 300; x < W; x += 320) line([[x, 720], [x - 120, H]], '#565b6b', 8); lampCone(1100, 40, 860, 640, 0.26, '220,240,255');
    g.save(); g.translate(1150, 720); rect(-480, -110, 960, 220, '#243554', 26); rect(120, -330, 330, 230, '#243554', 50); rect(190, -300, 180, 130, '#0d1526', 20); rect(-460, -130, 540, 40, '#31476e', 8); for (const w of [-300, 290]) { disc(w, 120, 100, '#05060a'); disc(w, 120, 42, '#6a7080'); } g.restore();
    const p = ease((k - 1) / 1.1), x = lerp(520, 930, p), y = 430 - Math.sin(p * Math.PI) * 190 + (p === 1 ? 110 : p * 110); g.save(); g.translate(x, y); g.rotate(-0.25 + p * 0.4); rect(-62, -90, 124, 180, '#d9a53a', 8); rect(-46, -62, 92, 40, '#b8462f', 6); disc(0, 30, 36, '#efe4c4'); g.restore();
    person(430 - ease((k - 3) / 4) * 280, 960, 520, k > 3 ? 'walk' : 'reach', t, { dir: k > 3 ? -1 : 1, hood: true });
    g.strokeStyle = 'rgba(255,255,255,0.75)'; g.lineWidth = 6; for (const [a, b, c, d] of [[70, 150, 1, 1], [1850, 150, -1, 1], [70, 930, 1, -1], [1850, 930, -1, -1]]) line([[a + c * 90, b], [a, b], [a, b + d * 90]], 'rgba(255,255,255,0.75)', 6);
    if (t % 1 < 0.6) disc(1610, 180, 16, '#ff3a3a'); g.fillStyle = '#fff'; g.font = '700 34px "Courier New", monospace'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText('CAMERA', 1640, 182);
  },
  church(t, k) {                                   // a church at night
    night(t); rect(-200, 880, W + 400, 300, '#14161f'); g.save(); g.translate(1100, 880);
    rect(-420, -330, 700, 330, '#1d2134'); poly([[-460, -320], [-70, -560], [320, -320]], '#151827'); rect(250, -560, 190, 560, '#1d2134'); poly([[230, -550], [345, -760], [460, -550]], '#151827'); rect(338, -860, 14, 110, '#8b93ad'); rect(308, -830, 74, 14, '#8b93ad');
    const lit = `rgba(255,205,120,${0.75 * ease((k - 1.5) / 1.5)})`; for (let i = 0; i < 4; i++) { const x = -370 + i * 150; rect(x, -240, 66, 150, '#0a0c16', 30); rect(x, -240, 66, 150, lit, 30); } rect(300, -170, 90, 170, '#0a0c16', 40); disc(345, -420, 46, '#0a0c16'); g.restore();
    for (let i = 0; i < 3; i++) glow(400 + i * 700 + Math.sin(t * 0.3 + i) * 120, 930, 420, '150,165,200', 0.12);
  },
  letter(t, k) {                                   // a letter being written and sealed
    wall('#1b130e', '#2a1d14'); for (let y = 0; y < H; y += 90) line([[0, y], [W, y + 26]], 'rgba(0,0,0,0.25)', 5); glow(1200, 280, 900, '255,206,130', 0.28);
    g.save(); g.translate(1160, 560); g.rotate(0.05); rect(-330, -380, 660, 760, '#e9e4d3', 6); for (let i = 0; i < 15; i++) rect(-270, -310 + i * 44, (540 - rnd(i) * 160) * clamp(k * 2 - i * 0.6), 11, '#4b463d', 5); g.restore();
    const row = clamp(k * 2 / 0.6 / 15), px = 900 + (t * 420) % 520, py = 260 + Math.min(14, Math.floor(k / 0.3)) * 44; if (row < 1) { line([[px, py], [px + 130, py - 170]], '#20232e', 22); disc(px + 40, py - 30, 52, '#2b2a33'); line([[px + 60, py - 30], [px + 420, py + 160]], '#14151d', 90); }
  },
  lake(t, k) {                                     // a crowded lakeside on a summer day
    const sky = g.createLinearGradient(0, 0, 0, 560); sky.addColorStop(0, '#3a6ea8'); sky.addColorStop(1, '#e6b98a'); g.fillStyle = sky; g.fillRect(-200, -200, W + 400, 800);
    disc(1560, 190, 70, '#fff0c4'); glow(1560, 190, 320, '255,230,170', 0.6); poly([[-200, 520], [300, 410], [800, 500], [1300, 390], [2120, 510], [2120, 600], [-200, 600]], '#2c4a4a');
    rect(-200, 560, W + 400, 220, '#2f5f7c'); for (let i = 0; i < 80; i++) rect(((rnd(i) * 2200 + t * 20) % 2200) - 140, 575 + rnd(i + 3) * 190, 40 + rnd(i + 9) * 60, 4, 'rgba(255,230,180,0.45)', 2);
    const bx = 1380 + Math.sin(t * 0.4) * 30; poly([[bx, 640], [bx, 480], [bx + 90, 630]], '#f2ede2'); rect(bx - 60, 640, 190, 24, '#5a3a2a', 10);
    rect(-200, 780, W + 400, 400, '#c9a06a'); for (let i = 0; i < 6; i++) { const x = 180 + i * 330; rect(x - 70, 930 - (i % 2) * 60, 150, 30, ['#a8433a', '#3a6b8c', '#d9b23a'][i % 3], 8); }
    for (let i = 0; i < 9; i++) { const sp = (i % 3) - 1, x = ((i * 250 + t * sp * 22 + 2200) % 2200) - 120; person(x, 850 + (i % 4) * 55, 190 + (i % 4) * 30, sp ? 'walk' : 'stand', t, { seed: i, dir: sp || 1, col: '#1a1418' }); }
  },
  beetle(t, k) {                                   // a small rounded car on a night road
    night(t); for (let i = 0; i < 12; i++) poly([[((i * 210 - t * 90) % 2500 + 2500) % 2500 - 200, 760], [((i * 210 - t * 90) % 2500 + 2500) % 2500 - 130, 520 - rnd(i) * 140], [((i * 210 - t * 90) % 2500 + 2500) % 2500 - 60, 760]], '#0d1424');
    rect(-200, 760, W + 400, 400, '#181b24'); for (let x = -((t * 420) % 300); x < W; x += 300) rect(x, 940, 160, 14, '#8a8468');
    g.save(); g.translate(1050 + Math.sin(t * 0.8) * 20, 800 + Math.sin(t * 11) * 2); g.fillStyle = '#a8895c'; g.beginPath(); g.ellipse(-20, -150, 230, 165, 0, Math.PI, TAU); g.fill(); rect(-370, -165, 740, 150, '#a8895c', 70); g.beginPath(); g.ellipse(-260, -100, 130, 90, 0, Math.PI, TAU); g.fill(); g.beginPath(); g.ellipse(250, -110, 130, 100, 0, Math.PI, TAU); g.fill();
    g.fillStyle = '#10182a'; g.beginPath(); g.ellipse(-20, -165, 185, 118, 0, Math.PI, TAU); g.fill(); rect(-30, -285, 16, 125, '#a8895c'); rect(130, -96, 40, 10, '#4a3b26', 4);
    for (const w of [-240, 240]) { disc(w, -10, 80, '#05060a'); disc(w, -10, 36, '#9aa0ae'); for (let i = 0; i < 4; i++) { const a = t * 12 + i * Math.PI / 2; line([[w, -10], [w + Math.cos(a) * 34, -10 + Math.sin(a) * 34]], '#5a6070', 6); } }
    disc(-375, -90, 24, '#fff2c0'); disc(372, -100, 14, '#ff4a3a'); g.restore();
    g.save(); g.globalCompositeOperation = 'lighter'; const l = g.createLinearGradient(675, 0, 0, 0); l.addColorStop(0, 'rgba(255,240,190,0.4)'); l.addColorStop(1, 'rgba(255,240,190,0)'); poly([[680, 690], [-100, 560], [-100, 900], [680, 730]], l); g.restore();
  },
  sling(t, k) {                                    // a man with his arm in a sling asks for help
    wall('#6d8db0', '#d9b48c'); rect(-200, 820, W + 400, 400, '#8a6f52'); glow(1500, 200, 500, '255,230,170', 0.5);
    const p = ease((k - 0.4) / 2.6), x = lerp(520, 760, p), col = '#171218';
    person(x, 940, 560, p < 1 ? 'walk' : 'stand', t, { col }); poly([[x - 30, 555], [x + 66, 640], [x + 30, 670]], '#f4f2ea'); line([[x - 26, 520], [x + 44, 640]], '#f4f2ea', 9);
    person(lerp(1560, 1360, p), 940, 520, p < 1 ? 'walk' : 'stand', t, { col: '#2b2230', dir: -1, seed: 3 });
    if (k > 3) { const a = ease((k - 3) / 0.4); g.save(); g.translate(960, 300); g.scale(a, a); rect(-250, -80, 500, 140, '#f4f2ea', 30); poly([[-120, 50], [-170, 130], [-50, 55]], '#f4f2ea'); g.fillStyle = '#17131a'; g.font = '700 46px "Helvetica Neue", Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('Could you help me?', 0, -8); g.restore(); }
  },
  badge(t, k) {                                    // a false police officer shows a badge
    room('#181c2b', '#252b40', 900, '#141722'); for (let i = 0; i < 6; i++) { rect(120 + i * 300, 260, 230, 420, '#0d1020'); rect(140 + i * 300, 290, 190, 120, 'rgba(255,205,130,0.14)'); }
    person(640, 960, 640, 'reach', t, {}); person(1420, 960, 580, 'stand', t, { dir: -1, seed: 4 });
    const a = back01((k - 0.8) / 0.6); g.save(); g.translate(980, 520); g.scale(a, a); g.shadowColor = 'rgba(255,215,90,0.8)'; g.shadowBlur = 26; poly([[0, -130], [115, -85], [95, 60], [0, 140], [-95, 60], [-115, -85]], '#d9ab3c'); g.shadowBlur = 0; disc(0, -5, 52, '#8a6a1f'); const st = []; for (let i = 0; i < 10; i++) { const r = i % 2 ? 18 : 44, q = -Math.PI / 2 + i * Math.PI / 5; st.push([Math.cos(q) * r, -5 + Math.sin(q) * r]); } poly(st, '#f2d27a'); g.restore();
    if (k > 2) { g.fillStyle = '#ff5a52'; g.font = '800 190px "Helvetica Neue", Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('?', 1210, 400 + Math.sin(t * 3) * 8); }
  },
  jump(t, k) {                                     // out of a courthouse window
    const sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, '#4a78b0'); sky.addColorStop(1, '#b8d0e8'); g.fillStyle = sky; g.fillRect(-200, -200, W + 400, H + 400);
    poly([[-200, 700], [350, 250], [760, 620], [1150, 200], [1700, 640], [2120, 360], [2120, 900], [-200, 900]], '#4d627a'); rect(-200, 880, W + 400, 300, '#5b6b45');
    rect(330, 130, 620, 750, '#8a4a38'); for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) rect(390 + c * 180, 190 + r * 220, 120, 150, '#1b2233', 60); rect(750, 410, 140, 160, '#0b0f1a', 60); poly([[890, 420], [970, 390], [970, 560], [890, 565]], '#c9b7a0');
    const p = clamp((k - 1.6) / 0.8), x = lerp(820, 1220, p), y = lerp(560, 890, p * p); if (k < 1.6) person(820, 570, 190, 'crouch', t, { col: '#10121a' }); else if (p < 1) { g.save(); g.translate(x, y - 130); g.rotate(p * 0.5); person(0, 130, 320, 'reach', t, { col: '#10121a' }); g.restore(); } else person(1220 + ease((k - 2.9) / 2.5) * 650, 900, 320, k < 2.9 ? 'crouch' : 'walk', t, { col: '#10121a' });
    g.strokeStyle = '#fff'; g.lineWidth = 5; g.setLineDash([18, 14]); line([[1420, 480], [1420, 880]], '#fff', 5); g.setLineDash([]); g.fillStyle = '#fff'; g.font = '800 58px "Helvetica Neue", Arial'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText('about 25 ft', 1450, 680);
  },
  ceiling(t, k) {                                  // cutting through a jail ceiling
    room('#1b222b', '#2b343f', 930, '#141a21'); rect(-200, -200, W + 400, 450, '#11151c'); rect(-200, 250, W + 400, 22, '#566070');
    for (let y = 320; y < 900; y += 90) for (let x = (y / 90) % 2 ? 0 : -80; x < W; x += 180) { g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 3; g.strokeRect(x, y, 180, 90); }
    rect(870, 150, 240, 122, '#05070b'); glow(990, 250, 260, '255,220,150', 0.35 * clamp(k / 1.5)); g.save(); g.translate(1140, 268); g.rotate(ease((k - 0.6) / 1) * 1.1); rect(0, 0, 200, 20, '#566070'); g.restore();
    rect(620, 820, 620, 60, '#12161c', 8); rect(690, 770, 420, 70, '#3b4658', 34); for (let i = 0; i < 4; i++) rect(1020 - i * 6, 760 - i * 24, 130, 22, ['#7a3a30', '#3a5a7a', '#6b663a', '#54406b'][i], 4);
    const p = ease((k - 1.4) / 2.6); g.save(); g.beginPath(); g.rect(0, 272, W, H); if (p > 0.55) g.rect(870, 150, 240, 130); g.clip(); person(990, lerp(880, 420, p), 430, 'reach', t, { col: '#07080d' }); g.restore();
  },
  lineup(t, k) {                                   // a police lineup, one is picked out
    room('#d8d4c8', '#b8b3a4', 900, '#4a463d'); for (let i = 0; i < 12; i++) { const y = 260 + i * 56; rect(180, y, 1560, 4, '#6e695c'); g.fillStyle = '#4b473d'; g.font = '600 26px Arial'; g.textAlign = 'right'; g.textBaseline = 'middle'; g.fillText(String(78 - i * 3), 165, y); }
    for (let i = 0; i < 5; i++) { const x = 420 + i * 270; person(x, 920, 560 - (i % 3) * 24, 'stand', t, { col: '#15161c', seed: i * 2 }); rect(x - 34, 940, 68, 60, '#17181d', 6); g.fillStyle = '#fff'; g.font = '800 40px Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(i + 1), x, 972); }
    const m = ease((k - 2.6) / 0.8); if (m) { g.strokeStyle = '#d0171f'; g.lineWidth = 12; g.beginPath(); g.ellipse(960, 640, 120, 320, 0, -1.6, -1.6 + TAU * m); g.stroke(); }
  },
  tv(t, k) {                                       // the trial on a television set
    room('#1a1420', '#2a2032', 860, '#141018'); glow(960, 460, 900, '150,180,255', 0.2); rect(380, 130, 1160, 720, '#5a4030', 40); rect(430, 180, 900, 620, '#0b1018', 60); for (const y of [300, 420]) disc(1435, y, 40, '#c9b48a');
    g.save(); g.beginPath(); g.roundRect(430, 180, 900, 620, 60); g.clip(); rect(430, 180, 900, 620, '#3d3428'); disc(880, 320, 70, '#b79b52'); rect(660, 500, 440, 130, '#5a3b28', 8); person(880, 520, 260, 'stand', t, { col: '#0d0e14' }); person(560, 790, 360, 'reach', t, { col: '#0d0e14', seed: 2 }); person(1210, 790, 330, 'stand', t, { col: '#0d0e14', dir: -1 });
    for (let y = 180; y < 800; y += 6) rect(430, y, 900, 2, 'rgba(0,0,0,0.25)'); rect(430, 180 + (t * 140) % 620, 900, 34, 'rgba(255,255,255,0.07)'); rect(470, 720, 210, 52, '#c4161c', 6); g.fillStyle = '#fff'; g.font = '800 32px Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('LIVE TRIAL', 575, 747); g.restore();
    line([[760, 130], [620, 20]], '#777', 6); line([[1160, 130], [1300, 20]], '#777', 6);
  },
  forest(t, k) {                                   // wooded mountain slopes, searchers with torches
    night(t); poly([[-200, 700], [420, 330], [900, 640], [1420, 300], [2120, 660], [2120, 900], [-200, 900]], '#101a2c');
    for (let row = 0; row < 3; row++) for (let i = 0; i < 26; i++) { const x = i * 86 - 120 + rnd(i + row * 31) * 60, y = 760 + row * 110, h = 150 + rnd(i * 3 + row) * 150 + row * 30; poly([[x - 55, y], [x, y - h], [x + 55, y]], ['#0c1420', '#090f19', '#060a12'][row]); }
    rect(-200, 960, W + 400, 300, '#05080e'); for (let i = 0; i < 3; i++) { const x = ((t * (34 + i * 9) + i * 700) % 2300) - 180; person(x, 1000, 260, 'walk', t, { seed: i * 3, col: '#03050a' }); g.save(); g.globalCompositeOperation = 'lighter'; const l = g.createLinearGradient(x, 0, x + 360, 0); l.addColorStop(0, 'rgba(255,240,190,0.4)'); l.addColorStop(1, 'rgba(255,240,190,0)'); poly([[x + 50, 880], [x + 420, 800], [x + 420, 1010]], l); g.restore(); }
    for (let i = 0; i < 3; i++) glow(400 + i * 700 + Math.sin(t * 0.3 + i) * 130, 820, 480, '150,165,200', 0.13);
  },
  prison(t, k) {                                   // a prison at dawn, a crowd across the road
    const sky = g.createLinearGradient(0, 0, 0, 760); sky.addColorStop(0, '#141b38'); sky.addColorStop(1, lerpc(clamp(k / 6))); g.fillStyle = sky; g.fillRect(-200, -200, W + 400, H + 400);
    rect(360, 480, 1200, 280, '#0d0f18'); for (const x of [330, 660, 1180, 1510]) { rect(x, 330, 90, 430, '#0a0c14'); rect(x - 20, 300, 130, 60, '#0a0c14'); rect(x + 18, 316, 54, 26, '#ffd98a'); } for (let i = 0; i < 24; i++) rect(400 + i * 48, 560, 18, 40, i % 5 ? '#05060a' : '#ffd98a');
    for (let x = -100; x < W + 100; x += 46) line([[x, 760], [x, 670]], '#20242f', 5); line([[-100, 690], [W + 100, 690]], '#20242f', 4); rect(-200, 760, W + 400, 500, '#0c0e15');
  },
  database(t, k) {                                 // records compared until names match (illustrated)
    room('#0c1016', '#161d28', 900, '#0a0d12'); glow(960, 460, 900, '90,200,160', 0.15); rect(420, 150, 1280, 720, '#c9c2ae', 30); rect(470, 200, 1180, 620, '#06140f', 8);
    g.font = '700 30px "Courier New", monospace'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.fillStyle = '#6dffb0'; g.fillText('> COMPARING RECORDS ACROSS LISTS', 510, 260);
    for (let c = 0; c < 4; c++) { const x = 510 + c * 280; g.fillText('LIST ' + (c + 1), x, 330); for (let i = 0; i < 11; i++) { const y = 380 + i * 36, hit = i === 5 && k > 1 + c * 0.6; rect(x, y - 9, 130 + rnd(c * 17 + i + Math.floor(t * 3 + i) * (k < 1 + c * 0.6 ? 1 : 0)) * 100, 18, hit ? '#ffd24d' : 'rgba(109,255,176,0.32)', 3); } }
    if (k > 3.4) line([[510, 560], [1560, 560]], 'rgba(255,210,77,0.9)', 6); for (let y = 205; y < 815; y += 7) rect(470, y, 1180, 2, 'rgba(0,0,0,0.28)');
  },
  highway(t, k) {                                  // a strip of motels and neon at night
    night(t, false); rect(-200, 700, W + 400, 450, '#15161f'); for (let x = -((t * 260) % 300); x < W; x += 300) rect(x, 900, 160, 14, '#8a8468');
    const signs = [['MOTEL', '#ff5a8a'], ['DINER', '#4ad8ff'], ['LOUNGE', '#ffc94d'], ['VACANCY', '#7dff9a']];
    for (let i = 0; i < 6; i++) { const x = ((i * 430 - t * 40) % 2580 + 2580) % 2580 - 300, [s, c] = signs[i % 4]; rect(x, 540, 300, 170, '#1d2030'); for (let j = 0; j < 3; j++) rect(x + 30 + j * 92, 590, 56, 60, j === i % 3 ? '#ffd98a' : '#0b0d17');
      rect(x + 140, 330, 14, 220, '#0a0b12'); g.save(); const on = Math.sin(t * 3 + i * 2) > -0.85; g.shadowColor = c; g.shadowBlur = on ? 38 : 0; rect(x + 40, 260, 220, 90, '#10111c', 14); g.fillStyle = on ? c : '#3a3d4c'; g.font = '800 46px "Helvetica Neue", Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, x + 150, 307); g.restore(); rect(x + 40, 820, 220, 8, c + '55'); }
    person(420, 860, 300, 'stand', t, { seed: 2 }); const cx = ((t * 190) % 2600) - 300; g.save(); g.translate(cx, 960); rect(-220, -110, 440, 90, '#2a3148', 40); rect(-110, -180, 230, 90, '#2a3148', 40); disc(-130, -20, 44, '#05060a'); disc(140, -20, 44, '#05060a'); disc(225, -70, 14, '#fff2c0'); glow(330, -70, 190, '255,240,190', 0.35); g.restore();
  },
  river(t, k) {                                    // a quiet river between wooded banks
    const sky = g.createLinearGradient(0, 0, 0, 500); sky.addColorStop(0, '#1d2b45'); sky.addColorStop(1, '#7b8ba0'); g.fillStyle = sky; g.fillRect(-200, -200, W + 400, 760);
    for (let row = 0; row < 2; row++) for (let i = 0; i < 30; i++) { const x = i * 74 - 140 + rnd(i + row * 7) * 40, y = 470 + row * 70, h = 110 + rnd(i * 5 + row) * 120; poly([[x - 45, y], [x, y - h], [x + 45, y]], ['#14252b', '#0d1a1f'][row]); }
    const w = g.createLinearGradient(0, 530, 0, H); w.addColorStop(0, '#4a6474'); w.addColorStop(1, '#0d1a26'); g.fillStyle = w; g.fillRect(-200, 530, W + 400, 700);
    for (let i = 0; i < 130; i++) { const y = 545 + rnd(i) * 500, x = ((rnd(i + 5) * 2300 + t * (20 + (y - 500) * 0.12)) % 2300) - 190; rect(x, y + Math.sin(t * 2 + i) * 3, 30 + rnd(i + 9) * 90, 3 + (y - 545) / 180, 'rgba(190,215,235,0.28)', 2); }
    const bx = 500 + k * 45; poly([[bx - 190, 760], [bx + 190, 760], [bx + 130, 815], [bx - 130, 815]], '#1a1512'); person(bx - 20, 770, 210, 'sit', t, { col: '#0a0b10' }); line([[bx + 20, 660], [bx + 150 + Math.sin(t * 2) * 50, 830]], '#2a2320', 10);
    for (let i = 0; i < 40; i++) line([[i * 52 - 60, 1090], [i * 52 - 50 + Math.sin(t + i) * 14, 970 - rnd(i) * 70]], '#060d10', 9);
    for (let i = 0; i < 3; i++) glow(300 + i * 750 + Math.sin(t * 0.25 + i) * 150, 560, 460, '190,205,220', 0.14);
  },
  pickup(t, k) {                                   // an old pickup truck idling at the roadside
    night(t); rect(-200, 790, W + 400, 350, '#171a24'); lampCone(560, 60, 800, 430, 0.26);
    g.save(); g.translate(1120, 850 + Math.sin(t * 13) * 1.6); rect(-470, -200, 560, 150, '#4a2f2a', 16); rect(60, -350, 330, 300, '#4a2f2a', 42); rect(110, -320, 190, 130, '#0c1322', 18); rect(360, -190, 150, 140, '#4a2f2a', 24); rect(-460, -215, 530, 24, '#5d3d36', 8);
    for (const w of [-310, 330]) { disc(w, -20, 100, '#05060a'); disc(w, -20, 42, '#6a7080'); } disc(495, -130, 24, '#fff2c0'); disc(-460, -130, 14, '#ff4a3a'); g.restore();
    g.save(); g.globalCompositeOperation = 'lighter'; const l = g.createLinearGradient(1610, 0, 2000, 0); l.addColorStop(0, 'rgba(255,240,190,0.45)'); l.addColorStop(1, 'rgba(255,240,190,0)'); poly([[1620, 700], [2100, 610], [2100, 900], [1620, 745]], l); g.restore();
    for (let i = 0; i < 3; i++) { const p = (t * 0.5 + i / 3) % 1; glow(620 - p * 170, 820 - p * 90, 50 + p * 70, '200,200,210', 0.16 * (1 - p)); }
  },
  polygraph(t, k) {                                // a lie detector drawing its lines
    room('#1c1a16', '#2c2922', 900, '#14120f'); rect(430, 160, 1290, 720, '#4a463c', 28); rect(480, 210, 1190, 560, '#f1ead6', 8);
    g.strokeStyle = 'rgba(160,140,100,0.35)'; g.lineWidth = 1.5; for (let x = 480 - ((t * 60) % 40); x < 1670; x += 40) { if (x > 480) line([[x, 210], [x, 770]], 'rgba(160,140,100,0.35)', 1.5); }
    [['BREATHING', 330, 40, 1.3], ['HEART RATE', 490, 62, 3.1], ['SKIN', 650, 30, 0.8]].forEach(([n, y, a, f], i) => { g.fillStyle = '#4a463c'; g.font = '700 28px "Courier New", monospace'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText(n, 500, y - 62);
      g.strokeStyle = ['#1f4f8a', '#a8231f', '#2c6b3a'][i]; g.lineWidth = 4; g.beginPath(); const end = 500 + 1140 * clamp(k / 4); for (let x = 500; x < end; x += 5) { const q = x * 0.05 * f + i, v = Math.sin(q) * a * 0.55 + (i === 1 ? Math.pow(Math.max(0, Math.sin(q * 0.9)), 14) * -a : Math.sin(q * 2.7) * a * 0.18); x === 500 ? g.moveTo(x, y + v) : g.lineTo(x, y + v); } g.stroke(); });
    const s = back01((k - 3.6) / 0.6); if (s > 0) { g.save(); g.translate(1360, 600); g.rotate(-0.14); g.scale(s, s); g.strokeStyle = '#1d7a3a'; g.lineWidth = 12; g.strokeRect(-190, -75, 380, 150); g.fillStyle = '#1d7a3a'; g.font = '800 96px "Helvetica Neue", Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('PASSED', 0, 4); g.restore(); }
    for (let i = 0; i < 8; i++) disc(540 + i * 74, 830, 20, i % 3 ? '#1d1b17' : '#8a2a24');
  },
  freezer(t, k) {                                  // evidence kept in cold storage
    room('#0d1720', '#17303f', 900, '#0a1118'); rect(580, 140, 900, 760, '#c4d0d8', 20); rect(620, 180, 820, 680, '#0f2634', 8); glow(1030, 480, 620, '130,210,255', 0.3);
    for (let i = 0; i < 3; i++) { const y = 360 + i * 210; rect(620, y, 820, 14, '#7f929f'); for (let j = 0; j < 5; j++) { const x = 660 + j * 155, hit = i === 1 && j === 2; rect(x, y - 120, 110, 118, hit ? '#f2e2b0' : '#8fa6b3', 8); rect(x + 16, y - 92, 78, 34, '#eef2f4', 4); for (let q = 0; q < 2; q++) rect(x + 26, y - 82 + q * 12, 58, 4, '#56656f'); } }
    const m = ease((k - 1.2) / 0.8); if (m) { g.strokeStyle = '#ff3a32'; g.lineWidth = 11; g.beginPath(); g.ellipse(1025, 510, 110, 100, 0, -1.4, -1.4 + TAU * m); g.stroke(); g.fillStyle = '#fff'; g.font = '800 40px "Helvetica Neue", Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('APRIL 1987', 1025, 640); }
    const open = 1 - ease(k / 1.4) * 0.92; g.save(); g.translate(1480, 140); poly([[0, 0], [360 * (1 - open) + 40, -60], [360 * (1 - open) + 40, 820], [0, 760]], 'rgba(190,205,215,0.9)'); rect(30, 340, 24, 120, '#56656f', 10); g.restore();
    for (let i = 0; i < 5; i++) { const p = (t * 0.22 + i / 5) % 1; glow(700 + i * 190, 880 + p * 80, 90 + p * 130, '200,230,255', 0.16 * (1 - p)); }
  },
  coast(t, k) {                                    // the southern coast at night
    night(t); poly([[-200, 620], [260, 520], [560, 590], [900, 560], [900, 700], [-200, 700]], '#10152a'); for (let i = 0; i < 40; i++) rect(rnd(i) * 860, 560 + rnd(i + 2) * 100, 7, 7, `rgba(255,212,130,${0.4 + 0.4 * Math.sin(t + i * 3)})`);
    rect(-200, 700, W + 400, 500, '#0b1630'); for (let i = 0; i < 90; i++) { const y = 712 + rnd(i) * 330, x = ((rnd(i + 5) * 2100 + t * (18 + rnd(i) * 30)) % 2100) - 100, moon = Math.abs(x - 1600) < 150; rect(x, y, 30 + rnd(i + 9) * 60, 4, moon ? 'rgba(232,239,255,0.55)' : 'rgba(120,160,220,0.22)', 2); }
    for (const [px, s] of [[1760, 1], [1610, 0.72]]) { line([[px, 1080], [px - 30 * s, 800], [px - 10 * s, 1080 - 560 * s]], '#04050a', 24 * s); for (let i = 0; i < 7; i++) { const a = -Math.PI / 2 + (i - 3) * 0.55, sw = Math.sin(t * 1.3 + i) * 10; line([[px - 10 * s, 1080 - 560 * s], [px - 10 * s + Math.cos(a) * 120 * s, 1080 - 560 * s + Math.sin(a) * 90 * s + sw], [px - 10 * s + Math.cos(a) * 230 * s, 1080 - 560 * s + Math.sin(a) * 60 * s + 70 * s + sw]], '#04050a', 16 * s); } }
  },
};
window.Scenery = { person(ctx, x, y, h, pose, t, col) { g = ctx; person(x, y, h, pose, t, { col }); }, draw(ctx, mode, t, k) { g = ctx; g.save(); const z = 1.03 + 0.008 * Math.min(k, 9) + 0.004 * Math.sin(t * 0.4); g.translate(W / 2, H / 2); g.scale(z, z); g.translate(-W / 2 + Math.sin(t * 0.23) * 9, -H / 2);
  PAINT[mode](t, k); if (['suburb', 'arrest', 'trash', 'coast'].includes(mode)) rain(t, 0.14); g.restore(); } };
})();
