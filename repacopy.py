#!/data/data/com.termux/files/usr/bin/env python
'\nCopy the installed packages into a wheel-like directory structure. Finds the packages of the active environment (or of the local scan, --skip-scan), copies their files plus the dist-info metadata into ~/tmp/repack and reports the packages it could not find.\n\nUsage:\n    repacopy [-o OUTDIR] [-v] [--skip-scan]\n\nOptions:\n    --output, -o Output directory (default: ~/tmp/repack) --verbose, -v Enable verbose output --skip-scan Skip local scan and use current active environment only\n\nExamples:\n    $ repacopy -o ~/tmp/repack\n\nCommand-line script:\n    run python repacopy.py or the repacopy command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/repacopy.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/repacopy.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
