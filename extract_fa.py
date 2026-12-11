#!/data/data/com.termux/files/usr/bin/env python
'extract_fa.py — extract unique Persian words from text files.\n\nWalks the current directory (".") with a generator-style filesystem walker,\nskips binary files (via the `binaryornot` package), extracts Persian words\nwith the `spasy` package tokenizer, and writes the sorted unique words to\n``fa.txt`` (one word per line).\n\nFiles are processed in parallel by 4 worker processes; a progress bar is\nrendered with `rich`.\n\nUsage:\n    python extract_fa.py                 # walk ".", write ./fa.txt\n    python extract_fa.py -o out/fa.txt   # custom output path\n    python extract_fa.py -j 4            # number of workers (default 4)\n    python extract_fa.py --min-len 2     # drop 1-char tokens\n\nRequirements:\n    pip install spasy binaryornot rich\n'
# Compatibility launcher: source relocated to text_language_translation/extract_fa.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'text_language_translation/extract_fa.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
