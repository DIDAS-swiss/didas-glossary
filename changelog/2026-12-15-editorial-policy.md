# 2026-12-15: Editorial policy

## Added

- `EDITORIAL_POLICY.md`: the language and editorial requirements common to the
  DIDAS repositories (didas-glossary, use-case-repository,
  industry-function-graph). The same text is stored in each of them.
- `scripts/editorial_check.py` and the *Editorial check* workflow: report the
  patterns from the policy that can be found mechanically (listed expressions,
  contrasts, em dashes, sharp s, American spellings) in the lines a pull request
  adds or rewrites. The workflow reports warnings and does not fail.
- `AGENTS.md`: instructions for tools and automated workflows that write to
  the repository. They refer to the policy, the guidelines and the checks to run.

## Changed

- README.md, *Contributing and governance*: refers to the policy.
- GOVERNANCE.md:
  - *Workflow A*, review gates: the editorial approval includes a review
    against the policy;
  - *Normative scope separation*: states that section 8 of the policy applies
    the same separation to all DIDAS repositories and that the glossary's rules
    are the more specific ones for entries. The rules themselves are unchanged.
- `spec/outro.md`, *Contributing*: refers to the policy. The rendered glossary
  carries the reference in its contribution guide.
- Issue forms *New term* and *Change to existing term*: a line that links the
  policy. *New term* no longer opens with an acknowledgement (policy,
  section 12).
- CODEOWNERS: `EDITORIAL_POLICY.md` has the same owner as GOVERNANCE.md.
- Editorial correction without change of meaning: `governance artifact` becomes
  `governance artefact` (GOVERNANCE.md, principle 1).

## Editorial assessment of existing content

Run on 15 December 2026 with `scripts/editorial_check.py` on `main` at
4348adb, over the sources (`spec/`, `federation/`, `changelog/`, `.github/`,
GOVERNANCE.md, README.md, NOTICE.md): 273 findings (em dash 257, spelling 14,
contrast 2). `docs/index.html` is rendered from `spec/` and is not assessed
separately. Each finding outside the em dashes was read in context.

### Facts

| Pattern | Where | Count |
|---|---|---|
| Em dash | `spec/terms-definitions/` (26 of 37 term files) | 93 |
| Em dash | `spec/outro.md` and other `spec/` pages | 30 |
| Em dash | `federation/` | 36 |
| Em dash | `changelog/` | 57 |
| Em dash | `.github/` (forms, workflows) | 22 |
| Em dash | GOVERNANCE.md (including the headings of Workflow A and Workflow B), README.md, NOTICE.md | 19 |
| Em dash in the ToIP relation line (`Relation to ToIP: … — [[xref: …]]`) | term files; the format is documented in `spec/outro.md` and checked by `scripts/check-toip-links.mjs` | 16 files |
| `authorization`, `authorized`, `organization` | ToIP term ids in `federation/toip-review.md` (5); the Trust Protocol marker name `Governed use case authorization` and the protocol message `authorization request` in term files (4) | 9 |
| `artifact` | GOVERNANCE.md, `federation/trust-flow-feasibility.md`, changelog 2026-06-11 | 4 |
| `modeled` | changelog 2026-08-28 | 1 |
| `not only`, `not just` | `verifier.md` (statutory versus protocol-level limit), GOVERNANCE.md (Workflow B) | 2 |
| Listed expressions | none | 0 |

### Assessment

- The recurring pattern is the em dash as a clause separator, used in term
  definitions, documentation and changelog entries alike. It is a style
  deficiency under section 3 of the policy. Replacing it with a colon,
  parentheses or a full stop does not change meaning in most cases, but each
  replacement in a term definition has to be read, because a dash often
  separates a definition from a qualification.
- The em dash in the ToIP relation line is part of a documented and checked
  format. Changing it changes the convention, `spec/outro.md` and
  `scripts/check-toip-links.mjs` together.
- The dashes in the headings of Workflow A and Workflow B are part of the
  anchors that other pages may link to.
- ToIP term ids, Trust Protocol marker names and protocol message names keep
  their spelling: they are identifiers and names (policy, section 7).
- `artifact` in `federation/trust-flow-feasibility.md` and in the changelog
  stays: both are dated analyses or records. GOVERNANCE.md is corrected.
- The two contrasts state factual distinctions (a statutory limit beside a
  protocol limit; definition-writing beside a federation decision). They are
  not rhetorical.
- Changelog entries are records of their date and stay as they are (policy,
  section 14).
- The `swiyu context — …` and `Relation to eIDAS/ARF: …` paragraphs already
  apply the separation of normative contexts that section 8 of the policy
  requires.

### Open questions

1. Em dashes in term definitions: a separate editorial pull request, term file
   by term file, with the dash replaced where the meaning stays the same and
   kept where it does not. Proposed for review, not part of this change.
2. Format of the ToIP relation line: keep the em dash as a fixed separator, or
   change it to a colon in `spec/outro.md`, `scripts/check-toip-links.mjs` and
   the 16 term files. A separate proposal.
3. The use-case-repository's credential template uses other relationship
   classes for mappings (equivalent, partially equivalent, different
   representation, transformation required, no equivalent) than this
   glossary's GOVERNANCE.md (equivalent, narrower, broader, related but not
   equivalent). Section 7 of the policy makes the glossary the common reference.
   Aligning the two changes semantic meaning and is a separate proposal.
