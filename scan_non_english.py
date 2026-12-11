#!/data/data/com.termux/files/usr/bin/env python
'\nRecursively scan files under the current directory for non-English text (Persian/Arabic, Chinese, Japanese, Korean) using Unicode ranges.\n\n- Skips symlinks and .git directories - Skips binary files (binaryornot) - Looks inside archives too (zip/whl/jar, tar, tar.gz/bz2/xz, .gz/.bz2/.xz), including archives nested inside archives, via fswalk - Live console output as matches are found - Writes a JSON report at the end\n\n'
# Compatibility launcher: source relocated to text_language_translation/scan_non_english.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/scan_non_english.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
