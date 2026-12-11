#!/data/data/com.termux/files/usr/bin/env python
'\nFormat the TOML files of a tree with tree-sitter. Parses and re-emits each .toml file with the configured indentation (--indent) and line width (--column-width), validates the result before writing and processes the files in parallel.\n\nUsage:\n    fmt_toml [--indent N] [--column-width N] [paths ...]\n\nPositional arguments:\n    paths ... Files or directories to format (default: current directory)\n\nOptions:\n    --indent Indentation size (default: 2) --column-width Column width for line wrapping (default: 80)\n\nExamples:\n    $ fmt_toml pyproject.toml\n\nCommand-line script:\n    run python fmt_toml.py or the fmt_toml command.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/fmt_toml.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/fmt_toml.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
