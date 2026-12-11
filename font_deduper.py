#!/data/data/com.termux/files/usr/bin/env python
'\nFind fonts that share the same PostScript name and keep only one copy. Groups the .ttf/.woff/.woff2 files below the current directory by the PostScript name read from their name table with fontTools and reports (or with DRY_RUN = False deletes) the duplicates.\n\nUsage:\n    font_deduper\n\nExamples:\n    $ font_deduper Runs as a script (python font_deduper.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/font_deduper.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/font_deduper.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
