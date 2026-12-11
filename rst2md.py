#!/data/data/com.termux/files/usr/bin/env python
'\nConvert reStructuredText files to Markdown. Renders the RST with docutils to HTML and then converts that HTML with html_to_markdown, writing the .md file next to the source and deleting the original. Files are converted in parallel.\n\nUsage:\n    rst2md [files ...]\n\nExamples:\n    $ rst2md docs/ The original .rst file is removed after a successful conversion.\n\n'
# Compatibility launcher: source relocated to documents_pdf/rst2md.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/rst2md.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
