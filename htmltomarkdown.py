#!/data/data/com.termux/files/usr/bin/env python
'\nConvert an HTML file to Markdown. Builds a small document tree from the HTML and renders the supported tags (headings, lists, links, images, emphasis, tables, pre/code blocks with language detection) as Markdown.\n\nUsage:\n    htmltomarkdown INPUT.html [OUTPUT.md]\n\nExamples:\n    $ htmltomarkdown page.html page.md Runs as a script (python htmltomarkdown.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to documents_pdf/htmltomarkdown.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/htmltomarkdown.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
