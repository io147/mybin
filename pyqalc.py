#!/data/data/com.termux/files/usr/bin/env python
"\nQuick command-line calculator with unit conversion. Evaluates the arithmetic, the scientific functions and the unit conversions with :class:`decimal.Decimal` at 28 digits, honours the -p precision and the -d degrees mode for the trigonometry and offers an interactive shell with -i.\n\nUsage:\n    pyqalc EXPRESSION [-p PRECISION] [-d] [-i]\n\nPositional arguments:\n    expression ... Mathematical expression to evaluate\n\nOptions:\n    -f, --format Output format (default: auto) -p, --precision Decimal precision (default: 15) -d, --degrees Use degrees instead of radians for trig functions -i, --interactive Start interactive calculator mode\n\nExamples:\n    $ pyqalc '3 km to m' $ pyqalc -i\n\nCommand-line script:\n    run python pyqalc.py or the pyqalc command.\n\n"
# Compatibility launcher: source relocated to system_cli_automation/pyqalc.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/pyqalc.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
