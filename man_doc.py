#!/data/data/com.termux/files/usr/bin/env python
'\nRender man pages to HTML with mandoc. Finds the man pages below the current directory (sections 1, 3, 4, 5, 7, 8 and the .3*/.n variants, gzipped or not), converts each one with mandoc -T html, writes <name>.html and deletes the original. Files are processed in parallel.\n\nUsage:\n    man_doc [files ...]\n\nExamples:\n    $ man_doc /usr/share/man/man1/ Runs as a script (python man_doc.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/man_doc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/man_doc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
