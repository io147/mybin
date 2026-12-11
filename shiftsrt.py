#!/data/data/com.termux/files/usr/bin/env python
'\nShift SRT subtitle timestamps in place.\n\n'
# Compatibility launcher: source relocated to audio_video_media/shiftsrt.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'audio_video_media/shiftsrt.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
