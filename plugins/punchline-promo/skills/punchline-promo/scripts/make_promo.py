#!/usr/bin/env python3
"""Turn a clip into: confident setup, close-up, fail, hard cut to black, credits, real message.

make_promo.py plan.json out.mp4      Needs ffmpeg and Pillow. plan.json:
{"clip": "clip.mp4", "start": 0, "cut": 5.9,            seconds in the clip; cut = most awkward frame
 "size": [1080, 1920],                                   output size
 "caption": "Launch day. Nothing can go wrong.",         stays on screen until the cut ("" for none)
 "closeups": [{"from": 2.1, "to": 3.2, "zoom": 2, "x": 0.64, "y": 0.63}],   x,y = centre of interest, 0 to 1
 "sound": 0,                                             volume of the clip's own sound, 0 to 1
 "cards": [["Directed by", "OVERCONFIDENCE", 2.4]],      small line, big line, seconds; white on black
 "end": {"title": "Your name", "line": "Your point.", "small": "Where to get it", "seconds": 4.5, "back": "#ffce3a", "ink": "#17181d"},
 "outro": "ending.mp4",                                  an animated ending, used after or instead of "end"
 "music": "music.wav", "serif": "font.ttf", "bold": "font.ttf"}
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

def font(path, size, fallbacks):
    for f in [path] + fallbacks:
        try: return ImageFont.truetype(f, size)
        except (OSError, TypeError): pass
    return ImageFont.load_default(size)
SERIF = ["DejaVuSerif.ttf", "LiberationSerif-Regular.ttf", "Times New Roman.ttf", "times.ttf", "Georgia.ttf"]
BOLD = ["Inter-Black.otf", "Arial Bold.ttf", "arialbd.ttf", "LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf"]

def wrap(d, s, f, w):
    lines, cur = [], ""
    for word in s.split():
        if d.textlength((cur + " " + word).strip(), font=f) <= w or not cur: cur = (cur + " " + word).strip()
        else: lines.append(cur); cur = word
    return lines + [cur]

def fit(d, s, path, fb, size, w, rows):
    while True:
        f = font(path, size, fb); L = wrap(d, s, f, w)
        if (len(L) <= rows and max(d.textlength(x, font=f) for x in L) <= w) or size < 20: return f, L, size
        size = int(size * .93)

def main(plan, out):
    p = json.load(open(plan, encoding="utf-8")); base = os.path.dirname(os.path.abspath(plan)); rel = lambda f: f if os.path.isabs(f) else os.path.join(base, f)
    W, H = p.get("size", [1080, 1920]); u = min(W, H) / 1080; tmp = tempfile.mkdtemp(); start, cut = p.get("start", 0), p["cut"]
    serif, bold = p.get("serif"), p.get("bold")
    cap = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(cap)
    if p.get("caption"):
        f, L, s = fit(d, p["caption"], bold, BOLD, int(74 * u), int(W * .86), 3)
        for i, x in enumerate(L): d.text((W / 2, H * .1 + i * s * 1.18), x, font=f, fill="white", anchor="mt", stroke_width=max(2, int(s * .1)), stroke_fill="#111")
    cap.save(f"{tmp}/cap.png"); stills = []
    for i, (a, b, sec) in enumerate(p.get("cards", [])):
        im = Image.new("RGB", (W, H), "black"); d = ImageDraw.Draw(im); f1 = font(serif, int(44 * u), SERIF); f2, L, s = fit(d, b, serif, SERIF, int(62 * u), int(W * .84), 2)
        d.text((W / 2, H / 2 - 46 * u), a, font=f1, fill="white", anchor="mm")
        for j, x in enumerate(L): d.text((W / 2, H / 2 + 26 * u + j * s * 1.2), x, font=f2, fill="white", anchor="mm")
        im.save(f"{tmp}/{i}.png"); stills.append((f"{tmp}/{i}.png", sec))
    if p.get("end"):
        e = p["end"]; ink = e.get("ink", "#17181d"); im = Image.new("RGB", (W, H), e.get("back", "#ffce3a")); d = ImageDraw.Draw(im); m = int(W * .075); y = H * (.24 if H > W else .16)
        for txt, size, rows, gap, ft, fb in ((e["title"], 200, 3, 1.0, bold, BOLD), (e.get("line", ""), 70, 4, 1.22, bold, BOLD), (e.get("small", ""), 42, 4, 1.3, bold, BOLD)):
            if not txt: continue
            f, L, s = fit(d, txt, ft, fb, int(size * u), W - 2 * m, rows)
            for x in L: d.text((m, y), x, font=f, fill=ink, anchor="lt"); y += s * gap
            y += 60 * u
        im.save(f"{tmp}/end.png"); stills.append((f"{tmp}/end.png", e.get("seconds", 4.5)))
    marks, t = [], start
    for c in sorted(p.get("closeups", []), key=lambda c: c["from"]):
        if c["from"] > t: marks.append((t, c["from"], None))
        marks.append((c["from"], min(c["to"], cut), c)); t = c["to"]
    if t < cut: marks.append((t, cut, None))
    fmt = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"; g = [f"[0:v]fps=30,{fmt},split={len(marks)}" + "".join(f"[s{i}]" for i in range(len(marks)))]
    for i, (a, b, c) in enumerate(marks):
        z = ""
        if c:
            k = c.get("zoom", 2); z = f",crop=iw/{k}:ih/{k}:min(max(iw*{c.get('x', .5)}-ow/2\\,0)\\,iw-ow):min(max(ih*{c.get('y', .5)}-oh/2\\,0)\\,ih-oh),scale={W}:{H}:flags=lanczos"
        g.append(f"[s{i}]trim={a}:{b},setpts=PTS-STARTPTS{z},setsar=1[c{i}]")
    g.append("".join(f"[c{i}]" for i in range(len(marks))) + f"concat=n={len(marks)}[body];[body][1:v]overlay=0:0,format=yuv420p,setsar=1[v0]")
    ins = ["-i", rel(p["clip"]), "-i", f"{tmp}/cap.png"]
    for i, (f, sec) in enumerate(stills): ins += ["-framerate", "30", "-loop", "1", "-t", str(sec), "-i", f]; g.append(f"[{i+2}:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1[k{i}]")
    if p.get("outro"):
        f = rel(p["outro"]); sec = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); i = len(stills)
        ins += ["-i", f]; g.append(f"[{i+2}:v]fps=30,{fmt},format=yuv420p,setsar=1[k{i}]"); stills.append((f, sec))
    g.append("[v0]" + "".join(f"[k{i}]" for i in range(len(stills))) + f"concat=n={len(stills)+1}[v]")
    total = cut - start + sum(s for _, s in stills); cmd = ["ffmpeg", "-v", "error", "-y"] + ins; maps = ["-map", "[v]"]; aud = []
    if p.get("music"): cmd += ["-i", rel(p["music"])]; g.append(f"[{len(stills)+2}:a]atrim=0:{total},apad=whole_dur={total}[m]"); aud.append("[m]")
    if p.get("sound"): g.append(f"[0:a]atrim={start}:{cut},asetpts=PTS-STARTPTS,volume={p['sound']},apad=whole_dur={total}[n]"); aud.append("[n]")
    if aud: g.append("".join(aud) + f"amix=inputs={len(aud)}:normalize=0[a]"); maps += ["-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
    subprocess.run(cmd + ["-filter_complex", ";".join(g)] + maps + ["-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-r", "30", "-t", str(total), "-movflags", "+faststart", out], check=True)
    print(f"wrote {out}, {total:.1f} s. The cut to black is at {cut-start:.1f} s: start the music's silence there.")

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
