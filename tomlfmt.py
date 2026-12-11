#!/data/data/com.termux/files/usr/bin/env python
'\nFormat TOML files in place (taplo-style).\n\n'
# Compatibility launcher: source relocated to data_formats_databases/tomlfmt.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/tomlfmt.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
