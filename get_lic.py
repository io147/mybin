#!/data/data/com.termux/files/usr/bin/env python
"\nFetch a license text for an author and year and cache the answer. Looks the license kind up in the local cache (~/.license), validates the author and year, inserts them into the template fetched with gh api and prints the result. Driven by :mod:`click` options --author, --year (default: this year) and --kind.\n\nUsage:\n    get_lic [-a AUTHOR] [-y YEAR] [-k KIND]\n\nExamples:\n    $ get_lic -a 'Jane Doe' -k mit Runs as a script (python get_lic.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to web_network_download/get_lic.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/get_lic.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
