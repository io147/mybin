#!/data/data/com.termux/files/usr/bin/env python
'\nStrip selected tags and attributes from HTML with BeautifulSoup. A click CLI that removes the tags by bundle (hs for the headings, metadata, structure ...) or by name, can keep only the href/alt/meta attributes, drops the hidden elements and rewrites the document with normalised whitespace.\n\nUsage:\n    striptags [options] FILE.html\n\nExamples:\n    $ striptags page.html --remove hs $ striptags --help Runs as a script (python striptags.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to documents_pdf/striptags.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/striptags.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
