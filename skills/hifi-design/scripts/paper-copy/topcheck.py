"""Export a Final board and its source board at 1x and diff the source's height from the top (after swap.py).
Env: SRC_FILE, DST_FILE, SRC_PAGE, DST_PAGE. Retry the export when it fails: re-hosted images load late.
Run: python3 -I topcheck.py export <finalId> <srcId>   then   <venv>/python -I topcheck.py compare <finalId> <srcId>"""
import json, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE / "px-top"; OUT.mkdir(exist_ok=True)
import os
F, E = os.environ["DST_FILE"], os.environ["SRC_FILE"]  # Final (the board), the source file
mode, fid, sid = sys.argv[1:4]
if mode == "export":
    sys.path.insert(0, str(HERE))
    from paper import call
    from copy_boards import body
    for f, n, page, tag in [(F, fid, os.environ["DST_PAGE"], "final"), (E, sid, os.environ["SRC_PAGE"], "src")]:
        j = json.loads(body(call("export", {"fileId": f, "pageId": page, "nodes": {n: [{"format": "png", "scale": "1x"}]}})))
        shutil.move(j["exports"][0]["filePath"], OUT / f"{tag}-{n}.png")
else:
    from PIL import Image, ImageChops
    a = Image.open(OUT / f"final-{fid}.png").convert("RGB"); b = Image.open(OUT / f"src-{sid}.png").convert("RGB")
    h = min(a.height, b.height); w = min(a.width, b.width)
    a, b = a.crop((0, 0, w, h)), b.crop((0, 0, w, h))
    d = ImageChops.difference(a, b)
    px = list(d.getdata()); n = len(px)
    big = sum(1 for p in px if max(p) > 16)
    print(fid, sid, "sizes", a.size, "mad", round(sum(map(sum, px)) / (n * 3), 4), "gt16%", round(100 * big / n, 4), "bbox", d.getbbox())
    if big:
        d.point(lambda x: 255 if x > 16 else 0).save(OUT / f"diff-{fid}.png")
