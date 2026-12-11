#!/data/data/com.termux/files/usr/bin/env python
'\nSplit PDFs into one file per page or extract the text page by page. Processes the PDFs given on the command line (or found below the current directory) with pypdf in a worker pool. --text writes .txt files per page instead of single-page PDFs, and --output-dir selects where the results go (./output by default).\n\nUsage:\n    perpage [options] [pdfs ...]\n\nPositional arguments:\n    paths ... PDF files or directories to scan; defaults to CWD.\n\nOptions:\n    -o, --output-dir Directory to write outputs into (default: ./output). -t, --text Extract per-page text to .txt files instead of splitting PDF pages. --pool-method Multiprocessing pool method to use for processing.\n\nExamples:\n    $ perpage book.pdf -o pages/ $ perpage book.pdf --text\n\nCommand-line script:\n    run python perpage.py or the perpage command.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/perpage.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/perpage.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
