#!/data/data/com.termux/files/usr/bin/env python
"\nTranslate the lines of a text file with progress saving. Groups the lines into chunks of 2000 characters, translates them with deep_translator in parallel, saves the progress every ten chunks and on interruption, and writes plain text, JSON or merged source/translation pairs (-o).\n\nUsage:\n    dt2 -i input.txt [-s ru] [-t en] [-o json|text|merged]\n\nOptions:\n    -i, --input Input text file (one phrase per line) -s, --source Source language code (default: ru) -t, --target Target language code (default: en) -o, --output-type Output type: 'text' (translated lines only), 'json' (structured JSON; failed lines go to a separate file), 'merged' (source line + translation line pairs). Default: json --max-chunk-size --save-interval\n\nExamples:\n    $ dt2 -i messages.txt -o merged\n\nCommand-line script:\n    run python dt2.py or the dt2 command.\n\n"
# Compatibility launcher: source relocated to text_language_translation/dt2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/dt2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
