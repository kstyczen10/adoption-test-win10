# Requirements

## Purpose

ACME Notes is a small Python application used to test template adoption.

## Functional requirements

- Normalize note titles.
- Reject empty titles.
- Preserve the spec-driven workflow and human approvals.
- Retain agent permissions, guard hooks and reviewer boundaries.

## Non-functional requirements

- Support Python 3.12 and 3.13 on Windows and Linux.
- Require at least 90% line and branch coverage.
- Use locked dependencies, Ruff, pytest and pre-commit.
- Keep secret scanning enabled in local hooks and CI.
- Preserve the 200-line agent instruction budget.
- Preserve existing quality and performance targets.

## Out of scope for v1.0.0

Docker, persistent note storage and external integrations.

See [quality gates](quality-gates.md),
[workflow](workflow.md).
