#!/data/data/com.termux/files/usr/bin/env python
'\nConvert an SVG file to PNG with CairoSVG. Writes the .png next to the source and, with -r, deletes the original SVG.\n\nUsage:\n    svg2png FILE.svg [-r]\n\nExamples:\n    $ svg2png logo.svg Runs as a script (python svg2png.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/svg2png.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/svg2png.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
