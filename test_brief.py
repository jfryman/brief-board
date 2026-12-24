import unittest
from brief_board import event
sample="""Goal: Review demo
Scope: Sample document
Non-goals: Changes
Acceptance:
- Count all headings
Authority: Read only
Output limits: One line
Handoff: Report"""
class Test(unittest.TestCase):
    def test_no_payload(self):
        self.assertEqual(set(event(sample)),{'kind','digest'})
    def test_missing(self):
        with self.assertRaises(ValueError):event(sample.split('Handoff')[0])
    def test_duplicate(self):
        with self.assertRaises(ValueError):event(sample+'\nGoal: Different')

from brief_board import send, JsonLines
import io, json
from unittest.mock import Mock


class Delivery(unittest.TestCase):
    def test_invalid(self):
        board = Mock()
        for text, stage in [("", "start"), (sample, "other"), (sample.replace("- ", ""), "done")]:
            with self.assertRaises(ValueError):
                send(text, board, stage)
        board.post.assert_not_called()

    def test_stream(self):
        buf = io.StringIO()
        for stage in ("start", "progress", "ask", "done"):
            send(sample, JsonLines(buf), stage)
        rows = list(map(json.loads, buf.getvalue().splitlines()))
        self.assertEqual([r["stage"] for r in rows], ["start", "progress", "ask", "done"])
        self.assertEqual(len({r["digest"] for r in rows}), 1)
        self.assertNotIn("Review demo", buf.getvalue())

    def test_adapter(self):
        board = Mock()
        send(sample, board)
        board.post.assert_called_once_with(dict(event(sample), stage="start"))

    def test_failure(self):
        board = Mock()
        board.post.side_effect = OSError()
        with self.assertRaises(OSError):
            send(sample, board)
