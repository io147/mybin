#!/data/data/com.termux/files/usr/bin/env python
'\nTranslate text files in place with an AI model. Collects the files of the requested extensions (txt and md by default), translates each one with the OpenAI client and falls back to Gemini when OpenAI is unavailable, writing the translation over the original in the target language.\n\nUsage:\n    aitrans [-e txt,md] [-l LANGUAGE]\n\nOptions:\n    -e, --extensions Comma-separated file extensions to look for (default: txt,md) -l, --lang Target translation destination language (default: English)\n\nExamples:\n    $ aitrans -l English -e md Needs an API key for OpenAI or Gemini and overwrites the source files with their translation.\n\n'
# Compatibility launcher: source relocated to text_language_translation/aitrans.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/aitrans.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
