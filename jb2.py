#!/data/data/com.termux/files/usr/bin/env python
'\nReformat every JSON file below the current directory with two-space indentation. Parses each file, writes it back through :func:`json.dump` (ensure_ascii off) and reports the size change per file plus the total freed, using a worker pool.\n\nUsage:\n    jb2\n\nExamples:\n    $ jb2 Runs as a script (python jb2.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/jb2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/jb2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
