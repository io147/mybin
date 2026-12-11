#!/data/data/com.termux/files/usr/bin/env python
'\nDetect the language of every text file with pycld2. Walks the current directory (hidden entries ignored), guesses the language of each readable file with pycld2 and prints a table of file, language, probability and a short snippet.\n\nUsage:\n    python noneng_pycld2.py\n\nExamples:\n    $ python noneng_pycld2.py Runs its scan at import time, so start it in the tree to inspect.\n\n'
# Compatibility launcher: source relocated to text_language_translation/noneng_pycld2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/noneng_pycld2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
