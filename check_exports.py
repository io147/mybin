#!/data/data/com.termux/files/usr/bin/env python
"\nCompare the public definitions of a package with its __init__.py exports. Scans the Python files of the given paths for the top-level functions, classes and constants, reads the __all__ of the package initialisers, reports the definitions that are not exported and can add them with -a (--dry-run previews).\n\nUsage:\n    check_exports [-a] [--dry-run] [paths ...]\n\nPositional arguments:\n    paths ... Files or directories to scan (default: '.' — recursive)\n\nOptions:\n    -a, --autofix Automatically add missing definitions to __init__.py --dry-run With -a, show what would change without writing -v, --verbose Enable debug logging\n\nExamples:\n    $ check_exports -a pkg/\n\nCommand-line script:\n    run python check_exports.py or the check_exports command.\n\n"
# Compatibility launcher: source relocated to python_dev_packaging/check_exports.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/check_exports.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
