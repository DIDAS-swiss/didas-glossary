# 2026-12-22: Scheduled refresh of the ToIP definitions works again

## Changed

- The workflow *fetch and push xrefs* had failed every week since September
  2026: it called `spec-up-t/src/get-xrefs-data.js`, which the installed
  spec-up-t version no longer ships. So no upstream change to a referenced ToIP
  definition reached the glossary as a pull request for re-approval.
- `scripts/refresh_toip_xrefs.py` replaces the call. For each
  `[[xref: toip-glossary, …]]` it reads the latest upstream commit of the term
  file and its Markdown content, and writes `output/xrefs-data.json` and `.js`
  in the format they had. A term that cannot be read keeps its cached entry; an
  unreferenced term is dropped. Unit tests in `tests/test_refresh_toip_xrefs.py`
  run before the refresh.
- `npm run xrefs` runs the script. `remove-xref.js` relied on the same missing
  module and is removed; `npm run removexref` now explains that deleting the
  xref from the term file and refreshing drops the entry.
- `.gitignore` excludes Python bytecode (`__pycache__/`, `*.pyc`); two tracked
  bytecode files are removed. Without this the automated pull request carried
  the bytecode the unit tests left behind.
