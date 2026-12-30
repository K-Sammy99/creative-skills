#!/usr/bin/env python3
"""Photograph a website at computer, tablet and phone size, as one long picture each.

capture.py https://example.com folder     writes laptop.png, tablet.png, phone.png and header.json
Only capture a site you own or may show. Pages behind a sign-in, and anyone's private details, stay out of the film.
Needs: pip install playwright pillow, and Chrome or Chromium.
If this computer cannot reach the site, take the screenshots by hand (browser tools, or a phone) and use those files.
"""
import asyncio, json, pathlib, shutil, sys
SIZES = {"laptop": (1440, 900, 1.5, False), "tablet": (820, 1100, 1.5, True), "phone": (390, 844, 2, True)}
async def main(url, out):
    from playwright.async_api import async_playwright
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True); info = {}
    exe = next((x for x in map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome")) if x), None)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=exe)
        for name, (w, h, k, touch) in SIZES.items():
            c = await b.new_context(viewport={"width": w, "height": h}, device_scale_factor=k, is_mobile=touch, has_touch=touch, reduced_motion="reduce"); q = await c.new_page()
            try: await q.goto(url, wait_until="networkidle", timeout=45000)
            except Exception as e: raise SystemExit(f"PROBLEM: cannot open {url}: {str(e).splitlines()[0]}")
            # scroll once so pictures that load late are there
            await q.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=innerHeight*.8){scrollTo(0,y);await new Promise(r=>setTimeout(r,250))}scrollTo(0,0);await new Promise(r=>setTimeout(r,400))}")
            wide = await q.evaluate("document.documentElement.scrollWidth-innerWidth"); head = await q.evaluate("(()=>{const e=[...document.querySelectorAll('header,nav')].find(e=>['fixed','sticky'].includes(getComputedStyle(e).position));return e?Math.round(e.getBoundingClientRect().height):0})()")
            await q.screenshot(path=out / f"{name}.png", full_page=True, clip=None); info[name] = {"header": round(head * k)}
            if wide > 2: print(f"NOTE: at {name} size the page is {wide} px wider than the screen. Tell the owner; it needs fixing before the film.")
            await c.close()
        await b.close()
    (out / "header.json").write_text(json.dumps(info)); print("wrote", ", ".join(f"{n}.png" for n in SIZES))
if __name__ == "__main__":
    if len(sys.argv) != 3: raise SystemExit(__doc__)
    asyncio.run(main(*sys.argv[1:]))
