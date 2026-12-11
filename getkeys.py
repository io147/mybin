#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the keys of a JSON document into a text file. Recurses through the objects and the lists, writes the keys one per line to keys.txt (or -o) and can sort them (-s) and keep only the unique ones (-u).\n\nUsage:\n    getkeys INPUT.json [-o keys.txt] [-s] [-u]\n\nPositional arguments:\n    input Path to input JSON file\n\nOptions:\n    -o, --output Output text file (default: keys.txt) -s, --sort Sort keys alphabetically before writing -u, --unique Write only unique keys\n\nExamples:\n    $ getkeys data.json -s -u\n\nCommand-line script:\n    run python getkeys.py or the getkeys command.\n\n'
# Compatibility launcher: source relocated to documents_pdf/getkeys.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'documents_pdf/getkeys.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
