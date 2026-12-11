#!/data/data/com.termux/files/usr/bin/env python
'\ncclean — command-line code-quality and cleanup tool for Python source trees.\n\nScans files and directories recursively for Python sources, reports hygiene\nproblems, optionally rewrites them safely, and can act as a CI gate.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/dfk2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/dfk2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
