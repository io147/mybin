#!/data/data/com.termux/files/usr/bin/env python
"Sort the archives in the current directory into folders and extract them.\n\nDerives a directory name from each archive's stem (splitting on the first underscore), moves the archive into it, extracts it (zip/tar variants) and deletes the archive on success.\n"
# Compatibility launcher: source relocated to filesystem_cleanup/subdir.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/subdir.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
