#!/data/data/com.termux/files/usr/bin/env python
'\nExtract python here-documents from shell scripts into standalone Python files. Finds python <<EOF style blocks, re-indents the captured code and writes it next to the caller as <script>.py (<script>_1.py, _2 ... when a script contains several blocks), formatting the result along the way.\n\nUsage:\n    bash2py SCRIPT.sh\n\nExamples:\n    $ bash2py install.sh Runs as a script (python bash2py.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/bash2py.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/bash2py.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
