#!/data/data/com.termux/files/usr/bin/env python
'\nMerge all CSS files of the current directory into merged.css. Calls cleancss -O2 with duplicate-rule removal over *.css and writes the combined, minified stylesheet to merged.css.\n\nUsage:\n    mergecss\n\nExamples:\n    $ mergecss Runs as a script (python mergecss.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/mergecss.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/mergecss.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
