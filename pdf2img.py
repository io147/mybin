#!/data/data/com.termux/files/usr/bin/env python
'\nRender the PDFs below the current directory to JPEG pages. Converts each page at 300 dpi into output_jpgs/<name>/<name>_page_N.jpg with PyMuPDF and deletes the original PDF after a successful conversion; failed conversions keep their sources and are counted in the summary.\n\nUsage:\n    pdf2img\n\nExamples:\n    $ pdf2img Deletes each PDF once all of its pages were written.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/pdf2img.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/pdf2img.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
