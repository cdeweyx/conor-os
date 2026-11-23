"""Step 4: export source and copy at 1x PNG and compare with Pillow.

Run (any Python with the Paper client):  python3 -I pixcheck.py export [srcId ...]
       (Pillow venv):                   <venv>/python -I pixcheck.py compare
export: for every done artboard in state.json (or the listed ones), exports the source from the old file
        and the copy from the new file, ten nodes per call, moving each PNG out of the Downloads folder into
        px/src/<srcId>.png and px/new/<srcId>.png right away (both share the artboard name).
compare: writes px/results.json with size match, mean abs diff (0-255, over RGBA), share of pixels that
        differ by more than 16 on any channel, and a diff bbox; saves px/diff/<srcId>.png for failures.
"""
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
import os
PX = HERE / os.environ.get("PXDIR", "px")
for d in ("src", "new", "diff"):
    (PX / d).mkdir(parents=True, exist_ok=True)


def do_export(ids):
    sys.path.insert(0, str(HERE))
    from paper import call
    from copy_boards import body
    import os
    OLD, NEWF = os.environ["SRC_FILE"], os.environ["DST_FILE"]
    SP, DP = os.environ["SRC_PAGE"], os.environ["DST_PAGE"]
    st = json.loads((HERE / os.environ.get("STATE", "state.json")).read_text())
    ids = ids or [k for k, v in st.items() if v.get("done")]
    for side in ("src", "new"):
        fid = OLD if side == "src" else NEWF
        for i in range(0, len(ids), 10):
            chunk = ids[i:i + 10]
            for sid in chunk:  # one node per call: shared names would collide in the Downloads folder
                nid = sid if side == "src" else st[sid]["new"]
                page = SP if side == "src" else DP
                r = call("export", {"fileId": fid, "pageId": page, "nodes": {nid: [{"format": "png", "scale": "1x"}]}})
                j = json.loads(body(r))
                for e in j["exports"]:
                    shutil.move(e["filePath"], PX / side / f"{sid}.png")
                print(side, sid, flush=True)


def do_compare():
    import os
    from PIL import Image, ImageChops
    st = json.loads((HERE / os.environ.get("STATE", "state.json")).read_text())
    res = {}
    for sid, v in st.items():
        a, b = PX / "src" / f"{sid}.png", PX / "new" / f"{sid}.png"
        if not (a.exists() and b.exists()):
            continue
        ia, ib = Image.open(a).convert("RGBA"), Image.open(b).convert("RGBA")
        r = {"name": v["name"], "src_size": ia.size, "new_size": ib.size}
        if ia.size != ib.size:
            r["size_match"] = False
            w, h = min(ia.width, ib.width), min(ia.height, ib.height)
            ia, ib = ia.crop((0, 0, w, h)), ib.crop((0, 0, w, h))
        else:
            r["size_match"] = True
        d = ImageChops.difference(ia, ib)
        px = list(d.get_flattened_data()) if hasattr(d, "get_flattened_data") else list(d.getdata())
        n = len(px)
        r["mad"] = round(sum(sum(p) for p in px) / (n * 4), 4)
        big = sum(1 for p in px if max(p) > 16)
        r["pct_px_gt16"] = round(100 * big / n, 4)
        r["bbox"] = d.convert("RGB").getbbox()
        if not r["size_match"] or r["pct_px_gt16"] > 0.01:
            m = d.convert("L").point(lambda x: 255 if x > 16 else 0)
            m.save(PX / "diff" / f"{sid}.png")
        res[sid] = r
    (PX / "results.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
    for sid, r in res.items():
        flag = "OK " if r["size_match"] and r["pct_px_gt16"] <= 0.01 else "BAD"
        print(flag, sid, r["name"], r["src_size"], r["new_size"], "mad", r["mad"], "gt16%", r["pct_px_gt16"], r["bbox"])


if __name__ == "__main__":
    if sys.argv[1] == "export":
        do_export(sys.argv[2:])
    else:
        do_compare()
