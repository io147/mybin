#!/data/data/com.termux/files/usr/bin/env python
'\nCreate a competitive-programming C++ file from a template and open it in $EDITOR. Writes a skeleton with bits/stdc++.h, fast I/O and an empty main to the requested path (refusing to overwrite an existing file), then launches the editor named by EDITOR (nano by default).\n\nUsage:\n    cppnew FILE.cpp\n\nExamples:\n    $ cppnew a.cpp Runs as a script (python cppnew.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/cppnew.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/cppnew.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
