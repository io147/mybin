#!/data/data/com.termux/files/usr/bin/env python
'\nRename wheels that were mangled by a bulk rename back to their canonical name. Opens each .whl in the current directory, reads Name/Version from the bundled METADATA and renames the file to name-version-pyX-none-any.whl, refusing to overwrite an existing file.\n\nUsage:\n    fixwhl\n\nExamples:\n    $ fixwhl Runs as a script (python fixwhl.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/fixwhl.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/fixwhl.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
