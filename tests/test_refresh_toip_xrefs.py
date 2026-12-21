import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import refresh_toip_xrefs as rx  # noqa: E402


def getter(commits):
    def get(path):
        term = path.split("terms-definitions/")[1].split(".md")[0]
        return [{"sha": commits[term]}] if term in commits else []
    return get


def reader(contents):
    return lambda sha, path: contents[sha]


class Refresh(unittest.TestCase):
    def test_referenced_terms(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d, "a.md").write_text("x [[xref: toip-glossary, claim]] [[xref: toip-glossary,  holder ]]")
            pathlib.Path(d, "b.md").write_text("[[xref: other-spec, claim]]")
            self.assertEqual(rx.referenced_terms(pathlib.Path(d)), ["claim", "holder"])

    def test_changed_added_removed_and_kept(self):
        cached = [rx.entry("claim", "old", "A"), rx.entry("gone", "g", "G"), rx.entry("holder", "h", "H")]
        get = getter({"claim": "new", "issuer": "i"})
        out, notes = rx.refresh(["claim", "holder", "issuer"], cached, get, reader({"new": "B", "i": "I"}))
        self.assertEqual([(e["term"], e["commitHash"], e["content"]) for e in out],
                         [("claim", "new", "B"), ("holder", "h", "H"), ("issuer", "i", "I")])
        self.assertTrue(any("claim: upstream definition changed" in n for n in notes))
        self.assertTrue(any(n.startswith("holder: upstream file not read") for n in notes))
        self.assertIn("issuer: added", notes)
        self.assertIn("gone: no longer referenced; removed", notes)


if __name__ == "__main__":
    unittest.main()
