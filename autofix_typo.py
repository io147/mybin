#!/data/data/com.termux/files/usr/bin/env python
'\nFix typos in text files with learned substitution patterns. Learns the keyboard-adjacency and common-substitution patterns from a JSON database, proposes the corrections for the files of a directory and can apply them, optionally asking for confirmation and learning from each decision; --show-patterns dumps what was learned.\n\nUsage:\n    autofix_typo [--apply] [--interactive] [--dir DIR] [--db FILE]\n\nOptions:\n    --apply Actually apply fixes --interactive Interactive mode (learn from each fix) --dir Directory to process --db Learning database file --show-patterns Show learned patterns and exit\n\nExamples:\n    $ autofix_typo --dir notes/ --interactive\n\nCommand-line script:\n    run python autofix_typo.py or the autofix_typo command.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/autofix_typo.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/autofix_typo.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
