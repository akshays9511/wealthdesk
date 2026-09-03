"""WealthDesk agent package.

Applied at package import so every entry point is covered -- the Streamlit app,
`python -m wealthdesk.agent`, evaluate.py, and pytest alike.

On Windows the console defaults to cp1252, which cannot encode characters the
LLM routinely emits (U+2019 curly quote, U+2011 non-breaking hyphen, U+202F
narrow no-break space). Printing a response containing one raises
UnicodeEncodeError and kills the graph mid-request. errors="replace" guarantees
a log or response line can never crash a run.
"""

import sys

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")
