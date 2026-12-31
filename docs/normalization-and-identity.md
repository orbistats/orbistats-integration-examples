# Normalization and identity resolution

## Canonical models are an application decision

Sports products often need concepts such as Sport, Competition, Season, Fixture, Participant, Team, Player, Event, Statistic, Market, and Price. Model only concepts supported by the provider contract and the application use case. Do not assume every sport exposes the same shape.

## Preserve provenance

A canonical record should retain:
- Provider/source identifier.
- Canonical identifier, if your system owns one.
- Source name and source version.
- Original observation time and receive time.
- Mapping version.
- Confidence or reconciliation state where appropriate.

Do not overwrite a provider ID with a locally generated ID and lose the ability to trace the record back to its source.

## Identity resolution

Name matching alone is not a reliable identity strategy. Prefer documented stable identifiers. When identifiers are absent or conflicting, route records to a reconciliation workflow rather than silently merging entities.

## Schema evolution

Version mappings. Define compatibility rules for adding optional fields, changing enum values, and handling nullability. Unknown values should be preserved or quarantined, not mapped to a misleading default.

## Synthetic examples

Any example data in this repository is synthetic. It is intentionally not a canonical Orbistats schema. Build actual mapping code only after inspecting an authorized, documented response.
