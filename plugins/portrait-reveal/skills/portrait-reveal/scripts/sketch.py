"""Turn a portrait photo into an ink sketch and the order in which a hand would draw it. Needs opencv-python."""
import json
import numpy as np

def make(photo, tmp, cfg):
    try: import cv2
    except ImportError: raise SystemExit("PROBLEM: this look needs OpenCV: pip install opencv-python")
    w, h = map(int, cfg.get("size", "1080x1920").split("x")); W = 720; H = round(W * h / w)
    im = cv2.imread(str(photo)); m = cfg["media"][0]; fx, fy = m["focus"]; ih, iw = im.shape[:2]; zoom = float(cfg.get("zoom", 1))
    ar = W / H; cw = min(iw, ih * ar) / zoom; ch = cw / ar; x0 = np.clip(fx * iw - cw / 2, 0, iw - cw); y0 = np.clip(fy * ih - ch * .45, 0, ih - ch)
    crop = cv2.resize(im[int(y0):int(y0 + ch), int(x0):int(x0 + cw)], (W, H), interpolation=cv2.INTER_AREA if cw > W else cv2.INTER_CUBIC)
    full = cv2.resize(im[int(y0):int(y0 + ch), int(x0):int(x0 + cw)], (w, h), interpolation=cv2.INTER_CUBIC); cv2.imwrite(str(tmp / "portrait.jpg"), full, [1, 94])
    # keep the person, quieten the background
    keep = np.ones((H, W), np.float32); fw = .22 if not m.get("face") else .2
    if cfg.get("background", "clear") == "clear":
        s = 4; small = cv2.resize(crop, (W // s, H // s)); mask = np.full(small.shape[:2], cv2.GC_PR_BGD, np.uint8); sh, sw = mask.shape; cx, cy = int(np.clip((fx * iw - x0) / cw, 0, 1) * sw), int(np.clip((fy * ih - y0) / ch, 0, 1) * sh)
        cv2.ellipse(mask, (cx, cy), (int(sw * .36), int(sw * .5)), 0, 0, 360, cv2.GC_PR_FGD, -1); cv2.rectangle(mask, (int(sw * .08), min(sh - 1, cy + int(sw * .5))), (int(sw * .92), sh), cv2.GC_PR_FGD, -1); cv2.ellipse(mask, (cx, cy), (int(sw * .17), int(sw * .24)), 0, 0, 360, cv2.GC_FGD, -1); mask[:, :2] = mask[:, -2:] = mask[:2] = cv2.GC_BGD
        cv2.grabCut(small, mask, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); fg = np.isin(mask, (1, 3)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(fg)
        if n > 1: fg = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
        fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((9, 9))); part = fg.mean()
        if .08 < part < .92: keep = cv2.GaussianBlur(cv2.dilate(cv2.resize(fg.astype(np.float32), (W, H)), np.ones((9, 9))), (0, 0), 4)
        else: print("NOTE: could not separate the person from the background, so the whole photo is sketched")
    g = cv2.cvtColor(cv2.bilateralFilter(crop, 9, 40, 9), cv2.COLOR_BGR2GRAY); g = cv2.createCLAHE(2.2, (6, 6)).apply(g).astype(np.float32) / 255
    d = cv2.GaussianBlur(g, (0, 0), 1.1) - .985 * cv2.GaussianBlur(g, (0, 0), 2.6); ink = np.clip(1 - np.where(d > .004, 1, 1 + np.tanh(38 * (d - .004))), 0, 1)
    tone = np.clip((.42 - cv2.GaussianBlur(g, (0, 0), 3)) * 2.4, 0, 1); yy, xx = np.mgrid[:H, :W].astype(np.float32); rng = np.random.default_rng(3)
    soft = lambda k, a: (lambda q: a * (q - q.mean()) / (q.std() + 1e-6))(cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), k))
    lines = lambda ang, gap, k: np.clip((np.cos(((xx * np.cos(ang) + yy * np.sin(ang)) + soft(28, 2.2)) * 2 * np.pi / gap) + soft(5, .35) - (1 - k)) * 2.2, 0, 1)
    hatch = np.maximum(lines(.8, 8.5, tone * .95) * .62, lines(2.2, 9.5, np.clip(tone - .45, 0, 1) * 1.2) * .5) * (tone > .06); ink = np.maximum(ink, hatch) * keep
    rgba = np.zeros((H, W, 4), np.uint8); rgba[..., :3] = (38, 32, 30); rgba[..., 3] = np.clip(ink * 255, 0, 255); cv2.imwrite(str(tmp / "ink.png"), rgba)
    # strokes: outlines joined top to bottom, longest first inside each band
    e = ((ink > .42) * 255).astype(np.uint8); cs, _ = cv2.findContours(e, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE); cs = [c[:, 0][::5] for c in cs if len(c) > 45]; cs.sort(key=lambda c: -len(c)); cs = cs[:420]
    band = H / 9; order = []; pos = np.array([W * .2, 0.]); left = sorted(cs, key=lambda c: c[:, 1].mean() // band)
    while left:
        b = left[0][:, 1].mean() // band; pool = [i for i, c in enumerate(left) if c[:, 1].mean() // band == b]; i = min(pool, key=lambda i: min(np.hypot(*(left[i][0] - pos)), np.hypot(*(left[i][-1] - pos)))); c = left.pop(i)
        if np.hypot(*(c[-1] - pos)) < np.hypot(*(c[0] - pos)): c = c[::-1]
        order.append(c.tolist()); pos = np.array(c[-1], float)
    (tmp / "strokes.json").write_text(json.dumps({"w": W, "h": H, "s": order}))
