#!/data/data/com.termux/files/usr/bin/env python
'\nReport the file types and sizes of a directory. Scans the given path, groups the files by extension with their counts and sizes, prints the report (-s saves it to /sdcard/.dirinfo) and -i renders the same data as a Matplotlib bar chart in English or Persian.\n\nUsage:\n    dirinfo [-s] [-i chart.png] [-t english|persian] [PATH]\n\nPositional arguments:\n    path The directory to scan (default: current directory).\n\nOptions:\n    -s, --save Save the report to a file named .dirinfo in the current directory. -i, --image Save a Matplotlib bar chart of file types and sizes to the specified image file (e.g., chart.png). -t, --type Specify the language/type of the Matplotlib chart title and labels (default: english).\n\nExamples:\n    $ dirinfo -i chart.png ~/projects\n\nCommand-line script:\n    run python dirinfo.py or the dirinfo command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/dirinfo.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/dirinfo.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
