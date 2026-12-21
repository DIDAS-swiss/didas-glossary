[[def: protected issuance trust list statement, protected issuance trust list statements, piTLS]]

~ A trust list statement of the swiyu Trust Protocol that lists the credential types (`vct` values) which only authorised issuers may issue. A credential type is protected if and only if its `vct` value appears in the `vct_values` claim of an active piTLS ([Trust Protocol 2.0](https://swiyu-admin-ch.github.io/specifications/trust-protocol-v2-0/), draft, "Protected issuance").

~ Structure ([Trust Protocol 2.0](https://swiyu-admin-ch.github.io/specifications/trust-protocol-v2-0/), draft, "Protected Issuance Trust List Statement (piTLS)"): a JWT with header `typ` "swiyu-protected-issuance-trust-list-statement+jwt" and a `kid` of a trust statement issuer identified in the [Swiss Profile Trust](https://swiyu-admin-ch.github.io/specifications/swiss-profile-trust/). The payload carries a `status` reference to a status list and `vct_values`, an array of credential type identifiers as defined in the Swiss Profile VC.

~ Use in trust evaluation ([Trust Protocol 2.0](https://swiyu-admin-ch.github.io/specifications/trust-protocol-v2-0/), draft): a wallet or verifier acts upon a piTLS that is valid at the time of the trust process and **SHOULD** fetch the currently active piTLS from the trust registry. If the `vct` of the offered or presented credential is listed, the interaction carries the [[ref: trust marker]] gucTM, and the issuer then needs a [[ref: protected issuance authorization trust statement]] (gucaTM).

~ Does not imply: a piTLS states which credential types are protected. It does not authorise any issuer, and a credential type that is not listed is not thereby unregulated by law.

~ Relation to ToIP: related but not equivalent — [[xref: toip-glossary, trust-list]]. A ToIP trust list names entities that are trusted in a trust context; a piTLS names credential types, not entities.

~ Language equivalents: no official translation; the English name and the abbreviation piTLS are specification identifiers.
