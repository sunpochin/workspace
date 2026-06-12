# Next Actions

Last updated: 2026-06-09 Asia/Taipei.

This is the unfinished work queue. Start here instead of rescanning every repo.

## 1. Fix youtube-podcast-translator Microservice Semantics

Repo: `/Users/pac/codes/interview/content-tools/youtube-podcast-translator`

Current branch at last check: `feature/microservice-maturity`

First command:

```bash
git -C /Users/pac/codes/interview/youtube-podcast-translator status --short --branch
```

Required work:

- Preserve the real frontend functionality: IG Story QR image generation and native Web Share API.
- Stop presenting backend social publishing as a mature microservice integration unless the code proves it.
- Change `/api/social/publish` so downstream failure is not returned as `success: true` by default.
- If mock fallback is needed, make it explicit through configuration such as `SOCIAL_POST_MODE=mock`.
- Add or keep tests proving both success and failure semantics.
- Add a cross-service verifier similar to `music-release-agent`'s social handoff verifier.

Recommended verifier shape:

```bash
npm run demo:verify:social
```

Expected proof:

- starts `youtube-podcast-translator`
- starts or targets `social-post-service`
- submits an IG Story share payload
- receives a real `202` and `jobId` from the companion service
- polls status until `completed`, or documents why polling is intentionally not implemented
- verifies unavailable downstream returns a non-success response unless explicit mock mode is enabled

## 2. Recalibrate youtube-podcast-translator Docs And Score

Repo: `/Users/pac/codes/interview/youtube-podcast-translator`

Required work:

- Update README and interview guide to separate true frontend sharing from backend proxy maturity.
- Keep this claim: mobile-native share is real when `navigator.share` and `navigator.canShare({ files })` are available.
- Avoid this claim unless implemented: mature Meta Graph API publishing, rate-limit handling, retry queue, production-grade distributed workflow.
- Re-score after verification.

Current score before backend fix:

```text
8.4 / 10
```

Possible score after backend fix and verification:

```text
8.8-9.0 / 10
```

## 3. Open music-release-agent PR Manually If Needed

Repo: `/Users/pac/codes/interview/music-release-agent`

Branch already pushed:

```text
feat/portfolio-case-study-surface
```

Manual PR URL:

```text
https://github.com/sunpochin/music-release-agent/pull/new/feat/portfolio-case-study-surface
```

Suggested PR title:

```text
Add portfolio showcase and verification surface
```

Do not spend time debugging the GitHub connector unless the user specifically asks. The connector failed with `403 Resource not accessible by integration`, but the git push succeeded.

## 4. Optional External Portfolio Work

This is not required for code maturity, but would improve interview presentation:

- deploy or record `music-release-agent`
- create a public portfolio case study page
- add a short demo GIF or video
- link the hero image and case study from a personal site

This is the difference between a strong repo and a stronger external showcase, not a blocker for the current codebase.
