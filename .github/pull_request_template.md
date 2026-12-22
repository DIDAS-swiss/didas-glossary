## Change

<!-- Affected files, the problem and the change made. Name the sources for any statement of fact. -->

Closes #

## Kind of change

<!-- Tick one. Wording corrections and changes of meaning go in separate pull requests (EDITORIAL_POLICY.md, section 14). -->

- [ ] Editorial correction: wording only, meaning unchanged
- [ ] Change of meaning, proposed in a change-term issue
- [ ] New term, proposed in a new-term issue with a tier ruling
- [ ] Process, tooling or documentation outside the terms

## Checks

- [ ] Reviewed against EDITORIAL_POLICY.md, section 13
- [ ] `python3 scripts/editorial_check.py --changed origin/main`: findings corrected or explained below
- [ ] `node scripts/check-toip-links.mjs` passes
- [ ] swiyu statements cite Swiss law, a Swiss Profile or the Trust Protocol, with the section; EU material appears only as a classified mapping (GOVERNANCE.md, *Normative scope separation*)
- [ ] Term ids, `[[…]]` references and ToIP ids unchanged, unless the change is about them
- [ ] DE, FR and IT aliases and language equivalents consistent
- [ ] Changelog entry in `changelog/` and a line in `changelog/README.md`
- [ ] `docs/index.html` not edited; it is rendered on merge

## Notes for review

<!-- Findings of the checks that are kept on purpose, dependencies on other pull requests, open questions. Delete if empty. -->
