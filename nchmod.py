#!/data/data/com.termux/files/usr/bin/env python
'Normalize permissions under a directory: dirs 755, files 644 or 755.\n\nWalks the target recursively; directories become 755, files become 644, or 755 when any executable bit is already set. The target directory itself is included.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/nchmod.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/nchmod.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
