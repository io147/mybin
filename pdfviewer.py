#!/data/data/com.termux/files/usr/bin/env python
"ptv - a page-by-page PDF text viewer for the terminal.\n\nExtracts a PDF's text with pdfminer.six and shows it one page at a time.\nPage Up / Page Down scroll a long page first, then move to the previous /\nnext page.  When stdout is not a TTY the whole document is printed instead,\nso the script also works as a plain text extractor.\n\nKeys:\n    PgDn / Space / f / J    scroll down, then next page\n    PgUp / b / K            scroll up, then previous page\n    j / Down / Enter        scroll one line down\n    k / Up                  scroll one line up\n    n / Right               next page\n    p / N / Left            previous page\n    g / Home                first page\n    G / End                 last page\n    0                       top of the current page\n    q / Esc / Ctrl-C        quit\n\nUsage:\n    python ptv.py FILE.pdf [-p PAGE]\n"
# Compatibility launcher: source relocated to documents_pdf/pdfviewer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/pdfviewer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
