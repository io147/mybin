#!/data/data/com.termux/files/usr/bin/env python
'\nDetect the non-English text files of a directory. Detects the language of each text file with pycld2 (or the -b backend) on a 4 KB sample, skipping the files with too few letters, prints the detected language and optionally saves the report; the files are scanned in a pool.\n\nUsage:\n    noneng [paths ...] [-b pycld2|gcld3|langdetect]\n\nPositional arguments:\n    paths ... Files or directories to scan. Defaults to the current directory.\n\nOptions:\n    -b, --backend Language-detection backend. Defaults to pycld2.\n\nExamples:\n    $ noneng docs/ -b gcld3\n\nCommand-line script:\n    run python noneng.py or the noneng command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/noneng1.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/noneng1.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
