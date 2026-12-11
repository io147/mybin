#!/data/data/com.termux/files/usr/bin/env python
'\nWrap a Mermaid or SVG diagram in a self-contained HTML page. Reads the .mmd/.svg file, embeds the diagram (Mermaid loaded from its CDN, or the SVG inlined as a data URI) into a minimal HTML document and writes it next to the source with an .html suffix.\n\nUsage:\n    render_diagram FILE.mmd\n\nExamples:\n    $ render_diagram flow.mmd Runs as a script (python render_diagram.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/render_svg.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/render_svg.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
