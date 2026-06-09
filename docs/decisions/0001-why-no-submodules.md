# 0001: Why this workspace does not default to submodules

## Status

Accepted

## Context

The parent directory contains multiple independent repositories.
Only some of them form product families.
Most do not need commit-level coupling through a parent repo.

## Decision

The meta repo will coordinate repos through documentation and helper scripts.
It will not make every repo a submodule.

## Consequences

Positive:

- lower day-to-day git friction
- no parent pointer churn for unrelated work
- easier to keep independent release cadence
- clearer distinction between flagship projects and companion services

Negative:

- cross-repo setup remains convention-based
- no single parent commit pins the entire workspace state

## Revisit conditions

Revisit this only if one of these becomes true:

- a stack is shipped and versioned as a single product
- CI needs exact parent-level pinning across multiple repos
- onboarding cost from separate repos becomes repeatedly painful
