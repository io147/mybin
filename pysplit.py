#!/data/data/com.termux/files/usr/bin/env python
'Split a file into fixed-size chunks.\n\nParses a size like 512KB/10MB/1GB and writes sequential .partNNN files next to the input, in binary multiples.\n'
# Compatibility launcher: source relocated to miscellaneous_review/pysplit.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/pysplit.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
