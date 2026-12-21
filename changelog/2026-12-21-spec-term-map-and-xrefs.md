# 2026-12-21: Spec-term map complete; ToIP references embedded in the rendered page

## Changed

- `federation/swiyu-refs.md`: seven missing rows added. The spec drift workflow
  reads this table to name the terms a changed swiyu specification affects;
  without a row, a change reported "no mapped terms". Added: `credential` →
  Swiss Profile Issuance; `issuer`, `trust-marker`, `trust-statement` and
  `verifier` → Swiss Profile Trust; `trust-marker` and `trust-statement` →
  Trust Protocol 2.0.
- `scripts/check-toip-links.mjs`, check 8: every swiyu specification a term
  cites needs a row in `federation/swiyu-refs.md`.
- `.github/workflows/render-specs.yml`: the page is rendered through spec-up-t's
  `collectExternalReferences`, which embeds the referenced ToIP definitions
  before rendering. The page published until now carried an empty `allXTrefs`,
  so none of the 30 `[[xref: toip-glossary, …]]` references (among them
  `trust-list` in *trust statement*) resolved on the page; the links themselves
  went to the ToIP glossary. A local run embeds all 30.

## Why

The DIDAS Ecosystem Reviewer's report for week 51 (2026-12-14 to 2026-12-20)
found missing spec-term relations in the Swiss Profile monitoring and an
unresolved local reference to `trust-list`.

## Not changed

The definitions that cite the updated specification version need a subject
review (re-approval) by the glossary editors. The tier decisions for
conformity assessment, certification and accreditation (ToIP reviews #74, #123
and #125) stay with the editors.
