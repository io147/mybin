#!/data/data/com.termux/files/usr/bin/env python
'Watch a path and copy archives (.zip/.whl/.tar.*) into ~/tmp/tgz.\n\nPerforms an initial filesystem walk, then watches with watchfiles (falling back to watchdog) copying every archive that appears; errors are logged per file.\n'
# Compatibility launcher: source relocated to archive_compression/wtmp.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/wtmp.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
