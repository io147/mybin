#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the functions, classes and constants of Python files and archives. Parses the sources with ast or tree-sitter, collects the module-level uppercase constants, writes each entity into a per-type output folder with the imports it needs and a global_imports module, and also reads the .py members of zip, wheel, tar and zstd archives in a worker pool.\n\nUsage:\n    cext [-d DIR] [-t]\n\nOptions:\n    -t, --tmp Write output to ~/tmp/output/ instead of ./output/ -d, --dir Root directory to scan (default: current directory)\n\nExamples:\n    $ cext -d src/\n\nCommand-line script:\n    run python cext.py or the cext command.\n\n'
# Compatibility launcher: source relocated to archive_compression/cext.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/cext.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
