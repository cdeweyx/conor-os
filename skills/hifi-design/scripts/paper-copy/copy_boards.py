"""Copy artboards between Paper files (a split, a Final move, superseded copies). Env: SRC_FILE, DST_FILE,
NAME_SUFFIX (e.g. " (superseded)"), STATE (state file name), IDS_OK=1 to allow a truncated artboard list.

Run: python3 -I copy_boards.py <src-page> <dst-page> [srcId ...]       copy the listed artboards (all on the page if none)
     python3 -I copy_boards.py recopy <srcId>                           delete the copy of one artboard and copy again
State: state.json maps source artboard id -> {"new": id, "name": ...}; artboards already in it are skipped.

Per artboard:
  1. get_computed_styles (artboard frame styles, height mode), get_jsx with node ids, get_tree_summary
     (layer names, recursed past depth 10).
  2. Ids in the JSX become layer-name="<source layer name>", then jsx2html.py turns it into HTML parts,
     one per top-level child.
  3. create_artboard with the source's frame styles, then one write_html per top-level child; a child over
     LIMIT chars is written as an empty shell and its children are inserted one call each (recursively).
  4. update_styles left/top to the source position and height to the source's mode (px, fit-content or auto).
Every Paper response is checked for the "file is too large" warning on the new file (paper.TooLarge).
"""
import html as htmlmod
import json
import os
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from paper import call  # noqa: E402

OLD = os.environ["SRC_FILE"]
NEW = os.environ["DST_FILE"]
SUFFIX = os.environ.get("NAME_SUFFIX", "")
CONVERTER = str(HERE / "jsx2html.py")  # keeps the spaces JSX drops around inline values
STATE = HERE / os.environ.get("STATE", "state.json")
LIMIT = 40000
LOG = HERE / "copy.log"


def body(text):
    """Strip the file header JSON (and the old file's warning line) from a tool response. The header is
    decoded rather than matched, since Paper has sent it both pretty-printed and on one line."""
    _, end = json.JSONDecoder().raw_decode(text)
    rest = text[end:].lstrip("\n")
    if rest.startswith("Warning:"):
        rest = rest[rest.index("\n") + 1:]
    return rest


def jbody(text):
    return json.loads(body(text))


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    with open(LOG, "a") as f:
        f.write(s + "\n")


def load_state():
    return json.loads(STATE.read_text()) if STATE.exists() else {}


def save_state(st):
    STATE.write_text(json.dumps(st, indent=1, ensure_ascii=False))


# Node ids: a prefix, a dash and a number until December 2026, then bare ("a1ZYA"); match both.
NID = r"[A-Za-z0-9]+(?:-\d+)?"
LINE = re.compile(r'^(\s*)(\w+) "(.*)" \((' + NID + r')\) ')


def ids_to_layer_names(jsx, names, src_id):
    """Swap each node id for its layer name. Stop when no names parsed, since every
    layer would copy as a generic Frame or Text. An id the markup points at (an SVG
    gradient's url(#g1) or href="#g1") isn't a node id, so it stays."""
    if not names:
        raise RuntimeError(f"{src_id}: no layer names parsed; the tree-summary line or node id format drifted")

    def rename(m):
        nid = m.group(1)
        if nid in names:
            return f' layer-name="{htmlmod.escape(names[nid], quote=True)}"'
        if re.search(r'(?:url\(#|href="#)' + re.escape(nid) + r'[)"]', jsx):
            return m.group(0)
        return ""

    return re.sub(r' id="(' + NID + r')"', rename, jsx)


def names_of(node_id, out):
    """Fill out[id] = layer name for the whole subtree, recursing where depth 10 truncates."""
    s = jbody(call("get_tree_summary", {"fileId": OLD, "nodeIds": [node_id], "depth": 10}))["summaries"][0]["summary"]
    lines = s.split("\n")
    prev = None
    for ln in lines:
        m = LINE.match(ln)
        if m:
            out[m.group(4)] = m.group(3)
            prev = m.group(4)
        elif ln.strip().startswith("...") and "children" in ln and prev:
            if prev != node_id:
                names_of(prev, out)
    return out


