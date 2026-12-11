#!/data/data/com.termux/files/usr/bin/env python
'Normalize permissions across a tree (dirs 775, files 644, execs 755).\n\nSets directory modes to 775 and file modes to 644, flipping files with any executable bit to 755; honors an exclusion list and skip patterns.\n'
# Compatibility launcher: source relocated to miscellaneous_review/nch.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/nch.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
