#!/usr/bin/env python3
"""Turn a picture into a printed style in the page's own ink and ground.

  uv run -q --with pillow --with numpy python -I print-picture.py <mode> in.jpg out.(png|svg)
      [--ink "#1C1B18"] [--ground "#FBFAF7"] [--width 1440] [--cell 8] [--levels 4] [--gamma 1.0] [--clear 0.9]

  duotone   PNG   luminance mapped from ink to ground
  dither    SVG   4x4 ordered dither to --levels tones between ink and ground, --cell px a dot
  halftone  SVG   dots on a 45 degree grid, radius from luminance
  lines     SVG   a line screen: horizontal lines that bend with the tone, width from luminance

Tones are pre-blended hex, never opacity, since Paper drops stroke opacity. --gamma over 1 darkens
the picture. --clear snaps every tone above it to the ground, so a textured ground prints clean;
set it just under the ground's tone, since lower eats soft edges (clouds, smoke). Paper white at the edges is what makes the result sit on the page with no box, so pick a
picture whose sky is already pale. A missing or unreadable input exits non-zero.
"""
import argparse, sys
import numpy as np
from PIL import Image

def rgb(h):
    h = h.lstrip("#")
    if len(h) != 6: sys.exit(f"bad hex: {h}")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)

def hexof(c): return "#%02X%02X%02X" % tuple(int(round(v)) for v in c)

def lum(path, size, gamma, clear):
    im = Image.open(path).convert("L")
    w = size; h = max(1, round(im.height * w / im.width))
    a = np.asarray(im.resize((w, h), Image.LANCZOS), float) / 255
    lo, hi = np.percentile(a, [1, 99])
    L = np.clip((a - lo) / max(hi - lo, 1e-6), 0, 1) ** gamma
    return np.where(L >= clear, 1.0, L)

def svg(w, h, body, ground):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<rect width="{w}" height="{h}" fill="{ground}"/>{body}</svg>')

def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["duotone", "dither", "halftone", "lines"])
    p.add_argument("src"); p.add_argument("out")
    p.add_argument("--ink", default="#1C1B18"); p.add_argument("--ground", default="#FBFAF7")
    p.add_argument("--width", type=int, default=1440); p.add_argument("--cell", type=int, default=8)
    p.add_argument("--levels", type=int, default=4); p.add_argument("--gamma", type=float, default=1.0)
    p.add_argument("--clear", type=float, default=0.9)
    a = p.parse_args()
    if not a.out.endswith(".png" if a.mode == "duotone" else ".svg"):
        sys.exit("duotone writes .png; the other modes write .svg")
    if a.cell < 2 or a.levels < 2: sys.exit("--cell and --levels start at 2")
    ink, ground, W, c = rgb(a.ink), rgb(a.ground), a.width, a.cell
    if a.mode == "duotone":
        L = lum(a.src, W, a.gamma, a.clear)[..., None]
        Image.fromarray((ink + (ground - ink) * L).round().astype("uint8")).save(a.out); return
    body = []
    if a.mode == "dither":
        L = lum(a.src, W // c, a.gamma, a.clear); H, w = L.shape
        B = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
        t = np.tile(B, (H // 4 + 1, w // 4 + 1))[:H, :w]
        q = np.clip(np.floor(L * (a.levels - 1) + t), 0, a.levels - 1).astype(int)
        for k in range(a.levels - 1):
            d = []
            for y in range(H):
                x = 0
                while x < w:
                    if q[y, x] == k:
                        s = x
                        while x < w and q[y, x] == k: x += 1
                        d.append(f"M{s*c} {y*c}h{(x-s)*c}v{c}h{-(x-s)*c}z")
                    else: x += 1
            if d: body.append(f'<path fill="{hexof(ink + (ground - ink) * k / (a.levels - 1))}" d="{"".join(d)}"/>')
        W, hh = w * c, H * c
    elif a.mode == "halftone":
        L = lum(a.src, W, a.gamma, a.clear); hh = L.shape[0]; d = []
        for j in range(int(hh / c * 2) + 1):
            y = j * c / 2
            for i in range(W // c + 1):
                x = i * c + (c / 2 if j % 2 else 0)
                r = (1 - L[min(int(y), hh - 1), min(int(x), W - 1)]) ** .5 * c * .5
                if r > .35: d.append(f"M{x-r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0")
        body.append(f'<path fill="{a.ink}" d="{"".join(d)}"/>')
    else:
        L = lum(a.src, W, a.gamma, a.clear); hh = L.shape[0]; step = 3; d = []
        for y0 in np.arange(c / 2, hh, c):
            run = []
            def flush(run):
                if len(run) > 1:
                    d.append("M" + "L".join(f"{x:.0f} {y-w/2:.1f}" for x, y, w in run)
                             + "L" + "L".join(f"{x:.0f} {y+w/2:.1f}" for x, y, w in run[::-1]) + "z")
            for x in range(0, W, step):
                l = L[min(int(y0), hh - 1), x]; w = (1 - l) * c * .95
                if w > c * .06: run.append((x, y0 - (1 - l) * c * .35, w))
                else: flush(run); run = []
            flush(run)
        body.append(f'<path fill="{a.ink}" d="{"".join(d)}"/>')
    out = svg(W, hh, "".join(body), a.ground)
    open(a.out, "w").write(out)
    print(f"{a.out}: {len(out)//1024} KB, {W}x{hh}")

if __name__ == "__main__": main()
