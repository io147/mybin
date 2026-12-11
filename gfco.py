#!/data/data/com.termux/files/usr/bin/env python
"\nConvert font files between the TTF/OTF/WOFF/WOFF2/EOT containers. Converts each input to the --to format with fontTools through a four-worker executor (--pool-method), writes the results into --output-dir or next to the source and removes the originals with -r.\n\nUsage:\n    gfco FONT [...] --to ttf|otf|woff|woff2|eot [--output-dir DIR] [-r]\n\nPositional arguments:\n    input_files ... Path(s) to font file(s) to convert.\n\nOptions:\n    --to Target format (ttf, otf, woff, woff2, eot). Defaults to 'ttf'. --output-dir Optional output directory for converted fonts. -r, --remove Remove the original font file if conversion is successful. --pool-method Method/Executor strategy to use with 4 workers. Defaults to 'imap_unordered'.\n\nExamples:\n    $ gfco fonts/*.otf --to woff2\n\nCommand-line script:\n    run python gfco.py or the gfco command.\n\n"
# Compatibility launcher: source relocated to python_dev_packaging/gfco.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/gfco.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
