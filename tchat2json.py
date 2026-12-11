#!/data/data/com.termux/files/usr/bin/env python
'\nConvert a chat export into JSON, CSV or SQLite. Parses the [YYYY-MM-DD HH:MM:SS] user: message lines into per-user message groups, optionally merges consecutive messages of the same user or removes the timestamps, and writes the chosen output format.\n\nUsage:\n    tchat2json INPUT [--time] [--merge] [--remove] [-o OUTPUT]\n\nPositional arguments:\n    input ...\n\nOptions:\n    -t, --time -o, --output -m, --merge -r, --remove\n\nExamples:\n    $ tchat2json chat.txt -o chat.json\n\nCommand-line script:\n    run python tchat2json.py or the tchat2json command.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/tchat2json.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/tchat2json.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
