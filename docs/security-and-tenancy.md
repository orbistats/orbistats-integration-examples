# Security, tenancy, and data governance

## Threat model

Protect credentials, private feeds, customer data, internal service identities, and administrative operations. Treat provider payloads as untrusted input.

## Core controls

- TLS for network transport.
- Secret manager for credentials.
- Least-privilege service identities.
- Tenant checks at authorization boundaries.
- Tenant-scoped caches, subscriptions, exports, and audit records.
- Input validation and bounded payload sizes.
- Redaction in logs and traces.
- Dependency and container scanning.
- Audited administrative and credential operations.

## Data rights

Publish synthetic or explicitly approved sanitized examples only. Confirm redistribution rights before committing production feed payloads. Respect retention, deletion, backup expiry, and contractual restrictions.

## Supply chain

Pin and review dependencies where practical. Enable automated dependency update PRs. Review CI permissions, use minimal token scopes, and avoid running untrusted pull-request code with secrets.

## Disclosure

Report vulnerabilities privately using the process in `SECURITY.md`. Do not publish exploit details before a coordinated fix is available.
