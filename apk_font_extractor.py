#!/data/data/com.termux/files/usr/bin/env python
'\nExtract the TTF/WOFF/WOFF2 fonts packed inside APK files. Opens each APK with zipfile, pulls the .ttf/.woff/.woff2 members (also the fonts embedded as base64 resources), names them from their internal font names and writes them to the output directory with eight fixed workers.\n\nUsage:\n    apk_font_extractor [apks or directories] [-o OUTDIR]\n\nPositional arguments:\n    inputs ... Input APK files or directories (default: current directory)\n\nOptions:\n    -o, --output Output directory for extracted fonts (default: fonts) -v, --verbose Enable verbose logging\n\nExamples:\n    $ apk_font_extractor apps/ -o fonts\n\nCommand-line script:\n    run python apk_font_extractor.py or the apk_font_extractor command.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/apk_font_extractor.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/apk_font_extractor.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
