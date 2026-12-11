#!/data/data/com.termux/files/usr/bin/env python
'\nDeduplicate a quotes JSON file and sort it by author. Loads the list of {"quote", "author"} objects, drops the duplicate quotes (compared case-insensitively) and writes the list back sorted by author.\n\nUsage:\n    sort_quotes QUOTES.json\n\nExamples:\n    $ sort_quotes quotes.json Runs as a script (python sort_quotes.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/sort_quotes.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/sort_quotes.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
