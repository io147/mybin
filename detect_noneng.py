#!/data/data/com.termux/files/usr/bin/env python
'\nDetect the Chinese, Persian, Japanese and Korean text in files. Matches the CJK, kana, hangul and Arabic script ranges in the files below a directory (10 MB limit), reports the hits and with -c copies each file into ~/tmp/langs/<lang>; it is a dry run by default.\n\nUsage:\n    detect_noneng [-c] [directory]\n\nPositional arguments:\n    directory Root directory to scan (default: current dir)\n\nOptions:\n    -c, --copy Copy matched files into ~/tmp/langs/<lang>/ directories\n\nExamples:\n    $ detect_noneng -c ~/downloads\n\nCommand-line script:\n    run python detect_noneng.py or the detect_noneng command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/detect_noneng.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/detect_noneng.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
