#!/data/data/com.termux/files/usr/bin/env python
'\nList the files in the current directory whose name contains a substring. Prints the matching names sorted alphabetically, marking symlinks with their target; -s also includes symlinks (they are skipped by default).\n\nUsage:\n    lkk [-s] SUBSTRING\n\nExamples:\n    $ lkk dup Runs as a script (python lkk.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/lkk.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/lkk.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
