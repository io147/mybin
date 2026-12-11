#!/data/data/com.termux/files/usr/bin/env python
'\nRun srp once for every ASCII letter. Calls the external srp command with each lowercase and then each uppercase letter, printing the output of each run.\n\nUsage:\n    python srpr.py\n\nExamples:\n    $ python srpr.py Wrapper around the external srp executable; it does nothing useful without it.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/srpr.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/srpr.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
