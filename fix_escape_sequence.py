#!/data/data/com.termux/files/usr/bin/env python
'\nRewrite string literals that raise SyntaxWarning: invalid escape sequence. Tokenizes each module, detects backslash sequences that are not valid escapes and either prefixes the literal with r (when it contains no valid escapes) or doubles the offending backslashes. --dry-run reports the files without writing, --quiet hides the per-file lines.\n\nUsage:\n    fix_escape_sequence [options] [paths ...]\n\nPositional arguments:\n    paths ...\n\nOptions:\n    -n, --dry-run -q, --quiet\n\nExamples:\n    $ fix_escape_sequence src/ --dry-run\n\nCommand-line script:\n    run python fix_escape_sequence.py or the fix_escape_sequence command.\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/fix_escape_sequence.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/fix_escape_sequence.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
