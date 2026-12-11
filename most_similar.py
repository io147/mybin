#!/data/data/com.termux/files/usr/bin/env python
"\nFind the Python scripts of ~/bin that are most similar to a given file. Compares the target with every script in the folder using a normalized AST hash, a line-level difflib score and an ssdeep fuzzy score, prints the best --top matches per method and can report each comparison live with -v.\n\nUsage:\n    most_similar FILE [--bin-dir DIR] [--top N] [-v]\n\nPositional arguments:\n    file Target Python file to compare\n\nOptions:\n    --bin-dir Directory to search (default: ~/bin) --top Number of results per method (default: 3) -v, --verbose Show each comparison result live as it's computed\n\nExamples:\n    $ most_similar tool.py --top 5\n\nCommand-line script:\n    run python most_similar.py or the most_similar command.\n\n"
# Compatibility launcher: source relocated to git_github/most_similar.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/most_similar.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
