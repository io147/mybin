#!/data/data/com.termux/files/usr/bin/env python
'\nRemove lines from the first file that also occur in the second file. Pass the two file paths as command-line arguments; the first file is replaced.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/a-b.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/a-b.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
