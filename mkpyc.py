#!/data/data/com.termux/files/usr/bin/env python
'\nCompile Python files to __pycache__ bytecode in parallel. Compiles every .py file given on the command line (or below the current directory) with compileall using a small spawn-based worker pool and reports how the tree size changed.\n\nUsage:\n    mkpyc [files ...]\n\nExamples:\n    $ mkpyc src/ Runs as a script (python mkpyc.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/mkpyc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/mkpyc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
