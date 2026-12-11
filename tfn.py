#!/data/data/com.termux/files/usr/bin/env python
'\nRename font files based on their internal metadata.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/tfn.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/tfn.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
