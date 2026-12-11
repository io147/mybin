#!/data/data/com.termux/files/usr/bin/env python
'\nOCR the images below the current directory and keep only readable results.\n\nRuns Tesseract with the English and Persian models, keeps the output only when\nit looks like real words and writes <image>.txt next to the image. Existing\ntext files are skipped unless OVERWRITE is enabled; images are processed in\nparallel.\n\nUsage:\n    imagetotext\n\nExamples:\n    $ imagetotext Runs as a script (python imagetotext.py) in the directory it should act on; the module can also be imported.\n'
# Compatibility launcher: source relocated to images_graphics_fonts/imagetotext.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/imagetotext.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
