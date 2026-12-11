#!/data/data/com.termux/files/usr/bin/env python
'\nOCR images and collect the extracted text per image. Converts each image with pytesseract, filters the lines that contain plausible words and reports the text it found. Files are processed in a pool; the work is independent of the tesseract CLI.\n\nUsage:\n    img2txt [images ...]\n\nExamples:\n    $ img2txt scan.png Runs as a script (python img2txt.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/img2txt.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/img2txt.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
