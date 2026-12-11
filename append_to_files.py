#!/data/data/com.termux/files/usr/bin/env python
'\nappend_to_files.py — Append the contents of an input file to every file with a given extension in the current directory (non-recursive).\n\nUsage:\n    python append_to_files.py notes.txt --ext md python append_to_files.py header.html --ext .html --dry-run python append_to_files.py banner.md --ext md --separator " --- "\n\nNotes:\n    * Only files in the current directory are touched (no recursion). * The input file itself is skipped if it happens to match --ext. * Files that end with a newline don\'t get an extra blank line inserted.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/append_to_files.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/append_to_files.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
