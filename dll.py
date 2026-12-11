#!/data/data/com.termux/files/usr/bin/env python
'\nDelete a range of lines from a file. Without an end line everything from the start line to the end of the file is removed; line numbers are one-based and the file is rewritten in place, printing how many lines remained.\n\nUsage:\n    dll FILE START_LINE [END_LINE]\n\nExamples:\n    $ dll notes.txt 10 20\n\n'
# Compatibility launcher: source relocated to archive_compression/dll.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/dll.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
