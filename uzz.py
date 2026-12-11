#!/data/data/com.termux/files/usr/bin/env python
'\nUnpack the .whl/.zip archives of a directory in place. Extracts every wheel below the given directory into the same folder and deletes the archive, keeping the original when it is not a valid ZIP or cannot be written.\n\nUsage:\n    uzz [DIRECTORY]\n\nExamples:\n    $ uzz ~/wheels Runs as a script (python uzz.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to archive_compression/uzz.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/uzz.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
