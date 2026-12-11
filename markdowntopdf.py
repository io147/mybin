#!/data/data/com.termux/files/usr/bin/env python
'\nConvert Markdown files to PDF with WeasyPrint. Renders the Markdown (tables, magic links, better emphasis, fenced code; extras and a JSON config are accepted), styles it with the given CSS (.xz supported, default /sdcard/_static/css/markdown.css.xz) and writes one PDF per input, in parallel.\n\nUsage:\n    markdowntopdf FILE.md [more.md ...] [-o OUT.pdf] [--css STYLE.css]\n\nPositional arguments:\n    md ... Markdown input file(s)\n\nOptions:\n    -o, --output PDF output file (only with single input) --css CSS file to style the PDF (supports .xz) --extras Extra markdown extensions --config JSON configuration for extensions\n\nExamples:\n    $ markdowntopdf notes.md -o notes.pdf\n\nCommand-line script:\n    run python markdowntopdf.py or the markdowntopdf command.\n\n'
# Compatibility launcher: source relocated to documents_pdf/markdowntopdf.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/markdowntopdf.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
