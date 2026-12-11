#!/data/data/com.termux/files/usr/bin/env python
'\nRebuild a project tree from a Markdown answer file. Each ## `path/to/file` heading starts a section whose fenced code block becomes the content of that file. Relative paths are recreated below the output directory, so a pasted answer from a chat model turns back into a set of files.\n\nUsage:\n    ans2proj SOURCE.md [OUTPUT_DIR]\n\nExamples:\n    $ ans2proj answer.md ./project Runs as a script (python ans2proj.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/ans2proj.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/ans2proj.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
