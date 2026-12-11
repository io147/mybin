#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the keys or the values of a JSON file into a text file. Flattens the nested document, writes one key (or one value) per line to keys.txt/values.txt or to -o, sorts them with --sort and deduplicates the result.\n\nUsage:\n    get_keys INPUT.json [-k|-v] [-o OUT.txt] [--sort]\n\nPositional arguments:\n    input Path to input JSON file\n\nOptions:\n    -o, --output Output text file (default: keys.txt or values.txt) -k, --keys Extract keys to keys.txt (default) -v, --values Extract values to values.txt --sort Sort output lines\n\nExamples:\n    $ get_keys data.json --values --sort\n\nCommand-line script:\n    run python get_keys.py or the get_keys command.\n\n'
# Compatibility launcher: source relocated to filesystem_cleanup/get_keys.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'filesystem_cleanup/get_keys.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
