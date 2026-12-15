# DIDAS Glossary Governance

This document defines how terms enter, change in, and leave the DIDAS Glossary.
The glossary establishes a common language for the swiyu trust ecosystem and is
maintained by the DIDAS community; its credibility depends on a transparent,
recorded decision process.

## Principles

1. **Issues are intake, the pull request is the governance artifact, merge to
   `main` is the publication event.** Every decision is recorded in the issue
   and PR history.
2. **The three-tier rule is the decision axis.** Every term ruling answers one
   question: what is the relationship of this term to the international
   reference vocabulary (the [Trust over IP Main Glossary](https://glossary.trustoverip.org/))?
3. **Multilingual by default.** Every term carries aliases for all four working
   languages (EN/DE/FR/IT) unless the term is a proper name or a legal term of
   art with no established translation.
4. **One editorial policy.** Term files, documentation, generated artefacts,
   issues, pull requests, review comments and commit messages follow
   [EDITORIAL_POLICY.md](EDITORIAL_POLICY.md), the language and editorial
   requirements shared by the DIDAS repositories. This document and the
   contribution guide apply in addition to it (policy §1); see
   [Editorial policy](#editorial-policy) for how the two fit together.

## The three-tier rule

| | Tier 1 — Adopt | Tier 2 — Extend | Tier 3 — Own |
|---|---|---|---|
| **When** | The ToIP definition is complete and sufficient as-is | ToIP has a good base, but Swiss law or the swiyu context adds meaning | Defined by Swiss law (e.g., BGEID, ZertES), swiyu-specific, or no ToIP equivalent |
| **Artifact** | One-line `[[tref: toip-glossary, term, DE, FR, IT]]` | Local `[[def:]]` + body + `[[xref: toip-glossary, term]]` | Local `[[def:]]` + cited legal/primary source; `[[xref:]]` to nearest ToIP concept if one exists |
| **What is reviewed** | Alias correctness only | The Swiss delta — what we add and why | The full definition |
| **Review depth** | Light; batchable (10–20 terms per PR) | Standard editorial review | Deepest; legal review required where statutory wording is involved |
| **Drift handling** | Automatic — tref diff badges; weekly xref workflow surfaces upstream changes for re-approval | Tooltip content updates; the local definition is ours | None needed |

Authoring conventions (file format, alias order, language-equivalents section)
are specified in the contribution guide rendered at the end of the glossary
(`spec/outro.md`).

## Normative scope separation

The glossary draws on three normative spaces, and no entry may import
authority from one into another:

| Normative space | What it governs | How it appears in an entry |
|---|---|---|
| **ToIP Main Glossary** | The international reference vocabulary | The ToIP relation line (`[[tref:]]` / `[[xref:]]` / "no equivalent term") per the three-tier rule |
| **Swiss law and the Swiss Profiles** (BGEID, swiyu specifications, Trust Protocol) | What is normative **in the swiyu ecosystem** | The only admissible source for swiyu-context statements, MUST/SHOULD/MAY wording included |
| **eIDAS 2 / EU ARF** (Regulation (EU) 2024/1183, EUDI ARF) | The EU framework | Interoperability mapping only — a clearly labelled EU-side comparison (e.g. "Relation to eIDAS/ARF: …"), never a definition source for a swiyu term |

Rules that follow:

1. **No silent import.** A definition, requirement or construct from one space
   (e.g. an ARF concept such as *Wallet Unit*, or a ToIP definition) never
   becomes a swiyu statement by proximity. If an entry states what holds in
   the swiyu ecosystem, its source is a Swiss Profile, the Trust Protocol or
   Swiss law — nothing else.
2. **Mappings are explicit and classified.** Where two spaces name
   corresponding concepts (elektronischer Nachweis ↔ EAA; trust registry ↔
   ToIP trust-registry), the entry records the correspondence and classifies
   it (equivalent / narrower / broader / related but not equivalent), rather
   than treating same-sounding terms as the same concept.
3. **EU terms get their own entries, clearly marked.** A term of the EU
   framework that the glossary records for mapping (e.g. EAA, QEAA) carries a
   `~ Normative space: eIDAS 2 / EU ARF` paragraph and states that nothing in
   it applies in the swiyu context.
4. **"Does not imply" guards the boundary.** An entry that cites an EU or
   ToIP concept for mapping purposes states that the citation does not make
   that framework's requirements applicable in the swiyu context.
5. **Terminology sources are a fourth, non-normative input.** Official
   translation sources (e.g. the swiyu translation termbase) and terminology
   documentation inform the language-equivalents blocks and candidate lists;
   they define nothing and are cited as terminology, not as specification.

## Editorial policy

[EDITORIAL_POLICY.md](EDITORIAL_POLICY.md) is the common editorial policy of
the DIDAS repositories (use-case-repository, industry-function-graph,
didas-glossary). This repository applies it as follows; nothing here relaxes
the policy.

| Policy section | Implemented in this repository by |
|---|---|
| §5 Normative language | Uppercase MUST/SHOULD/MAY in a term file only in a paragraph that cites a Swiss source; `npm run check:toip` enforces this |
| §7 Terminological consistency | This glossary is the reference the policy names. Term requests from the other DIDAS repositories enter through Workflow A like any other proposal |
| §8 Separation of normative contexts | [Normative scope separation](#normative-scope-separation). Swiss legislation, the swiyu specifications and the Swiss Profiles form the second space; the ToIP Main Glossary is the international reference vocabulary; eIDAS 2 and the EU ARF are recorded as classified interoperability mapping only. International technical standards (for example IETF SD-JWT VC, OpenID4VP) support a swiyu statement only as profiled by a Swiss Profile (rule 1 above) |
| §13 Mandatory editorial review | The pull request template and the review gate in Workflow A, step 4 |
| §14 Existing repository content | The distinction below between editorial corrections and changes of meaning |

**Editorial corrections and changes of meaning.** An editorial correction
changes spelling, punctuation, formatting or sentence structure and leaves
the definition, every normative statement, every mapping classification and
every legal reading unchanged. Editorial corrections may be batched in one
pull request and need code-owner approval only. A wording change that could
alter any of those is a change of meaning: it goes through Workflow A as a
*Change to existing term* issue, with the `legal-review` label where statutory
wording is involved. Quotations from legislation, specifications and the ToIP
Main Glossary are reproduced as published, including their spelling; they are
not editorial corrections.

The initial editorial assessment of the existing content is recorded in
[editorial/2026-12-15-initial-assessment.md](editorial/2026-12-15-initial-assessment.md).

## Roles

- **Community** — anyone may propose a new term or a change via the issue
  forms. Proposals must state sources and answer the ToIP check.
- **Glossary editors** (`@DIDAS-swiss/glossary-editors`) — make tier rulings,
  review and approve term PRs, run the ToIP federation review. Defined as code
  owners for `spec/terms-definitions/`.
- **Legal reviewers** — second required review for terms whose definitions
  carry statutory wording (BGEID, ZertES, LSIE). Requested via the
  `legal-review` label.
- **Maintainers** — repository administration, releases, tooling.

## Workflow A — community proposals

1. **Intake**: proposer files an issue using the *New term* or *Change to
   existing term* form. The form requires a ToIP check and a suggested tier.
2. **Tier ruling**: an editor confirms or corrects the tier and applies the
   corresponding label (`tier-1-adopt`, `tier-2-extend`, `tier-3-own`), or
   labels `needs-work` / `rejected` with reasons.
3. **Drafting**: a term file is authored on a branch per the conventions in
   `spec/outro.md`; the PR carries `Closes #N`.
4. **Review gates**: code-owner (editorial) approval is required and includes
   the editorial review of [EDITORIAL_POLICY.md](EDITORIAL_POLICY.md) §13; the
   `legal-review` label adds the legal reviewer as a second gate. Contested
   rulings escalate per the section below.
5. **Publication**: merge to `main` re-renders and publishes the glossary.
   A changelog entry in `changelog/` is part of the same PR.

## Workflow B — ToIP federation review

The term-by-term review of the ToIP Main Glossary is tracked in
[`federation/toip-review.md`](federation/toip-review.md). Reviewers process
batches of pending terms, record a decision per term (`adopt` / `extend` /
`own` / `skip`), and submit each batch as one PR:

- **adopt** decisions are implemented directly in the batch PR (one-line tref
  files — cheap to review).
- **extend** and **own** decisions exit into Workflow A as term-proposal
  issues, because they require definition-writing, not just a federation
  decision.

Upstream drift: the scheduled xref workflow refreshes cached ToIP definitions;
its PRs show the upstream diff, and editorial approval of that PR constitutes
re-approval of the changed definitions. Federated terms are never silently
updated.

## Escalation

Tier rulings or definitions that are contested (e.g., where a Swiss legal
reading and the ToIP mapping diverge) are escalated to a GitHub Discussion or
the DIDAS community call. The decision and its rationale are recorded in the
originating issue before the PR proceeds. If no consensus is reached, the
maintainers decide; standing disagreement is recorded in the term file as a
note.

## Versioning

Merges to `main` update the living glossary continuously. At milestones, a
numbered snapshot is frozen via `npm run freeze` and published under
`docs/versions/`, giving ecosystem partners stable, citable versions.

## Repository settings (admin checklist)

The following are configured in GitHub settings, not in files:

- Branch protection on `main`: require a pull request, require review from
  code owners, dismiss stale approvals on new commits.
- Create the `glossary-editors` team and grant it write access.
- Keep the `new term`, `glossary`, `proposal`, `in-review`, `tier-1-adopt`,
  `tier-2-extend`, `tier-3-own`, `needs-work`, `legal-review` labels.
