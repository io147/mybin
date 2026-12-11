#!/data/data/com.termux/files/usr/bin/env python
'\nConvert tabular data between CSV, JSON, JSONL, SQLite, SQL, Excel, Parquet and the other supported formats. Detects the source format from the suffix or the SQLite magic bytes, loads the tables (optionally through an mmap for the big files), and writes them out in any registered format, keeping the multi-table structure where the target supports it.\n\nUsage:\n    dataconv INPUT -t TARGET_FORMAT [-o OUTPUT]\n\nPositional arguments:\n    inputs ... Input file(s)\n\nOptions:\n    -o, --output-dir Directory for outputs (default: next to input)\n\nExamples:\n    $ dataconv data.csv -t sqlite -o data.db\n\nCommand-line script:\n    run python dataconv.py or the dataconv command.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/dataconv.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/dataconv.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
