#!/data/data/com.termux/files/usr/bin/env python
'Convert .ico and .icns icon files to .jpg images.\n\nSelects the largest embedded size where available, writes a .jpg next to each input and optionally removes the original.\n'
# Compatibility launcher: source relocated to images_graphics_fonts/ico2jpg.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/ico2jpg.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
