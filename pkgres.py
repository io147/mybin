#!/data/data/com.termux/files/usr/bin/env python
'\nDetect and replace the deprecated pkg_resources usage. Rewrites the common calls (get_distribution version/entry points, resource_filename, require ...) to importlib.metadata/importlib.resources, reports the generic leftovers, and with -a applies the rewrite in a pool.\n\nUsage:\n    pkgres [-a] [paths ...]\n\nPositional arguments:\n    paths ... Python files or directories to process\n\nOptions:\n    -a, --autofix Autofix pkg_resources usage\n\nExamples:\n    $ pkgres -a src/\n\nCommand-line script:\n    run python pkgres.py or the pkgres command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/pkgres.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/pkgres.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
