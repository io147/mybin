#!/data/data/com.termux/files/usr/bin/env python
'\nA dependency-free fuzzy finder with an interactive prompt. Scores and ranks the lines read from stdin (or a built-in demo list) while you type, rendering the matches with the matched characters highlighted; arrow keys move the selection and Enter prints it. --filter QUERY prints the ranked matches non-interactively.\n\nUsage:\n    pfzf [--filter QUERY]\n\nExamples:\n    $ ls | pfzf $ pfzf --filter btn Runs as a script (python pfzf.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/pfzf.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/pfzf.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
