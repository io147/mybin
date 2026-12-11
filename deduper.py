#!/data/data/com.termux/files/usr/bin/env python
'Find repeated top-level Python objects and consolidate them into a utils module.\n\nParses modules with libcst (including .zip/.tar archives), hashes top-level functions, classes and constants, and reports exact duplicates; --move/--copy relocate or replicate the duplicates into a shared utils.py.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/deduper.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/deduper.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
