#!/data/data/com.termux/files/usr/bin/env python
'\nSpeech-to-text and text-to-speech utilities (transcribe, speak, play).\n\n'
# Compatibility launcher: source relocated to miscellaneous_review/speech_text_tool.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/speech_text_tool.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
