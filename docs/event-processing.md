# Event processing and delivery semantics

## Event envelope

A generic internal event envelope may include event identity, source, schema version, received time, correlation ID, tenant scope, and opaque payload. These are internal design fields, not claims about an Orbistats wire format.

## Idempotency

Consumers should be safe when a message is delivered more than once. The in-memory `IdempotentProcessor` demonstrates the principle with a caller-supplied stable event ID. Production systems need durable uniqueness and transaction boundaries.

## Delivery semantics

- **At-most-once:** message may be lost, but is not redelivered.
- **At-least-once:** message may be redelivered; consumers must be idempotent.
- **Effectively-once business processing:** achieved through idempotency and transactional state changes, not by assuming the broker guarantees exactly-once end-to-end behavior.

Document ordering scope, retry policy, dead-letter policy, and replay authorization.

## Outbox and inbox

Use a transactional outbox when a database update and event publication must be coordinated. Consumers can use an inbox/processed-message table to enforce deduplication. Define retention and cleanup rules so idempotency records are not removed before the replay horizon.

## Poison messages

Quarantine malformed or incompatible messages with restricted access and safe metadata. Avoid logging full sensitive payloads. Provide a controlled replay path after remediation.
