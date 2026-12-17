#!/usr/bin/env python3
"""Editorial check against EDITORIAL_POLICY.md.

Reports patterns that the policy names and that can be found mechanically:
the listed expressions (section 3), artificial contrasts (section 3), em dashes
(section 3), `ß` in German text (section 2) and American spellings (section 2:
British English). It does not judge content; a finding is a prompt for review,
not a verdict. Code spans, code blocks, URLs, link targets and identifiers in
backticks are skipped, since the policy forbids changing identifiers and
machine-readable values.

  python3 scripts/editorial_check.py [PATH ...]        report on files or folders
  python3 scripts/editorial_check.py --changed REF     only lines changed since REF
  python3 scripts/editorial_check.py --summary PATH    counts per check and file

In GitHub Actions the findings are printed as warnings. The check never fails a
run: existing content is assessed separately (see the editorial assessment).
"""

import csv
import io
import os
import re
import subprocess
import sys

EXTENSIONS = (".md", ".yml", ".yaml", ".csv", ".html")
SKIP_DIRS = {".git", "node_modules", "_site", "vendor", "output", "docs/versions"}

EXPRESSIONS = [
    "seamless interoperability", "seamlessly", "robust ecosystem", "transformative potential",
    "unlock value", "unlocks value", "empower stakeholders", "empowers stakeholders",
    "foster collaboration", "fosters collaboration", "pave the way", "paves the way",
    "bridge the gap", "bridges the gap", "navigate complexity", "game-changing",
    "game changing", "groundbreaking", "ground-breaking", "holistic approach",
    "future-proof", "at its core", "in an increasingly digital world", "a critical enabler",
    "a fundamental building block", "a paradigm shift", "the cornerstone of trust",
]
CONTRASTS = [
    r"\bnot (?:merely|just|only|simply)\b",
    r"\bnot (?:a |an |the )?\w+(?: \w+){0,3}, but\b",
    r"\bbeyond (?:just|merely|simply)\b",
]
# American spelling -> British spelling. Word forms only; names and identifiers
# in backticks are skipped before matching.
SPELLING = {
    r"organi[z]ation": "organisation", r"organi[z]e": "organise", r"organi[z]ed": "organised",
    r"organi[z]ing": "organising", r"authori[z]ation": "authorisation", r"authori[z]e": "authorise",
    r"authori[z]ed": "authorised", r"recogni[z]e": "recognise", r"recogni[z]ed": "recognised",
    r"recogni[z]es": "recognises", r"standardi[z]ed": "standardised", r"standardi[z]ation": "standardisation",
    r"harmoni[z]ation": "harmonisation", r"harmoni[z]ed": "harmonised", r"characteri[z]e": "characterise",
    r"summari[z]e": "summarise", r"minimi[z]e": "minimise", r"minimi[z]ation": "minimisation",
    r"prioriti[z]e": "prioritise", r"categori[z]e": "categorise", r"normali[z]e": "normalise",
    r"utili[z]e": "utilise", r"speciali[z]ed": "specialised", r"digiti[z]ation": "digitisation",
    r"behavior": "behaviour", r"behaviors": "behaviours", r"artifact": "artefact", r"artifacts": "artefacts",
    r"catalog": "catalogue", r"catalogs": "catalogues", r"center": "centre", r"centers": "centres",
    r"favor": "favour", r"labeled": "labelled", r"labeling": "labelling", r"modeling": "modelling",
    r"modeled": "modelled", r"defense": "defence", r"analyze": "analyse",
    r"analyzed": "analysed", r"fulfill": "fulfil", r"enrollment": "enrolment",
}
SPELLING_RE = [(re.compile(r"\b" + k + r"\b"), v) for k, v in SPELLING.items()]
EXPR_RE = [(re.compile(r"\b" + re.escape(e) + r"\b", re.I), e) for e in EXPRESSIONS]
CONTRAST_RE = [re.compile(c, re.I) for c in CONTRASTS]


def strip(line):
    """Remove code spans, URLs, link targets and HTML attributes before matching."""
    line = re.sub(r"`[^`]*`", " ", line)
    line = re.sub(r"\]\([^)]*\)", "]", line)
    line = re.sub(r"<[^>]+>", " ", line)
    line = re.sub(r"https?://\S+", " ", line)
    line = re.sub(r"\[\[[^\]]*\]\]", " ", line)  # spec-up references
    return line


