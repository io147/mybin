#!/data/data/com.termux/files/usr/bin/env python
'\nCompile and import every module in site-packages and write a JSON report. Byte-compiles each .py file of the system and user site-packages, imports every top-level module with pkgutil and saves the compilation and import failures to site_packages_sanity_report.json, printing the two counts.\n\nUsage:\n    python site_check.py\n\nExamples:\n    $ python site_check.py Runs the full check at import time; it can take a while on a large environment.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/site_check.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/site_check.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
