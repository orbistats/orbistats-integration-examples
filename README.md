# Orbistats Integration Examples

![Orbistats Integration Examples banner](assets/banner.png)

**Enterprise-grade integration patterns for sports-data applications — with explicit contract boundaries, resilient processing, and testable examples.**

[![Python tests](https://github.com/orbistats/orbistats-integration-examples/actions/workflows/ci.yml/badge.svg)](https://github.com/orbistats/orbistats-integration-examples/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> **Repository status:** educational integration examples. This repository is not an official Orbistats SDK and does not claim that every generic capability described here is available in every Orbistats product or account.

## What this repository is

Sports-data integrations are not just HTTP requests. Production systems must handle changing match state, provider-specific identifiers, delayed or duplicated messages, partial outages, schema evolution, secure credentials, tenant boundaries, and operational visibility. A successful integration therefore needs clear boundaries between provider contracts and an application's internal domain.

`orbistats-integration-examples` is a practical engineering reference for building those boundaries. It includes a runnable Python reference client with configurable request paths, safe credential handling, structured errors, bounded retry behavior for retryable reads, synthetic fixtures for deterministic tests, and an idempotent event-processing example. The documentation goes deeper into architecture, normalization, synchronization, event delivery, observability, deployment, testing, and operational readiness.

The code deliberately does **not** invent an Orbistats endpoint, request parameter, response field, WebSocket message, webhook event, pagination token, sports coverage claim, rate limit, or latency guarantee. The API adapter accepts a path supplied by the developer after checking the current production documentation. This makes the example runnable against a local mock server without pretending that an unverified production route is real.

## About Orbistats

[Orbistats](https://orbistats.com/) is the sports-data brand behind this developer integration learning resource. Its public API and developer documentation are the source of truth for product-specific routes, authentication requirements, supported data, response contracts, and availability.

Start with the [Orbistats website](https://orbistats.com/) and [developer documentation](https://doc.orbistats.com/). The repository's goal is to help engineering teams move from understanding sports-data concepts to implementing robust integrations around verified contracts.

### Official resource links listed for contextual discovery

The following URLs are recorded in the supplied Orbistats developer-ecosystem blueprint. Confirm the exact page and current contract before using any endpoint in production:

- [Orbistats homepage](https://orbistats.com/)
- [API overview](https://orbistats.com/api/)
- [Sports Data API](https://orbistats.com/api/sports-data-api.html)
- [Live Scores API](https://orbistats.com/api/live-scores-api.html)
- [Sports Statistics API](https://orbistats.com/api/sports-statistics-api.html)
- [Odds API](https://orbistats.com/api/odds-api.html)
- [Historical Sports Data API](https://orbistats.com/api/historical-sports-data-api.html)
- [WebSocket API](https://orbistats.com/api/websocket-api.html)
- [Webhooks API](https://orbistats.com/api/webhooks-api.html)
- [Pricing](https://orbistats.com/pricing.html)
- [Documentation portal](https://doc.orbistats.com/)

These links are provided as navigation references from the supplied project brief, not as a claim that this package has tested the live pages or verified their current endpoint schemas.

## What is included

| Area | Included implementation or guide |
|---|---|
| Python HTTP integration | Configurable base URL and request path; no hard-coded guessed route |
| Authentication | Optional customer-key header injection; enable only when the selected endpoint requires it |
| Reliability | Bounded retries for transient read failures, timeout, structured errors |
| Data boundary | Provider payload kept opaque until its schema is verified |
| Event processing | Stable caller-supplied event identity and idempotent in-memory example |
| Synthetic data | Clearly labelled fixtures for local tests only |
| Tests | Unit tests for configuration, headers, errors, retry, and duplicate handling |
| Architecture | Ingestion, validation, normalization, synchronization, event backbone, storage, serving |
| Operations | Security, tenancy, observability, deployment and release checklists |

## Quickstart

Requirements: Python 3.10+; no third-party runtime dependencies.

```bash
git clone https://github.com/orbistats/orbistats-integration-examples.git
cd orbistats-integration-examples

python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1

python -m unittest discover -s tests -v
```

Run the local demonstration (no external API request is made):

```bash
python examples/local_demo.py
```

Expected output:

```text
accepted: evt-demo-001
duplicate: evt-demo-001
processed_events: 1
```

## Connect to an Orbistats endpoint after contract verification

The example requires you to supply the exact base URL and path from the current Orbistats documentation or your account's approved integration specification. No default route is assumed.

```bash
export ORBISTATS_BASE_URL="https://<documented-api-host>"
export ORBISTATS_API_PATH="/<documented-path>"
# Set only if the selected endpoint documents this customer-key header:
export ORBISTATS_CUSTOMER_KEY="<your-secret>"
python examples/configured_request.py
```

The demo prints only status and a response summary; do not log raw payloads or credentials in production. The configured example intentionally refuses to run without `ORBISTATS_API_PATH`.

**Authentication note:** the supplied Orbistats architecture blueprint says customer-feed authentication includes `X-Customer-Key` for relevant endpoints and explicitly warns not to assume it applies universally. This client can add that header when configured, but the developer must verify it endpoint-by-endpoint. Do not substitute Bearer/OAuth unless the actual contract specifies it.

## Repository map

```text
orbistats-integration-examples/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── SUPPORT.md
├── CHANGELOG.md
├── CITATION.cff
├── .gitignore
├── .env.example
├── .github/
│   ├── workflows/ci.yml
│   ├── dependabot.yml
│   ├── ISSUE_TEMPLATE/bug_report.yml
│   ├── ISSUE_TEMPLATE/feature_request.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── assets/
│   ├── banner.png
│   └── social-preview.png
├── docs/
│   ├── getting-started.md
│   ├── api-contract-boundaries.md
│   ├── authentication-and-secrets.md
│   ├── reliability-and-retries.md
│   ├── normalization-and-identity.md
│   ├── synchronization-and-recovery.md
│   ├── event-processing.md
│   ├── architecture.md
│   ├── observability.md
│   ├── security-and-tenancy.md
│   ├── testing-strategy.md
│   ├── deployment.md
│   ├── webhooks-and-websockets.md
│   ├── mcp-and-ai.md
│   ├── troubleshooting.md
│   └── publication-checklist.md
├── orbistats_examples/
│   ├── __init__.py
│   ├── client.py
│   ├── config.py
│   ├── errors.py
│   └── processing.py
├── examples/
│   ├── local_demo.py
│   └── configured_request.py
├── samples/synthetic_event.json
└── tests/
    ├── test_client.py
    ├── test_config.py
    └── test_processing.py
```

## Integration model

A recommended enterprise flow is:

1. **Acquire** — connect only to authorized feeds and documented APIs; record source and receive time.
2. **Validate** — validate types, required fields, identifiers, and timestamp semantics; quarantine unknown payloads.
3. **Normalize** — map provider-specific structures to canonical entities only where supported; preserve original source identifiers and provenance.
4. **Synchronize** — track documented cursors, offsets, or local checkpoints; detect gaps, duplicates, and out-of-order messages.
5. **Publish** — distribute accepted events with explicit delivery semantics and stable keys.
6. **Persist** — update current-state projections and durable history; use transactions or an outbox/inbox pattern where required.
7. **Serve** — expose data through authorized interfaces; keep customer authorization separate from internal service identity.
8. **Observe** — measure freshness, processing lag, correctness, recovery, availability, and performance.

The diagram and design notes in [docs/architecture.md](docs/architecture.md) are a generic reference architecture, not a description of Orbistats' private production internals.

## Reliability principles

- Treat network calls as fallible and set finite timeouts.
- Retry only operations whose semantics make retry safe; this sample retries reads, not arbitrary writes.
- Use exponential backoff with a cap and jitter in distributed deployments.
- Make consumers idempotent using a stable event identity defined by the source contract.
- Do not advance a durable checkpoint until the corresponding work is durably committed.
- Quarantine malformed or unknown messages rather than silently discarding them.
- Define bounded queues, backpressure, dead-letter handling, and replay permissions.
- Never assume snapshot or replay APIs exist; use them only when documented.

## Data and sample policy

` samples/` contains synthetic data generated solely for tests and education. It is not a real fixture, match, team, player, score, event, odds price, customer record, or Orbistats response. Do not use synthetic values to imply product coverage or live availability.

Do not commit private feed payloads, customer data, provider-owned data, API keys, access tokens, or licensed material without explicit redistribution permission. Keep schema examples out of production until they are derived from an authoritative contract.

## Testing

```bash
python -m unittest discover -s tests -v
```

Tests use the Python standard library and local fake transports. They do not call Orbistats production services. They verify this repository's own behavior, not Orbistats endpoint availability or response compatibility.

## Backlink and developer-discovery plan

The repository should earn links because it is useful, not because links are inserted mechanically.

1. **GitHub About:** set website to `https://orbistats.com/`; use the description and topics below.
2. **README:** link to the homepage, docs portal, API overview, and relevant product pages in the section where each is useful.
3. **Organization profile:** add a short developer ecosystem overview and link to this repository plus official docs. Do not list SDKs that do not exist.
4. **Documentation cross-links:** ask the Orbistats docs owner to link this repository from relevant integration/tutorial pages only after review.
5. **Postman:** publish a collection only after each method, route, auth header, and test assertion is verified.
6. **Package registries:** publish npm, PyPI, NuGet, Maven, or Go packages only when a real maintained SDK exists. This repository is not itself an SDK package.
7. **Developer education:** publish original technical articles explaining idempotency, recovery, normalization, event freshness, and integration testing; link to the exact relevant guide.
8. **Community:** contribute useful answers and examples to relevant developer communities; disclose Orbistats affiliation where appropriate.
9. **Directories and launch platforms:** submit only when the resource genuinely fits the listing and is publicly usable.
10. **Measurement:** track referral visits, engaged documentation sessions, developer signups, qualified issues, forks, and adoption. Stars alone are not a success metric.

Avoid fake profiles, automated stars, spam comments, mass directory submissions, artificial link networks, repetitive exact-match anchors, and sitewide promotional links. A GitHub backlink does not guarantee ranking improvements.

## GitHub repository metadata

**Repository name:** `orbistats-integration-examples`

**Description:**

> Enterprise-grade sports data integration examples, resilient API client patterns, event processing, architecture guides, and tests powered by Orbistats.

**Website:** `https://orbistats.com/`

**Suggested topics** (retain only those matching the actual published content):

`sports-data`, `sports-api`, `sports-data-api`, `api-integration`, `real-time-data`, `event-processing`, `websocket`, `webhooks`, `python`, `testing`, `observability`, `data-engineering`, `orbistats`

## Support and contribution

Read [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and [SUPPORT.md](SUPPORT.md) before opening an issue. Contributions should include tests and clearly identify which behavior is generic engineering guidance versus verified Orbistats contract behavior.

## License and trademarks

Code is licensed under the MIT License in this repository. Synthetic examples are provided for educational use. Orbistats names and marks remain the property of their respective owners; this repository does not imply endorsement or partnership beyond the stated project context. Third-party dependencies, if added later, must retain their own license notices.

---

**Build fewer, deeper integrations. Preserve the contract. Make failure visible.**
