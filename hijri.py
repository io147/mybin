#!/data/data/com.termux/files/usr/bin/env python
"\nPrint today's date in the Jalali calendar with Persian digits. Converts the current Gregorian date to Jalali with the classic day-number algorithm and prints the Persian weekday, day, month name and year (through faprint for right-to-left rendering).\n\nUsage:\n    hijri\n\nExamples:\n    $ hijri Runs as a script (python hijri.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to text_language_translation/hijri.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/hijri.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
