#!/data/data/com.termux/files/usr/bin/env python
'\nDetect the repeated functions of a project and refactor them into a shared module. Normalizes the definitions with ast, groups the ones that appear more than once, writes them to repeated_functions.py (imported as dh) and with -a removes the duplicates and adds the imports.\n\nUsage:\n    dupfuncanalyzer [-a] [paths ...]\n\nPositional arguments:\n    paths ... Directories or files to process (default: current directory)\n\nOptions:\n    -a, --apply Apply refactoring: remove duplicates and add imports\n\nExamples:\n    $ dupfuncanalyzer -a src/\n\nCommand-line script:\n    run python dupfuncanalyzer.py or the dupfuncanalyzer command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/dupfuncanalyzer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/dupfuncanalyzer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
