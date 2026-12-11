#!/data/data/com.termux/files/usr/bin/env python
'\nDetect and extract an archive or compressed file whatever its format. Sniffs the magic bytes, ranks the candidate decoders and tries them in order: libarchive, the stream decompressors (gzip, bz2, lzma, brotli, zstd, lzma, cramjam), tarfile, zipfile, py7zr, rarfile, acefile, cabarchive and pycdlib, with a pickle fallback. Members are written under a safe path.\n\nUsage:\n    trydecomp FILE [OUTDIR]\n\nExamples:\n    $ trydecomp mystery.bin out/ Runs as a script (python trydecomp.py) in the directory it should act on; the module can also be imported.\n\n'
# Compatibility launcher: source relocated to archive_compression/trydecomp.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'archive_compression/trydecomp.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
