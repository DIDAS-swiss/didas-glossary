[[def: decentralized identifier, decentralized identifiers, DID, DIDs]]

~ A globally unique identifier whose syntax is defined by W3C Decentralized Identifiers (DIDs) v1.0, section 3.1, and which resolves to a DID document through the DID method named in the identifier. In the swiyu ecosystem a DID identifies an issuer, a verifier or another public actor, and its DID document carries the public keys against which signatures of that actor are verified.

~ swiyu context ([Swiss Profile Anchor](https://swiyu-admin-ch.github.io/specifications/swiss-profile-anchor/), version 1.0): the profile adopts DID Core 1.0 and the did:webvh DID method 1.0 with the following restrictions. DID parameters **MUST NOT** be used (§3.2.1). Relative DID URLs are **NOT SUPPORTED** (§3.2.2). The DID document properties `alsoKnownAs` and `service` **MUST NOT** be used, and `controller`, where present, **MUST** point to the DID itself (§5). JWS signatures use ES256 or Ed25519 (section "Cryptography"). The method used is [[ref: did:webvh]]; the DID logs are hosted by the [[ref: base registry]].

~ Does not imply: a resolvable DID identifies an actor technically. It does not establish who the actor is, whether the actor is authorised to issue a credential type, or whether the actor is trusted. Those properties are expressed by [[ref: trust statement]]s and evaluated as [[ref: trust marker]]s ([Trust Protocol 2.0](https://swiyu-admin-ch.github.io/specifications/trust-protocol-v2-0/), draft).

~ Relation to ToIP: equivalent with Swiss extension — [[xref: toip-glossary, decentralized-identifier]]. The ToIP definition ("a globally unique persistent identifier that does not require a centralized registration authority") applies; the Swiss Profile Anchor restricts the permitted DID method and DID document properties.

~ Language equivalents: DID (Decentralized Identifier) in DE, FR and IT (official swiyu translation). The W3C specification name "Decentralized Identifier" is a proper name and keeps its spelling.
