# API contract boundaries

## Why this boundary exists

The provider contract is an external dependency. A route, field, enum, or authentication header that appears plausible is still incorrect until documented. The adapter should be the only layer that knows the provider's wire format.

## Contract verification record

For every integration, maintain a reviewed record containing:
- Source documentation URL and review date.
- Endpoint name and HTTP method.
- Exact path and parameter definitions.
- Authentication scheme and header names.
- Required/optional response fields and nullability.
- Timestamp timezone and precision.
- Identifier scope and stability.
- Pagination, ordering, and consistency guarantees.
- Error codes and retry semantics.
- Account entitlements and data rights.

A contract change should update the verification record, adapter mapping, fixtures, tests, and release notes in the same change.

## Orbistats-specific guardrails

The supplied Orbistats architecture blueprint identifies `X-Customer-Key` as customer-feed authentication for relevant endpoints, while warning that it must not be assumed for every endpoint. The example client therefore adds this header only when a key is explicitly configured. Verify the selected endpoint's actual requirement.

No production route, parameter, response property, sport list, event type, odds market, pagination token, sequence number, snapshot/replay operation, request limit, SLA, or latency guarantee is hard-coded in this repository. Treat any such detail as **NOT VERIFIED — CONFIRM BEFORE PUBLICATION** until authoritative documentation supports it.

## Anti-corruption layer

Keep raw provider data separate from canonical domain objects. A recommended boundary is:

`transport -> raw payload -> contract validation -> provider mapper -> canonical domain`

Preserve the original provider identifier and provenance. Do not silently coerce unknown enum values to a known value. Unknown fields should be observable and handled according to compatibility policy.

## Contract tests

Unit tests in this repository verify the generic client. They are not provider contract tests. Once an endpoint is verified, add an opt-in integration test using an authorized test account, secret injection, redacted logs, and assertions based only on documented fields. Never make public CI depend on private credentials.
