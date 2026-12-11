#!/data/data/com.termux/files/usr/bin/env python
'\nFind visually duplicate images with perceptual hashing and keep the largest copy. Computes the imagehash pHash of every JPEG/PNG/WebP/TIFF below the current directory, groups the images whose hashes match, keeps the one with the most pixels and deletes the rest. DRY_RUN is on by default, so only the report is printed until it is turned off.\n\nUsage:\n    image_deduper\n\nExamples:\n    $ image_deduper Runs as a script (python image_deduper.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/image_deduper.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/image_deduper.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
