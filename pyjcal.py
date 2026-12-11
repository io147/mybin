#!/data/data/com.termux/files/usr/bin/env python
"\nPrint a Jalali (Persian) calendar, or convert a date to Jalali. Without arguments the current month is rendered as a calendar grid; jdate prints today's Jalali date and accepts a format string (-f), a language (-l) and an explicit Gregorian date to convert. The date arithmetic lives in the JalaliDate/JalaliCalendar/JalaliDateFormatter classes.\n\nUsage:\n    pyjcal [jdate [-f FORMAT] [-l LANG] [YYYY-MM-DD]]\n\nExamples:\n    $ pyjcal $ pyjcal jdate -f '%Y/%m/%d' Runs as a script (python pyjcal.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to text_language_translation/pyjcal.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/pyjcal.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
