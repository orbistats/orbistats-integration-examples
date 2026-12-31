# Reliability, timeouts, and retries

## Timeouts are mandatory

A network request without a finite timeout can tie up workers indefinitely. Choose connect/read timeouts based on the workload and documented provider guidance. The small reference client exposes a single timeout for clarity; production clients may need separate connect, read, and total deadlines.

## Retry safety

Retry only when the operation is safe to repeat. This repository retries GET requests for selected transient HTTP statuses and transport failures. It does not implement automatic retries for writes because a timeout after server-side commit can create duplicate side effects.

## Backoff

A common policy is capped exponential backoff with jitter:

`delay = min(base * 2^attempt, maximum) * random_factor`

Jitter reduces synchronized retry storms. Enforce a retry budget and total request deadline. Honor `Retry-After` only where the provider contract and response semantics support it.

## Circuit breaking and bulkheads

At service scale, isolate provider calls with concurrency limits and a circuit breaker. A circuit breaker should move between closed, open, and half-open states based on measured failures and a recovery probe policy. Bulkheads prevent a slow provider dependency from exhausting unrelated application capacity.

## Backpressure

Bound in-memory queues. When consumers fall behind, apply explicit admission control, pause reads where supported, or persist to a durable buffer. Do not silently drop events to protect throughput.

## Failure classification

Separate:
- Authentication and authorization failures.
- Invalid request or contract mismatch.
- Rate limiting.
- Transient provider/server failures.
- Network and DNS failures.
- Invalid JSON or schema violations.
- Business-level unavailable data.

Only retry classes that are explicitly safe. A 401 or 403 should not be retried blindly.
