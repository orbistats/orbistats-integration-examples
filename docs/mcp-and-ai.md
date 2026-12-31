# MCP and AI integration: safe design notes

Model Context Protocol can expose tools and resources to AI clients, but an MCP server should be implemented only after the underlying API contracts are verified.

## Recommended boundaries

- Keep provider credentials on the server, never in model-visible arguments.
- Prefer read-only tools for initial demonstrations.
- Validate tool arguments against strict schemas.
- Apply tenant authorization before querying data.
- Bound result size and execution time.
- Return source timestamps and provenance where available.
- Distinguish missing data from empty data and provider failure.
- Avoid claims of client compatibility until tested against the exact protocol and client versions.

## Tool design

A tool should have a narrow purpose, explicit input/output schema, authorization policy, and failure model. Do not expose arbitrary URL fetching or raw credential configuration as a tool.

## Publication rule

This repository includes design guidance only. It does not ship an Orbistats MCP server or claim compatibility with Claude, ChatGPT, or other clients.
