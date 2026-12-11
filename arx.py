#!/data/data/com.termux/files/usr/bin/env python
'\nExtract archives in many formats, including nested ones. Handles .tar/.tar.gz/.tar.xz/.tar.bz2, .zip, .7z, .zst, .br and .lz4 (raw streams as well as tar containers). Integrity is checked first; archives that are found inside extracted output are picked up again so a single run can unwrap several layers.\n\nUsage:\n    arx [directory]\n\nExamples:\n    $ arx $ arx ~/Downloads Runs as a script (python arx.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to archive_compression/arx.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/arx.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
