# Troubleshooting

| Symptom | Likely area | Safe next step |
|---|---|---|
| Startup says API path is missing | Configuration | Supply the exact route from the verified contract |
| 401/403 | Authentication/entitlement | Check endpoint-specific auth and account access; do not retry blindly |
| 404 | Route/version | Re-check documented host and path; do not guess alternatives |
| 429 | Rate limiting | Follow documented provider guidance; avoid retry storms |
| 5xx or network error | Transient dependency | Use bounded retry for safe reads and monitor failure rate |
| Invalid JSON | Transport or contract | Capture redacted metadata and investigate response media/body safely |
| Duplicate state | Consumer idempotency | Use durable source-defined event identity |
| Stale state | Ingestion/processing | Compare receive age, queue lag, validation and source freshness |
| Missing messages | Synchronization | Check documented replay/snapshot support; otherwise escalate or reconcile |

Do not paste API keys, private feed payloads, customer records, or unredacted logs into public issues.
