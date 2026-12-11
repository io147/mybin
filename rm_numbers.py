#!/data/data/com.termux/files/usr/bin/env python
'\nBatch-clean filenames recursively by stripping numbering patterns, with dry-run and undo.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/rm_numbers.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/rm_numbers.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
