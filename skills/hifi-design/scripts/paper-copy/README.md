# Paper copy scripts

Scripted copies between Paper files over Paper Desktop's local MCP server (`paper.py`, 127.0.0.1:29979). Every call checks the response for the file-size warning and stops. Run each with `python3 -I`; the pixel checks need Pillow, so run their compare step from a venv kept in `.context/`.

- `copy_boards.py <src-page> <dst-page> [ids]`: whole artboards, one `write_html` per top-level child, oversized children split with a 1px placeholder shell. For a file split, a Final move, or superseded copies (`NAME_SUFFIX=" (superseded)"`).
- `swap.py <srcNode> <dstNode> [<sectionsNode> <paddingTop>]`: replaces one element (a hero) on a board in another file, keeping layer names, and optionally resets the next block's top padding.
- `pixcheck.py export|compare`: every copied board against its source, from the state file.
- `topcheck.py export|compare <board> <source>`: a swapped board's top against its source board's height.
- `jsx2html.py`: the converter the others call. It keeps the spaces JSX drops around inline values.

`copy_boards.py` drops a layer name with a newline in it, and a page past 100 artboards needs its own listing (`paper-loop.md`, Tool sequences).

A board restores from files alone: save its `get_jsx` plus meta (frame computed styles and height mode, size, position, the full tree summary) and answer `copy_boards.copy_one`'s live reads from them. Proven at 0 px, a photo aside (it resamples).

Paper's response shapes drift: in December 2026 the file header went to one line and `get_tree_summary` and `get_node_info` moved to `nodeIds` arrays. When a call breaks, probe it with `python3 -I paper.py <tool> '<json args>'` on a file you only read, and fix the script here, never with a shim in the project, so the next product gets the fix too. Later that month node ids went from a prefix, a dash and a number to bare `a1ZYA`, so the id pattern matched nothing and every copied layer came out as a generic Frame or Text. `NID` in `copy_boards.py` now matches both, and `ids_to_layer_names` stops the copy when a board parses no layer names, so the next id change fails loudly instead of copying nameless layers. It keeps any id the markup points at (an SVG gradient's `url(#g1)`), since a bare id looks like a node id. Later still, `get_jsx` started rejecting `includeNodeIds` and printing ids by default, so both scripts dropped the flag.

Env: `SRC_FILE`, `DST_FILE`, `SRC_PAGE`, `DST_PAGE`, and `PAPER_READONLY_FILE` for a source file whose size warning is expected.

Run state (`STATE`, `PXDIR`) resolves beside the scripts unless it's an absolute path, so point both at the project workspace's `.context` (`STATE=/abs/.context/paper-copy/state.json`); the live checkout is `~/.claude/skills` and shouldn't collect run files. `html/` and `copy.log` still land here and are gitignored.
