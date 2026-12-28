#!/usr/bin/env python3
"""Film an HTML scene to MP4, frame by frame, so nothing stutters.

The page must define window.DURATION (seconds) and window.seek(t), which draws the moment t
(seek may return a promise). Needs: pip install playwright, a Chrome or Chromium, and ffmpeg.

film.py scene.html out.mp4 --size 1920x1080 [--audio track.wav] [--stills 1,4.5,9] [--workers 2]
"""
import argparse, asyncio, json, os, pathlib, shutil, subprocess, tempfile
from playwright.async_api import async_playwright

async def page_for(pw, a, w, h):
    exe = a.chrome or shutil.which("google-chrome") or shutil.which("chromium")
    b = await pw.chromium.launch(executable_path=exe, args=["--allow-file-access-from-files", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    p = await b.new_page(viewport={"width": w, "height": h})
    p.on("pageerror", lambda e: print("PAGE ERROR", e)); p.on("console", lambda m: m.type == "error" and print("console:", m.text))
    if a.offline:                                  # serve library and font requests from a local folder
        root = pathlib.Path(a.offline)
        async def serve(r):
            u = r.request.url
            if "cdn.jsdelivr.net/npm/" in u:
                n = u.split("/npm/")[1]; at = n.find("@", 1); n = n[:at] + n[n.find("/", at):]
                f = root / "node_modules" / n
                if f.exists(): return await r.fulfill(path=str(f), headers={"access-control-allow-origin": "*"})
            await r.abort()
        await p.route(lambda u: u.startswith("http"), serve)
    await p.goto(pathlib.Path(a.html).resolve().as_uri() + "#film")
    await p.evaluate("document.fonts.ready"); await p.wait_for_function("window.seek&&window.DURATION")
    if a.config: await p.evaluate("c=>window.configure&&window.configure(c)", json.load(open(a.config)))
    await p.evaluate("Promise.resolve(window.seek(0)).then(()=>document.fonts.ready)")
    return b, p

async def segment(pw, a, w, h, frames, out):
    b, p = await page_for(pw, a, w, h)
    ff = await asyncio.create_subprocess_exec("ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(a.fps), "-i", "-",
        "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", str(a.crf), "-preset", "veryfast", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out, stdin=asyncio.subprocess.PIPE)
    for f in frames:
        await p.evaluate("t=>Promise.resolve(window.seek(t)).then(()=>0)", f / a.fps)
        ff.stdin.write(await p.screenshot(type="jpeg", quality=92)); await ff.stdin.drain()
    ff.stdin.close(); await ff.wait(); await b.close()
    if ff.returncode: raise SystemExit("ffmpeg failed")

async def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    q.add_argument("html"); q.add_argument("out"); q.add_argument("--size", default="1920x1080"); q.add_argument("--fps", type=int, default=30)
    q.add_argument("--audio"); q.add_argument("--stills"); q.add_argument("--workers", type=int, default=2); q.add_argument("--crf", type=int, default=19)
    q.add_argument("--chrome"); q.add_argument("--config"); q.add_argument("--offline")
    a = q.parse_args(); w, h = map(int, a.size.split("x"))
    async with async_playwright() as pw:
        if a.stills:
            b, p = await page_for(pw, a, w, h)
            for t in a.stills.split(","):
                await p.evaluate("t=>Promise.resolve(window.seek(t)).then(()=>0)", float(t))
                await p.screenshot(path=f"{os.path.splitext(a.out)[0]}_{float(t):05.2f}.jpg", type="jpeg", quality=90)
            return await b.close()
        b, p = await page_for(pw, a, w, h); total = round(await p.evaluate("window.DURATION") * a.fps); await b.close()
        tmp = tempfile.mkdtemp(); n = a.workers; cut = [total * i // n for i in range(n + 1)]
        parts = [f"{tmp}/{i}.mp4" for i in range(n)]
        await asyncio.gather(*[segment(pw, a, w, h, range(cut[i], cut[i + 1]), parts[i]) for i in range(n)])
    open(f"{tmp}/l.txt", "w").write("".join(f"file '{x}'\n" for x in parts))
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/l.txt"]
    if a.audio: cmd += ["-i", a.audio, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-t", str(total / a.fps)]
    subprocess.run(cmd + ["-c:v", "copy", "-movflags", "+faststart", a.out], check=True); shutil.rmtree(tmp); print("wrote", a.out)

asyncio.run(main())
