# Handoff

Last updated: 2026-06-09 Asia/Taipei.

Read this file first after any crash, model switch, or handoff between Codex, Gemini, Antigravity, Copilot, GPT, Claude, or another coding agent. Do not rescan every repo before reading the files listed below.

## Start Here

1. Read this file.
2. Read `docs/agent-handoff.md` for repo-by-repo current state.
3. Read `docs/next-actions.md` for unfinished work and exact next steps.
4. Read only the repo-specific file needed for the next task.

Repo-specific handoff files:

- `docs/repos/youtube-podcast-translator-current-review.md`
- `docs/repos/music-release-agent-current-state.md`
- `docs/repos/social-post-service-current-state.md`

## Current Workspace Truth

The workspace root is `/Users/pac/codes/interview`.

The meta repo is `/Users/pac/codes/interview/workspace`. It coordinates sibling repos. It is not a monorepo and should not absorb app code.

Do not convert all sibling repos into submodules. The current decision is to keep repos independent and use this meta repo for portfolio ordering, runbooks, and cross-repo notes.

## Active Threads

- `music-release-agent` is the strongest portfolio repo. Current branch `feat/portfolio-case-study-surface` is pushed. PR creation through the GitHub connector failed with 403, so open the PR manually if needed.
- `social-post-service` has standalone verification work committed locally, but has no remote configured.
- `youtube-podcast-translator` is the active unfinished repo. It has real frontend IG Story QR + Web Share functionality, but the backend microservice story needs stricter semantics and verification.

## Important Caveat

Some older score docs in this meta repo are now optimistic or stale, especially `docs/repos/youtube-podcast-translator.md`, which says `9.0 / 10`. Treat `docs/repos/youtube-podcast-translator-current-review.md` as the current override until the repo is fixed and re-evaluated.

## Fast Status Commands

```bash
git -C /Users/pac/codes/interview/workspace status --short --branch
git -C /Users/pac/codes/interview/music-release-agent status --short --branch
git -C /Users/pac/codes/interview/social-post-service status --short --branch
git -C /Users/pac/codes/interview/youtube-podcast-translator status --short --branch
```

## Verification Caveat

Several verifier scripts bind local ports. In the Codex sandbox they can fail with `listen EPERM` even when the code is valid. If a port-binding verifier fails only because of sandboxing, rerun it with appropriate approval instead of rewriting code.
