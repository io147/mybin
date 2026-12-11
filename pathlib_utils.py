'Small Linux-path helpers for pathlib-first scripts.'
# Compatibility launcher: source relocated to filesystem_cleanup/pathlib_utils.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/pathlib_utils.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
