#!/data/data/com.termux/files/usr/bin/env python
'\n\nUnified tool for cleaning and\nrepairing installed-package metadata\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/sitetools.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/sitetools.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
