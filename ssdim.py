#!/data/data/com.termux/files/usr/bin/env python
'\nGroup similar files by their ssdeep fuzzy hashes. Hashes every file below the current directory with ssdeep, clusters the files whose compare score exceeds the threshold and can copy or move each cluster into a groupNNN directory, writing a CSV/JSON report of the similarity matrix.\n\nUsage:\n    ssdim [--copy] [threshold]\n\nExamples:\n    $ ssdim 60 Runs as a script (python ssdim.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/ssdim.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/ssdim.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
