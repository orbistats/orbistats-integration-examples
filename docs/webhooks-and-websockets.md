# WebSockets and webhooks: generic integration patterns

This guide explains engineering patterns only. It does not assert that a particular Orbistats account or endpoint supports a specific message, event, subscription, replay mechanism, signature format, or delivery guarantee. Verify the actual product documentation first.

## WebSocket consumer lifecycle

A robust consumer generally needs:
- documented URL and authentication;
- documented subscription message and acknowledgement;
- bounded reconnect with backoff and jitter;
- heartbeat/ping behavior only if specified;
- message validation and schema version handling;
- duplicate and out-of-order handling;
- checkpoint/recovery strategy only where supported;
- observability for disconnects, reconnects and message age.

Do not assume reconnecting restores missed messages. Confirm whether the source offers replay, snapshots, or only current state.

## Webhook receiver lifecycle

A receiver should:
1. Accept only documented methods and content types.
2. Verify signatures exactly as documented, if signatures are provided.
3. Enforce timestamp/replay protection where the contract defines it.
4. Validate payload size and schema.
5. Persist or enqueue accepted work durably.
6. Return the documented acknowledgement promptly.
7. Process asynchronously and idempotently.
8. Quarantine malformed messages and expose safe diagnostics.

Never invent a signature header, event name, retry schedule, or response code. Use only the provider's documented values.
