#!/data/data/com.termux/files/usr/bin/env python
'\nConvert a Persian date to Gregorian and say how long ago it was. Takes day, month and year in the Persian calendar, converts them with the bundled PersianDateConverter (including leap-year handling) and prints the Persian and Gregorian dates, the weekday and the number of days since that date.\n\nUsage:\n    since DAY MONTH YEAR\n\nExamples:\n    $ since 10 12 1404 Runs as a script (python since.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/since.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/since.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
