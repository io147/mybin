#!/data/data/com.termux/files/usr/bin/env python
'\nGroup a list of movie URLs into one text file per movie. Reads the URLs from the given file, takes the name that follows /series/ in each URL and writes the URLs of each movie to split_movies/<movie>.txt with a sanitised file name.\n\nUsage:\n    split_movies_list MOVIES.txt\n\nExamples:\n    $ split_movies_list links.txt Runs as a script (python split_movies_list.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to audio_video_media/split_movies_list.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'audio_video_media/split_movies_list.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
