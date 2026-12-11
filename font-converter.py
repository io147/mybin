#!/data/data/com.termux/files/usr/bin/env python
'Convert font files in the current directory to WOFF, WOFF2, or TTF.\n\nUsage:\n    python fontconv.py -t woff\n    python fontconv.py -t woff2 --keep\n    python fontconv.py -t ttf\n'
# Compatibility launcher: source relocated to images_graphics_fonts/font-converter.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/font-converter.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
