#!/usr/bin/env python3
"""Turn a project file, plus real logos, photos and clips, into a finished MP4 with sound.

render.py project.json out.mp4                   full film
render.py project.json check.jpg --stills 1,4,7  look at moments first (one contact sheet)
render.py project.json --check                   test the project file and media only

Needs ffmpeg, Chrome or Chromium, and: pip install playwright numpy scipy pillow (opencv-python for sketches)
Paths in the project file are relative to that file. Every field is explained in references/project-file.md.
"""
import argparse, asyncio, functools, http.server, json, os, pathlib, shutil, subprocess, sys, tempfile, threading
from PIL import Image, ImageOps
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ASSETS = HERE.parent / "assets"
VIDEO = {".mp4", ".mov", ".webm", ".m4v", ".mkv", ".avi"}; PICTURE = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".heic"}

def die(m): raise SystemExit("PROBLEM: " + m)
def sh(*c): return subprocess.run([str(x) for x in c], check=True, capture_output=True, text=True).stdout
def probe(p):
    j = json.loads(sh("ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type", "-of", "json", p))
    return float(j["format"]["duration"]), any(s["codec_type"] == "audio" for s in j["streams"])

def logo_png(src, out):
    """Logo with a clear background. A flat background touching the edges is removed; photos are left alone."""
    if src.suffix.lower() == ".svg": shutil.copy(src, out.with_suffix(".svg")); return out.with_suffix(".svg").name, None
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGBA"); im.thumbnail((1600, 1600), Image.LANCZOS); a = np.array(im); note = None
    if a[..., 3].min() > 250:
        rim = np.concatenate([a[0, :, :3], a[-1, :, :3], a[:, 0, :3], a[:, -1, :3]]).astype(int); bg = np.median(rim, 0)
        if (np.abs(rim - bg).max(1) < 14).mean() > .97:
            from scipy.ndimage import label, gaussian_filter
            near = np.abs(a[..., :3].astype(int) - bg).max(2) < 26; lab, _ = label(near)
            edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); gone = np.isin(lab, edge[edge > 0])
            a[..., 3] = np.clip(255 * (1 - gaussian_filter(gone.astype(float), .8)), 0, 255); im = Image.fromarray(a); note = "flat background removed from the logo"
        else: note = "the logo has a full picture background; a PNG with a clear background will look better"
    box = im.getchannel("A").point(lambda v: 255 * (v > 12)).getbbox()
    if not box: die(f"{src.name} is completely see-through")
    im = im.crop(box); im.save(out)
    if max(im.size) < 400: note = (note + "; " if note else "") + f"the logo is only {im.size[0]}x{im.size[1]} px and may look soft; send a bigger one or an SVG"
    return out.name, note

def media(item, base, tmp, i, secs, fps, notes):
    m = {"src": item} if isinstance(item, str) else dict(item); p = (base / m["src"]).expanduser()
    if not p.exists(): die(f"file not found: {m['src']}")
    ext = p.suffix.lower(); d = tmp / f"m{i}"; d.mkdir()
    if ext in VIDEO:
        total, sound = probe(p); start = float(m.get("start", 0)); n = min(float(m.get("seconds", secs)), total - start)
        if n <= 0.2: die(f"{p.name} is {total:.1f} s long, so it cannot start at {start} s")
        sh("ffmpeg", "-v", "error", "-ss", start, "-t", n, "-i", p, "-vf", f"fps={fps},scale='min(1440,iw)':-2", "-q:v", 3, d / "%05d.jpg")
        fr = sorted(d.glob("*.jpg")); w, h = Image.open(fr[0]).size
        m.update(video=True, frames=len(fr), length=len(fr) / fps, w=w, h=h, dir=d.name, sound=sound, path=str(p), start=start)
        faces = [str(fr[int((len(fr) - 1) * k)]) for k in (.5, .85, .2, 1)]
    elif ext in PICTURE:
        try:
            im = ImageOps.exif_transpose(Image.open(p)); clear = im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info; im = im.convert("RGBA" if clear else "RGB"); clear = clear and im.getchannel("A").getextrema()[0] < 250; im = im if clear else im.convert("RGB")
        except Exception as e: die(f"cannot open {p.name} ({e}); save it as JPG or PNG")
        if min(im.size) < 500: notes.append(f"{p.name} is only {im.size[0]}x{im.size[1]} px and will look soft")
        im.thumbnail((2400, 9000), Image.LANCZOS); name = "00001.png" if clear else "00001.jpg"; im.save(d / name, quality=93); m.update(video=False, frames=1, w=im.size[0], h=im.size[1], dir=d.name, clear=clear); faces = [str(d / name)]
    else: die(f"{p.name}: use JPG, PNG, WEBP, MP4, MOV or WEBM")
    seen = next(filter(None, map(face, faces)), None); m["face"] = m.get("face", bool(seen)); m.setdefault("focus", seen or [.5, .5])
    return m

