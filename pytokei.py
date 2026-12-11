#!/data/data/com.termux/files/usr/bin/env python
'\nCount the code, comment and blank lines by language. Detects the language from the extension or the shebang, counts the code/comment/blank lines per file, skips the binaries and the excluded paths and prints the per-language totals (--no-report silences the summary).\n\nUsage:\n    pytokei [ROOT] [--exclude SUBSTR] [--no-report]\n\nPositional arguments:\n    root Root directory to analyze. Default: current directory.\n\nOptions:\n    --no-report Suppress final statistics report (pytokei2.py behavior). --exclude Substrings to exclude from paths. Can be repeated. Default: .git\n\nExamples:\n    $ pytokei . --exclude node_modules\n\nCommand-line script:\n    run python pytokei.py or the pytokei command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/pytokei.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/pytokei.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
