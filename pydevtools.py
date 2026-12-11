#!/data/data/com.termux/files/usr/bin/env python
'Toolkit for Python packaging and project tasks.\n\nArgparse CLI with init/dev/new-script/setup/cargo command groups: scaffolds projects and scripts, generates setup.py from various sources, inspects wheels and Cargo.lock files.\n'
# Compatibility launcher: source relocated to miscellaneous_review/pydevtools.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/pydevtools.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
