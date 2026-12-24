# brief-board

A reviewer can reject an incomplete task before handing it off. Workers can then
report status against the same brief without copying the text into a shared feed.

Python 3.9+; no install, build, account or network required. Try:

    python3 -m unittest
    python3 brief_board.py lint < example.txt
    python3 brief_board.py start < example.txt
    python3 brief_board.py done < example.txt

Lint succeeds silently. Missing, empty or repeated required headings and a
missing dash bullet under Acceptance fail before delivery. Use example.txt
as the format. This checks structure, not permission or quality.

Start, progress, ask and done each emit one JSON line with kind, stage and
the SHA-256 digest of the input text. Keep the same input for all four.
An ask is a signal, not a question or authorization. Identical briefs share
an identifier. Digests can be guessed for predictable text; keep the feed trusted.

For another board, implement post(record) and call send(text, board, "progress")
from brief_board. Handle retries and ordering in your adapter. Errors propagate.
MIT.
