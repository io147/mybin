#!/data/data/com.termux/files/usr/bin/env python
'\nStrip outputs from Jupyter notebook (.ipynb) files.\n\n'
# Compatibility launcher: source relocated to documents_pdf/strip_notebooks.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/strip_notebooks.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
