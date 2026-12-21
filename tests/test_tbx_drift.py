"""The translation drift check compares the tree of tbx/, not commit IDs."""

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))

import tbx_drift   # noqa: E402

TREES = {"c-old": "t1", "c-readme": "t1", "c-tbx": "t2"}


def fake(latest):
    def get(url):
        if "/commits?" in url:
            return [{"sha": latest}]
        commit = url.rsplit("/", 1)[1]
        return {"tree": [{"path": "README.md", "type": "blob", "sha": "r"},
                         {"path": "tbx", "type": "tree", "sha": TREES[commit]}]}
    return get


class TbxDrift(unittest.TestCase):
    def test_other_commit_same_tbx_content_is_no_alert(self):
        self.assertEqual(tbx_drift.decide("c-old", fake("c-readme"))["changed"], "false")

    def test_change_under_tbx_is_an_alert(self):
        r = tbx_drift.decide("c-old", fake("c-tbx"))
        self.assertEqual((r["changed"], r["stored_tree"], r["latest_tree"]), ("true", "t1", "t2"))

    def test_same_commit_is_no_alert(self):
        self.assertEqual(tbx_drift.decide("c-old", fake("c-old"))["changed"], "false")

    def test_no_baseline_is_an_alert(self):
        self.assertEqual(tbx_drift.decide("none", fake("c-old"))["changed"], "true")


if __name__ == "__main__":
    unittest.main()
