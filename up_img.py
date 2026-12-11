#!/data/data/com.termux/files/usr/bin/env python
'\nUpload image from clipboard and return Markdown link.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/up_img.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/up_img.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
