#!/usr/bin/env python3
"""Decide whether the official swiyu translations changed.

The termbase lives in `tbx/` of swiyu-admin-ch/swiyu_glossary. A new commit
that touches `tbx/` is not enough: the path-filtered history can return a
different commit while the content of `tbx/` is unchanged (for example when a
merge or a README change follows). So the check compares the git tree ID of
`tbx/` at the stored baseline commit with the one at the latest commit. Only a
different tree raises a translation alert.

Writes `changed`, `stored`, `latest`, `stored_tree` and `latest_tree` to
$GITHUB_OUTPUT (or prints them). Standard library only.

  python3 scripts/tbx_drift.py output/swiyu-specs-cache/glossary-last-seen-commit.txt
"""

import json
import os
import pathlib
import sys
import urllib.request

REPO = "swiyu-admin-ch/swiyu_glossary"
API = "https://api.github.com"
PATH = "tbx"


def get_json(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "didas-glossary tbx-drift"}
    token = os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"token {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as resp:
        return json.loads(resp.read())


def latest_commit(get=get_json):
    """The latest commit that touches tbx/."""
    return get(f"{API}/repos/{REPO}/commits?path={PATH}&per_page=1")[0]["sha"]


def tbx_tree(commit, get=get_json):
    """The tree ID of tbx/ at `commit`, or None if the commit has no tbx/ directory."""
    tree = get(f"{API}/repos/{REPO}/git/trees/{commit}")
    return next((e["sha"] for e in tree.get("tree") or [] if e.get("path") == PATH and e.get("type") == "tree"), None)


def decide(stored, get=get_json):
    """{changed, stored, latest, stored_tree, latest_tree}. Without a stored baseline,
    any termbase counts as changed."""
    latest = latest_commit(get)
    latest_tree = tbx_tree(latest, get)
    stored_tree = tbx_tree(stored, get) if stored and stored != "none" else None
    changed = stored_tree is None or stored_tree != latest_tree
    return {"changed": "true" if changed else "false", "stored": stored or "none", "latest": latest,
            "stored_tree": stored_tree or "none", "latest_tree": latest_tree or "none"}


def main(argv):
    baseline = pathlib.Path(argv[1])
    stored = baseline.read_text().strip() if baseline.exists() else "none"
    result = decide(stored)
    lines = "".join(f"{k}={v}\n" for k, v in result.items())
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a", encoding="utf-8") as f:
            f.write(lines)
    print(lines, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
