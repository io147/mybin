#!/data/data/com.termux/files/usr/bin/env python
'Unified PDF toolkit.\n\nConsolidates the former pdftools2.py (pypdf-based) and pdftoolz.py\n(pymupdf-based) scripts into a single CLI.  All PDF read/write/render\noperations use pymupdf; Ghostscript / qpdf are still used by ``shrink``.\n\nSubcommands\n-----------\noutline       Add a TOC to a PDF from an mdBook SUMMARY.md + print.html.\nmerge         Merge PDFs (numeric-suffix aware ordering).\nto-img        Convert PDFs to JPG images (optionally deleting sources).\nrename-pages  Rename PDFs by appending their page count.\nshrink        Shrink PDFs with Ghostscript or qpdf.\nsplit-size    Split PDFs into chunks bounded by --max-mb.\nsplit-page    Split PDFs into one file per page.\n'
# Compatibility launcher: source relocated to documents_pdf/pdftoolz.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/pdftoolz.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
