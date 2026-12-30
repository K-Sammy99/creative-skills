#!/usr/bin/env python3
"""Remove a plain background from product photos, and keep a set of colours lined up.

cutout.py red.jpg blue.jpg green.jpg --out img            same product, same angle: one shared outline and crop
cutout.py cup.jpg lamp.jpg --out img --each               different products: every photo gets its own outline
Options: --guide blue.jpg  the photo whose outline to trust   --shadow 0.85  cut everything below this height (a floating shadow)
Writes PNG (full quality) and WEBP (for the web). Needs: pip install opencv-python pillow numpy
"""
import argparse, pathlib
import cv2, numpy as np
from PIL import Image, ImageOps
def read(p): return np.array(ImageOps.exif_transpose(Image.open(p)).convert("RGB"))[..., ::-1].copy()
def backdrop(im): k = max(4, min(im.shape[:2]) // 50); return np.median(np.concatenate([im[:k].reshape(-1, 3), im[-k:].reshape(-1, 3), im[:, :k].reshape(-1, 3), im[:, -k:].reshape(-1, 3)]), 0)
def stands_out(im): d = np.abs(im.astype(int) - backdrop(im)).max(2); return np.median(d[d > 30]) if (d > 30).any() else 0
def outline(im, floor):
    h, w = im.shape[:2]; bg = backdrop(im); d = np.abs(im.astype(int) - bg).max(2); sat = lambda a: a.max(-1).astype(int) - a.min(-1); s = sat(im) - sat(bg[None, None])
    # a shadow is darker than the backdrop but has no colour and no detail; do not mistake it for the product
    detail = cv2.GaussianBlur(np.abs(cv2.Laplacian(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.CV_32F)), (0, 0), 3); shade = (s < 14) & (detail < 2.2) & (im.min(2) > 95) & (d < 110)
    m = np.full((h, w), cv2.GC_PR_BGD, np.uint8); m[(d > 34) & ~shade] = cv2.GC_PR_FGD; m[(d > 80) & ~shade] = cv2.GC_FGD; m[d < 7] = cv2.GC_BGD
    if floor < 1: m[int(h * floor):] = cv2.GC_BGD
    if not (m == cv2.GC_FGD).any(): raise SystemExit("PROBLEM: the product is too close in colour to its background. Photograph it on grey or another colour.")
    cv2.grabCut(im, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK); a = ((m == 1) | (m == 3)).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((7, 7)))
    n, l, st, _ = cv2.connectedComponentsWithStats(a); big = st[1:, 4].max(); a = np.isin(l, [i for i in range(1, n) if st[i, 4] > big * .04]).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(1 - a)   # fill pinholes, keep real openings
    for i in range(1, n):
        if st[i, 4] < h * w * .0012: a[l == i] = 1
    a = cv2.erode(cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5))), np.ones((3, 3))) * 255; return cv2.GaussianBlur(a, (0, 0), .9)
def main():
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q.add_argument("photos", nargs="+"); q.add_argument("--out", default="img"); q.add_argument("--each", action="store_true"); q.add_argument("--guide"); q.add_argument("--shadow", type=float, default=1.0)
    a = q.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); ims = {p: read(p) for p in a.photos}; same = not a.each and len(ims) > 1
    if same and len({i.shape for i in ims.values()}) > 1: raise SystemExit("PROBLEM: the photos of one set must have the same size. Crop them alike, or use --each.")
    shared = outline(ims[a.guide] if a.guide in ims else read(a.guide) if a.guide else max(ims.values(), key=stands_out), a.shadow) if same else None
    for p, im in ims.items():
        m = shared if same else outline(im, a.shadow); ys, xs = np.where(m > 20); k = 6; box = (max(xs.min() - k, 0), max(ys.min() - k, 0), min(xs.max() + k, m.shape[1]), min(ys.max() + k, m.shape[0])); r = Image.fromarray(np.dstack([im[..., ::-1], m]), "RGBA").crop(tuple(map(int, box))); n = pathlib.Path(p).stem
        r.save(out / f"{n}.png"); r.save(out / f"{n}.webp", quality=88, method=6); print(f"{n}: {r.width}x{r.height}, {m.mean() / 2.55:.0f}% of the photo kept")
        if min(r.size) < 500: print(f"NOTE: {n} is small and may look soft on a large screen")
if __name__ == "__main__": main()
