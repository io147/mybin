#!/data/data/com.termux/files/usr/bin/env python
'\nRun a CLI tool over every file of one extension in the current directory. The first argument is the extension to match, the second the command to execute; the remaining arguments are passed through before the file path. Files are processed in a process pool (75% of the cores) and a success/failure summary is printed, e.g. svgo for .svg files.\n\nUsage:\n    forfin EXTENSION COMMAND [args ...]\n\nExamples:\n    $ forfin .svg svgo -o out/ Runs as a script (python forfin.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/forfin.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/forfin.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
