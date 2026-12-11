#!/data/data/com.termux/files/usr/bin/env python
# Compatibility launcher: source relocated to filesystem_cleanup/rename_html_by_title.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/rename_html_by_title.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
