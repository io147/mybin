#!/data/data/com.termux/files/usr/bin/env python
'Report files larger than a threshold, showing paths relative to the scan root.\n\nUsage:\n    python big_files.py [THRESHOLD] [ROOT]\n\nTHRESHOLD examples: 5MB (default), 500k, 1.5GB, 1048576 (plain bytes)\nROOT defaults to the current working directory.\n'
# Compatibility launcher: source relocated to git_github/show_big_files.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/show_big_files.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
