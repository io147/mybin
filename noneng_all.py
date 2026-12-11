#!/data/data/com.termux/files/usr/bin/env python
'\nDetect the language of every file below a directory. Runs pycld2, gcld3, cld3, langdetect, py3langid, fast-langdetect or lingua (-b) on each file and prints the language and the confidence, with --only-non-english for the filtered list.\n\nUsage:\n    noneng_all [ROOT] [-b BACKEND] [--only-non-english]\n\nPositional arguments:\n    root Root directory to scan (default: .)\n\nOptions:\n    -b, --backend Language detection backend (default: pycld2) --only-non-english Only print files detected as non-English\n\nExamples:\n    $ noneng_all ~/docs -b lingua --only-non-english\n\nCommand-line script:\n    run python noneng_all.py or the noneng_all command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/noneng_all.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/noneng_all.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
