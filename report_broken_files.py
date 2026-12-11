#!/data/data/com.termux/files/usr/bin/env python
'\nReport files with text-based extensions but binary content.\nUses rignore for directory walking and saves found files to errors.txt.\n'
# Compatibility launcher: source relocated to git_github/report_broken_files.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/report_broken_files.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
