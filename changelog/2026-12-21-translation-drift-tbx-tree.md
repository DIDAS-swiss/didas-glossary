# 2026-12-21: Translation drift compares the content of tbx/

## Changed

- `.github/workflows/check-swiyu-specs.yml`, job `check-translation-drift`:
  the check compares the git tree ID of `tbx/` at the stored baseline commit
  with the one at the latest commit that touches `tbx/`
  (`scripts/tbx_drift.py`). Before, any different commit ID raised a
  translation alert. The pull request it opens names both commits and both
  tree IDs.
- `tests/test_tbx_drift.py`: a new commit with unchanged `tbx/` content raises
  no alert, a change under `tbx/` does. The job runs the tests before the
  check.

## Why

In [didas-glossary#609](https://github.com/DIDAS-swiss/didas-glossary/pull/609)
the stored baseline and the commit returned by the path-filtered history
differed, although the upstream comparison between them changed only
`README.md`. The review comment on that pull request pointed out that the
check treated unequal commit IDs as translation drift.
