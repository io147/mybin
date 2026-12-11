#!/data/data/com.termux/files/usr/bin/env python
'Delete empty files below the current directory (-z also <100-byte files).\n\nSkips __init__.py; lists every match and unlinks them in place. Permanent deletion with no confirmation prompt.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/rmempty.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/rmempty.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