def kebab(k):
    v = {"MozOsxFontSmoothing": "-moz-osx-font-smoothing", "WebkitFontSmoothing": "-webkit-font-smoothing"}
    return v.get(k) or re.sub(r"[A-Z]", lambda m: "-" + m.group().lower(), k)


def root_style(jsx):
    m = re.search(r"style=\{\{(.*?)\}\}", jsx, flags=re.S)
    parts = re.findall(r"(\w+):\s*('(?:[^'\\]|\\.)*'|[-\d.]+)", m.group(1))
    return {k: (v[1:-1] if v.startswith("'") else v) for k, v in parts}


class Kids(HTMLParser):
    """Find the end of the outer element's start tag and the spans of its direct child elements."""
    VOID = {"img", "br", "hr", "input", "path", "circle", "rect", "line", "polyline", "polygon", "ellipse", "stop"}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.depth = 0
        self.kids = []
        self.open_end = None
        self.text_direct = False

    def handle_starttag(self, tag, attrs):
        if self.depth == 1:
            self.kids.append(self.getpos())
        if self.depth == 0 and self.open_end is None:
            self.open_end = (self.getpos(), self.get_starttag_text())
        if tag not in self.VOID:
            self.depth += 1

    def handle_startendtag(self, tag, attrs):
        if self.depth == 1:
            self.kids.append(self.getpos())

    def handle_endtag(self, tag):
        if tag not in self.VOID:
            self.depth -= 1

    def handle_data(self, data):
        if self.depth == 1 and data.strip():
            self.text_direct = True


def offset(src, pos):
    line, col = pos
    lines = src.split("\n")
    return sum(len(x) + 1 for x in lines[:line - 1]) + col


def write_part(target, part, stats):
    """write_html one element; split it when over LIMIT and it holds only element children."""
    part = part.strip()
    tag = re.match(r"<(\w+)", part).group(1)
    if len(part) > LIMIT and tag == "div":
        k = Kids()
        k.feed(part)
        if k.kids and not k.text_direct:
            start_tag = k.open_end[1]
            close = part.rfind("</")
            # write_html prunes a frame with nothing visible in it, and an empty div becomes a Rectangle,
            # so the shell carries a filled 1px absolute placeholder, deleted once the real children are in.
            ph = ('<div layer-name="__placeholder__" style="position: absolute; left: 0px; top: 0px; '
                  'width: 1px; height: 1px; background-color: #000000"></div>')
            shell = start_tag + ph + part[close:]
            r = jbody(call("write_html", {"fileId": NEW, "targetNodeId": target, "mode": "insert-children", "html": shell}))
            stats["calls"] += 1
            if len(r["createdNodes"]) < 2 or r["createdNodes"][0]["component"] != "Frame":
                raise RuntimeError(f"shell not created: {shell[:600]} -> {r}")
            new_id, ph_id = r["createdNodes"][0]["id"], r["createdNodes"][1]["id"]
            idx = [offset(part, p) for p in k.kids] + [close]
            for i in range(len(k.kids)):
                write_part(new_id, part[idx[i]:idx[i + 1]], stats)
            call("delete_nodes", {"fileId": NEW, "nodeIds": [ph_id]})
            stats["split"] += 1
            return
    call("write_html", {"fileId": NEW, "targetNodeId": target, "mode": "insert-children", "html": part})
    stats["calls"] += 1


SKIP = {"position", "left", "top", "right", "bottom", "height", "width"}


