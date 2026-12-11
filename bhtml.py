#!/data/data/com.termux/files/usr/bin/env python
'\nBeautify HTML files in parallel with js-beautify. Runs html-beautify on the .html/.htm/.xhtml files (plus the suffixes passed with --ext) through a temporary file and eight workers, logging only the warnings with --quiet.\n\nUsage:\n    bhtml [options] [paths ...]\n\nPositional arguments:\n    paths ... Files or directories to process\n\nOptions:\n    --ext Extra file suffix to include (repeatable), e.g. --ext .vue -q, --quiet Only log warnings and errors.\n\nExamples:\n    $ bhtml --ext .vue templates/\n\nCommand-line script:\n    run python bhtml.py or the bhtml command.\n\n'
# Compatibility launcher: source relocated to archive_compression/bhtml.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/bhtml.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
