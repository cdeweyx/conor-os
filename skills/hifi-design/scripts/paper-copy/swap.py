"""Swap a Final board's hero for the picked hero from an Explorations file, and set the sections' top padding.

Run: SRC_FILE=<explorations> DST_FILE=<final> python3 -I swap.py <srcHero> <dstHero> [<dstSections> <paddingTop>]
Converts the source hero's JSX (ids -> layer names) to HTML and write_html replaces the target hero.
"""
import html as htmlmod, json, re, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from paper import call
from copy_boards import body, jbody, names_of, OLD, NEW, CONVERTER

src, dst = sys.argv[1], sys.argv[2]
jsx = body(call("get_jsx", {"fileId": OLD, "nodeId": src, "includeNodeIds": True})).strip()
names = names_of(src, {})
jsx2 = re.sub(r' id="([A-Za-z0-9]+-\d+)"',
              lambda m: f' layer-name="{htmlmod.escape(names[m.group(1)], quote=True)}"' if m.group(1) in names else "", jsx)
with tempfile.TemporaryDirectory() as td:
    Path(td, "in.jsx").write_text("<div>" + jsx2 + "</div>")
    subprocess.run([sys.executable, "-I", CONVERTER, f"{td}/in.jsx", f"{td}/out"], check=True, capture_output=True, text=True)
    part = Path(td, "out", "part-0.html").read_text()
(HERE / "html").mkdir(exist_ok=True)
(HERE / "html" / f"hero-{src}.html").write_text(part)
r = jbody(call("write_html", {"fileId": NEW, "targetNodeId": dst, "mode": "replace", "html": part}))
new = r["createdNodes"][0]
print("hero", src, "->", new["id"], new.get("name"), "nodes", len(r["createdNodes"]), "src nodes", len(names))
if len(sys.argv) > 4:
    call("update_styles", {"fileId": NEW, "updates": [{"nodeIds": [sys.argv[3]], "styles": {"paddingTop": sys.argv[4]}}]})
    print("sections", sys.argv[3], "paddingTop", sys.argv[4])
json.dump({"src": src, "dst": dst, "new": new["id"]}, open(HERE / f"swap-{dst}.json", "w"))
