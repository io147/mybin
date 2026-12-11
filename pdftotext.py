#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the text of PDF files with a choice of backends. --backend selects pymupdf (PyMuPDF), pypdf, pdfplumber or pdfminer; pages can be joined or written one file per page with --perpage, spaces are normalised, and --password opens protected documents.\n\nUsage:\n    pdftotext FILE.pdf [more.pdf ...] [--backend pymupdf|pypdf|pdfplumber|pdfminer] [--perpage]\n\nPositional arguments:\n    pdffiles ...\n\nOptions:\n    -p, --perpage -b, --backend --password\n\nExamples:\n    $ pdftotext report.pdf --backend pypdf $ pdftotext book.pdf --perpage\n\nCommand-line script:\n    run python pdftotext.py or the pdftotext command.\n\n'
# Compatibility launcher: source relocated to documents_pdf/pdftotext.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/pdftotext.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
