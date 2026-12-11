#!/data/data/com.termux/files/usr/bin/env python
'\nPrint the public IP address and its country and city via ipinfo. Loads the IPINFO_TOKEN from ~/.env with python-dotenv, queries the ipinfo service and prints the address, the country and the city in colour.\n\nUsage:\n    xip\n\nExamples:\n    $ xip Runs at import time and needs IPINFO_TOKEN in ~/.env.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/xip.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/xip.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
