#!/data/data/com.termux/files/usr/bin/env python
'\nBuild every Python project under the current directory.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/trybuild.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/trybuild.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
