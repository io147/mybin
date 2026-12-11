#!/data/data/com.termux/files/usr/bin/env python
"\nOptimise PDF files with qpdf's object streams.\nRuns qpdf --linearize --object-streams=generate into a temporary file and keeps it only when it is smaller than the original, reporting the sizes and the total space freed.\n\nUsage:\n    spdf2 [pdfs ...]\n\nExamples:\n    $ spdf2 books/ Runs as a script (python spdf2.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to documents_pdf/spdf2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/spdf2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
