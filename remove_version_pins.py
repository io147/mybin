#!/data/data/com.termux/files/usr/bin/env python
'\nRemove version pins/specifiers from a requirements.txt file, in place.\n\nUsage:\n    python strip_versions.py requirements.txt\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/remove_version_pins.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/remove_version_pins.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
