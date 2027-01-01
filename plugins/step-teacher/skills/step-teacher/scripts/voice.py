#!/usr/bin/env python3
"""Free offline voice, plus the time of every word, for Step Teacher.

voice.py script.txt out.wav --voice 16        one line of script.txt = one sentence; a line with only --- marks a new step
                                              start a line with @12.5 to place it at that second of the film
voice.py --own talk.wav script.txt out.json  no new voice: only spread the typed words over your own recording (first word at --start, last at --end)

Writes out.wav and out.json: {"words": [[seconds, "word"], ...], "steps": [seconds, ...], "seconds": total}
Voices: 2 Bella, 3 Heart, 9 Sarah (women); 11 Adam, 16 Michael (men); 20 Alice, 21 Emma (British women); 26 George, 27 Lewis (British men).
Needs: pip install sherpa-onnx numpy. The first run downloads the open Kokoro voice (about 130 MB, Apache 2.0) from GitHub.
Where a word is read badly, write it the way it sounds after a bar: "1NF|first normal form". The left side is shown, the right side is spoken.
"""
import argparse, json, pathlib, re, subprocess, urllib.request, wave
import numpy as np
URL = "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-int8-multi-lang-v1_0.tar.bz2"
def lexicon(m, text):
    """The voice skips words it does not know. Add simple endings (depends, planned, reading) and warn about the rest."""
    lex = {}
    for l in open(m / "lexicon-us-en.txt", encoding="utf-8"):
        w, _, ph = l.strip().partition(" "); lex.setdefault(w.lower(), ph)
    extra = []; missing = []
    for w in sorted({x.lower() for x in re.findall(r"[A-Za-z']+", text)}):
        if w in lex: continue
        made = None
        for end, cut, add in (("ies", "y", "z"), ("s", "", None), ("es", "", "ɪ z"), ("ed", "e", "d"), ("ed", "", "d"), ("ing", "", "ɪ ŋ"), ("ing", "e", "ɪ ŋ")):
            base = w[:-len(end)] + cut
            if w.endswith(end) and base in lex: ph = lex[base]; made = ph + " " + (add or ("s" if ph.split()[-1] in "ptkfθ" else "z")); break
        if made: extra.append(f"{w} {made}")
        elif len(w) > 1: missing.append(w)
    if missing: print("NOTE: the voice may skip these words; write a spoken form after a bar, for example Kofi|Co_fee:", ", ".join(missing))
    f = m / "lexicon-plus.txt"; f.write_text(open(m / "lexicon-us-en.txt", encoding="utf-8").read().rstrip() + "\n" + "\n".join(extra) + "\n", encoding="utf-8"); return str(f)
def engine(folder, text):
    import sherpa_onnx as s
    d = pathlib.Path(folder).expanduser(); m = d / "kokoro-int8-multi-lang-v1_0"
    if not m.exists():
        d.mkdir(parents=True, exist_ok=True); f = d / "voice.tar.bz2"; urllib.request.urlretrieve(URL, f); subprocess.run(["tar", "xjf", f, "-C", d], check=True); f.unlink()
    k = s.OfflineTtsKokoroModelConfig(model=str(m / "model.int8.onnx"), voices=str(m / "voices.bin"), tokens=str(m / "tokens.txt"), data_dir=str(m / "espeak-ng-data"), lexicon=lexicon(m, text), dict_dir=str(m / "dict") if (m / "dict").exists() else "")
    return s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(kokoro=k, num_threads=2)))
def pieces(line): return [(p.split("|")[0].replace("_", " "), p.split("|")[-1].replace("_", " ")) for p in line.split()]
def weight(s): return len(re.sub(r"\W", "", s)) + 1.6 + (3 if s[-1:] in ".?!:" else 1.6 if s[-1:] == "," else 0)
def spread(ps, a, b):
    w = [weight(s) for _, s in ps]; t = a; out = []
    for (show, _), k in zip(ps, w): out.append([round(t, 2), show]); t += (b - a) * k / sum(w)
    return out
def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q.add_argument("script"); q.add_argument("out")
    q.add_argument("--voice", type=int, default=16); q.add_argument("--speed", type=float, default=1.0); q.add_argument("--gap", type=float, default=.22); q.add_argument("--models", default="~/.cache/kokoro"); q.add_argument("--own", action="store_true"); q.add_argument("--start", type=float, default=0); q.add_argument("--end", type=float)
    a = q.parse_args(); lines = [l.strip() for l in open(a.script, encoding="utf-8") if l.strip()]; words, steps = [], []
    if a.own:
        if a.end is None: q.error("--own needs --end, the second the last word finishes")
        ps = [p for l in lines if l != "---" for p in pieces(l)]; words = spread(ps, a.start, a.end); n = 0
        for l in lines:
            if l == "---": steps.append(words[min(n, len(words) - 1)][0])
            else: n += len(pieces(l))
        json.dump({"words": words, "steps": steps, "seconds": a.end}, open(a.out, "w"), ensure_ascii=False); return print("wrote", a.out)
    tts = engine(a.models, " ".join(s for l in lines for _, s in pieces(re.sub(r"^@[\d.]+\s+", "", l)))); R = 24000; buf = [np.zeros(int(.15 * R))]; t = .15; new = False
    for l in lines:
        if l == "---": new = True; continue
        m = re.match(r"@([\d.]+)\s+", l)
        if m:
            at = float(m[1]); l = l[m.end():]
            if at > t: buf.append(np.zeros(int((at - t) * R))); t = at
            elif at < t - .3: print(f"NOTE: '{l[:40]}' starts {t - at:.1f} s late; shorten the line before it or raise --speed")
        ps = pieces(l); r = tts.generate(" ".join(s for _, s in ps), sid=a.voice, speed=a.speed); R = r.sample_rate; x = np.array(r.samples); on = np.where(np.abs(x) > .01)[0]; x = x[max(0, on[0] - 400):on[-1] + 1200]
        if new: buf.append(np.zeros(int(.25 * R))); t += .25; steps.append(round(t, 2)); new = False
        words += spread(ps, t, t + len(x) / R - .05); buf += [x, np.zeros(int(a.gap * R))]; t += len(x) / R + a.gap
    y = np.concatenate(buf); y = y / np.abs(y).max() * .9
    with wave.open(a.out, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((y * 32767).astype("<i2").tobytes())
    json.dump({"words": words, "steps": steps, "seconds": round(len(y) / R, 2)}, open(str(pathlib.Path(a.out).with_suffix(".json")), "w"), ensure_ascii=False); print(f"wrote {a.out} ({len(y) / R:.1f} s)")
if __name__ == "__main__": main()
