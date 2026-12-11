#!/data/data/com.termux/files/usr/bin/env python
'\nReplace HTML entities with their characters in text files. Substitutes a built-in table of entities (&lt;, &gt;, &amp;, &nbsp;, &copy; ...) and rewrites the matching files in place, in parallel.\n\nUsage:\n    html_entity [paths ...]\n\nExamples:\n    $ html_entity page.html Runs as a script (python html_entity.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/html_entity.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/html_entity.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
