#!/data/data/com.termux/files/usr/bin/env python
"\nPlot a mathematical expression and save it as plot.png. Accepts f(x)=<expression> on the command line, evaluates it over -10..10 with numpy (sin, cos, tan, sqrt, exp, log, pi and e are available) and renders a labelled Matplotlib figure to plot.png at 300 dpi.\n\nUsage:\n    plotter 'f(x)=EXPRESSION'\n\nExamples:\n    $ plotter 'f(x)=sin(x)/x' Runs as a script (python plotter.py) in the directory it should act on; the module can also be imported.\n\n"
# Compatibility launcher: source relocated to system_cli_automation/plotter.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'system_cli_automation/plotter.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
