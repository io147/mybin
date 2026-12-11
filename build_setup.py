#!/data/data/com.termux/files/usr/bin/env python
'\nGenerate a setup.py for an existing package directory. Finds the importable package inside the given folder (a directory with __init__.py or a single module file), scrapes __version__/__author__/__email__/__url__/__license__ from __init__.py and writes a ready-to-run setup.py next to it that reads the README for the long description.\n\nUsage:\n    build_setup PACKAGE_FOLDER [VERSION]\n\nExamples:\n    $ build_setup ./mypkg 1.4.7 Runs as a script (python build_setup.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/build_setup.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/build_setup.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
