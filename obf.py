#!/data/data/com.termux/files/usr/bin/env python
'\nObfuscate a shell script into three-character variables evaluated at the end. Splits the script into three-character chunks, assigns each chunk to a generated variable name and finishes with a single eval that concatenates them, so the original text is no longer readable in the file.\n\nUsage:\n    obf SCRIPT.sh\n\nExamples:\n    $ obf install.sh > obfuscated.sh Runs as a script (python obf.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/obf.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/obf.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
