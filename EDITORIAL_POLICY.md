# Language and Editorial Requirements

This policy is common to the DIDAS repositories listed in section 1. The same
text is stored as `EDITORIAL_POLICY.md` in each of them.

## 1. Scope

Apply this policy to all contributions to:

* DIDAS-swiss/use-case-repository
* DIDAS-swiss/industry-function-graph
* DIDAS-swiss/didas-glossary

It applies to documentation, specifications, use cases, credential definitions, data models, semantic mappings, glossary entries, governance documents, generated artefacts, issues, pull requests, review comments and commit messages.

Apply repository-specific governance and authoring conventions in addition to this policy.

## 2. Language and register

Use precise international technical English consistent with the editorial practices of standards development organisations such as ISO, IETF, W3C, OpenID Foundation and eCH.

Write for technically informed professionals, policymakers, regulators, architects and implementers.

* Use British English consistently.
* Use Swiss standard German, including umlauts and `ss` instead of `ß`.
* Preserve required German, French, Italian and English translations and language equivalents.
* Preserve official names, legal terminology, normative quotations and specification identifiers.
* Use established domain terminology consistently.
* Introduce abbreviations where necessary.
* Prefer concrete descriptions of actors, responsibilities, relationships, conditions and operations.

Do not translate official identifiers or machine-readable values.

## 3. Prohibited writing patterns

Avoid recognisable generative writing patterns, including:

* Artificial contrasts: “not X, but Y”, “not merely X”, “beyond X”.
* Artificial rhetorical groupings, particularly groups of three.
* Promotional language and unsupported value propositions.
* Unnecessary metaphors and analogies.
* Excessive use of em dashes.
* Rhetorical questions.
* Dramatic introductory sentences.
* Generic concluding paragraphs.
* Repetition of headings in the following paragraph.
* Unnecessary summaries of previously stated information.
* Statements about the importance of a subject without explaining its relevance.
* Excessive bold formatting.
* Decorative adjectives and adverbs.
* Fragmented sentences intended to create emphasis.
* Unsubstantiated claims of novelty, effectiveness or superiority.

Avoid expressions such as:

* seamless interoperability
* robust ecosystem
* transformative potential
* unlock value
* empower stakeholders
* foster collaboration
* pave the way
* bridge the gap
* navigate complexity
* game-changing
* groundbreaking
* holistic approach
* future-proof
* at its core
* in an increasingly digital world
* a critical enabler
* a fundamental building block
* a paradigm shift
* the cornerstone of trust

These expressions may only be used where they have a specific, demonstrable technical meaning.

Do not replace prohibited expressions with equally vague synonyms.

## 4. Precision and economy

Every sentence shall convey information relevant to the subject.

Remove redundancy without removing technical detail, qualifications, dependencies or evidence.

Prefer:

* Defined actors over unspecified stakeholders.
* Named mechanisms over abstract capabilities.
* Explicit conditions over broad assertions.
* Documented relationships over implied associations.
* Specific outcomes over general benefits.
* Measurable properties over qualitative adjectives.
* Active voice where responsibility matters.

Do not simplify technically distinct concepts into apparently interchangeable terms.

Do not force prose into repetitive templates, equally sized sections or symmetrical bullet lists.

## 5. Normative language

Distinguish normative requirements from descriptive statements, recommendations, proposals and open questions.

Use normative keywords consistently with the convention applicable to the document.

Where RFC 2119 and RFC 8174 conventions are adopted, use uppercase MUST, MUST NOT, SHOULD, SHOULD NOT and MAY only with their defined normative meaning.

Do not introduce normative requirements without an established source or an explicitly identified specification proposal.

Distinguish:

* Legal obligations.
* Normative technical requirements.
* Governance requirements.
* Implementation constraints.
* Recommendations.
* Design proposals.
* Observed behaviour.
* Assumptions.
* Open questions.

Use “shall” only where the document's normative status and editorial convention support it.

Avoid presenting proposed implementation choices as established requirements.

## 6. Evidence and factual assertions

Support material factual assertions with authoritative, verifiable sources.

Identify the applicable specification version, legal provision, publication status and relevant section.

Do not use references as decorative support for claims they do not establish.

Distinguish:

* Published specifications from implemented capabilities.
* Candidate schemas from normative credential profiles.
* Prototypes from production deployments.
* Potential demand from stakeholder-confirmed demand.
* Intended benefits from observed outcomes.
* Technical verification from legal acceptance.
* Proposed governance from established governance.

Do not infer adoption, regulatory acceptance or interoperability from publication alone.

Where evidence is insufficient, identify the uncertainty precisely.

## 7. Terminological consistency

Use the DIDAS Glossary as the common terminology reference:
<https://github.com/DIDAS-swiss/didas-glossary>

Follow its federation and governance rules.

Before introducing a term, determine whether an equivalent concept already exists in the DIDAS Glossary, Trust over IP Main Glossary or applicable authoritative specification.

Do not redefine established terms unnecessarily.

Preserve distinctions between:

* Identity, identifier, identification and authentication.
* Authentication and authorisation.
* Subject, holder, issuer and verifier.
* Issuer identity and issuance authority.
* Authority, representation, mandate and delegation.
* Credential, claim, attribute, evidence and fact.
* Authenticity, integrity, accuracy, reliability and validity.
* Data model, schema, credential profile and encoding.
* Trust framework, trust registry and trust resolution.
* Interoperability and compatibility.
* Legal, organisational, semantic and technical interoperability.
* Accountability and liability.

