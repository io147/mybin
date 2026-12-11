#!/data/data/com.termux/files/usr/bin/env python
'\nPrint a Persian (Jalali) calendar with the current day highlighted. Converts the Gregorian date with its own Jalali arithmetic, prints the month grid with Persian month names, Persian digits and right-to-left alignment (through faprint) and marks today.\n\nUsage:\n    facal\n\nExamples:\n    $ facal Runs as a script (python facal.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/facal.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/facal.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
