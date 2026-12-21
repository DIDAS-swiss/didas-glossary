#!/usr/bin/env python3
"""Refresh the cached ToIP Main Glossary definitions in output/xrefs-data.json.

The cache pins, for every term the glossary references with
`[[xref: toip-glossary, <term>]]`, the upstream Markdown source and the commit
that last changed it. A change upstream therefore shows as a diff of this file,
and merging that diff is the editorial re-approval (GOVERNANCE.md).

spec-up-t used to write this file (`spec-up-t/src/get-xrefs-data.js`); that
module no longer exists in the version the glossary installs, so the scheduled
workflow failed from September 2026 on. This script keeps the same file format.

For each referenced term it reads, from trustoverip/ctwg-main-glossary on its
default branch:
- the latest commit touching spec/terms-definitions/<term>.md (commitHash), and
- the file's Markdown content at that commit.

Terms no longer referenced are dropped; a term whose upstream file is missing is
reported and keeps its cached entry.

Run from the repository root:  python3 scripts/refresh_toip_xrefs.py
Uses GITHUB_API_TOKEN or GITHUB_TOKEN for the GitHub API when set.
"""

import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
TERMS = ROOT / "spec" / "terms-definitions"
OUT_JSON = ROOT / "output" / "xrefs-data.json"
OUT_JS = ROOT / "output" / "xrefs-data.js"
SPEC = "toip-glossary"
OWNER, REPO, TERMS_DIR = "trustoverip", "ctwg-main-glossary", "spec/terms-definitions"
SITE = "https://glossary.trustoverip.org/"


def api(path):
    """GitHub REST API; with a token when one is set, else unauthenticated (60 calls an hour,
    enough for one commit lookup per term)."""
    token = os.environ.get("GITHUB_API_TOKEN") or os.environ.get("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "didas-glossary-xrefs"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request("https://api.github.com/" + path, headers=headers)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def raw(sha, path):
    url = f"https://raw.githubusercontent.com/{OWNER}/{REPO}/{sha}/{path}"
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "didas-glossary-xrefs"}),
                                timeout=60) as r:
        return r.read().decode("utf-8")


def referenced_terms(folder=TERMS):
    found = set()
    for path in folder.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        for m in re.finditer(r"\[\[xref:\s*" + SPEC + r",\s*([^\]]+?)\s*\]\]", text):
            found.add(m.group(1).strip())
    return sorted(found)


def entry(term, commit, content):
    return {"repoUrl": f"https://github.com/{OWNER}/{REPO}", "terms_dir": TERMS_DIR,
            "owner": OWNER, "repo": REPO, "site": SITE, "externalSpec": SPEC,
            "term": term, "commitHash": commit, "content": content}


def fetch(term, get=api, read=None):
    """(commitHash, Markdown content) of the upstream term file, or None if it is missing."""
    read = read or raw
    path = f"{TERMS_DIR}/{term}.md"
    commits = get(f"repos/{OWNER}/{REPO}/commits?path={path}&per_page=1")
    if not commits:
        return None
    sha = commits[0]["sha"]
    return sha, read(sha, path)


def refresh(terms, cached, get=api, read=None):
    """New list of entries, and messages."""
    old = {e["term"]: e for e in cached if e.get("externalSpec") == SPEC}
    out, notes = [], []
    for term in terms:
        try:
            got = fetch(term, get, read)
        except (urllib.error.URLError, KeyError, ValueError) as exc:
            got, err = None, exc
        else:
            err = None
        if got is None:
            if term in old:
                out.append(old[term])
                notes.append(f"{term}: upstream file not read ({err or 'not found'}); cached entry kept")
            else:
                notes.append(f"{term}: upstream file not read ({err or 'not found'}); no cached entry")
            continue
        out.append(entry(term, *got))
        if term not in old:
            notes.append(f"{term}: added")
        elif old[term].get("content") != got[1]:
            notes.append(f"{term}: upstream definition changed ({old[term].get('commitHash', '')[:7]} -> {got[0][:7]})")
    for term in sorted(set(old) - set(terms)):
        notes.append(f"{term}: no longer referenced; removed")
    return out, notes


def main():
    cached = json.loads(OUT_JSON.read_text(encoding="utf-8")).get("xrefs", []) if OUT_JSON.exists() else []
    entries, notes = refresh(referenced_terms(), cached)
    for n in notes:
        print(n)
    text = json.dumps({"xrefs": entries}, indent=2, ensure_ascii=False)
    OUT_JSON.write_text(text, encoding="utf-8")
    OUT_JS.write_text(f"const allXrefs = {text};\n", encoding="utf-8")
    print(f"{len(entries)} ToIP definitions cached")
    return 0


if __name__ == "__main__":
    sys.exit(main())
