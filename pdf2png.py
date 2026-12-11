#!/data/data/com.termux/files/usr/bin/env python
"\nRender a PDF to PNG files with pdftoppm. Calls poppler's pdftoppm for the given file at the requested dpi (200 by default), writes the images into the output directory (named after the PDF when omitted) and renumbers them as <name>_page_NNN.png.\n\nUsage:\n    pdf2png FILE.pdf [OUTPUT_DIR] [DPI]\n\nExamples:\n    $ pdf2png report.pdf pages/ 150 Runs as a script (python pdf2png.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to images_graphics_fonts/pdf2png.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/pdf2png.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
