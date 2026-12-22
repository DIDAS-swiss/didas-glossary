# 2026-12-22: Unlinkability and batch issuance

## Added

- `unlinkability` (Tier 3, own definition): the property that the parties receiving
  two or more presentations cannot tell from the presentations that they come from the
  same holder or credential, stated relative to a set of observers. The swiyu context
  paragraph cites the Swiss Profile Issuance, sections 14.6, 14.A and 15.4.1, and the
  swiyu issuer release 2.2.0 for the random status list index per batch credential.
  The ToIP Main Glossary has no equivalent; `contextual-linkability` and
  `correlation-privacy` are recorded as the nearest concepts.
- `batch issuance` (Tier 3, own definition): several credentials with the same
  credential dataset, each bound to a different holder key, issued in response to one
  request. Cites the Swiss Profile Issuance, sections 12.2.4, 14.6, 14.A and 15.4.1.
  The nearest ToIP concept is `issuance`.
- Rows for both terms in `federation/swiyu-refs.md`, so that the swiyu drift workflow
  can name them. The cited sections were compared with the specification at commit
  `c7663258c51d5c506d2a7578ff6d806ae18d4af5` on 2026-12-22.
- `federation/toip-review.md`: `contextual-linkability`, `correlation-privacy` and
  `issuance` marked `referenced`.
- `output/xrefs-data.json` and `.js`: cached entries for the three ToIP terms, read at
  ToIP commit `00608bb6ce7f7e6285f202b580548d61ee716621`. The next scheduled refresh
  replaces them with the latest upstream commit per term.

## Changed

- `status list`: one sentence on the random index per batch credential, with a link to
  `unlinkability`.
- `selective disclosure`: the existing statement that unlinkability is a separate
  property now links to `unlinkability` and `batch issuance`. The meaning is unchanged.

## Proposed

- German, French and Italian names for both terms are proposals. For `batch issuance`
  the German *Batch-Ausstellung* and *Stapelausstellung* are both possible; an editor
  should rule.
