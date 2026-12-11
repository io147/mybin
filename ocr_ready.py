#!/data/data/com.termux/files/usr/bin/env python
'\nPreprocess images so that Tesseract reads them reliably. Deskews each scan, binarises it (OpenCV, scikit-image or Pillow depending on what is installed), removes noise and writes the cleaned image next to the original, in parallel. A quick Tesseract pass decides which variant is kept.\n\nUsage:\n    ocr_ready\n\nExamples:\n    $ ocr_ready Runs as a script (python ocr_ready.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/ocr_ready.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/ocr_ready.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
