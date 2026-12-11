#!/data/data/com.termux/files/usr/bin/env python
'\nDetect and fix the file extensions that do not match the MIME type. Uses libmagic for each file, maps the MIME type to the expected suffix (falling back to the shebang), renames the mismatches in parallel and can ask before each -i rename.\n\nUsage:\n    fixext [directory] [-i] [--no-color]\n\nPositional arguments:\n    directory Directory to scan (default: current directory)\n\nOptions:\n    -i, --interactive Interactive confirmation before renaming --no-color Disable colored output\n\nExamples:\n    $ fixext ~/Downloads -i\n\nCommand-line script:\n    run python fixext.py or the fixext command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/fixext.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/fixext.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
