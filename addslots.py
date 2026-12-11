#!/data/data/com.termux/files/usr/bin/env python
'Rewrite @dataclass decorators below a directory to include slots=True.\n\nRecursively scans the Python files under the target directory (default: cwd) with libcst and rewrites each @dataclass decorator to @dataclass(slots=True), preserving formatting; files are rewritten in place.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/addslots.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/addslots.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
