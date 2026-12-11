#!/data/data/com.termux/files/usr/bin/env python
'\nFormat web and Markdown files in place with prettier. Runs prettier -w over the given files, or over every .html/.js/.ts/.tsx/.md/.scss/.coffee file below the current directory, skipping empty and single-line files and rewriting the Android /storage/emulated/0 prefix to /sdcard. Files are processed in parallel.\n\nUsage:\n    pret [files ...]\n\nExamples:\n    $ pret src/ Runs as a script (python pret.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to web_network_download/pret.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/pret.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
