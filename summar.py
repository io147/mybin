#!/data/data/com.termux/files/usr/bin/env python
"\nSummarise a text file with TextRank and save the summary next to it. Runs summa's summarizer at a 70 % ratio, writes the result to <name>_summsry.txt and prints it.\n\nUsage:\n    summar FILE\n\nExamples:\n    $ summar article.txt The entry point refers to syd.argv instead of sys.argv, so running the script directly raises NameError until that typo is fixed; use :func:`summarize_with_summa` programmatically.\n\n"
# Compatibility launcher: source relocated to miscellaneous_review/summar.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/summar.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
