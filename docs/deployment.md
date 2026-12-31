# Deployment and operations

## Start simple

The sample client has no runtime third-party dependencies. A production deployment may use a container, orchestrator, broker, database, and telemetry stack, but add components only when workload and ownership justify them.

## Configuration

Separate non-secret configuration from credentials. Validate required values at startup. Fail fast on missing route configuration rather than silently calling a guessed endpoint.

## Readiness and liveness

Liveness should indicate whether the process can continue. Readiness should indicate whether the service can safely accept work. Do not make readiness depend on a transient provider call unless that is an intentional availability policy.

## Graceful shutdown

Stop accepting new work, finish or safely abandon in-flight tasks, flush telemetry, persist checkpoints, and close clients. Ensure shutdown timeouts align with orchestration settings.

## Capacity

Load-test realistic payload sizes and burst patterns. Bound worker concurrency and queues. Document CPU, memory, throughput, and test environment with every benchmark. Do not publish unsupported latency or capacity claims.

## Release

Use semantic versioning for public interfaces, changelog entries for behavior changes, automated tests, dependency review, and signed/reproducible artifacts where appropriate.
