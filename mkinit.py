#!/data/data/com.termux/files/usr/bin/env python
"\nGenerate or refresh __init__.py files that re-export a package's public names. Parses each module of the package, collects the public functions, classes and constants (honouring an existing __all__), writes the from .module import name block within the line limit and skips private or excluded names. --recursive descends into sub-packages, --check/--dry-run only report.\n\nUsage:\n    mkinit [path] [-r] [--check] [--dry-run] [-e PATTERN]\n\nPositional arguments:\n    path\n\nOptions:\n    -r, --recursive -n, --dry-run --check -e, --exclude --no-constants --upper-only --ignore-all\n\nExamples:\n    $ mkinit pkg/ -r $ mkinit pkg/ --check\n\nCommand-line script:\n    run python mkinit.py or the mkinit command.\n\n"
# Compatibility launcher: source relocated to python_dev_packaging/mkinit.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/mkinit.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
