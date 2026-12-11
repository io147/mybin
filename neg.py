#!/data/data/com.termux/files/usr/bin/env python
'\nInvert the colours of image files in place. Negates the RGB channels while keeping the alpha channel and the EXIF/ICC/DPI metadata, and replaces each file atomically (JPEG saved at quality 95). Files it cannot decode are reported and the exit status becomes 1.\n\nUsage:\n    neg IMAGE [IMAGE ...]\n\nExamples:\n    $ neg photo.jpg scan.png Runs as a script (python neg.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/neg.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/neg.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
