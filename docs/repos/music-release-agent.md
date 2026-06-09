# music-release-agent

## Snapshot

- status: flagship
- maturity: 8.5 / 10
- best use in interview: primary opening demo
- stack role: core app in the `music` stack

## Architecture

`music-release-agent` is the core service in a two-repo music system.
It combines release discovery, AI-assisted review generation, a dashboard UI, GitOps-style publishing, and an outbound posting boundary delegated to `social-post-service`.

Strong architectural signals:

- read-heavy core service separated from write-heavy posting service
- fallback and circuit-breaker story around external APIs
- dashboard plus backend plus automation in one coherent product
- dry-run sandbox for reproducible evaluation without credentials

## Test Signal

- package-level test command exists: `vitest run`
- explicit test suite exists under `tests/`
- test topics include:
  - cache service
  - circuit breaker
  - release scanner
  - Spotify client
  - system state service
  - strategy behavior

Assessment:

- good test signal for interview purposes
- stronger than most sibling repos

## Deploy And Run Signal

- local dev entrypoint exists: `npm run dev`
- PM2 orchestration doc exists
- ecosystem config exists and coordinates multiple processes
- dry-run entrypoint is documented in the README

Assessment:

- strong operational credibility
- better than average interview packaging because there is a practical run path

## Demo Status

Current demo posture is strong.
The repo already includes:

- a 3-minute dry-run path
- a PM2-based full-stack demo path
- an explicit interview guide
- a demo script

Best live demo sequence:

1. run dry-run pipeline
2. show generated output
3. show dashboard
4. explain companion service boundary

## README And Docs Quality

This is the best-documented repo in the workspace.

High-value docs present:

- `README.md`
- `PORTFOLIO_SUMMARY.md`
- `INTERVIEW_GUIDE.md`
- `DEMO_SCRIPT.md`
- `PM2_DAEMON_GUIDE.md`

Assessment:

- very strong evaluator onboarding
- easy for a hiring manager to understand value quickly

## Interview Highlights

- system boundary design: core app versus outbound posting service
- resilience: fallback and circuit-breaker design
- product thinking: dashboard, publishing, sharing flow
- demoability: dry-run sandbox without external credentials
- practical frontend detail: async pre-rendering and platform constraints

## Main Gaps

- full demo still depends on companion repo when showing the whole stack
- branch naming and release posture are not yet presented as a clean candidate build
- product scope is broad, so the demo must stay disciplined to avoid rambling

## Recommendation

Lead with this repo unless the interview is explicitly architecture-first and privacy/local-first themes are more relevant than product breadth.

See also:

- `docs/repos/music-release-agent-roadmap.md`
