#!/usr/bin/env python3
"""Original, licence-free music and effects made from numbers. Needs numpy and scipy.

soundtrack.py STYLE out.wav [--seconds 24] [--hits 3,5.5] [--whoosh 2.6,17]
STYLE: heroic | groove | bright | ambient | comic   (comic: tension, silence at the first hit, then a bouncy tune)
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
def comic(m, T, cut):
    t = 0.; step = .4
    while t < cut: m.add(kick(.15), t, .3 + .5 * t / cut); m.add(snare(), t + step / 2, .1 + .2 * t / cut); t += step; step = max(.11, step * .93)
    n = int(cut * R); tt = np.arange(n) / R; m.add(filt(saw(1, n) * 0 + np.sin(2 * np.pi * (110 * tt + 55 * tt ** 2 / cut)), 2000) * (tt / cut) ** 2, 0, .3)
    s = cut + .45; b = .25; tune = [67, 0, 71, 74, 0, 72, 69, 0, 66, 0, 69, 72, 0, 71, 67, 0]
    for i in range(int((T - s) / b)):
        x = tune[i % 16]; r = (43, 38)[(i // 8) % 2]
        if i % 4 == 0: m.add(bass(r - 0, .2), s + i * b, .5, 0, .05)
        if i % 4 == 2: [m.add(pluck(c, .09, 6), s + i * b, .16, -.3, .1) for c in ((59, 62, 67) if r == 43 else (60, 62, 66))]
        if x: m.add(pluck(x, .16, 3), s + i * b, .34, .25, .2)

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("style", choices="heroic groove bright ambient comic".split()); p.add_argument("out")
    p.add_argument("--seconds", type=float, default=24); p.add_argument("--hits", default=""); p.add_argument("--whoosh", default="")
    a = p.parse_args(); hits = [float(x) for x in a.hits.split(",") if x]; m = Mix(a.seconds)
    cut = hits[0] if hits else a.seconds * .4
    comic(m, a.seconds, cut) if a.style == "comic" else globals()[a.style](m, a.seconds)
    if a.style != "comic":
        for h in hits: m.add(boom(), h, .8, 0, .4)
    for w in [float(x) for x in a.whoosh.split(",") if x]: m.add(whoosh(), w, .5, 0, .3)
    m.out(a.out, (cut, cut + .4) if a.style == "comic" else None); print("wrote", a.out)

if __name__ == "__main__": main()
