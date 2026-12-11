#!/data/data/com.termux/files/usr/bin/env python
'\nKeep lines containing mkv or mp4 and a selected resolution in a file. Pass a file path as the first argument. The selected string is 480 if it appears anywhere in the file, otherwise 720. Rewrite only if lines match.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/480mkv.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/480mkv.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
