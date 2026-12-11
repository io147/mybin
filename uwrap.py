#!/data/data/com.termux/files/usr/bin/env python
'\nUniversal command wrapper with logging, colors, and clipboard support.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/uwrap.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/uwrap.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
