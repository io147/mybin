#!/data/data/com.termux/files/usr/bin/env python
'\nRun SQL queries defined in YAML/JSON config files and export the results to JSON or CSV. Reads the connection and query definitions (a config file or the queries folder), binds the parameters and the date placeholders (CURRENT_DATE and the month/year boundaries), executes the statements in a read-only transaction with SQLAlchemy and writes the rows as JSON, NDJSON or CSV. The CLI is driven by fire.\n\nUsage:\n    sqltojson run_query CONFIG --params \'{"key": "value"}\'\n\nExamples:\n    $ sqltojson run_query reports.yml --params \'{"year": 2024}\' Runs as a script (python sqltojson.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/sqltojson.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/sqltojson.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
