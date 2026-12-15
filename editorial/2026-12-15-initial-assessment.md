# Initial editorial assessment, 2026-12-15

Assessment of the repository content on `main` at commit `4348adb` against
[EDITORIAL_POLICY.md](../EDITORIAL_POLICY.md). Scope: the 37 term files in
`spec/terms-definitions/`, the other pages in `spec/`, `GOVERNANCE.md`,
`README.md`, `federation/`, the issue templates, the workflow pull request
bodies and `scripts/check-toip-links.mjs`. The dated files in `changelog/`
are version history and were not assessed (policy §14).

The findings are split by policy §14 and GOVERNANCE.md, "Editorial policy":

- **Editorial corrections** leave the definition, every normative statement,
  every mapping classification and every legal reading unchanged. They can
  be made in one pull request with code-owner approval.
- **Changes of meaning** need a *Change to existing term* issue or a
  documentation proposal of their own.

Content not listed here was found adequate and is to be kept as it is.

## Patterns with no findings

| Check | Result |
|---|---|
| Prohibited expressions (policy §3) | None found |
| `ß` in German text (policy §2) | None found |
| Uppercase MUST/SHOULD/MAY outside a paragraph citing a Swiss source (policy §5) | None; `npm run check:toip` enforces this |
| EU vocabulary outside a labelled mapping line (policy §8) | None; `npm run check:toip` enforces this |
| A signature or a credential presented as proof of factual accuracy (policy §10) | None. The only "ensures … authentic" statement (`protocol.md`, TSP) is a quotation of ToIP material and is labelled as such |

## Editorial corrections

### E1. Em dashes

233 em dashes in the assessed files. Distribution:

| Location | Count | Assessment |
|---|---|---|
| Term files, `~ Relation to ToIP:` lines | 16 | Separator prescribed by the authoring convention (`spec/outro.md`, `scripts/check-toip-links.mjs`). Keep; replacing it is a convention change and needs its own proposal |
| Term files, language-equivalents blocks | 32 | Separator between language and term. Keep |
| Term files, trust marker lists (`trust-protocol.md`) | 5 | Separator between abbreviation and definition. Keep |
| Term files, running prose | 49 | Replace where the dash joins two clauses: use a colon, a semicolon or two sentences |
| `spec/outro.md`, `GOVERNANCE.md`, `spec/eu-mapping.md`, `spec/intro.md`, `README.md`, `spec/status.md`, `NOTICE.md` | 55 | Replace in running prose; headings of the form "Tier 1 — Adopt" change only together with the heading convention |
| `federation/trust-flow-feasibility.md` | 33 | Working paper; see C5 |
| `federation/toip-review.md` | 6 | Review log; replace in running prose |
| Issue templates, workflow pull request bodies, `scripts/check-toip-links.mjs` messages | 33 | Replace in running prose |
| `changelog/README.md` | 4 | Index of dated entries whose titles are version history. Keep |

This pull request removes the em dashes from the three drift pull request
titles in `check-swiyu-specs.yml` and from the introduction of the *New term*
form.

### E2. American spelling in DIDAS prose

| Location | Wording | Correction |
|---|---|---|
| `spec/intro.md`, Purpose | "private organizations", "organizational contexts" | organisations, organisational (see also C1) |
| `spec/intro.md`, Scope | "Decentralized identity infrastructure" | Decentralised identity infrastructure |
| `spec/terms-definitions/ecosystem.md`, general sense | "a network of organizations" | organisations (see also C4) |
| `GOVERNANCE.md`, Principles | "the governance artifact" | artefact |
| `federation/trust-flow-feasibility.md` | "artifacts", "artifact" | artefacts, artefact |

Not to be changed (policy §2, official names, identifiers and quotations):
"Authorization" in the swiyu Trust Protocol marker and statement names
(gucaTM, piaTS), "JWT-Secured Authorization Requests" and "Pre-Authorized Code
Flow" (OpenID names), "Decentralized Identifier" (W3C DID Core), ToIP term
identifiers in `federation/toip-review.md`, and URLs.

### E3. Bold formatting

Bold is used as run-in labels in lists (`GOVERNANCE.md`, `spec/outro.md`),
for defined abbreviations (`trust-protocol.md`, `trust-marker.md`) and for
quoted specification keywords (`NOT SUPPORTED`). These uses are structural
and are kept. Bold used for emphasis in running prose is to be removed:
`spec/intro.md` ("swiyu trust ecosystem", "swiyu Orchestrator", "IETF SD-JWT VC")
and the verdicts in `federation/trust-flow-feasibility.md`.

### E4. Conversational introduction

The *New term* form opened with "Thank you for proposing a term. Please
check …" (policy §12). Corrected in this pull request.

### E5. Contrastive construction

`spec/terms-definitions/protocol.md`: "a term of its own, not a species of
this generic definition". Proposed: "Trust protocol is defined as a separate
term."

## Changes of meaning (separate proposals)

### C1. `spec/intro.md`, Purpose

"Switzerland's open, interoperable infrastructure for digital credentials"
states interoperability without a source (policy §6). "Clear, shared
terminology is a prerequisite for interoperability" and "trust can be
established and verified reliably — across cantonal boundaries, sector lines,
and organizational contexts" state outcomes without evidence (policy §3, §6).
Proposed direction: describe what the glossary defines and for which actors,
and describe swiyu by its legal basis, for example "the trust infrastructure
of the Confederation under the Federal Act on Electronic Proof of Identity
(BGEID)".

### C2. `spec/intro.md`, Scope

"terms are aligned with the Trust over IP (ToIP) Main Glossary and eSSIF-Lab
where applicable". The ToIP alignment is recorded per term; eSSIF-Lab is
cited in one entry (`credential.md`). Proposed: state the ToIP alignment and
name eSSIF-Lab only as a cited source.

### C3. `spec/intro.md` and `spec/terms-definitions/didas.md`, DIDAS

The designation of DIDAS as swiyu Orchestrator by the Federal Office of
Justice in February 2026 has no cited source (policy §6). The paraphrases of
the statutes are not linked to the statutes. Proposed: add both sources. The
wording of the statutes ("a leading ecosystem", "swiyu and beyond") is kept,
as a paraphrase of a governing document (policy §2, §14).

### C4. `spec/terms-definitions/ecosystem.md`, general sense

"enables its participants to tap into the resources, capabilities, products
and services of their partners (adapted from Mark Greeven, IMD)" uses a
metaphor in a definition adapted from a cited source. Any rewording changes
the adapted definition and has to be checked against the source.

### C5. `federation/trust-flow-feasibility.md`

A dated working paper with evaluative wording ("clear win, low cost"),
emphasis bold and 33 em dashes. Policy §14 requires its historical context
to be preserved. Proposed: no rewrite; if the paper is superseded, mark it
as a historical analysis with its date.

### C6. ToIP relation line separator

Replacing the em dash in `~ Relation to ToIP: <classification> — [[xref: …]]`
changes the authoring convention in `spec/outro.md` and the examples in
`scripts/check-toip-links.mjs`. Proposed only together with an update of
both; the 16 existing lines would change in the same pull request.
