#!/data/data/com.termux/files/usr/bin/env python
'\nExtract URLs/links from a Telegram channel using Telethon.\n\n'
# Compatibility launcher: source relocated to web_network_download/telegram_link_extractor.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'web_network_download/telegram_link_extractor.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
