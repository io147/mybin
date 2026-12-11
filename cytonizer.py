#!/data/data/com.termux/files/usr/bin/env python
"\nRun cythonize over Cython sources in parallel. Collects the .pyx files given on the command line (directories are searched recursively) or below the current directory and runs cythonize in each file's parent directory with a worker pool.\n\nUsage:\n    cytonizer [paths ...]\n\nExamples:\n    $ cytonizer src/ Runs as a script (python cytonizer.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to system_cli_automation/cytonizer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/cytonizer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
