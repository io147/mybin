#!/data/data/com.termux/files/usr/bin/env python
'\nCount the word frequencies of the files below the current directory. Matches the lowercase words of each text file, counts them in a process pool and writes the totals with a timestamp to counter.json.\n\nUsage:\n    word_freq_counter\n\nExamples:\n    $ word_freq_counter Runs as a script (python word_freq_counter.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/word_freq_counter.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/word_freq_counter.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
