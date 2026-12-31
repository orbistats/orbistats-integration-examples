# Observability and service objectives

## Measure data correctness, not only uptime

A green health endpoint does not prove that sports data is fresh or correct. Track multiple signal families.

| Signal | Example measurement |
|---|---|
| Freshness | Age of latest received and successfully processed record |
| Processing lag | Consumer lag, queue depth, oldest pending message |
| Correctness | Duplicate rate, sequence gaps, validation failures, reconciliation mismatches |
| Availability | Request success, connection availability, dependency health |
| Recovery | Reconnect count, recovery duration, replay volume, unresolved gaps |
| Performance | Throughput and p50/p95/p99 processing duration |

## Metric design

Use bounded-cardinality labels. Avoid fixture IDs, player names, customer IDs, and raw URLs as metric labels. Put high-cardinality identifiers in traces or structured logs with appropriate access controls.

## Tracing

Propagate correlation and trace context across ingress, validation, broker publication, consumers, storage, and delivery. Record source and schema version as safe attributes. Redact secrets and customer data.

## Alerting

Alert on sustained freshness breaches, growing queue age, elevated validation failures, unresolved gaps, repeated reconnects, and dependency errors. Thresholds must be derived from actual product commitments and observed workload; this repository defines no Orbistats SLA.

## Incident runbook

For a freshness incident:
1. Confirm source availability and last receive time.
2. Compare receive time with processing time.
3. Inspect queue depth and consumer lag.
4. Check validation/quarantine rates.
5. Determine whether the issue is upstream, transport, mapping, or storage.
6. Apply the approved recovery mechanism.
7. Record impact, recovery duration, and follow-up actions.
