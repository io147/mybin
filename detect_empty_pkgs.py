#!/data/data/com.termux/files/usr/bin/env python
'\nFind the empty or useless Python archives (tar.gz, wheel, zip). Opens each archive of the current directory and flags the ones without code (no files, only metadata, only setup.py, only __pycache__, only docs/tests, import-only modules or trivially small content), moving them into ./empty with -a.\n\nUsage:\n    detect_empty_pkgs [-a]\n\nOptions:\n    -a, --apply Actually move the archives (default is dry-run)\n\nExamples:\n    $ detect_empty_pkgs -a\n\nCommand-line script:\n    run python detect_empty_pkgs.py or the detect_empty_pkgs command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/detect_empty_pkgs.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/detect_empty_pkgs.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
