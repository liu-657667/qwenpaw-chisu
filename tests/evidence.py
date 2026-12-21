"""Deterministic state and retry deadline tests; no GitHub request."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("inbox", Path(__file__).resolve().parents[1] / "github-pr-inbox/inbox.py")
inbox = importlib.util.module_from_spec(spec)
spec.loader.exec_module(inbox)


class EvidenceTests(unittest.TestCase):
    def test_retry_headers(self):
        self.assertEqual(inbox.reset_time({"retry-after": "90"}, 1000.25), 1091)
        self.assertEqual(inbox.reset_time({"retry-after": "Thu, 01 Jan 1970 00:20:00 GMT"}, 1000), 1200)
        self.assertEqual(inbox.reset_time({"retry-after": "20", "x-ratelimit-remaining": "0",
                                          "x-ratelimit-reset": "1100"}, 1000), 1100)
        self.assertIsNone(inbox.reset_time({"x-ratelimit-remaining": "12", "x-ratelimit-reset": "1100"}, 1000))
        for headers in ({}, {"retry-after": "-2"}, {"retry-after": "bad"}, {"retry-after": "0"}):
            self.assertIsNone(inbox.reset_time(headers, 1000))

    def test_partial_same_head_keeps_old_evidence_separate_and_idempotent(self):
        key = "owner/repo#1"
        base = dict(head="a"*40, ci="passed_observed", review="current", conflict="clear",
                    checked_at={"ci":"2026-12-18T00:00:01Z","review":"2026-12-18T00:00:02Z"})
        first = inbox.update({}, {key:base})
        partial = dict(base, ci="unknown", review="unknown", checked_at={})
        second = inbox.update(first, {key:partial})
        row = second["observed"][key]
        self.assertEqual("unknown", row["ci"])
        self.assertEqual("unknown", row["review"])
        self.assertEqual({}, row["checked_at"])
        self.assertEqual(base["checked_at"]["ci"], row["last_known"]["ci"]["at"])
        self.assertEqual("passed_observed", row["last_known"]["ci"]["value"])
        recovery = inbox.update(second, {key:base})
        self.assertEqual({}, recovery["unread"])
        self.assertNotIn("last_known", recovery["observed"][key])
        advanced = inbox.update(second, {key:dict(partial, head="b"*40)})
        self.assertNotIn("last_known", advanced["observed"][key])
        legacy = inbox.update({"rows":{key:dict(base, checked_at={})}}, {key:partial})
        self.assertNotIn("last_known", legacy["observed"][key])

    def test_conflict_cache_requires_same_base_as_well_as_head(self):
        key = "owner/repo#1"
        checked = "2026-12-18T00:00:01Z"
        row = dict(head="a"*40, base="c"*40, ci="unknown", review="current", conflict="clear",
                   checked_at={"conflict": checked, "review": checked})
        state = inbox.update({}, {key: row})
        pending = dict(row, review="unknown", conflict="unknown", checked_at={})
        same = inbox.update(state, {key: pending})["observed"][key]
        self.assertEqual(same["last_known"]["conflict"], {"value": "clear", "at": checked})
        for changed in ("d"*40, None):
            shifted = inbox.update(state, {key: dict(pending, base=changed)})["observed"][key]
            self.assertNotIn("conflict", shifted["last_known"])
            self.assertEqual(shifted["last_known"]["review"]["value"], "current")

    def test_review_carries_real_old_head_even_for_text_marker(self):
        head, old = "a"*40, "b"*40
        user = {"login":"clawsweeper[bot]", "type":"Bot"}
        record = dict(id=1,user=user,body=f"**Reviewed head:** `{old}`")
        self.assertEqual(("stale", 1, old), inbox.review_status([record], head, 2))
        self.assertEqual(("unknown", None, None), inbox.review_status([dict(record,user={"type":"User"})], head, 2))


if __name__ == "__main__":
    unittest.main()
