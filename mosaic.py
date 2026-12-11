#!/data/data/com.termux/files/usr/bin/env python
'\nBuild a photo mosaic from a folder of tile images. Loads and resizes the tiles, matches each grid cell of the target image to the tile with the closest average colour and blends the tile layer with the target (OVERLAY_STRENGTH) before saving the mosaic. The paths, grid size, tile size and blend strength are module constants.\n\nUsage:\n    python mosaic.py\n\nExamples:\n    $ python mosaic.py Configure FOLDER_OF_IMAGES, IMAGE_TO_MAKE and the grid constants before running.\n\n'
# Compatibility launcher: source relocated to images_graphics_fonts/mosaic.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'images_graphics_fonts/mosaic.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
