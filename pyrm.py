#!/data/data/com.termux/files/usr/bin/env python
'Remove entries in the current directory tree (dry-run by default).\nUsage:\n    python script.py                 dry run: list readme.md files and directories\n    python script.py -f              dry run: only readme.md files\n    python script.py -d              dry run: only readme.md directories\n    python script.py -e EXT          dry run: all files with extension EXT\n    add -a / --apply to actually delete\nName matching is case-insensitive and exact.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/pyrm.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/pyrm.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
