"""Validate a task brief and emit status events without sending its contents."""
import hashlib, json, re, sys

def event(text):
    fields={}
    for line in text.splitlines():
        match=re.fullmatch(r'([A-Za-z -]+):\s*(.*)',line)
        if match:
            field=match[1].lower().strip()
            if field in fields: raise ValueError('duplicate heading')
            fields[field]=match[2].strip()
        elif line.strip():
            if not fields: raise ValueError('expected heading')
            fields[field]+='\n'+line.strip()
    for key in ('goal','scope','non-goals','acceptance','authority','output limits','handoff'):
        if not fields.get(key,'').strip(): raise ValueError('missing '+key)
    if not re.search(r'(?m)^- \S',fields['acceptance']):
        raise ValueError('expected acceptance bullet')
    return dict(kind='brief.validated',digest=hashlib.sha256(text.encode()).hexdigest())

from typing import Protocol
import argparse


class Board(Protocol):
    def post(self, record: dict) -> None: ...


class JsonLines:
    def __init__(self, stream):
        self.stream = stream

    def post(self, record):
        print(json.dumps(record), file=self.stream, flush=True)


def send(text: str, board: Board, stage="start"):
    record = event(text)
    if stage not in ("start", "progress", "ask", "done"):
        raise ValueError("invalid stage")
    record["stage"] = stage
    board.post(record)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["lint", "start", "progress", "ask", "done"])
    args = parser.parse_args()
    try:
        text = sys.stdin.read()
        if args.stage == "lint":
            event(text)
        else:
            send(text, JsonLines(sys.stdout), args.stage)
    except (ValueError, OSError) as error:
        sys.exit(str(error))
