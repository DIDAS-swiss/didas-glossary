[[def: non-compliance trust list statement, non-compliance trust list statements, ncTLS]]

~ A trust list statement of the swiyu Trust Protocol that lists actors identified as non-compliant. The specification describes it as "provided by a trust registry … as a means to warn actors of known bad actors in the ecosystem" ([Trust Protocol 2.0](https://swiyu-admin-ch.github.io/specifications/trust-protocol-v2-0/), draft, "Non-Compliance Trust List Statement (ncTLS)").

~ Structure (same source): a JWT with header `typ` "swiyu-non-compliance-trust-list-statement+jwt" and a `kid` of a trust statement issuer identified in the [Swiss Profile Trust](https://swiyu-admin-ch.github.io/specifications/swiss-profile-trust/). The payload carries `status` and `non_compliant_actors`, an array of objects with `actor` (an identifier in the format of the Swiss Profile Anchor), `flagged_at` (an RFC 3339 timestamp) and `reason` (a human-readable text).

~ Use in trust evaluation ([Trust Protocol 2.0](https://swiyu-admin-ch.github.io/specifications/trust-protocol-v2-0/), draft): the actor **SHOULD** fetch the currently active ncTLS and acts upon one that is valid at the time of the trust process. The [[ref: trust marker]] caTM is set for an issuer whose DID, resolved from the `kid` of its signed issuer metadata, is not listed, and for a verifier whose `client_id` is not listed. Under the [Swiss Profile Trust](https://swiyu-admin-ch.github.io/specifications/swiss-profile-trust/), version 1.0, the wallet **MAY** decline a trust relationship without caTM during verification; if it allows the relationship, a warning **SHOULD** be shown to the user.

~ Does not imply: absence from the ncTLS establishes no compliance, authorisation or identity of an actor. Listing records a finding of the trust registry operator; the specification does not define the procedure, the legal basis or a remedy for a listing.

~ Relation to ToIP: related but not equivalent — [[xref: toip-glossary, trust-list]]. A ToIP trust list names entities that are trusted; an ncTLS names actors that are not.

~ Language equivalents: no official translation; the English name and the abbreviation ncTLS are specification identifiers.
