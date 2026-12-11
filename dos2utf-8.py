#!/data/data/com.termux/files/usr/bin/env python
'\nRe-encode every text file below the current directory as UTF-8 with LF line endings. Walks plain files and the members of the archives it can open (through archive_walker), skips binary data (NUL bytes), decodes as UTF-8 with a Latin-1 fallback, normalizes CRLF/CR to LF and writes the file back only when something changed.\n\nUsage:\n    dos2utf-8\n\nExamples:\n    $ dos2utf-8 Runs as a script (python dos2utf-8.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/dos2utf-8.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/dos2utf-8.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
