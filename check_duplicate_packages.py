#!/data/data/com.termux/files/usr/bin/env python
'\nReport Python packages installed both system-wide and in the user site directory. Scans every site-packages directory known to :mod:`site`, matches packages by name across the system and user locations and prints the version of each copy, flagging version mismatches. Scanning of the two sets runs in parallel threads.\n\nUsage:\n    check_duplicate_packages\n\nExamples:\n    $ check_duplicate_packages Runs as a script (python check_duplicate_packages.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/check_duplicate_packages.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/check_duplicate_packages.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
