#!/data/data/com.termux/files/usr/bin/env python
'\nTurn a package METADATA file into a Jupyter notebook. Parses the core metadata header, splits the remaining description into Markdown text and fenced code blocks and writes <package>.ipynb with a title cell followed by one Markdown or code cell per section.\n\nUsage:\n    meta_to_ipynb METADATA\n\nExamples:\n    $ meta_to_ipynb pkg/METADATA Runs as a script (python meta_to_ipynb.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to documents_pdf/meta_to_ipynb.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/meta_to_ipynb.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
