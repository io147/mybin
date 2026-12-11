#!/data/data/com.termux/files/usr/bin/env python
'List system-site distributions that install exactly one module: a top-level .py or a single-folder package with only __init__.py.'
# Compatibility launcher: source relocated to python_dev_packaging/list_single_file_modules.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/list_single_file_modules.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