Where terminology is ambiguous or missing, submit a proposal to the glossary repository rather than introducing an undocumented local definition.

## 8. Separation of normative contexts

Distinguish the normative scope of:

* Swiss legislation, including BGEID and applicable sectoral legislation.
* Official swiyu specifications and Swiss Profiles.
* International technical standards.
* International reference vocabularies.
* European regulatory and technical frameworks.

European regulations shall be referenced as comparative best practices or interoperability references within this repository context.

Do not derive Swiss obligations from European legislation.

Use the European Interoperability Framework as a methodological reference.

Do not import normative authority through terminological similarity or cross-references.

A credential or semantic mapping, and any comparison table, names a comparison, not a target. The Swiss source — Swiss legislation, an official swiyu specification, a Swiss Profile, or the Swiss data structure cited — remains authoritative. A European or other foreign claim set in such a mapping is a comparative reference only; do not label it, or treat it, as the target, the authority or the specification that the Swiss credential maps towards or derives from.

## 9. Use case language

Describe a use case through its actual business or administrative context.

Identify the participating actors, decision, required facts, available evidence, dependencies and expected outcome.

Distinguish evidence required by a process from evidence produced by that process.

Do not assume that a particular credential is necessary where alternative evidence can satisfy the same requirement.

Avoid describing hypothetical benefits as established outcomes.

Use the Industry Function Graph to maintain consistent classification, conditions, interfaces and realisation terminology.

## 10. Credential and semantic mapping language

Describe precisely what a credential attests, who is competent to issue it, which data source supports it and under which conditions it can be accepted.

Do not imply that:

* A valid signature guarantees factual accuracy.
* An identifiable issuer is necessarily an authorised issuer.
* A credential establishes a fact without verification.
* Similar attribute names establish semantic equivalence.
* A published schema constitutes a complete credential profile.
* Protected Issuance establishes legal liability.
* A technically valid credential necessarily satisfies a regulatory requirement.

An attribute (claim) of a credential is one data element with a defined type, taken from a source that defines it: the issuer's schema, a catalogue such as I14Y, a standard, or the law that defines the document. A bundle of facts, an alternative or a narrative summary is not an attribute. Where no source defines the data elements, say so; do not invent attributes to fill the gap.

Describe semantic mappings using explicit concept definitions, relationships, constraints and transformation requirements.

In a mapping table, label the Swiss source as such and any foreign claim set as a comparison, never as the target (section 8).

## 11. Examples of acceptable wording

Avoid:
“Verifiable credentials unlock seamless interoperability across organisational boundaries.”

Prefer:
“Relying parties can verify evidence issued by another organisation where they recognise the issuer, credential profile and applicable assurance requirements.”

Avoid:
“Protected Issuance ensures trust, reliability and accountability.”

Prefer:
“Protected Issuance enables verification of an issuer's authorisation to issue a specified credential type. Source-data quality, accountability and liability require separate governance arrangements.”

Avoid:
“This innovative approach empowers users to control their data.”

Prefer:
“The holder selects which supported attributes to disclose in response to a presentation request.”

Avoid:
“The credential replaces the existing paper document.”

Prefer:
“The credential is intended as an electronic equivalent of the existing document. Acceptance by the competent authorities remains to be established.”

Avoid:
“These use cases are interoperable because they use the same credential.”

Prefer:
“The use cases share an evidence requirement. Composability depends on their conditions, subject roles and contextual constraints.”

## 12. GitHub communication

Write issues, pull requests and comments as professional technical contributions.

State the affected passage or component, the identified problem, the rationale and a concrete proposed correction.

Include authoritative references where necessary.

Do not add:

* Generic praise.
* Conversational introductions.
* Unnecessary acknowledgements.
* Self-referential statements.
* Promotional signatures.
* References to AI tools or models in routine contribution text.

Preserve required platform attribution and disclosures. Do not misrepresent authorship.

Do not present unapproved proposals as official DIDAS positions.

## 13. Mandatory editorial review

Before submitting any contribution, review it against this policy.

Check whether:

1. Every sentence contributes relevant information.
2. The language is precise and unambiguous.
3. Terminology is consistent with the glossary.
4. Normative statements have an applicable basis.
5. Material assertions are supported by evidence.
6. Technical and legal distinctions are preserved.
7. Generic and rhetorical writing patterns have been removed.
8. Existing adequate content has been retained.
9. Required translations and identifiers remain consistent.
10. The contribution introduces no unnecessary duplication.

Correct deficiencies before publication.

## 14. Existing repository content

Apply this policy to new and modified content immediately.

When reviewing existing content, identify substantive editorial deficiencies and correct them where authorised.

Do not rewrite adequate content solely to impose a preferred writing style.

Preserve technical meaning, historical context, source references, governance decisions and version history.

Where wording changes could alter normative meaning, submit a separate proposal for review.

## 15. Continuous application

Treat this policy as a permanent repository requirement.

Apply it to every contribution, regardless of the originating author, tool, workflow or generation mechanism.

Technical accuracy, semantic precision, traceability and clarity take precedence over stylistic uniformity.
