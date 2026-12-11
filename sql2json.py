#!/data/data/com.termux/files/usr/bin/env python
'\nConvert SQL INSERT dump files to streaming newline-delimited JSON.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/sql2json.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/sql2json.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
