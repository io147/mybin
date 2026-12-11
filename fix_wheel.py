#!/data/data/com.termux/files/usr/bin/env python
'\nFix WHEEL files in .whl archives so pip accepts them.\n\nFor a wheel to be accepted by pip, the tag encoded in its filename (the last three --separated components) must appear as one of the Tag: lines inside its .dist-info/WHEEL file, and that tag must be one of:\n\ncp314-cp314-android_24_armeabi_v7a cp3{9,10,11,12,13,14}-abi3-android_24_armeabi_v7a\n\nWheels that already satisfy this are left untouched. Otherwise the wheel is fixed so both agree:\n\n* If the filename already carries an acceptable tag (e.g. an abi3 one), the WHEEL file is rewritten to match it, so the tag is preserved. * Otherwise the wheel is renamed to the target tag and the WHEEL file is replaced with TARGET_CONTENT.\n\nUsage:\n    python fix_wheel.py # fix wheels in place python fix_wheel.py --check # only report what would change\n\n'
# Compatibility launcher: source relocated to python_dev_packaging/fix_wheel.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'python_dev_packaging/fix_wheel.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
