// Shared drawing kit: easing, photos and clips, text, light, particles. Plain canvas, no libraries.
const C = window.CONFIG, W = innerWidth, H = innerHeight, U = Math.min(W, H) / 1080, TALL = H > W;
const cv = document.querySelector('canvas#c'), X = cv.getContext('2d', { alpha: false }); cv.width = W; cv.height = H;
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), mix = (a, b, t) => a + (b - a) * t, pr = (t, a, b) => cl((t - a) / (b - a));
const E = { io: t => t < .5 ? 4 * t ** 3 : 1 - (-2 * t + 2) ** 3 / 2, out: t => 1 - (1 - t) ** 3, expo: t => t >= 1 ? 1 : 1 - 2 ** (-10 * t), in: t => t ** 3, back: t => 1 + 2.2 * (t - 1) ** 3 + 1.2 * (t - 1) ** 2, sine: t => .5 - .5 * Math.cos(Math.PI * t) };
const rnd = (i, s = 0) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v) };
const hex = c => { const n = parseInt(c.slice(1).length === 3 ? [...c.slice(1)].map(x => x + x).join('') : c.slice(1), 16); return [n >> 16, n >> 8 & 255, n & 255] };
const rgba = (c, a) => `rgba(${hex(c).join()},${a})`, lum = c => { const [r, g, b] = hex(c).map(v => (v /= 255) <= .04 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b };
const shade = (c, k) => '#' + hex(c).map(v => Math.round(cl(k < 0 ? v * (1 + k) : v + (255 - v) * k, 0, 255)).toString(16).padStart(2, '0')).join('');
const load = src => new Promise((ok, no) => { const i = new Image; i.onload = () => ok(i); i.onerror = () => no(Error('cannot load ' + src)); i.src = src });
const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c };
const NOTES = window.NOTES = []; window.CUES = []; window.CLIPS = [];
const cue = (t, fx, gain = 1) => window.CUES.push({ t, fx, gain });

// ---- fonts
const FACES = { heavy: 'Outfit9', bold: 'Outfit7', plain: 'Outfit4', tall: 'Anton', serif: 'DMSerif', wide: 'Sync', chunky: 'Bowlby', hand: 'Caveat' };
async function fonts() { if (C.font) { const f = new FontFace('User', `url(${C.font})`); await f.load(); document.fonts.add(f) } await Promise.all(Object.values(FACES).map(f => Promise.all([document.fonts.load(`40px ${f}`, 'Aa'), document.fonts.load(`40px ${f}`, 'Ő')]))) }
const face = k => (C.font && k !== 'plain' && k !== 'hand') ? `User, ${FACES[k]}, sans-serif` : `${FACES[k]}, Outfit7, sans-serif`;
const setFont = (px, k) => { X.font = `${px}px ${face(k)}` };
/** Biggest size at which every line fits; long lines are split into at most `rows`. */
function fit(text, k, maxW, maxPx, rows = 2, ls = 0) {
  const words = String(text).split(/\s+/); let best = null;
  const width = (s, px) => { setFont(px, k); X.letterSpacing = ls * px + 'px'; const w = X.measureText(s).width; X.letterSpacing = '0px'; return w };
  for (let r = 1; r <= Math.min(rows, words.length); r++) {
    const tryAt = cap => { const L = []; let c = ''; for (const w of words) { const n = c ? c + ' ' + w : w; if (c && width(n, 100) > cap) { L.push(c); c = w } else c = n } L.push(c); return L };
    const total = width(words.join(' '), 100); let L = null; for (let cap = total / r; cap < total * 1.01 + 1; cap *= 1.04) { L = tryAt(cap); if (L.length <= r) break }
    const px = Math.min(maxPx, 100 * maxW / Math.max(...L.map(l => width(l, 100)))); if (!best || px > best.px * 1.12) best = { L, px };
  } return best;
}
function text(s, x, y, px, o = {}) {
  X.save(); setFont(px, o.face || 'heavy'); X.textAlign = o.align || 'center'; X.textBaseline = o.base || 'middle'; X.letterSpacing = (o.ls || 0) * px + 'px'; X.globalAlpha *= o.a ?? 1;
  if (o.blur) X.filter = `blur(${o.blur}px)`; if (o.glow) { X.shadowColor = o.glowC || o.c || '#fff'; X.shadowBlur = o.glow } if (o.shadow) { X.shadowColor = 'rgba(0,0,0,.65)'; X.shadowBlur = o.shadow; X.shadowOffsetY = o.shadow * .15 }
  X.translate(x + (o.ls ? o.ls * px / 2 : 0), y); if (o.skew) X.transform(1, 0, -o.skew, 1, 0, 0); if (o.scale) X.scale(o.scale, o.scale);
  if (o.stroke) { X.lineJoin = 'round'; X.lineWidth = o.stroke; X.strokeStyle = o.strokeC || '#fff'; X.strokeText(s, 0, 0) } if (!o.hollow) { X.fillStyle = o.c || '#fff'; X.fillText(s, 0, 0) } X.restore();
}
function block(b, x, y, o = {}) { const lh = o.lh || 1.02, n = b.L.length; b.L.forEach((l, i) => text(l, x, y + (i - (n - 1) / 2) * b.px * lh, b.px, o)) }
/** Each letter with its own x, y so letters can be animated one by one. */
function letters(b, k, x, y, lh = 1.05) { const out = []; setFont(b.px, k); b.L.forEach((l, r) => { const w = X.measureText(l).width, cy = y + (r - (b.L.length - 1) / 2) * b.px * lh; for (let i = 0; i < l.length; i++) if (l[i] !== ' ') { const a = X.measureText(l.slice(0, i)).width, c = X.measureText(l.slice(0, i + 1)).width; out.push({ ch: l[i], x: x - w / 2 + (a + c) / 2, y: cy, row: r, u: (a + c) / 2 / w }) } }); return out }

