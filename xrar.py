#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the RAR archives below a directory, including their split parts. Finds the .rar files, resolves the .partN.rar/.rNN companions, extracts each of them in a process pool into a folder next to the archive and reports the resulting size.\n\nUsage:\n    xrar [DIRECTORY]\n\nExamples:\n    $ xrar ~/Downloads Runs as a script (python xrar.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to archive_compression/xrar.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/xrar.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
