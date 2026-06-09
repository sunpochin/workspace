# Portfolio Map

## Recommendation

Use the workspace as a curated portfolio, not as a giant product tree.

Detailed repo writeups live under `docs/repos/`.

Recommended interview emphasis:

1. `music-release-agent`
2. `nanoclaw-markdown-agent`
3. `youtube-podcast-translator`
4. `trilou` stack
5. `caregiver-clinic-queue-notifier`

## Maturity Tiers

### Tier A: ready to feature now

| Repo | Score | Why it is credible now | Main gap |
| --- | ---: | --- | --- |
| `music-release-agent` | 8.5 | Strong README, demo script, interview guide, PM2 ops guide, tests, clear product story, clear companion-service boundary | Needs branch cleanup and a tighter headline demo path |
| `nanoclaw-markdown-agent` | 8.5 | Strong systems story, portfolio docs, interview docs, PM2 guide, local-first narrative | Needs a cleaner "safe public demo" path and tighter branch hygiene |
| `youtube-podcast-translator` | 7.5 | Clear end-user problem, concrete workflow, tests, docs, easy story to tell | Needs stronger ops/story polish and likely a better landing README |

Supporting summaries:

- `docs/repos/music-release-agent.md`
- `docs/repos/nanoclaw-markdown-agent.md`
- `docs/repos/youtube-podcast-translator.md`

### Tier B: useful but should be framed carefully

| Repo | Score | Best framing | Main gap |
| --- | ---: | --- | --- |
| `social-post-service` | 7.0 | Companion microservice inside the music stack | Weak standalone positioning, no remote configured today |
| `dashboard-trilou` | 6.5 | Visual analytics companion for `trilou` | Better as part of a stack than as a standalone portfolio anchor |
| `trilou` | 6.0 | Core app in a multi-repo stack | Generic README, branch divergence, dirty worktree, weaker interview packaging |
| `caregiver-clinic-queue-notifier` | 5.5 | Small practical product with real-world motivation | Thin docs and test signal, active edits still in progress |
| `mcp-trilou` | 4.5 | Technical extension that shows MCP/server integration | No meaningful test story, weak standalone narrative, active local edits |

### Tier C: do not feature as primary interview repos

| Repo | Score | Why not primary |
| --- | ---: | --- |
| `appscript` | 3.5 | Sparse documentation and packaging, unclear flagship narrative from repo surface |
| `social-dancing-notes` | 2.5 | Content site, not a strong software-engineering interview artifact |
| `trilou-vue-backup` | 1.5 | Backup/historical copy, should be archived or clearly excluded |

## Evidence Signals Used

- docs depth: README, interview guide, portfolio summary, demo script, ops docs
- execution signal: tests, test config, runnable scripts
- architecture signal: clear system boundaries and design choices
- demo signal: easy path to show value live
- hygiene signal: clean branch state, clear remote setup, low ambiguity

## Repo Notes

### `music-release-agent`

Strongest packaging in the workspace. It already has the supporting narrative files a hiring manager or interviewer needs to trust the project quickly.

Strong signals:

- README plus portfolio/interview/demo/PM2 docs
- test suite with Vitest
- coherent multi-service boundary with `social-post-service`
- productized UI plus backend plus automation story

Weak signals:

- current branch is not obviously tied to a release candidate
- relies on companion service and environment setup for the full demo

### `nanoclaw-markdown-agent`

Very strong systems project. Best if the interview values architecture, data ownership, retrieval design, and reliability rather than purely visual polish.

Strong signals:

- strong README and portfolio/interview materials
- clear local-first and rebuildable-index design
- operational framing through PM2 guide

Weak signals:

- public-safe demo path may need curation because it is tied to personal memory data
- testing is present but not yet obviously packaged into a clean suite story

### `youtube-podcast-translator`

Good utility product. Easier to understand quickly than the deeper system projects.

Strong signals:

- clear problem and workflow
- tests exist
- docs exist

Weak signals:

- less evidence of operational depth than the top two
- no strong interview-specific summary artifacts at repo root

### `trilou` stack

This should be presented as a stack, not as isolated repos.

Best framing:

- `trilou`: core product
- `dashboard-trilou`: analytics companion
- `mcp-trilou`: AI/MCP extension

Current blocker:

- packaging is fragmented across multiple repos
- `trilou` worktree is currently dirty and branch-diverged
- backup repo creates ambiguity about the "real" app

### `caregiver-clinic-queue-notifier`

This has a practical user-value story, which is good, but it needs more packaging and proof before it becomes a top-five interview artifact.

### `appscript`

This may still be worth mining for ideas or selected code samples, but not as a first-class showcased repo in its current shape.
