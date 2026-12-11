#!/data/data/com.termux/files/usr/bin/env python
'\nRegenerate SUMMARY.md from the Markdown files of a book tree. Collects every .md file below the current directory, turns the paths into chapter titles and rewrites SUMMARY.md with the sorted link list below the existing header.\n\nUsage:\n    update_summary\n\nExamples:\n    $ update_summary Runs as a script (python update_summary.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/update_summary.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/update_summary.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
