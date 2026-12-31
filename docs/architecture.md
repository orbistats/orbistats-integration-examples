# Enterprise sports-data reference architecture

> This is an educational target architecture, not a representation of Orbistats' current production internals.

## Logical layers

| Layer | Responsibility | Example building blocks |
|---|---|---|
| Source and access | Authorized feed/API connectivity and credentials | REST clients, WebSocket clients, provider adapters |
| Ingestion | Receive, validate, timestamp and envelope records | Workers, schema validation, source metadata |
| Normalization | Map source payloads to canonical entities/events | Mapping registry, identity resolution |
| Synchronization | Track checkpoints and detect gaps/duplicates | Cursor store, checkpoint manager |
| Event backbone | Distribute accepted events | Kafka/RabbitMQ, routing keys, consumer groups |
| State and storage | Maintain current state and durable history | PostgreSQL, Redis, object storage |
| Serving and integration | Deliver data to applications | REST gateway, WebSocket gateway, webhooks |
| Analytics and AI | Derived metrics and governed tools | Feature pipelines, analytics, optional MCP |
| Operations and governance | Security, lineage, metrics and release controls | OpenTelemetry, audit logs, CI/CD |

## End-to-end flow

`authorized source -> acquire -> validate -> normalize -> synchronize -> publish -> persist -> serve -> observe`

Each transition should have explicit ownership, failure handling, and telemetry. Keep source-specific parsing outside the canonical domain. Keep customer authorization at the external boundary. Do not expose internal broker or database credentials.

## Service boundaries

- **Source adapter:** owns protocol and provider-specific parsing.
- **Normalizer:** owns mapping and identity resolution.
- **Sync coordinator:** owns checkpoints and recovery state.
- **Event processor:** owns validation, deduplication and state transitions.
- **Broker/router:** owns routing and delivery policy.
- **State projector:** owns rebuildable current-state views.
- **API gateway:** owns external authentication, quotas and routing.
- **Observability plane:** owns metrics, logs, traces and alerts.

## Storage guidance

PostgreSQL can hold transactional state and metadata. Redis can support short-lived caching or coordination where correctness permits. Object storage can archive immutable raw payloads only when data rights and retention policies allow. A warehouse/lakehouse can support historical aggregates. These are candidate choices, not mandatory dependencies.

## Architecture decision records

Record decisions about:
- Event identity and deduplication.
- Canonical entity ownership.
- Ordering and late-arriving data.
- Checkpoint semantics.
- Storage retention.
- Tenant isolation.
- Broker selection.
- Recovery and replay permissions.
