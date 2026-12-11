#!/data/data/com.termux/files/usr/bin/env python
"\nCSS merger and minifier. The join subcommand concatenates the CSS files of the given directories into one file and rewrites the Google-Fonts imports and the remote @font-face URLs to --font-dir, minify runs the cleancss utility at the requested -l optimisation level.\n\nUsage:\n    merge_css {join,minify} [-i INPUT] [-o OUTPUT] [--font-dir DIR]\n\nSubcommands:\n    join Join CSS files and rewrite font URLs minify Minify CSS files using 'cleancss' utility\n\nOptions:\n    -i, --input Input directories or CSS files -o, --output Output file path --font-dir Local path to rewrite external fonts to -l, --level Optimization level (e.g., 2 for -O2)\n\nExamples:\n    $ merge_css join -i static/css -o bundle.css --font-dir fonts/ $ merge_css minify -i bundle.css -l 2\n\nCommand-line script:\n    run python merge_css.py or the merge_css command.\n\n"
# Compatibility launcher: source relocated to web_network_download/merge_css.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/merge_css.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
