#!/data/data/com.termux/files/usr/bin/env python
'\nSpell text with the NATO phonetic alphabet. Takes the text as an argument or from -f and prints the letters as the NATO words (Alpha, Bravo ... Zulu), ignoring everything that is not a letter.\n\nUsage:\n    nato TEXT | nato -f FILE\n\nPositional arguments:\n    text Text to convert\n\nOptions:\n    -f, --file File to read text from\n\nExamples:\n    $ nato hello\n\nCommand-line script:\n    run python nato.py or the nato command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/nato.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/nato.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
