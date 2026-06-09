# youtube-podcast-translator Current Review

Last updated: 2026-06-09 Asia/Taipei.

This file overrides older optimistic score notes until the current branch is fixed and re-evaluated.

## Current Score

Current fair score: `8.4 / 10`.

Reason: the project has strong product value, real frontend sharing functionality, and credible system-design pieces, but the backend microservice story currently overstates what the code proves.

## What Is Real

The IG Story QR card feature is real frontend functionality:

- the dashboard generates a shareable story image
- the QR code points users to the translated podcast page
- mobile-capable browsers can use `navigator.share`
- `navigator.canShare({ files })` is the right capability check for file sharing
- this can open the real system share sheet and let the user share to Instagram or other installed apps

Do not dismiss this as a mock. It is a valid product feature.

## What Is Not Yet Strong Enough

The backend social publishing story is not yet a mature microservice integration if these conditions remain true:

- `/api/social/publish` proxies to `social-post-service`
- downstream failure is returned as `success: true`
- mock fallback is implicit rather than explicit
- there is no cross-service verifier
- there is no job status polling proof from the translator repo
- docs imply production-grade Meta Graph API behavior that is not implemented in this repo

The precise critique:

```text
Native Share is real. The backend microservice narrative still needs stricter semantics and verification.
```

## Required Fix To Reach 8.8-9.0

- Return a non-success response when `social-post-service` is unreachable, unless explicit mock mode is enabled.
- Add tests for reachable downstream, unreachable downstream, and explicit mock mode.
- Add a cross-repo demo verifier that submits a real payload to `social-post-service`.
- Update README and interview guide to separate frontend native sharing from backend service integration.

## Suggested README Framing

Use this framing:

```text
The app supports two sharing paths:

1. Client-side native sharing: generates an IG Story image with QR code and uses the browser's Web Share API on supported devices.
2. Backend social publishing handoff: submits a structured payload to a companion social-post-service when configured.
```

Avoid this framing unless implemented:

```text
Full production Instagram publishing microservice with Meta Graph API rate limiting, retries, and durable job orchestration.
```

## What To Inspect First

Before editing, run:

```bash
git -C /Users/pac/codes/interview/youtube-podcast-translator status --short --branch
git -C /Users/pac/codes/interview/youtube-podcast-translator diff -- README.md server.js dashboard/src/App.jsx dashboard/src/utils/canvasRenderer.js docs/interview_guide.md package.json test/slug.test.js
```

At last handoff, the branch was `feature/microservice-maturity` with uncommitted changes in those areas.
