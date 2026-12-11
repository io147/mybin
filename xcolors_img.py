#!/data/data/com.termux/files/usr/bin/env python
'Count colors in an image and print them as RGB/hex.\n\nConverts the image to RGB, tallies pixel frequencies with a Counter and prints the most common colors; --brief (default) and the mutually exclusive options control the output.\n'
# Compatibility launcher: source relocated to images_graphics_fonts/xcolors_img.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/xcolors_img.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
