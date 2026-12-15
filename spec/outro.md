## Contributing

This glossary is a living document maintained by the DIDAS community. New terms, corrections,
and improvements can be proposed by opening an issue or pull request in the
[DIDAS Glossary repository](https://github.com/DIDAS-swiss/didas-glossary).

### Editorial policy

All content and contribution text in this repository, including term files,
issues, pull requests, review comments, commit messages and generated
artefacts, follows the
[DIDAS editorial policy](https://github.com/DIDAS-swiss/didas-glossary/blob/main/EDITORIAL_POLICY.md)
(`EDITORIAL_POLICY.md`). The conventions below apply in addition to it.
[GOVERNANCE.md](https://github.com/DIDAS-swiss/didas-glossary/blob/main/GOVERNANCE.md),
"Editorial policy", states how the two fit together and when a wording change
counts as a change of meaning.

### Authoring conventions

Terms are defined using the [spec-up-t](https://github.com/trustoverip/spec-up-t) toolchain.
Every term file lives in `spec/terms-definitions/` and follows one of three patterns:

**Tier 1 — Adopt a ToIP definition (preferred for common SSI/VC terms)**

Use `[[tref:]]` as the first and only line. The full definition is fetched from the
Trust over IP Main Glossary at build time and embedded in the rendered output.
Include all language aliases so the term is reachable via `[[ref:]]` in any of the
four working languages (EN/DE/FR/IT).

```
[[tref: toip-glossary, holder, Inhaber, Inhaberin, détenteur, détentrice, titolare]]
```

**Tier 2 — Extend a ToIP definition (Swiss/swiyu-specific additions)**

Define the term locally with `[[def:]]`, add the Swiss or swiyu-specific context,
and close with `[[xref: toip-glossary, term]]` as a "See also" link.

```
[[def: credential, credentials, Nachweis, Nachweise, attestation, attestato]]

~ <DIDAS/swiyu-specific definition body>

~ See also: [[xref: toip-glossary, credential]]
```

**Tier 3 — Own term (Swiss law, swiyu-specific, or no ToIP equivalent)**

Define fully locally. Cite the legal source (BGEID article, ZertES, etc.) where applicable.
Map to the nearest ToIP concept via `[[xref:]]` if one exists.

```
[[def: Aussage, Behauptung, assertion, affirmation, affermazione]]

~ <Swiss legal / DIDAS definition>

~ Nearest ToIP equivalent: [[xref: toip-glossary, claim]]
```

### Multilingual aliases

Every term file **must** include aliases for all four working languages as part of the
`[[def:]]` or `[[tref:]]` block. The alias order is: `EN primary, DE, FR, IT` (or
`DE primary, EN, FR, IT` for terms originating in Swiss law). The first alias after
the canonical term name becomes the display label in the rendered glossary.

Add a `Language equivalents:` section in the definition body for human-readable
cross-language notes:

```
~ Language equivalents:
~ [DE] **Nachweis**, **Beglaubigung**
~ [FR] **attestation**
~ [IT] **attestato**
```

### The ToIP relation line

Every term file carries one line stating its relationship to the ToIP Main
Glossary, placed after the definition body so a reader always finds it in the
same position. It takes one of three shapes, and the wording carries the tier
judgement rather than leaving a reader to infer it.

Where the upstream term means the same thing and this glossary adds Swiss or
swiyu context:

```
~ Relation to ToIP: equivalent with Swiss extension — [[xref: toip-glossary, credential]]
```

Where an upstream term is adjacent and the concepts differ:

```
~ Relation to ToIP: related but not equivalent — [[xref: toip-glossary, trust-domain]],
whose definition is technology-oriented where this one is a governance definition.
```

Where none exists, the absence is stated, with the nearest concept named when
there is one:

```
~ Relation to ToIP: no equivalent term. The nearest concept is
[[xref: toip-glossary, revocation]], which names the event where an issuer
stops attesting to a credential; the status list is the mechanism that makes
such an event checkable.
```

Recording "no equivalent term" is what justifies defining the term locally at
Tier 3. Stating it explicitly tells the reader that the upstream glossary was
checked and the term was not there.

Always write the reference as `[[xref: toip-glossary, <term>]]`, not as a link to
`glossary.trustoverip.org`. An `[[xref:]]` renders with the upstream definition
attached, and the federation workflow keeps that definition current. The workflow
does not detect plain URLs, so a pasted link is never updated.

`npm run check:toip` enforces all of this: one relation line per term, every
`[[xref:]]` resolving to a cached upstream definition, every `[[ref:]]`
resolving to a term this glossary defines and no bare upstream URLs. It also
enforces the normative scope separation: EU-framework vocabulary only inside a
labelled `~ Relation to eIDAS/ARF:` paragraph that classifies the relationship
and carries a does-not-imply sentence, and normative wording (MUST/SHOULD/MAY)
only in paragraphs that cite a Swiss source. It runs in
CI on every pull request that touches a term.

### Normative scope separation

Entries draw on three normative spaces, and an entry must never let one lend
authority to another (the policy is in
[GOVERNANCE.md](https://github.com/DIDAS-swiss/didas-glossary/blob/main/GOVERNANCE.md),
"Normative scope separation"). In practice, when writing a term:

- **A swiyu-context statement cites a Swiss source.** Anything the entry says
  about the swiyu ecosystem — behaviour, requirements, MUST/SHOULD/MAY — comes
  from a Swiss Profile, the Trust Protocol or Swiss law (BGEID), with the
  specific section named. No other source can carry such a statement.
- **ToIP appears on the relation line.** The term's relationship to the ToIP
  Main Glossary lives in the ToIP relation line described above — nowhere
  else, and a ToIP definition never substitutes for a Swiss source.
- **eIDAS 2 / EU ARF appears as a labelled comparison only.** Where the EU
  framework names a corresponding concept, record the mapping as its own line,
  for example:

  ```
  ~ Relation to eIDAS/ARF: the EU framework names the corresponding concept
  *electronic attestation of attributes (EAA)*; the relationship is <equivalent
  with … / narrower / broader / related but not equivalent>. This mapping does
  not make eIDAS or ARF requirements applicable in the swiyu context.
  ```

  Classify the relationship explicitly — same label does not mean same
  concept — and keep the does-not-imply sentence: it is what stops the
  mapping from becoming a silent import. Ruled and candidate mappings are
  aggregated in
  the [EU-CH Interoperability Mapping section](#eu-ch-interoperability-mapping) of this glossary (`spec/eu-mapping.md`);
  update its row in the same PR.
- **EU terms recorded for mapping are marked as such.** An entry for an EU
  term (e.g. *electronic attestation of attributes*) starts its body with
  `~ Normative space: eIDAS 2 / EU ARF` and includes the sentence "… does not
  make eIDAS or ARF requirements applicable in the swiyu context". Only such an
  entry may use EU vocabulary outside a mapping line.
- **Terminology sources are not specifications.** The official swiyu
  translation termbase and similar terminology material feed the
  language-equivalents block (attributed, e.g. "official swiyu translation")
  and may suggest candidate terms; they never back a definitional or
  normative sentence.

### Keeping federation up to date

After adding any `[[xref:]]` or `[[tref:]]` reference, run:

```bash
npm run xrefs
```

This fetches the current definition from the Trust over IP Main Glossary via the
GitHub API and caches it in `output/xrefs-data.json`. Commit the updated cache file
so the rendered output is reproducible without network access.

A GitHub Actions workflow (`fetch-and-push-xrefs.yml`) runs this automatically on schedule.

### ToIP cross-reference-first policy

Before writing a new local definition, check whether the term is already covered by
the [Trust over IP Main Glossary](https://glossary.trustoverip.org/). If so, use
`[[tref:]]` (Tier 1) or `[[xref:]]` on the ToIP reference line (Tier 2) rather than
duplicating the definition. Local definitions should capture meaning that is specific
to the Swiss, BGEID, or DIDAS/swiyu context only.

Record the outcome of that check either way. Whichever answer it produced, it goes on
the ToIP reference line described above, so the next reader inherits the check instead
of repeating it.

## Further Resources

- [DIDAS — Digital Identity & Data Sovereignty Association](https://www.didas.swiss/)
- [swiyu Trust Infrastructure](https://github.com/swiyu-admin-ch) — the Swiss federal trust infrastructure for digital credentials
- [Trust over IP Foundation Glossary](https://glossary.trustoverip.org/) — the international reference glossary this project aligns with
- [IETF SD-JWT VC](https://www.ietf.org/archive/id/draft-ietf-oauth-sd-jwt-vc-15.html) (draft 15, the version `swiss-profile-vc:1.0.0` references) — the credential format used in the swiyu ecosystem, as profiled by the [Swiss Profile VC](https://swiyu-admin-ch.github.io/specifications/swiss-profile-vc/)
- [W3C Verifiable Credentials Data Model](https://www.w3.org/TR/vc-data-model/) — conceptual reference for verifiable-credential terminology; not a supported format in the Swiss Profile
- **BGEID** — Bundesgesetz über den elektronischen Identitätsnachweis und andere elektronische Nachweise (E-ID-Gesetz) of 20 December 2024, BBl 2025 20, published on [fedlex.admin.ch](https://www.fedlex.admin.ch/) (Federal Act on Electronic Proof of Identity and Other Electronic Credentials). Governs the federal trust infrastructure and the e-ID
