#!/data/data/com.termux/files/usr/bin/env python
'\nConvert a SQLite database to JSON.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/sqlite2json.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/sqlite2json.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
