#!/data/data/com.termux/files/usr/bin/env python
'\nDeobfuscate a bash script whose commands are assembled from variables and eval. Parses the string assignments in the file, substitutes the variables into the eval string, removes the escape noise and prints (or writes with -o) the readable script. Variables that cannot be resolved are reported instead of guessed.\n\nUsage:\n    deob OBFUSCATED.sh [-o OUTPUT]\n\nPositional arguments:\n    input Obfuscated bash file\n\nOptions:\n    -o, --output Output path (optional)\n\nExamples:\n    $ deob payload.sh -o cleaned.sh\n\nCommand-line script:\n    run python deob.py or the deob command.\n\n'
# Compatibility launcher: source relocated to git_github/deob.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'git_github/deob.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
