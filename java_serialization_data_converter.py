#!/data/data/com.termux/files/usr/bin/env python
'\nConvert a Java serialized binary into JSON. Parses the stream with javaobj, turns the Java objects and strings into dictionaries (dropping the internal fields) and writes the list to the requested JSON file.\n\nUsage:\n    java_serialization_data_converter INPUT.bin OUTPUT.json\n\nExamples:\n    $ java_serialization_data_converter session.bin session.json Runs as a script (python java_serialization_data_converter.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to data_formats_databases/java_serialization_data_converter.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'data_formats_databases/java_serialization_data_converter.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
