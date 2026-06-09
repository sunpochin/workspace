# music-release-agent roadmap

## Goal

Turn `music-release-agent` from a strong `8.5 / 10` interview repo into a `9`, `9.5`, or `10` depending on how much evaluator confidence, reproducibility, and polish you want.

The gap is not mainly feature breadth.
The gap is evaluator trust.

## Scoring Model

The score moves on four axes:

1. evaluator path clarity
2. reproducible verification
3. system credibility under failure
4. repo and release hygiene

## 9.0 Target

### What 9.0 means

A strong evaluator can open the repo, understand the product quickly, run one clean demo path, and leave with very little confusion.

### Required upgrades

#### 1. One canonical demo path

Pick one official path and make everything point to it:

- install dependencies
- run dry-run validation
- start dashboard and companion service
- verify one publish flow

Concrete expectation:

- one README section called `Evaluator Quickstart`
- one command sequence
- one expected outcome section

#### 2. README tightening

The first screen should answer:

- what the system does
- why it is interesting
- how to verify it in 3 minutes

Cut duplication between:

- `README.md`
- `INTERVIEW_GUIDE.md`
- `DEMO_SCRIPT.md`

The README should be the entrypoint.
The other docs should support, not compete.

#### 3. Release-candidate repo hygiene

The repo should look intentional:

- clean default branch story
- no ambiguous in-progress branch as the only visible state
- no stale setup instructions
- no uncertainty about whether `social-post-service` is optional or required

Concrete expectation:

- branch used for demo is stable and named like a candidate, not a scratch branch
- all docs refer to the same commands and ports

#### 4. Companion-service contract clarity

Right now the architecture is strong, but evaluator friction can still come from setup ambiguity.

Concrete expectation:

- explicit section: `What requires social-post-service`
- explicit section: `What still works without it`
- `.env.example` clearly documents the service URL and fallback behavior

### Fastest path to 9.0

1. add `Evaluator Quickstart` to README
2. normalize all setup and demo docs around one flow
3. clean branch/repo presentation
4. make companion-service dependency explicit

## 9.5 Target

### What 9.5 means

The project is not only easy to understand.
It is easy to verify, and it proves key architectural claims with automation instead of relying on explanation.

### Required upgrades

#### 1. One-command verification

Add a command like:

```bash
npm run demo:verify
```

This should validate the project in a deterministic way.

Suggested contents:

- run dry-run scan
- assert expected files are generated
- assert expected metadata appears in output
- optionally probe core endpoints

Concrete expectation:

- evaluator can run one command and know whether the repo is healthy

#### 2. Integration proof across repo boundary

You already describe the `social-post-service` split well.
At 9.5, the repo should prove it.

Suggested options:

- a smoke script that starts a mocked posting service and verifies handoff
- an integration test that asserts `202 Accepted` behavior and payload shape
- a fixture-backed contract test for posting jobs

Concrete expectation:

- the microservice boundary is demonstrated by tests or a scripted verification path

#### 3. Failure-mode verification

Strong projects prove degraded behavior, not just happy paths.

Suggested verification cases:

- Spotify limited or unavailable
- Gemini translation/review call fails
- posting service unavailable
- stale cache format still loads safely

Concrete expectation:

- at least two important failure modes are documented and script-verifiable

#### 4. Stable demo artifacts

Your dry-run already helps.
At 9.5, make the outputs more inspectable.

Suggested upgrades:

- canonical mock input fixtures
- canonical expected output tree
- sample screenshots or sample output snippets in docs
- a verification script that diff-checks critical generated artifacts

Concrete expectation:

- dry-run output is not just "it ran"; it is checkable

### Fastest path to 9.5

1. add `demo:verify`
2. add one integration or contract test for posting handoff
3. add one failure-mode verification script
4. lock down expected dry-run artifacts

## 10.0 Target

### What 10.0 means

A senior engineer, staff engineer, or hiring manager opens the repo and sees something that feels complete, reliable, and externally credible.

This is not about more features.
It is about removing reasons to doubt.

### Required upgrades

#### 1. Production-grade proof story

The repo should demonstrate not only that it works, but that it was designed to survive reality.

Suggested signals:

- health endpoints and readiness checks
- explicit logging and observability notes
- rate-limit and retry strategy documentation tied to code
- clear operational runbook for local and hosted modes

Concrete expectation:

- a reviewer can see how the system behaves in steady state and failure state

#### 2. High-confidence automation pyramid

The testing story should feel intentional:

- unit tests for core logic
- integration tests for service boundaries
- smoke verification for evaluator path

Concrete expectation:

- claims about reliability and architecture map directly to automated checks

#### 3. Extremely low-friction evaluator experience

Suggested signals:

- one-command setup or near-one-command setup
- synthetic demo data included
- no hidden credentials needed for the main evaluator path
- screenshots or short demo video linked from README

Concrete expectation:

- even a skeptical evaluator can verify value in minutes

#### 4. External-facing polish

Suggested signals:

- clean repo history around the candidate version
- consistent naming across docs, scripts, and services
- published demo or stable recording
- architecture diagram that matches actual runtime

Concrete expectation:

- the repo reads like a finished flagship, not a very good in-progress build

#### 5. Narrowed flagship narrative

A 10/10 repo has ruthless narrative discipline.
It does not try to impress by listing everything.
It lands one clear message:

> This is an automated music-content system with strong service boundaries, resilient external integrations, and a reproducible evaluator path.

Anything that does not support that message should be demoted or moved to secondary docs.

### Fastest path to 10.0

1. complete the 9.5 work
2. add production-style health and observability proof
3. add a public-facing demo artifact
4. prune the story until the flagship message is unmistakable

## Recommended Execution Order

### Phase 1: push from 8.5 to 9.0

- rewrite README around evaluator quickstart
- normalize docs and commands
- clarify `social-post-service` dependency model
- clean demo branch posture

### Phase 2: push from 9.0 to 9.5

- add `npm run demo:verify`
- add service-boundary integration check
- add one or two failure-mode validations
- make dry-run artifacts deterministic and inspectable

### Phase 3: push from 9.5 to 10.0

- add health/readiness and observability story
- tighten automation pyramid
- add demo recording or stable public proof
- aggressively simplify narrative

## Highest ROI Tasks

If you only do five things, do these:

1. add an `Evaluator Quickstart` section to `README.md`
2. add `npm run demo:verify`
3. add one integration proof for `social-post-service` handoff
4. make dry-run output deterministic and checkable
5. record a short demo artifact or publish a stable walkthrough

## What Does Not Raise The Score Much

These may still be useful, but they are not the main score levers:

- adding more UI flourish
- adding more APIs without tightening validation
- adding more optional features to the dashboard
- making docs longer without making the main path clearer
