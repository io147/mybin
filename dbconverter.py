#!/data/data/com.termux/files/usr/bin/env python
'\nConvert data files between JSON, JSONL, CSV, TSV, pickle, SQLite, Parquet and Excel. Sniffs the input format (with the SQLite header check), reads it into a table list and writes the target format inferred from -d or -o, defaulting the output name to the input path with the new extension.\n\nUsage:\n    dbconverter INPUT -d FORMAT [-o OUTPUT]\n\nPositional arguments:\n    input Input file path\n\nOptions:\n    -d, --dest Target extension, e.g. csv, .json, sqlite, pkl -o, --output Output path (default: input path with new extension)\n\nExamples:\n    $ dbconverter dump.json -d sqlite\n\nCommand-line script:\n    run python dbconverter.py or the dbconverter command.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/dbconverter.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/dbconverter.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
