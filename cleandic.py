#!/data/data/com.termux/files/usr/bin/env python
'Drop translation entries whose target is missing or identical to the source.\n\nReads a JSON dict (or a list of {orig, translated} objects), removes every entry whose candidates are empty or equal to the original text, and writes the cleaned data back in place.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/cleandic.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/cleandic.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
