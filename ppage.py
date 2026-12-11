#!/data/data/com.termux/files/usr/bin/env python
'\nSplit PDFs into one file per page, or extract their text page by page. Uses PyMuPDF on the PDFs named on the command line (or below the current directory) and writes the pages concurrently; -t writes the per-page text instead of single-page PDFs.\n\nUsage:\n    ppage [pdfs ...] [-t]\n\nExamples:\n    $ ppage book.pdf $ ppage book.pdf -t Runs as a script (python ppage.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/ppage.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/ppage.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
