#!/data/data/com.termux/files/usr/bin/env python
'\nMinify HTML files in place with lxml. Parses the document with lxml, drops comments, collapses whitespace between tags and optionally removes attribute quotes before rewriting the file. HTMLMinifier exposes the same transformation as a class.\n\nUsage:\n    html_minify_py [paths ...]\n\nExamples:\n    $ html_minify_py site/ Runs as a script (python html_minify_py.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/html_minify_py.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/html_minify_py.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
