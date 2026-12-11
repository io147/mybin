#!/data/data/com.termux/files/usr/bin/env python
'Extract subtitle tracks from Matroska (MKV) files.\n\nParses the EBML structure manually (segment, tracks, clusters), lists subtitle tracks and writes the selected track(s) out as SRT-like text with a progress display.\n'
# Compatibility launcher: source relocated to audio_video_media/subtitle_extract.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'audio_video_media/subtitle_extract.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
