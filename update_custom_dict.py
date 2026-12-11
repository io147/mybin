#!/data/data/com.termux/files/usr/bin/env python
'\nBuild a word-frequency JSON from the files below the current directory. Tokenizes the text files (regex by default, or nltk, blingfire, sacremoses, spacy, pyonmttok) in a pool, counts the words and writes them to word_freq.json for the ~/.personal_dict used by the spelling tools.\n\nUsage:\n    update_custom_dict [--tokenizer regex|nltk|blingfire|sacremoses|spacy|pyonmttok]\n\nOptions:\n    -t, --tokenizer\n\nExamples:\n    $ update_custom_dict -t nltk\n\nCommand-line script:\n    run python update_custom_dict.py or the update_custom_dict command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/update_custom_dict.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/update_custom_dict.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
