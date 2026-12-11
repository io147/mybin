#!/data/data/com.termux/files/usr/bin/env python
"\nDownload helpers built on requests. get_resource fetches a URL (or a local path/file: URI) and returns its bytes, save_file stores it under the name derived from the URL (with a checksum for the duplicates) and the SaveToDisk stream wrapper adds a progress report while writing.\n\nUsage:\n    from urldownloader import get_resource, save_file\n\nExamples:\n    import urldownloader path = urldownloader.save_file('https://example.com/a.zip') Library module without a __main__ entry point; importing it does nothing.\n\n"
# Compatibility launcher: source relocated to web_network_download/urldownloader.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/urldownloader.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
