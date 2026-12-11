#!/data/data/com.termux/files/usr/bin/env python
"\nShrink PDF files with Ghostscript's screen profile. Runs gs with 85 dpi downsampling and font subsetting into a temporary file and replaces the original only when the result is smaller, printing the before/after sizes and the space saved. Files are processed in parallel.\n\nUsage:\n    spdf [pdfs ...]\n\nExamples:\n    $ spdf scans/ Runs as a script (python spdf.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to documents_pdf/spdf.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/spdf.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
