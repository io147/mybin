#!/data/data/com.termux/files/usr/bin/env python
'\nOCR every page of a PDF and print the extracted text. Opens the document with PyMuPDF, renders each page through its OCR text page (English, 300 dpi) in a pool of four workers and joins the page texts with newlines.\n\nUsage:\n    ocrpdf FILE.pdf\n\nExamples:\n    $ ocrpdf scan.pdf > scan.txt Runs as a script (python ocrpdf.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to documents_pdf/ocrpdf.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/ocrpdf.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
