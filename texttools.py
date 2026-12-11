#!/data/data/com.termux/files/usr/bin/env python
'\nNormalise and reflow text files.\n\nSubcommands:\n\n    clean:\n        removes the zero-width and exotic space characters\n\n    normalize-lines:\n        trims and normalises each line\n\n    norm-white:\n        collapses the whitespace and\n\n    reformat-text/:\n\n    reformatext:\n        rewraps the paragraphs to the configured maximum line length, splitting the long sentences at punctuation.\n\nUsage:\n    texttools {clean,normalize-lines,norm-white,reformat-text,reformatext} FILE\n\nPositional arguments:\n    filename\n\nSubcommands:\n    clean normalize-lines norm-white reformat-text reformatext\n\nExamples:\n    $ texttools reformat-text notes.txt\n\nCommand-line script:\n    run python texttools.py or the texttools command.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/texttools.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/texttools.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
