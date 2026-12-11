#!/data/data/com.termux/files/usr/bin/env python
'\nTranslate a text file in chunks while saving the progress. Splits the input into 2500-character chunks, translates them with the chosen backend (deep_translator, DeepL, translate, Bing, googletrans, pygoogletranslation), saves chunks.json every ten chunks, keeps a failed.txt list and --no-continue starts from scratch.\n\nUsage:\n    dt4 [-i input.txt] [-o chunks.json] [-s en] [-t fr]\n\nOptions:\n    -i, --input Input text file -o, --output Output JSON file --failed Failed chunk indices file -s, --source Source language code -t, --target Target language code -b, --backend Translator backend -d, --delay Delay between requests in seconds --chunk-size Characters per chunk --save-every Save JSON every N chunks --no-continue Start fresh, ignore existing output\n\nExamples:\n    $ dt4 -i book.txt -t en\n\nCommand-line script:\n    run python dt4.py or the dt4 command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/dt4.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/dt4.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
