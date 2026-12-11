#!/data/data/com.termux/files/usr/bin/env python
'\nReport every line of text that is not English, using py3langid. Decodes each text file, classifies the lines above the minimum length with py3langid and prints the lines whose detected language is not English with their confidence, colourising the output and skipping binary extensions.\n\nUsage:\n    noneng_langid\n\nExamples:\n    $ noneng_langid Runs as a script (python noneng_langid.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/noneng_langid.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/noneng_langid.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
