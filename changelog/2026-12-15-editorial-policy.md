# 2026-12-15: Editorial policy

## Added

- `EDITORIAL_POLICY.md`: the language and editorial requirements shared by
  the DIDAS repositories (use-case-repository, industry-function-graph,
  didas-glossary), stored in full.
- `GOVERNANCE.md`, section "Editorial policy": maps the policy sections to
  the mechanisms of this repository and defines when a wording change is an
  editorial correction and when it is a change of meaning. Principle 4 and
  the review gate in Workflow A refer to it.
- `.github/pull_request_template.md`: the editorial review of policy §13 and
  the existing review conditions as a checklist.
- *Change to existing term* form: a required field "Kind of change"
  (editorial correction or change of meaning) and a reference to policy §12.
- `npm run check:toip` reports prohibited expressions (policy §3) and `ß`
  (policy §2) in `spec/` as editorial notes. The notes do not fail the check.
- `editorial/2026-12-15-initial-assessment.md`: initial assessment of the
  existing content.

## Changed

- `spec/outro.md` (contribution guide) and `README.md` reference the policy.
- *New term* form: the conversational introduction is removed and the policy
  is referenced.
- Pull requests opened by the drift and xref workflows reference the policy;
  the em dashes in their titles are replaced by colons.

## Not changed

- No term definition, normative statement, mapping classification or
  translation. The corrections listed in the assessment are proposals.
