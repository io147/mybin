#!/data/data/com.termux/files/usr/bin/env python
'\nReduce each sub-directory of the current directory to its single .whl file. Looks for a wheel in the sub-directory or its dist/ folder, moves it up when needed and deletes every other file and folder in that sub-directory, leaving one wheel per project. Sub-directories without a wheel are skipped.\n\nUsage:\n    justwhl\n\nExamples:\n    $ justwhl Deletes the build leftovers of each sub-directory, so review the tree before running it.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/justwhl.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/justwhl.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
