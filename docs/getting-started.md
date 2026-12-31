# Getting started

## Audience and outcomes

This guide is for engineers who need to connect an application to a sports-data provider while keeping provider-specific details isolated. After completing it, you should be able to configure the reference client, run deterministic tests, identify what must be verified in the provider contract, and decide where production concerns belong.

## Prerequisites

- Python 3.10 or newer.
- Access to the current Orbistats documentation and, where applicable, an authorized account.
- A verified API base URL, route, method, authentication rule, and response contract before making a live request.

## Local-first workflow

1. Create and activate a virtual environment.
2. Run the unit tests.
3. Run `python examples/local_demo.py`.
4. Read `api-contract-boundaries.md` before configuring an external request.
5. Add only documented configuration values to your local environment.

The local demo uses synthetic values and does not connect to any provider. The request example is deliberately opt-in and will stop unless a base URL and path are supplied.

## First live request checklist

Before sending a request, write down the exact contract:
- HTTP method and route.
- Required path/query parameters and their types.
- Required headers and credential scope.
- Success status codes and response media type.
- Error response behavior.
- Pagination and ordering semantics, if documented.
- Rate limits and retry guidance, if documented.
- Entitlement and data-redistribution constraints.

Do not infer any of these from another endpoint. A provider can use different authentication or response conventions across products.

## Environment hygiene

Use a local `.env` file only if your chosen environment loader is configured; this project intentionally has no runtime dependency on dotenv. Do not commit secrets. Prefer a managed secret store in deployed environments. Rotate any credential that has entered source control or logs.
