#!/data/data/com.termux/files/usr/bin/env python
'\nDetect and optionally fix the misspelled words of a text file with Hunspell. Checks each line against the Hunspell dictionary (-d/--affix, or the ones it discovers with --list-dicts) in a process pool, prints the unknown words and with -a replaces them with the first suggestion.\n\nUsage:\n    hunspeller FILE [-a] [-d DIC] [--affix AFF] [--list-dicts]\n\nPositional arguments:\n    file Path to the text file to check\n\nOptions:\n    -a, --autofix Automatically correct misspelled words in the file -d, --dictionary Path to Hunspell dictionary file (.dic) --affix Path to Hunspell affix file (.aff) --list-dicts List available Hunspell dictionaries and exit\n\nExamples:\n    $ hunspeller notes.txt -a\n\nCommand-line script:\n    run python hunspeller.py or the hunspeller command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/hunspeller.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/hunspeller.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
