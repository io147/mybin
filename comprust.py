#!/data/data/com.termux/files/usr/bin/env python
'\nCompress a text file with the LLM-oriented Compressor prompt helper. Reads the given file, runs compression_prompt.Compressor.compress over it and writes the result next to the input with a .compressed suffix.\n\nUsage:\n    comprust FILE\n\nExamples:\n    $ comprust notes.md Runs as a script (python comprust.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to archive_compression/comprust.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/comprust.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
