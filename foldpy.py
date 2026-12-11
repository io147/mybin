#!/data/data/com.termux/files/usr/bin/env python
'\nGroup the Python files of the current directory by whether they parse cleanly. Compiles each .py file in a process pool and sorts the results into ok, warn (raised a SyntaxWarning) and error (unreadable or invalid syntax). It only lists the groups unless --apply is given, in which case the files are moved into matching folders.\n\nUsage:\n    foldpy [-a]\n\nOptions:\n    -a, --apply\n\nExamples:\n    $ foldpy $ foldpy --apply\n\nCommand-line script:\n    run python foldpy.py or the foldpy command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/foldpy.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/foldpy.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
