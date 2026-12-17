# didas-glossary

Repository for glossary.didas.swiss — the DIDAS Glossary, a common language for
the swiyu trust ecosystem, maintained by the DIDAS community.

**📖 Published glossary: https://didas-swiss.github.io/didas-glossary/**

## How it works

- Terms live in `spec/terms-definitions/`, one markdown file per term, written
  with the [spec-up-t](https://github.com/trustoverip/spec-up-t) toolchain.
- The glossary federates with the
  [Trust over IP Main Glossary](https://glossary.trustoverip.org/): common
  SSI/VC terms are adopted or cross-referenced rather than redefined.
- Every term carries aliases in all four working languages (EN/DE/FR/IT).
- **Normative scope separation**: entries keep three normative spaces apart —
  the ToIP reference vocabulary, Swiss law and the Swiss Profiles (the only
  sources for swiyu statements), and eIDAS 2 / EU ARF (interoperability
  mapping only). No entry imports authority from one space into another; see
  [GOVERNANCE.md](GOVERNANCE.md).

## Contributing and governance

- **Propose a term or a change**: use the issue forms (New term / Change to
  existing term). The forms ask for a ToIP check and language aliases.
- **Decision process**: see [GOVERNANCE.md](GOVERNANCE.md) — the three-tier
  rule (adopt / extend / own), review gates, and publication flow.
- **ToIP federation review**: tracked term-by-term in
  [federation/toip-review.md](federation/toip-review.md).
- **EU/CH interoperability mapping**: terminology-level, classified per pair,
  in [spec/eu-mapping.md](spec/eu-mapping.md), rendered as a section of the published glossary.
- **Authoring conventions**: documented in the contribution guide at the end
  of the rendered glossary (`spec/outro.md`).
- **Language and editorial policy**: [EDITORIAL_POLICY.md](EDITORIAL_POLICY.md),
  common to the DIDAS repositories, applies to term files, documentation,
  issues, pull requests and comments. `python3 scripts/editorial_check.py
  --changed origin/main` reports the patterns it lists in changed lines.
  Tools and automated workflows follow [AGENTS.md](AGENTS.md).
- **Changelog**: notable changes are recorded in [changelog/](changelog/).

## Common commands

```bash
npm install        # install toolchain
npm run edit       # local editing mode
npm run render     # render the glossary to docs/
npm run xrefs      # refresh cached ToIP definitions (needs GITHUB_API_TOKEN in .env)
npm run freeze     # snapshot a numbered version under docs/versions/
```

## Dependency notes

`package.json` contains an `overrides` block to pin transitive dependencies to safe versions. Do not remove it without checking whether the upstream package has updated its own dependency ranges.

| Package | Pinned to | Reason |
|---------|-----------|--------|
| axios   | ^1.17.0   | CVE-2026-44495 — prototype pollution in config merge |

## Licensing

| What | License |
|---|---|
| Glossary content (`spec/`, `federation/`, rendered `docs/`) | [CC BY 4.0](LICENSE-CONTENT) |
| Software components (workflows, scripts, toolchain config) | [MIT](LICENSE) |
| Third-party quoted/transcluded material | Original terms — see [NOTICE.md](NOTICE.md) |

The [ToIP Main Glossary](https://glossary.trustoverip.org/), which this
glossary federates with, is licensed under
[OWFa 1.0](https://github.com/trustoverip/ctwg-main-glossary/blob/main/LICENSE.md);
transclusions and extensions preserve attribution by linking each term to its
ToIP source. See [NOTICE.md](NOTICE.md) for the full alignment rationale.
