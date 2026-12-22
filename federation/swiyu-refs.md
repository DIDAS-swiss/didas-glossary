# swiyu Spec References

Mapping of DIDAS Glossary terms to the sections of the
[swiyu-admin-ch specifications](https://swiyu-admin-ch.github.io/specifications/) they reference.
Used by the automated drift-detection workflow (`.github/workflows/check-swiyu-specs.yml`) to
identify which terms need editorial review when a spec changes.

**To add an entry:** update the table in the same PR that adds or modifies the swiyu-context
paragraph of a term. Keep `Spec file` matching the filename under `_specifications/` exactly.

## Reference table

| Term | Spec file | Section | What the term references | Last verified |
|---|---|---|---|---|
| `verifiable-credential` | `swiss-profile-vc.md` | Referenced specs table; §4; SD-JWT VC section | SD-JWT = RFC 9901, SD-JWT VC = draft-15, TSL = draft-20; `profile_version` = swiss-profile-vc:1.0.0; `cnf`/SD-JWT+KB key binding | 2026-09-13 |
| `verifiable-credential` | `swiss-profile-issuance.md` | §3.3.1 | Only IETF SD-JWT VC is supported; W3C VCDM and ISO mdoc are NOT SUPPORTED | 2026-09-13 |
| `credential` | `swiss-profile-vc.md` | §4; SD-JWT VC section | swiyu credential structure (SD-JWT VC, `vct`, registered claims, status reference) | 2026-09-13 |
| `credential` | `swiss-profile-issuance.md` | §3.3.1 | credential format profiles W3C VCDM and ISO mdoc are NOT SUPPORTED | 2026-12-21 |
| `claim` | `swiss-profile-vc.md` | §4.1; SD-JWT VC section (registered claims) | payload MUST NOT contain permanently disclosed claims; `iat`/`exp`/`vct_metadata_uri` MUST NOT be disclosures; `sub` and `expiry_date` MUST be disclosures | 2026-09-13 |
| `claim` | `swiss-profile-trust.md` | Protected fields | protected field `personal_administrative_number` (AHV number) requires verifier authorisation | 2026-09-13 |
| `selective-disclosure` | `swiss-profile-vc.md` | §4.1–4.2 | SD-JWT (RFC 9901) disclosure mechanics; decoy digests NOT SUPPORTED; recursive disclosures MUST be supported | 2026-09-13 |
| `status-list` | `swiss-profile-vc.md` | Token Status List (TSL) Draft 20 sections | status list token signing rules; status provider MUST be the FOITT registry ("to prevent observability of Issuers"); size and freshness rules | 2026-09-13 |
| `issuer` | `swiss-profile-issuance.md` | §3.3.1; §3.3.3; DPoP sections | OpenID4VCI 1.0; Pre-Authorized Code Flow MUST be supported; key attestation for hardware-bound keys | 2026-09-13 |
| `issuer` | `swiss-profile-anchor.md` | did:webvh sections | did:webvh 1.0 registration in the Base Registry; published key material; DID document constraints | 2026-09-13 |
| `issuer` | `swiss-profile-trust.md` | Trust requirements | normative force of the trust markers derived from the governing actor's authorisation statement for issuer and credential type | 2026-12-21 |
| `verifier` | `swiss-profile-verification.md` | JAR and OpenID4VP sections | verification requests as JAR; OpenID4VP 1.0; DCQL query; `response_mode` MUST be direct_post.jwt | 2026-09-13 |
| `verifier` | `swiss-profile-trust.md` | Trust requirements | wallet evaluates statements about the verifier before disclosure; normative force of specific markers | 2026-12-21 |
| `wallet` | `swiss-profile-issuance.md` | DPoP sections | what reaches the wallet at issuance; DPoP nonce handling; key attestation duty | 2026-09-13 |
| `wallet` | `swiss-profile-vc.md` | Validation of aud claim in Key Binding JWT | wallet MUST verify the verifier's `client_id` before including it in the KB JWT `aud` | 2026-09-13 |
| `wallet` | `swiss-profile-verification.md` | OpenID4VP sections | what leaves the wallet at presentation | 2026-09-13 |
| `trust-protocol` | `trust-protocol-v2-0.md` | Introduction; Trust Markers; Statement types | based on JWTs signed by a root trust anchor; the five trust markers (viTM, caTM, tvTM, gucTM, gucaTM); statement kinds (trust / trust list / public statements; idTS, vqPS, pvaTS, piaTS, piTLS, ncTLS) | 2026-09-13 |
| `trust-protocol` | `swiss-profile-trust.md` | Trust requirements; Root trust anchors | actor MUST decline gucTM without gucaTM; actor SHOULD decline without viTM; the wallet MAY decline without caTM or tvTM; root trust anchors; swiyu Trust Registry | 2026-09-13 |
| `trust-infrastructure` | `swiss-profile-anchor.md` | Base Registry sections | Base Registry as identifier/key publication component | 2026-09-13 |
| `trust-infrastructure` | `swiss-profile-trust.md` | Environment specific details | root trust anchors; swiyu Trust Registry base URL | 2026-09-13 |
| `ecosystem` | `swiss-profile-trust.md` | Introduction | identification of public ecosystem actors and protection against impersonation | 2026-09-13 |
| `holder-binding` | `swiss-profile-vc.md` | §4.1.2; §4.3 | `cnf` with `jwk` for key binding; multiple bound keys NOT SUPPORTED; KB-JWT `aud` MUST be the verifier's `client_id` | 2026-11-23 |
| `holder-binding` | `swiss-profile-issuance.md` | DPoP / key attestation | key attestation at the holder-binding key's security level when a hardware-bound credential is requested; wallets MUST support key attestation | 2026-11-23 |
| `dcql` | `swiss-profile-verification.md` | §6; §6.1; §6.1.1 | `vp_formats_supported` NOT SUPPORTED, format via DCQL `format`; `multiple` NOT SUPPORTED; DID-based trusted-authorities query | 2026-11-23 |
| `dpop` | `swiss-profile-issuance.md` | specs table; §7.2; §8.2; §9 | RFC 9449; DPoP header on token, credential and deferred credential requests; issuers MUST provide a DPoP nonce | 2026-11-23 |
| `did-webvh` | `swiss-profile-anchor.md` | §3.2.1; §3.7.1; DIDDoc constraints | did:webvh 1.0; DID parameters MUST NOT be used; `portable` false, `witness` {}, `watchers` []; controller MUST be the DID itself | 2026-11-23 |
| `vct` | `swiss-profile-vc.md` | SD-JWT VC section; §5.3 | `vct_metadata_uri` precedence; `vct_version`/`vct_subtype`/`vct_subtype_version` MUST be disclosures if present; Type Metadata via HTTP GET | 2026-11-23 |
| `base-registry` | `swiss-profile-anchor.md` | Base Registry constraints | unsupported DID features (portability, witnesses, watchers, `alsoKnownAs`, `services`, some verification relationships) | 2026-11-23 |
| `base-registry` | `swiss-profile-vc.md` | TSL §§ (status provider, registry checks) | "The Base Registry, provided by FOITT, acts as the Status Provider"; registry upload checks | 2026-11-23 |
| `oca` | `oca-v1-0.md` | Introduction; OCA Bundle; OCA Bundle reference (SD-JWT VC) | OCA bundle structure (one root capture base, overlays); `oca` render method in Type Metadata; `uri#integrity` MUST be verified | 2026-11-23 |
| `wallet-backup-container` | `swiss-profile-portability.md` | File format; meta.json; wbak; Container Types | JWE with `dir`/`A256GCM`; `profile_version` REQUIRED; batch + hardware holder binding SHOULD hold one credential; refreshability | 2026-11-23 |
| `proximity-verification` | `swiss-profile-proximity.md` | Introduction; Terms; Cryptography; Specifications | ISO/IEC 18013-5 engagement/transport with DC-API; reader/device crypto MUSTs; reader = CheckApp, device = wallet | 2026-11-23 |
| `electronic-credential` | `swiss-profile-vc.md` | all | issued as SD-JWT VC in the swiyu trust infrastructure (legal statements cite the BGEID, not a spec) | 2026-11-23 |

## Translation source

Official DE/FR/IT/RM translations in the terms' `Language equivalents` blocks come
from the Confederation's translation termbase
[swiyu-admin-ch/swiyu_glossary](https://github.com/swiyu-admin-ch/swiyu_glossary)
(TBX, Weblate-managed). It is a terminology source, not a definition source: it is
not federated, and the ToIP Main Glossary remains the definitional upstream.
Baseline: `swiyu_glossary@29025eb` (verified 2026-11-23), watched by the
`check-translation-drift` job in `check-swiyu-specs.yml`
(`output/swiyu-specs-cache/glossary-last-seen-commit.txt`).

## Specs watched

All ten spec files in `_specifications/` are watched by the drift workflow:

| Spec file | Published URL |
|---|---|
| `introduction.md` | https://swiyu-admin-ch.github.io/specifications/introduction/ |
| `swiss-profile-anchor.md` | https://swiyu-admin-ch.github.io/specifications/swiss-profile-anchor/ |
| `swiss-profile-vc.md` | https://swiyu-admin-ch.github.io/specifications/swiss-profile-vc/ |
| `swiss-profile-issuance.md` | https://swiyu-admin-ch.github.io/specifications/swiss-profile-issuance/ |
| `swiss-profile-verification.md` | https://swiyu-admin-ch.github.io/specifications/swiss-profile-verification/ |
| `swiss-profile-trust.md` | https://swiyu-admin-ch.github.io/specifications/swiss-profile-trust/ |
| `trust-protocol-v2-0.md` | https://swiyu-admin-ch.github.io/specifications/trust-protocol-v2-0/ |
| `swiss-profile-portability.md` | https://swiyu-admin-ch.github.io/specifications/swiss-profile-portability/ |
| `swiss-profile-proximity.md` | https://swiyu-admin-ch.github.io/specifications/swiss-profile-proximity/ |
| `oca-v1-0.md` | https://swiyu-admin-ch.github.io/specifications/oca-v1-0/ |
| `trust-marker` | `trust-protocol-v2-0.md` | Trust Markers | the five markers viTM, caTM, tvTM, gucTM, gucaTM and what each establishes | 2026-12-21 |
| `trust-marker` | `swiss-profile-trust.md` | Trust requirements | actor MUST validate the trust relationship; MUST decline gucTM without gucaTM; SHOULD decline without viTM; wallet MAY decline without caTM or tvTM (version 1.0, draft) | 2026-12-21 |
| `trust-statement` | `trust-protocol-v2-0.md` | Introduction; Statement types | JWTs signed by a root trust anchor; trust / trust list / public statements; idTS, vqPS, pvaTS, piaTS, piTLS, ncTLS; a statement that fails validation MUST NOT set a marker | 2026-12-21 |
| `trust-statement` | `swiss-profile-trust.md` | Environment specific details | swiyu Trust Registry publishes and serves the statements; root trust anchors | 2026-12-21 |
| `protected-issuance-trust-list-statement` | `trust-protocol-v2-0.md` | Protected issuance; Protected Issuance Trust List Statement (piTLS); Issuance and Verification trust processes | `typ`, `kid`, `status`, `vct_values`; a credential type is protected if its `vct` is listed in an active piTLS; actor SHOULD fetch the active piTLS; listed type sets gucTM | 2026-12-22 |
| `protected-issuance-trust-list-statement` | `swiss-profile-trust.md` | Trust requirements; Root trust anchors | trust statement issuer identified in the profile signs the statement (`kid`) | 2026-12-22 |
| `protected-issuance-authorization-trust-statement` | `trust-protocol-v2-0.md` | Protected Issuance Authorization Trust Statement (piaTS); Issuance and Verification trust processes | `typ`, `kid`, `status`, `sub`, `can_issue` (`vct`, `vct_name`, `reason`); issuer MUST provide a piaTS per protected type in its issuer metadata; conditions for gucaTM | 2026-12-22 |
| `protected-issuance-authorization-trust-statement` | `swiss-profile-trust.md` | Trust requirements; Root trust anchors | trust statement issuer identified in the profile signs the statement (`kid`); actor MUST decline gucTM without gucaTM | 2026-12-22 |
| `non-compliance-trust-list-statement` | `trust-protocol-v2-0.md` | Non-Compliance Trust List Statement (ncTLS); Issuance and Verification trust processes | `typ`, `kid`, `status`, `non_compliant_actors` (`actor`, `flagged_at`, `reason`); actor SHOULD fetch the active ncTLS; caTM for issuers and verifiers not listed | 2026-12-22 |
| `non-compliance-trust-list-statement` | `swiss-profile-trust.md` | Trust requirements; Root trust anchors | wallet MAY decline without caTM during verification and SHOULD warn the user if it proceeds; trust statement issuer identified in the profile (version 1.0, draft) | 2026-12-22 |
| `decentralized-identifier` | `swiss-profile-anchor.md` | §3.2.1; §3.2.2; §5; Cryptography | DID Core 1.0 and did:webvh 1.0 adopted; DID parameters MUST NOT be used; relative DID URLs NOT SUPPORTED; `alsoKnownAs` and `service` MUST NOT be used; `controller` MUST point to the DID itself; JWS with ES256 or Ed25519 | 2026-12-22 |
| `decentralized-identifier` | `trust-protocol-v2-0.md` | Introduction; Trust Markers | a DID identifies an actor; trust in the actor is expressed by trust statements and evaluated as trust markers | 2026-12-22 |
