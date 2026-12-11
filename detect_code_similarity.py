#!/data/data/com.termux/files/usr/bin/env python
'\nDetect the identical and similar Python files of a tree. Normalizes each file (comments and formatting dropped), hashes it, compares the pairs with difflib and optionally ssdeep/tlsh, and writes a JSON report of the exact duplicates and of the pairs above the similarity threshold (70 % by default).\n\nUsage:\n    detect_code_similarity [--dir DIR] [--threshold N] [--output report.json]\n\nOptions:\n    --dir Root directory to scan (default: current folder) --threshold Similarity threshold percentage (default: 70) --mp-method Parallel processing method to use --output Path for JSON output report --exclude-dir Directories to exclude\n\nExamples:\n    $ detect_code_similarity --dir src --threshold 85\n\nCommand-line script:\n    run python detect_code_similarity.py or the detect_code_similarity command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/detect_code_similarity.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/detect_code_similarity.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
