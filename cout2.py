#!/data/data/com.termux/files/usr/bin/env python
'\nComment or un-comment a line range with the right token per language. The comment subcommand picks the token from the extension (#, //, --, ; ...) or --token, can undo with --undo and offers --dry-run, --stdout and --backup.\n\nUsage:\n    cout2 comment FILE START [END] [--undo] [--token TOKEN]\n\nPositional arguments:\n    file start First line (1-based) end Last line (default: EOF)\n\nSubcommands:\n    comment Comment (or --undo) lines START..END\n\nOptions:\n    --token Comment token override, e.g. --token // --undo Uncomment instead of commenting -n, --dry-run Only report how many lines change --stdout Print result instead of writing the file --backup Keep a .bak copy before writing\n\nExamples:\n    $ cout2 comment main.rs 5 20\n\nCommand-line script:\n    run python cout2.py or the cout2 command.\n\n'
# Compatibility launcher: source relocated to text_language_translation/cout2.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/cout2.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
