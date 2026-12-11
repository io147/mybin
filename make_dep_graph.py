#!/data/data/com.termux/files/usr/bin/env python
'\nDump the dependency graph of the installed distributions as JSON. Reads the METADATA of every .dist-info directory in the first site-packages on sys.path, collects the Requires-Dist entries (versions and markers stripped) and writes package_dependencies.json.\n\nUsage:\n    make_dep_graph\n\nExamples:\n    $ make_dep_graph Runs as a script (python make_dep_graph.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/make_dep_graph.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/make_dep_graph.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
