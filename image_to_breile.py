#!/data/data/com.termux/files/usr/bin/env python
'\nConvert an image to Unicode Braille art and render the same dots to PNG.\n\nRequires Pillow: pip install Pillow Run: python image_to_braille.py input.jpg -o output.png --text output.txt\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/image_to_breile.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/image_to_breile.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
