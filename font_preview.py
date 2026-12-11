#!/data/data/com.termux/files/usr/bin/env python
'Build an HTML page that previews every font file under a folder.'
# Compatibility launcher: source relocated to images_graphics_fonts/font_preview.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/font_preview.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