def lines_of(path):
    """(line number, text) pairs of the prose in a file."""
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    if path.endswith(".csv"):
        out = []
        reader = csv.reader(io.StringIO(text))
        for row in reader:
            for cell in row:
                if " " in cell:  # prose, not ids or codes
                    out.append((reader.line_num, cell))  # the line the row ends on
        return out
    if path.endswith(".html"):  # style sheets and scripts are code, not prose
        text = re.sub(r"<(style|script)\b.*?</\1>",
                      lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S | re.I)
    out, fence = [], False
    for n, line in enumerate(text.split("\n"), start=1):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if not fence:
            out.append((n, line))
    return out


def check(path):
    findings = []
    for n, raw in lines_of(path):
        line = strip(raw)
        for rx, e in EXPR_RE:
            if rx.search(line):
                findings.append((n, "expression", f"listed expression «{e}» (policy 3)"))
        for rx in CONTRAST_RE:
            m = rx.search(line)
            if m:
                findings.append((n, "contrast", f"possible artificial contrast «{m.group(0)}» (policy 3)"))
        dashes = line.count("—")
        if dashes:
            findings.append((n, "em-dash", f"{dashes} em dash(es) (policy 3)"))
        if "ß" in line:
            findings.append((n, "eszett", "«ß» in German text; Swiss standard German uses «ss» (policy 2)"))
        for rx, british in SPELLING_RE:
            m = rx.search(line)
            if m:
                findings.append((n, "spelling", f"American spelling «{m.group(0)}», British: {british} (policy 2)"))
    return findings


def added_lines(base, path):
    """Line numbers in the working copy of `path` that differ from `base`."""
    diff = subprocess.run(["git", "diff", "-U0", base, "--", path],
                          capture_output=True, text=True).stdout
    lines = set()
    for m in re.finditer(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", diff, re.M):
        start, count = int(m.group(1)), int(m.group(2) or 1)
        lines.update(range(start, start + count))
    return lines


def walk(paths):
    for p in paths:
        if os.path.isfile(p):
            if p.endswith(EXTENSIONS):
                yield p
            continue
        for root, dirs, files in os.walk(p):
            rel = os.path.relpath(root, ".")
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and os.path.join(rel, d).lstrip("./") not in SKIP_DIRS]
            for f in sorted(files):
                if f.endswith(EXTENSIONS) and f != "EDITORIAL_POLICY.md":
                    yield os.path.join(root, f)


def main():
    args = sys.argv[1:]
    summary = "--summary" in args
    args = [a for a in args if a != "--summary"]
    if "--changed" in args:
        ref = args[args.index("--changed") + 1]
        base = subprocess.run(["git", "merge-base", ref, "HEAD"],
                              capture_output=True, text=True).stdout.strip() or ref
        out = subprocess.run(["git", "diff", "--name-only", "--diff-filter=AM", base, "--"],
                             capture_output=True, text=True).stdout.split()
        files = [f for f in out if f.endswith(EXTENSIONS) and os.path.basename(f) != "EDITORIAL_POLICY.md"]
        added = {f: added_lines(base, f) for f in files}
    else:
        files = list(walk(args or ["."]))
        added = None
    actions = os.environ.get("GITHUB_ACTIONS") == "true"
    counts, per_file = {}, {}
    for f in files:
        for n, kind, msg in check(f):
            if added is not None and n not in added[f]:
                continue  # only lines the change adds or rewrites
            counts[kind] = counts.get(kind, 0) + 1
            per_file.setdefault(f, {}).setdefault(kind, 0)
            per_file[f][kind] += 1
            if not summary:
                print(f"::warning file={f},line={n}::{msg}" if actions else f"{f}:{n}: {msg}")
    if summary:
        for f in sorted(per_file, key=lambda x: -sum(per_file[x].values())):
            print(f"{sum(per_file[f].values()):5}  {f}  " + ", ".join(f"{k} {v}" for k, v in sorted(per_file[f].items())))
    total = sum(counts.values())
    print(f"{total} editorial finding(s) in {len(files)} file(s)"
          + (": " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) if counts else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
