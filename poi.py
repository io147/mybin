#!/data/data/com.termux/files/usr/bin/env python
'Install all wheels in one pip invocation and remove them afterwards.\n\nExpands the given paths (directories or .whl files) into a sorted list, runs a single pip install without dependencies, then deletes the installed archives.\n'
# Compatibility launcher: source relocated to python_dev_packaging/poi.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/poi.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
