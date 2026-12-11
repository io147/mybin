#!/data/data/com.termux/files/usr/bin/env python
'\nRemove invisible and bidirectional control characters from text files. Strips zero-width spaces and joiners, non-breaking spaces, soft hyphens, the BOM and the bidi overrides from each text file (default: every non-binary file below the current directory) and reports how many characters went away.\n\nUsage:\n    rmi [files ...]\n\nExamples:\n    $ rmi page.html Runs as a script (python rmi.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to git_github/rmi.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/rmi.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
