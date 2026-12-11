#!/data/data/com.termux/files/usr/bin/env python
'\nConvert an .m4a audio file to MP3 with ffmpeg. Transcodes the input with libmp3lame at 64 kbit/s (video streams dropped), writes <name>.mp3 next to it and prints the input/output sizes and their ratio.\n\nUsage:\n    m4a2mp3 SONG.m4a\n\nExamples:\n    $ m4a2mp3 podcast.m4a Runs as a script (python m4a2mp3.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to audio_video_media/m4a2mp3.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'audio_video_media/m4a2mp3.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
