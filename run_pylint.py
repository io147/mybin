#!/data/data/com.termux/files/usr/bin/env python
'\nRun pylint over Python files with a compact message template. Calls pylint with --persistent=n --reports=n --output-format=parseable and a file:line:column:object:message:id template on the given files (directories are expanded) or on every Python file below the current directory.\n\nUsage:\n    run_pylint [paths ...]\n\nExamples:\n    $ run_pylint src/ Runs as a script (python run_pylint.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/run_pylint.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/run_pylint.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
