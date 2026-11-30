# Paper copy scripts

Scripted copies between Paper files over Paper Desktop's local MCP server (`paper.py`, 127.0.0.1:29979). Every call checks the response for the file-size warning and stops. Run each with `python3 -I`; the pixel checks need Pillow, so run their compare step from a venv kept in `.context/`.

- `copy_boards.py <src-page> <dst-page> [ids]`: whole artboards, one `write_html` per top-level child, oversized children split with a 1px placeholder shell. For a file split, a Final move, or superseded copies (`NAME_SUFFIX=" (superseded)"`).
- `swap.py <srcNode> <dstNode> [<sectionsNode> <paddingTop>]`: replaces one element (a hero) on a board in another file, keeping layer names, and optionally resets the next block's top padding.
- `pixcheck.py export|compare`: every copied board against its source, from the state file.
- `topcheck.py export|compare <board> <source>`: a swapped board's top against its source board's height.
- `jsx2html.py`: the converter the others call. It keeps the spaces JSX drops around inline values.

Env: `SRC_FILE`, `DST_FILE`, `SRC_PAGE`, `DST_PAGE`, and `PAPER_READONLY_FILE` for a source file whose size warning is expected.

Run state (`STATE`, `PXDIR`) resolves beside the scripts unless it's an absolute path, so point both at the project workspace's `.context` (`STATE=/abs/.context/paper-copy/state.json`); the live checkout is `~/.claude/skills` and shouldn't collect run files. `html/` and `copy.log` still land here and are gitignored.
