#!/data/data/com.termux/files/usr/bin/env python
'\nOffline Persian to English (and back) dictionary lookup. Searches ~/dic.json for a word, lists the entries by --prefix, does a typo-tolerant --fuzzy search and, unless --no-fzf is given, lets fzf pick among the candidates; the results are printed with the Persian shaping of faprint.\n\nUsage:\n    fztrans WORD [--prefix P] [--fuzzy] [--no-fzf]\n\nPositional arguments:\n    word ... Word to translate\n\nOptions:\n    --prefix List words starting with prefix --fuzzy Fuzzy search (typo tolerant) --no-fzf Disable interactive fzf selector\n\nExamples:\n    $ fztrans کتاب --fuzzy\n\nCommand-line script:\n    run python fztrans.py or the fztrans command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/fztrans.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/fztrans.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
