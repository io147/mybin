#!/data/data/com.termux/files/usr/bin/env python
'\nBundle the scripts of each folder into one generated dispatcher module. For every top-level folder the .py files are embedded as source constants in <folder>.py together with a ...Unified tool class that exposes each script as a subcommand (info lists them). The generated module is compiled and checked for missing annotations before being written and made executable.\n\nUsage:\n    generate_unified\n\nExamples:\n    $ generate_unified Runs as a script (python generate_unified.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/generate_unified.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/generate_unified.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
