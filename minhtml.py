#!/data/data/com.termux/files/usr/bin/env python
'Recursively minify HTML files in place with the min-html binary.\n\nWalks the given roots (default: cwd), runs min-html on each HTML file with optional CSS/JS minification, reporting per-file savings; supports dry-run, backups and fsync.\n'
# Compatibility launcher: source relocated to miscellaneous_review/minhtml.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/minhtml.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
