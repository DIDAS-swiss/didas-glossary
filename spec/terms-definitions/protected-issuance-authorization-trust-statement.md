[[def: protected issuance authorization trust statement, protected issuance authorization trust statements, piaTS]]

~ A trust statement of the swiyu Trust Protocol that authorises one issuer to issue one protected credential type. The specification describes it as "provided by Issuers as proof of state authorization to issue protected VCs" ([Trust Protocol 2.0](https://swiyu-admin-ch.github.io/specifications/trust-protocol-v2-0/), draft, "Protected Issuance Authorization Trust Statement (piaTS)").

~ Structure (same source): a JWT with header `typ` "swiyu-protected-issuance-authorization-trust-statement+jwt" and a `kid` of a trust statement issuer identified in the [Swiss Profile Trust](https://swiyu-admin-ch.github.io/specifications/swiss-profile-trust/). The payload carries `status`, `sub` (the issuer's identifier in the format of the Swiss Profile Anchor) and `can_issue`, an object with `vct` (the credential type), `vct_name` (a display name of at most 40 characters) and an optional `reason` (at most 1000 characters).

~ Obligations ([Trust Protocol 2.0](https://swiyu-admin-ch.github.io/specifications/trust-protocol-v2-0/), draft): an issuer of a protected credential type **MUST** have a piaTS and **MUST** provide one for each protected type in its issuer metadata, below the credential configuration concerned. The wallet sets gucaTM if the piaTS is valid, its `sub` matches the DID resolved from the `kid` of the signed issuer metadata, and `can_issue.vct` equals the offered credential type. A verifier fetches the piaTS from the trust registry and checks that its `sub` matches the `sub` of the issuer's identity trust statement.

~ Does not imply: a piaTS establishes that the issuer is authorised to issue the named credential type. It does not establish the accuracy of the source data, the issuer's legal liability or acceptance of the credential by a relying party.

~ Relation to ToIP: related but not equivalent — [[xref: toip-glossary, attestation]]. A piaTS is an attestation in the ToIP sense, restricted to one issuer, one credential type and the Trust Protocol's evaluation rules.

~ Language equivalents: no official translation; the English name and the abbreviation piaTS are specification identifiers.
