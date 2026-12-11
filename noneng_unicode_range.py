#!/data/data/com.termux/files/usr/bin/env python
'\nFlag files that contain Arabic/Persian, CJK, kana or Hangul characters. Checks every text file (binaries are skipped with binaryornot) against the Unicode ranges of the major non-Latin scripts and reports the files with the detected scripts plus a short sample, optionally as JSON.\n\nUsage:\n    noneng_unicode_range\n\nExamples:\n    $ noneng_unicode_range Runs as a script (python noneng_unicode_range.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/noneng_unicode_range.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/noneng_unicode_range.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
