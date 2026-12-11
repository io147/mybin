#!/data/data/com.termux/files/usr/bin/env python
'\nDetect duplicate top-level objects across Python files, ignoring annotations and formatting. Canonicalizes each function, class and constant (annotations stripped, docstrings and whitespace normalised), hashes it and prints the objects that appear in more than one file. Works on the files below the current directory and uses a process pool for the parsing.\n\nUsage:\n    gdetect_dup_objects\n\nExamples:\n    $ gdetect_dup_objects Runs as a script (python gdetect_dup_objects.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/gdetect_dup_objects.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/gdetect_dup_objects.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
