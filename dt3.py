#!/data/data/com.termux/files/usr/bin/env python
'\nTranslate a text file in independently resumable chunks with many backends. Supports DeepL, deep_translator, translate, Bing, googletrans, pygoogletranslation, boto3, Azure, Baidu, Alibaba and Watson, maps the language codes per backend, atomically saves the chunk results, skips the identity translations and logs to a rotating file.\n\nUsage:\n    dt3 -i input.txt -o out.json [-s auto] [-t en] [-b BACKEND]\n\nOptions:\n    -i, --input -o, --output --failed -s, --source -t, --target -b, --backend -d, --delay --chunk-size --save-every --no-continue\n\nExamples:\n    $ dt3 -i article.txt -o article.json -t en\n\nCommand-line script:\n    run python dt3.py or the dt3 command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/dt3.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/dt3.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
