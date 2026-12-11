#!/data/data/com.termux/files/usr/bin/env python
'Summarize text files with NLTK frequency-based sentence scoring.\n\nScores sentences by stemmed word frequency minus stopwords and writes <stem>_summary<suffix> with the top-N sentences; downloads the required NLTK data on first run.\n'
# Compatibility launcher: source relocated to miscellaneous_review/nltk_summarizer.py.
from pathlib import Path as _Path
_source_file = _Path(__file__).parent / 'miscellaneous_review/nltk_summarizer.py'
exec(compile(_source_file.read_bytes(), str(_source_file), 'exec'), globals())
