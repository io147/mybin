#!/data/data/com.termux/files/usr/bin/env python
'\nCompress Python sources for an LLM prompt, with a header note. Same pipeline as :doc:`compy` (comments, docstrings, annotations and stdlib imports removed, short names, joined statements) and a COMPRESSION_NOTE header that explains the transformation to the model, written to compressed.txt.\n\nUsage:\n    compy [paths ...]\n\nPositional arguments:\n    inputs ... Python files and/or directories. Defaults to the current directory.\n\nExamples:\n    $ compy src/\n\nCommand-line script:\n    run python compy.py or the compy command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/compy.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/compy.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
