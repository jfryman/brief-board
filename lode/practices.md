Run python3 -m unittest, review changes, tag only reviewed releases.

## Canon
- `canon/` holds James's design docs, requirements and decisions; code + lode derive from it.
  Agents read and cite it, never edit it. enforced-by: CI `canon-guard` +
  CODEOWNERS `canon/** @jfryman`. Conflict with canon: quote it in an issue/MR comment, James edits.