def copy_one(src_id, info, dst_page, st):
    name = info["name"] + SUFFIX
    cs = jbody(call("get_computed_styles", {"fileId": OLD, "nodeIds": [src_id]}))["styles"][src_id]
    jsx = body(call("get_jsx", {"fileId": OLD, "nodeId": src_id})).strip()  # ids print by default since December 2026; includeNodeIds is now rejected
    names = names_of(src_id, {})

    jsx2 = ids_to_layer_names(jsx, names, src_id)
    with tempfile.TemporaryDirectory() as td:
        Path(td, "in.jsx").write_text(jsx2)
        subprocess.run([sys.executable, "-I", CONVERTER, f"{td}/in.jsx", f"{td}/out"], check=True,
                       capture_output=True, text=True)
        parts = []
        i = 0
        while Path(td, "out", f"part-{i}.html").exists():
            parts.append(Path(td, "out", f"part-{i}.html").read_text())
            i += 1
        full = Path(td, "out", "full.html").read_text()
        (HERE / "html").mkdir(exist_ok=True)
        (HERE / "html" / f"{src_id}.html").write_text(full)

    styles = {}
    for k, v in root_style(jsx).items():
        if k not in SKIP:
            styles[k] = v
    for k, v in cs.items():
        if k not in SKIP:
            styles[k] = v
    # A flex root that leaves flexDirection at its default (row) comes back without it, and create_artboard
    # then defaults to column; say row explicitly.
    if styles.get("display") == "flex" and "flexDirection" not in styles:
        styles["flexDirection"] = "row"
    w = info["width"]
    h = info["height"]
    styles["width"] = f"{round(w)}px"
    styles["height"] = f"{round(h)}px" if h else "900px"
    r = jbody(call("create_artboard", {"fileId": NEW, "pageId": dst_page, "name": name, "styles": styles}))
    new_id = r["id"]
    st[src_id] = {"new": new_id, "name": name, "done": False}
    save_state(st)

    stats = {"calls": 0, "split": 0}
    for p in parts:
        write_part(new_id, p, stats)

    hmode = cs.get("height")
    if hmode is None:
        hval = "auto"
    elif hmode == "fit-content":
        hval = "fit-content"
    else:
        hval = hmode
    upd = {"left": cs.get("left", f"{info['worldX']}px"), "top": cs.get("top", f"{info['worldY']}px"), "height": hval}
    call("update_styles", {"fileId": NEW, "updates": [{"nodeIds": [new_id], "styles": upd}]})
    st[src_id].update({"done": True, "parts": len(parts), "calls": stats["calls"], "split": stats["split"],
                       "height": hval, "nodes_src": len(names)})
    save_state(st)
    log(f"copied {src_id} -> {new_id} {name!r} parts={len(parts)} calls={stats['calls']} split={stats['split']} h={hval} nodes={len(names)}")


def artboards(page):
    j = jbody(call("get_basic_info", {"fileId": OLD, "pageId": page}))
    assert not j.get("truncated") or os.environ.get("IDS_OK"), "truncated"
    return j["artboards"]


def main():
    st = load_state()
    if sys.argv[1] == "recopy":
        sid = sys.argv[2]
        page = st[sid]["src_page"]
        if st.get(sid, {}).get("new"):
            call("delete_nodes", {"fileId": NEW, "nodeIds": [st[sid]["new"]]})
            del st[sid]
            save_state(st)
        dst = os.environ["DST_PAGE"]
        info = next(a for a in artboards(page) if a["id"] == sid)
        copy_one(sid, info, dst, st)
        st[sid]["src_page"] = page
        save_state(st)
        return
    src_page, dst_page = sys.argv[1], sys.argv[2]
    want = set(sys.argv[3:])
    for a in artboards(src_page):
        if want and a["id"] not in want:
            continue
        if st.get(a["id"], {}).get("done"):
            continue
        if a["id"] in st and st[a["id"]].get("new"):  # half-done: remove and redo
            call("delete_nodes", {"fileId": NEW, "nodeIds": [st[a["id"]]["new"]]})
        copy_one(a["id"], a, dst_page, st)
        st[a["id"]]["src_page"] = src_page
        save_state(st)


if __name__ == "__main__":
    main()
