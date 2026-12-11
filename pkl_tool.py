#!/data/data/com.termux/files/usr/bin/env python
"\nConvert, inspect or dump pickle files. The to-json subcommand serialises the payload (bytes as base64, the non-JSON types as strings), inspect describes the structure and the types with a --max-repr preview and to-raw writes a bytes payload verbatim.\n\nUsage:\n    pkl_tool {to-json,inspect,to-raw} FILE.pkl [-o OUT] [--stdout]\n\nPositional arguments:\n    files ... file\n\nSubcommands:\n    to-json Convert .pkl to .json inspect Describe a pickle's payload to-raw Write a bytes payload verbatim\n\nOptions:\n    -o, --output Single-file output --indent --stdout --max-repr --force-repr Non-bytes: write repr() as text\n\nExamples:\n    $ pkl_tool inspect model.pkl Unpickling executes code; only open files you trust.\n\n"
# Compatibility launcher: source relocated to data_formats_databases/pkl_tool.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/pkl_tool.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
