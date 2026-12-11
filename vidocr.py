#!/data/data/com.termux/files/usr/bin/env python
'\nExtract burned-in subtitles from a video using OCR.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/vidocr.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/vidocr.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
