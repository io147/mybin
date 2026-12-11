#!/data/data/com.termux/files/usr/bin/env python
"\nRefactor the MicroPython exports of .py files into standard Python. Renames the u<module> imports (uos, ujson ...) to their CPython counterparts when the name is not shadowed by a local one, and offers --dry-run for a preview.\n\nUsage:\n    micro2py [paths ...] [-n]\n\nPositional arguments:\n    paths ... Files or directories to refactor (recursively). Defaults to '.' if omitted.\n\nOptions:\n    -n, --dry-run Only report what would be changed; touch nothing.\n\nExamples:\n    $ micro2py firmware/ -n\n\nCommand-line script:\n    run python micro2py.py or the micro2py command.\n\n"
# Compatibility launcher: source relocated to python_dev_packaging/micro2py.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/micro2py.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
