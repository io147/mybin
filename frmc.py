#!/data/data/com.termux/files/usr/bin/env python
'\nStrip comments from configuration, shell and make-style files in place. Walks the tree, picks the files whose name or extension is in the allow-list (Makefile, Dockerfile, .env*, .ini, .conf, requirements.txt, shell dialects ...) and removes the full-line comments while leaving shebangs, #! lines and code-only # characters untouched. Python, YAML and other languages are skipped.\n\nUsage:\n    frmc [paths ...]\n\nExamples:\n    $ frmc . $ frmc ~/dotfiles Runs as a script (python frmc.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to text_language_translation/frmc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/frmc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
