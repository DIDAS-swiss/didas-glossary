# 2026-12-22: Trust list and authorisation statements

## Added

- `protected-issuance-trust-list-statement.md` (piTLS),
  `protected-issuance-authorization-trust-statement.md` (piaTS) and
  `non-compliance-trust-list-statement.md` (ncTLS): the three statement types
  of the swiyu Trust Protocol 2.0 (draft) that decide protected issuance and
  the compliant actor marker. Own definitions (Tier 3, ruled in #633, #634 and #635); the ToIP
  relation is "related but not equivalent" to `trust-list` and `attestation`.
  Proposals: #633, #634, #635.
- `federation/swiyu-refs.md`: a row per term for the Trust Protocol 2.0 and the
  Swiss Profile Trust, so that the spec drift workflow names the terms.
- `term-index.json`: the three files.

## Not changed

- The definitions quote the Trust Protocol as it stands. Defects found in the
  draft are raised as change requests CR-DIDAS-0002 to 0005 in
  DIDAS-swiss/swiyu-change-requests; the ncTLS entry quotes the introduction
  that CR-DIDAS-0002 concerns.
