#!/data/data/com.termux/files/usr/bin/env python
'\nSplit a text file into sentences and words with blingfire and print the words. A tiny driver for blingfire_compat.text_to_sentences/text_to_words; the sentence list is computed as well but only the word list is printed.\n\nUsage:\n    bf_nlp FILE\n\nExamples:\n    $ bf_nlp article.txt Runs as a script (python bf_nlp.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/bf_nlp.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/bf_nlp.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
