#!/data/data/com.termux/files/usr/bin/env python
'\nConvert the PNG/WebP/BMP/TIFF/GIF images below the current directory to JPEG. Flattens the transparency on white, saves each image as a quality-70 .jpg next to the original and deletes the source; existing .jpg targets are skipped and the run ends with the converted/error counts.\n\nUsage:\n    to_jpg\n\nExamples:\n    $ to_jpg Destructive: the original images are removed after conversion, so back them up first.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/to_jpg.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/to_jpg.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
