#!/data/data/com.termux/files/usr/bin/env python
'\nTrim .dist-info directories down to the standard metadata files. Keeps METADATA, RECORD, WHEEL and top_level.txt and removes the extra files that packagers leave behind (INSTALLER, REQUESTED, direct_url.json, license and author files, LICENSE copies ...).\n\nUsage:\n    distinfo2 [paths ...]\n\nExamples:\n    $ distinfo2 site-packages/ Runs as a script (python distinfo2.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/distinfo2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/distinfo2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