def finder():
    import cv2, gzip
    f = pathlib.Path(tempfile.gettempdir()) / "face-finder.xml"
    if not f.exists(): f.write_bytes(gzip.decompress((HERE / "data" / "haarcascade_frontalface_default.xml.gz").read_bytes()))
    return cv2.CascadeClassifier(str(f))

def face(path):
    """Centre of the biggest face (0 to 1), so crops keep people in the picture. None without a face or OpenCV."""
    try:
        import cv2
        g = cv2.imread(path, 0); c = finder(); s = 700 / max(g.shape); q = cv2.resize(g, None, fx=s, fy=s)
        f = c.detectMultiScale(q, 1.1, 5, minSize=(60, 60))
        if not len(f): return None
        x, y, w, h = max(f, key=lambda r: r[2] * r[3]); return [round(float(x + w / 2) / q.shape[1], 3), round(float(y + h * .6) / q.shape[0], 3)]
    except Exception: return None

async def film(url, cfg, a, w, h, out, tmp):
    from playwright.async_api import async_playwright
    exe = a.chrome or next((x for x in map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome")) if x), None)
    async with async_playwright() as pw:
        async def page():
            b = await pw.chromium.launch(executable_path=exe, args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
            p = await b.new_page(viewport={"width": w, "height": h}); errs = []
            p.on("pageerror", lambda e: errs.append(str(e))); p.on("console", lambda m: m.type == "error" and errs.append(m.text))
            await p.add_init_script("window.CONFIG=" + json.dumps(cfg)); await p.goto(url)
            try: await p.wait_for_function("window.READY", timeout=240000)
            except Exception: die("the scene did not start: " + ("; ".join(errs) or "no message"))
            return b, p
        b, p = await page(); info = await p.evaluate("({d:window.DURATION,cues:window.CUES||[],music:window.MUSIC||'ambient',clips:window.CLIPS||[],level:window.MUSIC_LEVEL??1,notes:window.NOTES||[]})")
        shot = "t=>Promise.resolve(window.seek(t)).then(()=>0)"
        if a.stills:
            ims = []
            for t in map(float, a.stills.split(",")):
                await p.evaluate(shot, min(t, info["d"] - .001)); f = f"{tmp}/still{len(ims)}.jpg"; await p.screenshot(path=f, type="jpeg", quality=92); ims.append(Image.open(f))
            s = min(1, 420 / w) if len(ims) > 1 else 1; q = [i.resize((int(w * s), int(h * s)), Image.LANCZOS) for i in ims]; cols = min(len(q), 6); rows = -(-len(q) // cols)
            sheet = Image.new("RGB", (cols * (q[0].width + 6), rows * (q[0].height + 6)), "#444")
            for i, im in enumerate(q): sheet.paste(im, (i % cols * (im.width + 6), i // cols * (im.height + 6)))
            sheet.save(out, quality=90); await b.close(); return info
        await b.close(); total = round(info["d"] * a.fps); n = max(1, min(a.workers, total // 30)); cut = [total * i // n for i in range(n + 1)]
        async def part(k):
            b, p = await page(); f = f"{tmp}/part{k}.mp4"
            ff = await asyncio.create_subprocess_exec("ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(a.fps), "-i", "-", "-vf", "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709",
                "-c:v", "libx264", "-crf", str(a.crf), "-preset", "veryfast", f, stdin=asyncio.subprocess.PIPE)
            for i in range(cut[k], cut[k + 1]):
                await p.evaluate(shot, i / a.fps); ff.stdin.write(await p.screenshot(type="jpeg", quality=93)); await ff.stdin.drain()
            ff.stdin.close(); await ff.wait(); await b.close()
            if ff.returncode: die("ffmpeg stopped")
        await asyncio.gather(*[part(k) for k in range(n)])
    open(f"{tmp}/list.txt", "w").write("".join(f"file '{tmp}/part{k}.mp4'\n" for k in range(n)))
    sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", 0, "-i", f"{tmp}/list.txt", "-c", "copy", f"{tmp}/silent.mp4"); return info

def mix(cfg, info, base, tmp, out):
    """Music and effects, plus the clips' own voices where the look keeps them, set to a normal phone volume."""
    d = info["d"]; own = cfg.get("sound", True); cmd = ["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/silent.mp4"]; parts = []; n = 1
    if own is not False:
        sys.path.insert(0, str(HERE)); import sound
        custom = isinstance(own, str); level = cfg.get("music_level", info["level"] * (.4 if cfg.get("voice") else 1))
        sound.make(f"{tmp}/fx.wav", d, "none" if custom else cfg.get("music", info["music"]), info["cues"], level); cmd += ["-i", f"{tmp}/fx.wav"]; parts.append(f"[{n}:a]volume={.9 if not custom else .6}[a{n}]"); n += 1
        if custom:
            f = base / own
            if not f.exists(): die(f"sound file not found: {own}")
            cmd += ["-ss", str(cfg.get("sound_start", 0)), "-i", str(f)]; parts.append(f"[{n}:a]aresample=44100,atrim=0:{d},afade=t=out:st={max(0, d - .8)}:d=0.8,volume={level}[a{n}]"); n += 1
    if cfg.get("voice"):
        f = base / cfg["voice"]; ms = int(cfg.get("voice_at", 0) * 1000); cmd += ["-i", str(f)]; parts.append(f"[{n}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms},volume=2.2[a{n}]"); n += 1
    for c in info["clips"]:
        m = cfg["media"][c["i"]]
        if m.get("sound"):
            ms = int(c["at"] * 1000); cmd += ["-ss", str(m["start"] + c.get("from", 0)), "-t", str(c["seconds"]), "-i", m["path"]]
            parts.append(f"[{n}:a]aresample=44100,afade=t=out:st={max(0, c['seconds'] - .05)}:d=0.05,adelay={ms}|{ms},volume={c.get('gain', 1.6)}[a{n}]"); n += 1
    if n > 1:
        mixdown = "".join(f"[a{i}]" for i in range(1, n)) + f"amix=inputs={n - 1}:normalize=0,apad,atrim=0:{d},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[a]"
        cmd += ["-filter_complex", ";".join(parts + [mixdown]), "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "192k"]
    subprocess.run(cmd + ["-c:v", "copy", "-t", str(d), "-movflags", "+faststart", str(out)], check=True)

def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    q.add_argument("project"); q.add_argument("out", nargs="?"); q.add_argument("--stills"); q.add_argument("--check", action="store_true"); q.add_argument("--fps", type=int, default=30)
    q.add_argument("--crf", type=int, default=18); q.add_argument("--workers", type=int, default=max(1, min(4, os.cpu_count() or 1))); q.add_argument("--chrome")
    a = q.parse_args(); pj = pathlib.Path(a.project).resolve(); base = pj.parent
    try: cfg = json.loads(pj.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e: die(f"{pj.name} line {e.lineno}: {e.msg}")
    looks = json.loads((ASSETS / "looks.json").read_text()); look = cfg.get("look")
    if look not in looks: die(f"look must be one of: {', '.join(looks)}")
    rule = looks[look]; notes = []; lo, hi = rule.get("media", [0, 0]); given = cfg.get("media", [])
    if len(given) < lo: die(f"'{look}' needs at least {lo} photo(s) or clip(s) in \"media\"; {len(given)} given")
    if hi and len(given) > hi: notes.append(f"'{look}' uses the first {hi} of {len(given)} media files"); given = given[:hi]
    for k in rule.get("text", []):
        if not cfg.get(k): die(f"'{look}' needs \"{k}\"")
    if rule.get("logo") and not cfg.get("logo"): die(f"'{look}' needs a \"logo\" file")
    if not a.out and not a.check: q.error("give an output file, or --check")
    tmp = pathlib.Path(tempfile.mkdtemp())
    try:
        for f in ASSETS.iterdir(): (shutil.copytree if f.is_dir() else shutil.copy)(f, tmp / f.name)
        if cfg.get("logo"):
            f = base / cfg["logo"]
            if not f.exists(): die(f"logo not found: {cfg['logo']}")
            cfg["logo"], n = logo_png(f, tmp / "logo.png"); n and notes.append(n)
        if cfg.get("wordmark"):
            f = base / cfg["wordmark"]
            if not f.exists(): die(f"wordmark not found: {cfg['wordmark']}")
            shutil.copy(f, tmp / "wordmark.png"); cfg["wordmark"] = "wordmark.png"
        if cfg.get("voice") and not (base / cfg["voice"]).exists(): die(f"voice file not found: {cfg['voice']}")
        if isinstance(cfg.get("words"), str):
            f = base / cfg["words"]
            if not f.exists(): die(f"word timing file not found: {cfg['words']}; make it with scripts/voice.py")
            j = json.loads(f.read_text(encoding="utf-8")); cfg["words"], cfg["word_steps"], cfg["voice_seconds"] = j["words"], j.get("steps", []), j["seconds"]
        if cfg.get("font"):
            f = base / cfg["font"]
            if not f.exists(): die(f"font not found: {cfg['font']}")
            shutil.copy(f, tmp / ("userfont" + f.suffix)); cfg["font"] = "userfont" + f.suffix
        if cfg.get("hand"):
            f = base / cfg["hand"]
            if not f.exists(): die(f"hand picture not found: {cfg['hand']}")
            shutil.copy(f, tmp / ("hand" + f.suffix)); cfg["hand_file"] = "hand" + f.suffix
        cfg["media"] = [media(m, base, tmp, i, rule.get("seconds", 5), a.fps, notes) for i, m in enumerate(given)]; cfg["fps"] = a.fps
        if rule.get("sketch"):
            sys.path.insert(0, str(HERE)); import sketch; sketch.make(tmp / cfg["media"][0]["dir"] / "00001.jpg", tmp, cfg)
        w, h = map(int, cfg.setdefault("size", "1080x1920").split("x"))
        if w % 2 or h % 2: die("size must use even numbers")
        for n in notes: print("NOTE:", n)
        if a.check: return print("OK: project file and media are ready")
        serve = functools.partial(type("Q", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *x: None}), directory=str(tmp)); s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), serve); threading.Thread(target=s.serve_forever, daemon=True).start()
        info = asyncio.run(film(f"http://127.0.0.1:{s.server_port}/scene.html", cfg, a, w, h, a.out, tmp))
        for n in info["notes"]: print("NOTE:", n)
        if not a.stills: mix(cfg, info, base, tmp, a.out)
        print(f"wrote {a.out} ({info['d']:.1f} s, {w}x{h})")
    finally: shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__": main()
