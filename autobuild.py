#!/data/data/com.termux/files/usr/bin/env python
'\nBuild every Python package directory below the current directory into wheels. A directory counts as a package when it holds setup.py, setup.cfg or pyproject.toml. Wheels are written to ./wheels by python -m build --wheel, one worker per package, with a success/failure summary at the end.\n\nUsage:\n    autobuild\n\nExamples:\n    $ autobuild Runs as a script (python autobuild.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/autobuild.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/autobuild.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