// ---- photos and clips
const M = C.media || []; const still = {};
const frameSrc = (i, n) => `${M[i].dir}/${String(n + 1).padStart(5, '0')}.${M[i].clear ? 'png' : 'jpg'}`; const cache = new Map;
async function frame(i, t) { const m = M[i], n = m.video ? cl(Math.floor(t * C.fps), 0, m.frames - 1) : 0, k = i + '/' + n; if (!cache.has(k)) { cache.set(k, await load(frameSrc(i, n))); if (m.video) for (const q of [...cache.keys()].filter(q => q.startsWith(i + '/')).slice(0, -3)) cache.delete(q) } return cache.get(k) }
const NEED = new Map; let WANT = [];
/** Draw media i filling the box. s zoom, dx/dy shift (fraction), r tilt, blur, grade: dark 0..1, tone. Call want() for the same (i,t) first. */
function photo(i, t, o = {}) {
  const im = NEED.get(i + '@' + t.toFixed(4)) || NEED.get(i); if (!im) return; const m = M[i], bx = o.x || 0, by = o.y || 0, bw = o.w || W, bh = o.h || H, ar = im.width / im.height, z = o.s || 1;
  let w = bw, h = bw / ar; if (h < bh) { h = bh; w = bh * ar } w *= z; h *= z; const [fx, fy] = m.focus, x = bx + cl(bw / 2 - fx * w, bw - w, 0) + (o.dx || 0) * bw, y = by + cl(bh * .45 - fy * h, bh - h, 0) + (o.dy || 0) * bh;
  X.save(); X.beginPath(); X.rect(bx, by, bw, bh); X.clip(); X.globalAlpha *= o.a ?? 1; const f = []; if (o.blur) f.push(`blur(${o.blur}px)`); if (o.sat != null) f.push(`saturate(${o.sat})`); if (o.bright != null) f.push(`brightness(${o.bright})`); if (o.contrast != null) f.push(`contrast(${o.contrast})`); if (f.length) X.filter = f.join(' ');
  if (o.r) { X.translate(bx + bw / 2, by + bh / 2); const k = 1 + Math.abs(Math.sin(o.r)) * Math.max(bh / bw, bw / bh) * .9; X.rotate(o.r); X.scale(k, k); X.translate(-bx - bw / 2, -by - bh / 2) }
  const n = o.smear || 0; if (n) { const N = 18, stp = Math.max(Math.abs(o.sx || 0) * bw, Math.abs(o.sy || 0) * bh, Math.abs(o.sz || 0) * bw * .5) * n / N; X.filter = [...f, `blur(${Math.max(.5, stp * .75)}px)`].join(' '); for (let q = 0; q < N; q++) { X.globalAlpha = (o.a ?? 1) / (q + 1); const e = (q / (N - 1) - .5) * n; const sx = (o.sx || 0) * e * bw, sy = (o.sy || 0) * e * bh, k = 1 + (o.sz || 0) * (q / (N - 1)) * n; X.drawImage(im, x + sx - w * (k - 1) / 2, y + sy - h * (k - 1) / 2, w * k, h * k) } } else X.drawImage(im, x, y, w, h);
  X.restore(); if (o.dark) { X.fillStyle = `rgba(0,0,0,${o.dark * (o.a ?? 1)})`; X.fillRect(bx, by, bw, bh) }
}
const want = (i, t = 0) => WANT.push([i, t]);

