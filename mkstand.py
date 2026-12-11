#!/data/data/com.termux/files/usr/bin/env python
'\nBundle HTML pages and their CSS into standalone documents. Inlines the local and remote stylesheets, rewrites the url(...) references as data URIs, embeds the images as base64 and writes the self-contained .html/.css files, fetching the remote resources with a 20-second timeout in a small pool.\n\nUsage:\n    mkstand [paths ...]\n\nPositional arguments:\n    paths ... Files or directories to process (default: current directory)\n\nExamples:\n    $ mkstand dist/\n\nCommand-line script:\n    run python mkstand.py or the mkstand command.\n\n'
# Compatibility launcher: source relocated to web_network_download/mkstand.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/mkstand.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
