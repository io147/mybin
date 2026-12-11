#!/data/data/com.termux/files/usr/bin/env python
"Generate a setup.py from an unpacked wheel's .dist-info directory.\n\nReads METADATA (RFC 822 headers) and the license/readme files from *.dist-info in the current folder and emits a setup.py with the extracted fields.\n"
# Compatibility launcher: source relocated to python_dev_packaging/mksetup.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/mksetup.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
