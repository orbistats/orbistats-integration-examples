# Contributing

Thanks for helping improve these integration examples.

## Before opening a change

- Search existing issues and pull requests.
- Keep examples focused and runnable.
- Distinguish generic engineering patterns from verified Orbistats behavior.
- Never add guessed endpoints, response fields, auth schemes, event types, coverage, limits or SLAs.
- Label all illustrative data as synthetic.

## Development

```bash
python -m unittest discover -s tests -v
python examples/local_demo.py
```

## Pull requests

Include:
- Problem and proposed behavior.
- Relevant documentation or contract evidence for provider-specific changes.
- Tests and their results.
- Security/data-rights impact.
- Any breaking changes and migration notes.

Do not include credentials, private feed data, customer data, unlicensed assets, or raw production payloads.
