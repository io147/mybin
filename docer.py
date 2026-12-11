#!/data/data/com.termux/files/usr/bin/env python
'\nMove a document into /sdcard/doc. Copies the given file into /sdcard/doc (creating the directory when needed) and deletes the original; an existing destination aborts the move instead of overwriting.\n\nUsage:\n    docer FILE\n\nExamples:\n    $ docer invoice.pdf Runs as a script (python docer.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/docer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/docer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
