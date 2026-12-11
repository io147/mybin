#!/data/data/com.termux/files/usr/bin/env python
'\nDetect the language of the text files below the current directory with gcld3. Identifies each file with gcld3 (falling back to py3langid for short samples) and prints the detected language with its confidence for every file whose language is not English.\n\nUsage:\n    noneng_gcld3\n\nExamples:\n    $ noneng_gcld3 Runs as a script (python noneng_gcld3.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/noneng_gcld3.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/noneng_gcld3.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
