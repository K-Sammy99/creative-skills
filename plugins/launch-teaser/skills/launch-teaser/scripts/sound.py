#!/usr/bin/env python3
"""Original, licence-free music and sound effects made from numbers. Needs numpy and scipy.

render.py calls make(). On its own: sound.py STYLE out.wav --seconds 12
STYLE: heroic | run | groove | bright | ambient | tension | elegant | none
Cues: {"t": seconds, "fx": name, "gain": 1}. Names are the keys of FX below.
"""
import argparse, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

R = 44100; rng = np.random.default_rng(4)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def env(n, a=.005, d=.3): t = np.arange(n) / R; return np.minimum(t / a, 1) * np.exp(-t / d)
def filt(x, f, kind="low", o=2): return sosfilt(butter(o, f, kind, fs=R, output="sos"), x)
def saw(f, n, voices=5, spread=.006):
    t = np.arange(n) / R; return sum(2 * ((f * (1 + spread * (i - voices // 2) / voices) * t + rng.random()) % 1) - 1 for i in range(voices)) / voices

class Mix:
    def __init__(s, sec): s.n = int(sec * R); s.dry = np.zeros((s.n, 2)); s.wet = np.zeros((s.n, 2))
    def add(s, x, t, g=1., pan=0., wet=.15):
        i = int(t * R)
        if i >= s.n or i < 0: return
        x = x[:s.n - i]; st = np.stack([x * (1 - max(pan, 0)), x * (1 + min(pan, 0))], 1) * g
        s.dry[i:i + len(x)] += st; s.wet[i:i + len(x)] += st * wet
    def out(s, path, gap=None):
        ir = rng.standard_normal((int(1.8 * R), 2)) * np.exp(-np.arange(int(1.8 * R)) / R / .45)[:, None]
        rev = np.stack([fftconvolve(s.wet[:, c], ir[:, c])[:s.n] for c in (0, 1)], 1) * .035
        x = s.dry + rev
        if gap: x[int(gap[0] * R):int(gap[1] * R)] = 0
        x = np.tanh(x / (np.percentile(np.abs(x), 99.7) + 1e-9) * .9) * .8
        f = int(.8 * R); x[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5; x[:200] *= np.linspace(0, 1, 200)[:, None]
        with wave.open(path, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((x * 32767).astype("<i2").tobytes())

def kick(d=.28): n = int(.5 * R); t = np.arange(n) / R; return np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 28)))) * env(n, .002, d * .6)
def snare(): n = int(.3 * R); return filt(rng.standard_normal(n), 1400, "high") * env(n, .001, .07) * .6 + np.sin(2 * np.pi * 190 * np.arange(n) / R) * env(n, .001, .05) * .6
def hat(d=.03): n = int(.12 * R); return filt(rng.standard_normal(n), 7500, "high") * env(n, .001, d)
def taiko(f=62): n = int(1.2 * R); t = np.arange(n) / R; return np.sin(2 * np.pi * (f * t + 5 * (1 - np.exp(-t * 16)))) * env(n, .003, .33) + filt(rng.standard_normal(n), 500) * env(n, .002, .06) * .8
def boom(): n = int(3 * R); t = np.arange(n) / R; return np.sin(2 * np.pi * (34 * t + 14 * (1 - np.exp(-t * 7)))) * env(n, .003, .9) + filt(rng.standard_normal(n), 900) * env(n, .003, .35) * .7
def whoosh(d=.7):
    n = int(d * R); x = rng.standard_normal(n); t = np.linspace(0, 1, n); lo, hi = filt(x, 900), filt(filt(x, 900, "high"), 6000)
    return (lo * (1 - t) + hi * t) * np.sin(np.pi * t ** 1.8) ** 2
def pluck(m, d=.35, br=3): n = int(1.2 * R); t = np.arange(n) / R; f = hz(m); return sum(np.sin(2 * np.pi * f * k * t) / k ** 1.5 * np.exp(-t * k * br / 2) for k in (1, 2, 3, 4)) * env(n, .003, d)
def marimba(m): n = int(.8 * R); t = np.arange(n) / R; f = hz(m); return np.sin(2 * np.pi * f * t) * env(n, .002, .22) + .35 * np.sin(2 * np.pi * f * 3.93 * t) * env(n, .001, .05)
def bass(m, d): n = int(d * R); t = np.arange(n) / R; x = np.sin(2 * np.pi * hz(m) * t) + .4 * np.sin(4 * np.pi * hz(m) * t); return np.tanh(x * 1.5) * np.minimum(1, np.minimum(t / .008, (d - t) / .04))
def brass(m, d): n = int(d * R); t = np.arange(n) / R; x = saw(hz(m), n); a = filt(x, 700) + filt(x, 2600) * np.minimum(t / .12, 1) * .7; return a * np.minimum(1, np.minimum(t / .04, (d - t) / .12))
def pad(ms, d, cut=1200):
    n = int(d * R); t = np.arange(n) / R; x = sum(filt(saw(hz(m), n, 7, .01), cut) for m in ms) / len(ms); return x * np.minimum(1, np.minimum(t / (d * .3), (d - t) / (d * .3)))

def heroic(m, T):
    b = .5; prog = [(38, [62, 65, 69]), (34, [58, 62, 65]), (36, [60, 64, 67]), (33, [57, 61, 64])]
    m.add(pad([38, 45, 50], 6, 500), 0, .5, wet=.5)
    for i in range(int(T / 2)):
        t = i * 2; root, ch = prog[i % 4]; on = t >= 3
        m.add(pad([x for x in ch], 2.4, 1500 if on else 600), t, .35, wet=.5)
        if on:
            for k in range(8): m.add(bass(root, .2), t + k * .25, .28 if k % 4 else .4, wet=0)
            for k, g in ((0, 1), (.75, .6), (1, .85), (1.5, .6), (1.75, .7)): m.add(taiko(), t + k, .75 * g, (k - 1) * .3, .3)
            for x in ch: m.add(brass(x, .9), t, .16, .2, .4); m.add(brass(x + (0 if i % 2 else 12), .4), t + 1.25, .12, -.2, .4)
            for k in range(8): m.add(hat(.02), t + k * .25 + .125, .12, .4)
            tune = [74, 77, 81, 79, 77, 74, 72, 73]; m.add(brass(tune[i % 8], 1.5), t, .2, 0, .5)
        else: m.add(taiko(50), t + 1, .5, 0, .5)
def run(m, T):
    b = .4; m.add(pad([33, 45, 52], 7, 500), 0, .5, 0, .5)
    prog = [(33, [57, 60, 64]), (29, [57, 60, 65]), (36, [55, 60, 64]), (31, [55, 59, 62])]
    for i in range(int(T / b)):
        t = i * b; root, ch = prog[(i // 8) % 4]; g = min(1, .35 + t / 6)
        m.add(taiko(54), t, .55 * g if i % 2 == 0 else .2 * g, 0, .25)
        for k in range(4): m.add(bass(root + (12 if k == 3 else 0), .09), t + k * b / 4, .26 * g, 0, 0)
        if t > 3: m.add(hat(.02), t + b / 2, .14, .4)
        if i % 8 == 0: m.add(pad([x + 12 for x in ch], b * 9, 1500), t, .3 * g, 0, .5)
        if t > 5 and i % 8 in (0, 3, 6): m.add(brass(ch[i % 3] + 12, .5), t, .13, .2, .5)
def groove(m, T):
    b = .55; prog = [(41, [60, 63, 67, 70]), (46, [62, 65, 68, 72]), (39, [58, 62, 65, 67]), (44, [60, 63, 67, 72])]
    for i in range(int(T / b)):
        t = i * b; root, ch = prog[(i // 4) % 4]
        m.add(kick(), t, .75, 0, .02)
        if i % 2: m.add(snare(), t, .45, .1, .15)
        for k in range(4): m.add(hat(.05 if k == 2 else .02), t + k * b / 4, .2 if k == 2 else .1, .35, .05)
        for k, o in ((0, 0), (.375, 12), (.75, 7)): m.add(bass(root + o - (12 if o == 12 else 0), b * .3), t + k * b, .42, 0, 0)
        if i >= 2:
            for x in ch: m.add(pluck(x, .13, 5), t + b * .5, .13, -.3, .3)
            m.add(marimba(ch[(i * 3) % 4] + 12), t + b * .25 * (i % 4), .2, .4, .35)
def bright(m, T):
    b = .3; prog = [(48, [60, 64, 67, 71]), (45, [57, 60, 64, 67]), (41, [57, 60, 65, 69]), (43, [59, 62, 67, 69])]; pat = [0, 2, 1, 3, 2, 0, 3, 1]
    for i in range(int(T / b)):
        t = i * b; root, ch = prog[(i // 8) % 4]
        m.add(marimba(ch[pat[i % 8]] + 12), t, .33, (-.3, .3)[i % 2], .3)
        if i % 8 in (0, 3, 6): m.add(bass(root - 12, .32), t, .3, 0, 0)
        if t > 2.4 and i % 4 == 0: m.add(kick(.2), t, .4, 0, 0)
        if t > 2.4 and i % 4 == 2: m.add(snare(), t, .13, 0, .3)
        if t > 2.4: m.add(hat(.015), t, .07, .4)
        if i % 8 == 0: m.add(pad(ch, b * 9, 1500), t, .13, 0, .4)
def ambient(m, T):
    prog = [[50, 57, 62, 66], [47, 54, 62, 66], [43, 55, 59, 66], [45, 57, 61, 64]]
    for i in range(int(T / 4) + 1):
        t = i * 4.; c = prog[i % 4]; m.add(pad(c, 5.6, 900), t, .4, 0, .6); m.add(pad([c[0] - 12], 5.2, 250), t, .4, 0, .1)
        for k, x in enumerate((c[2] + 12, c[3] + 12, c[1] + 24, c[2] + 12, c[3] + 12)): m.add(pluck(x, .7, 2), t + k * .75 + .5, .15, (-.4, .4)[k % 2], .9)
def tension(m, T):
    m.add(pad([26, 38, 45], T, 420), 0, .55, 0, .3)
    for i in range(int(T / .5)):
        t = i * .5; g = .35 + .5 * min(t / T, 1)
        m.add(taiko(48), t, g if i % 4 == 0 else .18 * g, 0, .25)
        for k in range(4): m.add(bass([26, 26, 29, 24][(i // 8) % 4] + 12, .1), t + k * .125, .2 * g, 0, 0)
        if t > T * .3: m.add(hat(.02), t + .25, .13, .4)
def elegant(m, T):
    prog = [[53, 60, 65, 69], [50, 57, 62, 69], [46, 58, 62, 65], [48, 55, 64, 67]]
    for i in range(int(T / 2.4) + 1):
        t = i * 2.4; c = prog[i % 4]; m.add(pad(c, 3.4, 1000), t, .3, 0, .6); m.add(bass(c[0] - 12, 2.2), t, .16, 0, .1)
        for k, x in enumerate((c[1], c[3], c[2] + 12, c[3])): m.add(pluck(x + 12, .8, 2), t + k * .6, .2, (-.35, .35)[k % 2], .8)

def tone(f, d, dec=None): n = int(d * R); t = np.arange(n) / R; return np.sin(2 * np.pi * f * t) * np.minimum(1, np.minimum(t / .004, (d - t) / .01)) * (np.exp(-t / dec) if dec else 1)
def layer(*xs):
    out = np.zeros(max(int(t * R) + len(x) for t, x in xs))
    for t, x in xs: i = int(t * R); out[i:i + len(x)] += x
    return out
def riser(d=1.2): n = int(d * R); t = np.linspace(0, 1, n); return (filt(rng.standard_normal(n), 2500, "high") * .5 + np.sin(2 * np.pi * np.cumsum(120 + 700 * t ** 2) / R) * .25) * t ** 2.2
def sparkle(): 
    x = np.zeros(int(1.2 * R))
    for k in range(9): y = pluck(84 + [0, 4, 7, 12, 16, 19, 24, 28, 31][k], .25, 1); i = int(k * .045 * R); x[i:i + len(y)] += y[:len(x) - i] * .5
    return x
def key(): n = int(.05 * R); return filt(rng.standard_normal(n), 2200, "high") * env(n, .0005, .009) + tone(320, .05, .012) * .4
def scribble(d=.5): n = int(d * R); t = np.arange(n) / R; return filt(filt(rng.standard_normal(n), 1800, "high"), 6500) * (.35 + .65 * np.abs(np.sin(2 * np.pi * 5.5 * t + np.sin(9 * t)))) * np.minimum(1, np.minimum(t / .03, (d - t) / .05))
def cloth(d=1.6): n = int(d * R); t = np.linspace(0, 1, n); return filt(filt(rng.standard_normal(n), 500, "high"), 4200) * np.sin(np.pi * t ** 1.6) ** 2 * (.7 + .3 * np.sin(2 * np.pi * 11 * t))
def ring(d=1.1): return sum(tone(f, d, .5) for f in (659, 880, 1318)) * .3 + np.pad(sum(tone(f, d - .18, .5) for f in (784, 1046)) * .3, (int(.18 * R), 0))[:int(d * R)]
def gear(): n = int(.16 * R); return filt(rng.standard_normal(n), 900, "high") * env(n, .001, .02) + sum(tone(f, .16, .05) for f in (523, 1377, 2210)) * .25
def shutter(): x = np.zeros(int(.16 * R)); a = key(); x[:len(a)] += a; b = int(.07 * R); x[b:b + len(a)] += a[:len(x) - b]; return x
def buzz(d=.25): n = int(d * R); return filt(rng.standard_normal(n), 3000) * (np.sin(2 * np.pi * 50 * np.arange(n) / R) > 0) * env(n, .002, .12)
def smash():
    n = int(.9 * R); x = filt(rng.standard_normal(n), 3000, 'high') * env(n, .001, .09) * .7
    for k in range(16): y = tone(1400 + 3200 * rng.random(), .12, .03) * .16; i = int(rng.random() * .4 * R); x[i:i + len(y)] += y
    b = boom()[:n]; return x + b * .7
def step(): n = int(.12 * R); return filt(rng.standard_normal(n), 420) * env(n, .002, .025) * 1.6 + tone(70, .12, .03) * .5
FX = dict(smash=smash, step=step, boom=boom, hit=lambda: taiko() * 1.1, whoosh=lambda: whoosh(.55), swish=lambda: whoosh(.3) * .8, tick=lambda: tone(1500, .05, .015), beep=lambda: tone(1000, .11), beeplong=lambda: tone(1000, .4), ring=ring,
          key=key, click=lambda: key() * 1.6, scribble=scribble, cloth=cloth, riser=riser, sparkle=sparkle, pop=lambda: layer((0, tone(520, .09, .03)), (0, tone(780, .06, .02))), gear=gear, shutter=shutter, buzz=buzz,
          sting=lambda: layer(*[(i * .13, marimba(k)) for i, k in enumerate((67, 71, 74, 79))]))

def make(path, seconds, style="ambient", cues=(), music=1.0, seed=4):
    global rng
    rng = np.random.default_rng(seed); m = Mix(seconds)
    if style != "none": globals()[style](m, seconds)
    m.dry *= .8 * music; m.wet *= .8 * music
    for c in cues:
        if c["fx"] not in FX: raise SystemExit(f"unknown sound {c['fx']}; use one of {', '.join(FX)}")
        m.add(FX[c["fx"]](), c["t"], .8 * c.get("gain", 1), 0, .25)
    if np.abs(m.dry).max() == 0: m.dry[0] = 1e-6
    m.out(path)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("style"); p.add_argument("out"); p.add_argument("--seconds", type=float, default=12)
    a = p.parse_args(); make(a.out, a.seconds, a.style); print("wrote", a.out)
