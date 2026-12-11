#!/data/data/com.termux/files/usr/bin/env python
'\nRebuild a readable shell script from its flattened Python form. Tokenizes the flattened input, splits it back into statements, restores the indentation of the blocks and rewrites the heredocs that had been flattened, optionally formatting the result with black and extracting the heredoc bodies to files.\n\nUsage:\n    unflatten [flattened.py] [-o script.sh] [--extract] [--no-black]\n\nPositional arguments:\n    input Flattened file (default: stdin)\n\nOptions:\n    -o, --output Restored shell script (default: stdout) --extract Also write each heredoc body as a file --no-black Skip black formatting\n\nExamples:\n    $ unflatten flat.py -o restore.sh --extract\n\nCommand-line script:\n    run python unflatten.py or the unflatten command.\n\n'
# Compatibility launcher: source relocated to system_cli_automation/unflatten.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/unflatten.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
