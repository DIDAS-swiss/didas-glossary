# Instructions for automated contributors

This file is for tools and automated workflows that write to this repository.
People follow the same rules through [GOVERNANCE.md](GOVERNANCE.md) and the
contribution guide in [spec/outro.md](spec/outro.md).

## Read first

- [EDITORIAL_POLICY.md](EDITORIAL_POLICY.md): language and editorial rules for
  all text, common to the DIDAS repositories.
- [GOVERNANCE.md](GOVERNANCE.md): the three-tier rule (adopt, extend, own),
  normative scope separation, review gates.
- [spec/outro.md](spec/outro.md): authoring conventions for term files, the
  ToIP relation line, multilingual aliases.

## Rules

1. Apply EDITORIAL_POLICY.md to every contribution: term files, documentation,
   commit messages, issues, pull requests and comments. Review the text against
   section 13 of the policy before submitting it.
2. Do not refer to the tool or model that produced a contribution in its text
   (policy, section 12).
3. Keep corrections of wording and changes of a definition's meaning in
   separate pull requests (policy, section 14).
4. Keep the three normative spaces apart as GOVERNANCE.md, *Normative scope
   separation*, requires. Only Swiss law and the Swiss Profiles carry swiyu
   statements; EU material enters as a classified mapping.
5. In a mapping, the Swiss source (Swiss law, a Swiss Profile, or an official
   swiyu specification) is authoritative. Name a European or other foreign claim
   set as a comparison, never as the target or the authority a Swiss term maps
   towards (policy, sections 8 and 10).
6. Keep term ids, `[[…]]` references, ToIP ids and names as they are.
7. `docs/index.html` is rendered from `spec/` on merge; do not edit it by hand.
   `docs/custom-assets/` is edited by hand.
8. Do not present a proposal as a DIDAS position (policy, section 12).
9. Do not merge or approve pull requests. The code owners decide
   (GOVERNANCE.md, Workflow A).

## Checks before a pull request

```sh
node scripts/check-toip-links.mjs
python3 scripts/editorial_check.py --changed origin/main
```
