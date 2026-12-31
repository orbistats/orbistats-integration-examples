# Authentication and secrets

## Authentication is endpoint-specific

Do not assume a single authentication mechanism applies across an entire API product. The supplied Orbistats blueprint notes that `X-Customer-Key` is used for relevant customer-feed endpoints, not necessarily all endpoints. Verify the exact header and credential scope for each route. Do not add Bearer tokens, OAuth flows, cookies, or query-string keys without contract evidence.

## Secret lifecycle

1. Issue credentials through the provider's approved process.
2. Store them in a managed secret store or protected environment.
3. Inject secrets at runtime; never bake them into images or source.
4. Redact authorization headers and secret-bearing query values.
5. Restrict access by service identity and environment.
6. Rotate and revoke credentials using an audited process.

## Tenant isolation

A multi-tenant application must bind tenant identity at the authorization boundary. Scope queries, caches, subscriptions, exports, and audit records by tenant. Never trust a tenant ID supplied by an untrusted client without authorization checks.

## Incident response

If a secret is exposed:
- Revoke or rotate it immediately.
- Identify affected deployments, logs, build artifacts, and forks.
- Remove the secret from current history and follow platform guidance for history cleanup.
- Review access logs and document the incident.
- Add a regression check to prevent recurrence.

## Logging

Log request correlation IDs, endpoint labels, status, duration, retry count, and safe error categories. Do not log keys, full authorization headers, private payloads, or customer-sensitive fields.
