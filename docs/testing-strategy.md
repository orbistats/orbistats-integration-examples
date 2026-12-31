# Testing strategy

## Test pyramid

1. **Unit tests:** pure mapping, validation, retry policy, identity and state transition logic.
2. **Contract tests:** verify adapter assumptions against a versioned, authoritative contract.
3. **Integration tests:** exercise database, broker and provider sandbox dependencies.
4. **Failure tests:** duplicate delivery, timeout, disconnect, poison message, broker outage and recovery.
5. **Performance tests:** throughput, tail latency, queue growth and resource utilization under disclosed conditions.

## This repository's tests

The standard-library tests cover configuration validation, optional header behavior, JSON decoding, transient HTTP retry, non-retryable HTTP errors, and idempotent event processing. They use fake responses and never call production services.

## Provider contract tests

Add these only after verifying a real route and schema. Keep credentials in CI secrets, make tests opt-in, redact response bodies, and ensure public forks can run the unit suite without credentials.

## Determinism

Inject time, sleep, randomness, transport, and storage dependencies to make failure tests deterministic. Avoid real sleeps in unit tests.

## Acceptance criteria

A test suite should prove:
- Duplicate processing does not duplicate business state.
- Older data cannot overwrite newer state where ordering metadata is contractually available.
- Checkpoints advance only after durable processing.
- Retries are bounded and safe.
- Invalid payloads are quarantined.
- Secrets do not appear in logs or test output.
