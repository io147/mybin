#!/data/data/com.termux/files/usr/bin/env python
'\nDetect and handle empty wheels and metadata-only installed packages.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/wheel_cleaner.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/wheel_cleaner.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
