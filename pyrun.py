#!/data/data/com.termux/files/usr/bin/env python
'\nRun every Python file of a directory with a per-file timeout, in parallel. Discovers the .py files, executes each one with a subprocess bounded by --timeout (30 s default), classifies the outcomes (ok, error, timeout) and prints the per-file result and the summary.\n\nUsage:\n    pyrun DIRECTORY [--timeout SECONDS] [--no-recursive] [-v]\n\nPositional arguments:\n    directory Directory to search for Python files.\n\nOptions:\n    --no-recursive Do not descend into subdirectories. --timeout --verbose Enable verbose logging.\n\nExamples:\n    $ pyrun examples/ --timeout 10\n\nCommand-line script:\n    run python pyrun.py or the pyrun command.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/pyrun.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/pyrun.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
