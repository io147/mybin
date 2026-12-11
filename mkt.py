#!/data/data/com.termux/files/usr/bin/env python
'\nGenerate a structural HTML skeleton template from a URL or a local page. Drops the scripts, styles, media and SVGs, keeps the class/id/role attributes up to --max-depth, preserves the head CSS for the visual fidelity and writes the template to -o or prints it.\n\nUsage:\n    mkt SOURCE [-o OUTDIR] [-d DEPTH] [--print]\n\nPositional arguments:\n    source Website URL or path to a local HTML file\n\nOptions:\n    -o, --out-dir -n, --name Base filename (no extension) -d, --max-depth --print Print to stdout instead of writing a file\n\nExamples:\n    $ mkt https://example.com -o skeletons\n\nCommand-line script:\n    run python mkt.py or the mkt command.\n\n'
# Compatibility launcher: source relocated to web_network_download/mkt.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/mkt.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
