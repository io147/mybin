#!/data/data/com.termux/files/usr/bin/env python
"Convert CSV files to JSON with auto-detected encodings.\n\nDetects each input's encoding with chardet, parses rows with the csv module and writes one JSON document per input file; supports recursive scans, parallel workers and --no-overwrite.\n"
# Compatibility launcher: source relocated to data_formats_databases/csv2json.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/csv2json.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
