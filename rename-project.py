#!/data/data/com.termux/files/usr/bin/env python
'Rename the current project: replace every occurrence of its directory name.\n\nUsage:\n    python script.py NEW_NAME\n\nReplaces the old name (the current directory name) in:\n    - text file contents (binary files are skipped)\n    - file and folder names\n    - the project directory itself, renamed last\n\nMatching is case-insensitive and preserves UPPER / lower / Title casing.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/rename-project.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/rename-project.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
