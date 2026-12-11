#!/data/data/com.termux/files/usr/bin/env python
'\nExtract on-screen text from a video using Tesseract OCR.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/vid2text.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/vid2text.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
