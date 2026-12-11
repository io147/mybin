#!/data/data/com.termux/files/usr/bin/env python
'\nClean and filter wordlist files.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/wordlist_cleaner.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/wordlist_cleaner.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
