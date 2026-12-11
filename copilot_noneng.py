#!/data/data/com.termux/files/usr/bin/env python
'\nDetect the non-English lines of text files. Runs gcld3, pycld2 and langdetect on each line, combines their votes, reports the lines that are not English in a JSON file and parallelises either by file (default) or by line.\n\nUsage:\n    copilot_noneng [paths ...] [--out report.json] [--parallel-mode file|line]\n\nPositional arguments:\n    paths ... Files or directories (default: .)\n\nOptions:\n    --out, -o Output JSON file. --max-line-length Max chars per line. --parallel-mode Parallelism mode: file (default) or line (inside each file).\n\nExamples:\n    $ copilot_noneng docs/ -o noneng.json\n\nCommand-line script:\n    run python copilot_noneng.py or the copilot_noneng command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/copilot_noneng.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/copilot_noneng.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
