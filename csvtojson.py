#!/data/data/com.termux/files/usr/bin/env python
'\nConvert a CSV file into a JSON list of row objects. Reads the CSV with :class:`csv.DictReader` and writes <name>.json next to the input, indented by four spaces.\n\nUsage:\n    csvtojson INPUT.csv\n\nExamples:\n    $ csvtojson table.csv Runs as a script (python csvtojson.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/csvtojson.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/csvtojson.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