// ---- light and texture
const clear = (c = '#000') => { X.setTransform(1, 0, 0, 1, 0, 0); X.globalAlpha = 1; X.filter = 'none'; X.globalCompositeOperation = 'source-over'; X.fillStyle = c; X.fillRect(0, 0, W, H) };
const add = f => { X.save(); X.globalCompositeOperation = 'lighter'; f(); X.restore() };
const blob = (x, y, r, c, a = 1) => { const g = X.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, rgba(c, a)); g.addColorStop(.35, rgba(c, a * .45)); g.addColorStop(1, rgba(c, 0)); X.fillStyle = g; X.fillRect(x - r, y - r, 2 * r, 2 * r) };
const vignette = (a = .5) => { const g = X.createRadialGradient(W / 2, H / 2, Math.min(W, H) * .35, W / 2, H / 2, Math.hypot(W, H) * .55); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,0,${a})`); X.fillStyle = g; X.fillRect(0, 0, W, H) };
const flash = (a, c = '#ffffff') => { if (a > 0) { X.fillStyle = rgba(c, a); X.fillRect(0, 0, W, H) } };
const leak = (p, seed = 1) => { if (p <= 0 || p >= 1) return; const k = Math.sin(Math.PI * p); add(() => { for (let i = 0; i < 6; i++) blob(W * mix(rnd(i, seed) * 1.4 - .2, rnd(i, seed + 5), p), H * (rnd(i, seed + 1) * 1.1), Math.max(W, H) * (.35 + .35 * rnd(i, seed + 2)), ['#ff6a1f', '#ffb52e', '#ff3b6b', '#ffd98a', '#a43bff', '#ff8a3b'][i], k * .75) }) };
const NOISE = []; const grain = (t, a = .06) => { if (!NOISE.length) for (let k = 0; k < 4; k++) { const c = canvas(256, 256), g = c.getContext('2d'), d = g.createImageData(256, 256); for (let i = 0; i < d.data.length; i += 4) { const v = rnd(i, k) * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255 } g.putImageData(d, 0, 0); NOISE.push(c) } X.save(); X.globalAlpha = a; X.globalCompositeOperation = 'overlay'; X.fillStyle = X.createPattern(NOISE[Math.floor(t * 15) % 4], 'repeat'); X.fillRect(0, 0, W, H); X.restore() };
const rr = (x, y, w, h, r) => { X.beginPath(); X.roundRect(x, y, w, h, r) };
/** Copy what is on screen, for effects that need the finished picture. */
const SNAP = canvas(W, H), snap = () => { SNAP.getContext('2d').drawImage(cv, 0, 0); return SNAP };
/** Red and cyan ghosts with torn strips. k 0..1 */
function glitch(k, t, y0 = 0, y1 = H) { if (k <= 0) return; const s = snap(), f = Math.floor(t * 18); add(() => { }); for (let i = 0; i < 14; i++) { const y = y0 + rnd(i, f) * (y1 - y0), h = (y1 - y0) * (.02 + .07 * rnd(i, f + 9)), dx = (rnd(i, f + 3) - .5) * W * .22 * k; X.drawImage(s, 0, y, W, h, dx, y, W, h) } X.save(); X.globalCompositeOperation = 'lighter'; X.globalAlpha = .35 * k; X.filter = 'hue-rotate(160deg) saturate(3)'; X.drawImage(s, 0, y0, W, y1 - y0, W * .015 * k, y0, W, y1 - y0); X.restore() }

/** Draw media i whole (never cropped) inside a box centred on x, y. */
function whole(i, x, y, w, h, o = {}) { const im = NEED.get(i); if (!im) return; const k = Math.min(w / im.width, h / im.height) * (o.s || 1), a = im.width * k, b = im.height * k; X.save(); X.globalAlpha *= o.a ?? 1; X.imageSmoothingQuality = 'high'; if (o.shadow) { X.shadowColor = 'rgba(0,0,0,.45)'; X.shadowBlur = o.shadow; X.shadowOffsetY = o.shadow * .5 } if (o.blur) X.filter = `blur(${o.blur}px)`; X.translate(x, y); o.r && X.rotate(o.r); X.drawImage(im, -a / 2, -b / 2, a, b); X.restore() }
/** Start: set window.DURATION, then boot(draw, prepare). draw(t) is called for each moment. */
async function boot(draw, plan) { window.seek = async t => { WANT = []; NEED.clear(); plan && plan(t); for (const [i, q] of WANT) { const im = await frame(i, q); NEED.set(i + '@' + q.toFixed(4), im); NEED.set(i, im) } clear(C.black || '#000'); await draw(t) }; await window.seek(0); window.READY = true }
