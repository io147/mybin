#!/data/data/com.termux/files/usr/bin/env python
'\nGenerate a requirements.txt by inspecting the Python files of a project. Collects the third-party imports with ast, resolves their installed versions, skips the local packages and the stdlib and writes the pinned requirements; -s writes a separate file per subdirectory.\n\nUsage:\n    imports [-s] [paths ...]\n\nOptions:\n    -s, --save-separate Save separate requirements.txt for each subdirectory\n\nExamples:\n    $ imports -s src/\n\nCommand-line script:\n    run python imports.py or the imports command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/imports.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/imports.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
