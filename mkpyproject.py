#!/data/data/com.termux/files/usr/bin/env python
"Generate a pyproject.toml from an unpacked wheel's .dist-info directory.\n\nReads METADATA from *.dist-info, maps the core fields (name, version, dependencies, ...) to [project] TOML and writes pyproject.toml; .dist-info handling is configurable (keep/backup/remove).\n"
# Compatibility launcher: source relocated to python_dev_packaging/mkpyproject.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/mkpyproject.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
