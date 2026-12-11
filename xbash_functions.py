#!/data/data/com.termux/files/usr/bin/env python
'\nExtract shell function definitions from scripts into individual files.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/xbash_functions.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/xbash_functions.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
