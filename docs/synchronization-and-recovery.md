# Synchronization and recovery

## Checkpoint discipline

A checkpoint represents the last unit of source work that has been durably applied. Advance it only after the corresponding state and event history are committed. Otherwise a crash can cause data loss.

## Generic processing sequence

1. Read the last committed checkpoint.
2. Fetch the next documented page or consume the next documented stream segment.
3. Validate payloads and derive event identity from documented identifiers.
4. Deduplicate using a durable uniqueness constraint or processed-event store.
5. Apply state changes transactionally.
6. Commit the checkpoint.
7. On uncertainty, recover through documented replay/snapshot mechanisms or a safe overlapping fetch window plus deduplication.

## Do not invent source semantics

Not every API provides cursors, sequence numbers, snapshots, replay endpoints, or gap-free streams. If the source exposes only page numbers or time filters, adapt the local synchronization design to those documented semantics. Do not label a locally created checkpoint as a provider cursor.

## Out-of-order events

If the source contract includes sequence/version information, use it to prevent older events overwriting newer state. If it does not, define a domain-specific reconciliation policy using documented timestamps and provenance; do not manufacture ordering guarantees.

## Recovery acceptance tests

- Duplicate batch replay does not duplicate state.
- A crash before checkpoint commit causes safe reprocessing.
- A crash after durable commit does not lose the checkpoint.
- Gaps are detected and either repaired using supported capabilities or escalated.
- Recovery volume and duration are observable.
