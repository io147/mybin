'Compatibility wrapper for :meth:`pathlib.Path.walk` (Python 3.12+).'
# Compatibility launcher: source relocated to filesystem_cleanup/pathwalk.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/pathwalk.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
