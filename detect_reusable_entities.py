#!/data/data/com.termux/files/usr/bin/env python
'\nFind reusable Python entities with LibCST and write a reviewable report.\n\nThe script never edits scanned source files. An optional --output-module writes a draft module containing candidate definitions; review it before importing it.\n\n'
# Compatibility launcher: source relocated to git_github/detect_reusable_entities.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/detect_reusable_entities.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
