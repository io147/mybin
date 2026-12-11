#!/data/data/com.termux/files/usr/bin/env python
'List the .whl files in the current directory and flag entry points.\n\nPrints each wheel highlighted when it declares console entry points, and can folderize copies into with/without (and pure/nonpure) directories via CLI flags.\n'
# Compatibility launcher: source relocated to filesystem_cleanup/lswhl.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/lswhl.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
