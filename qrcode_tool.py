#!/data/data/com.termux/files/usr/bin/env python
"\nRead and generate QR codes. The read subcommand decodes the codes of the given images or directories with pyzbar or OpenCV (--qr-only, --data-only, --json) and make renders a new code from the data with the qrcode package.\n\nUsage:\n    qrcode_tool {read,make} [options]\n\nPositional arguments:\n    images ... data\n\nSubcommands:\n    read Decode codes in image file(s)/dir(s) make Generate a QR code image (needs qrcode pkg)\n\nOptions:\n    --qr-only Ignore non-QR barcodes (qrcoder) --data-only Print payloads only --verbose Also print symbol positions --json JSON output -o, --output --size Force square pixel size\n\nExamples:\n    $ qrcode_tool read qr.png $ qrcode_tool make 'hello' -o hello.png\n\nCommand-line script:\n    run python qrcode_tool.py or the qrcode_tool command.\n\n"
# Compatibility launcher: source relocated to python_dev_packaging/qrcode_tool.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/qrcode_tool.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
