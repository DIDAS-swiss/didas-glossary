# 2026-12-19: Credential attributes are typed data elements

## Changed

- `EDITORIAL_POLICY.md`, section 10: an attribute (claim) of a credential is
  one data element with a defined type, taken from a source that defines it:
  the issuer's schema, a catalogue such as I14Y, a standard, or the law that
  defines the document. A bundle of facts, an alternative or a narrative
  summary is not an attribute. Where no source defines the data elements, the
  text says so and invents none. The same text is stored in each DIDAS
  repository.

## Why

The use case repository listed bundles such as "date and place" as credential
claims. The policy now states what an attribute is, so the rule holds in every
repository that describes credentials or their terms.
