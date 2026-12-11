#!/data/data/com.termux/files/usr/bin/env python
'\nConvert Windows .bat scripts into executable bash scripts. Translates the common batch commands (echo, cd, dir, del, copy, move, ren, type, findstr, if exist ...) and %VAR% variables into their shell equivalents. Every *.bat below the given directory becomes a *.sh with mode 755 and the original is removed.\n\nUsage:\n    bat2bash [DIRECTORY]\n\nExamples:\n    $ bat2bash ./scripts Runs as a script (python bat2bash.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/bat2bash.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/bat2bash.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
