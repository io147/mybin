#!/data/data/com.termux/files/usr/bin/env python
'\nCategorize installed packages (editable/pure/non-pure) into a requirements.txt file.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/dump_pkgs.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/dump_pkgs.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
