# social-post-service Current State

Last updated: 2026-06-09 Asia/Taipei.

## State

Path: `/Users/pac/codes/interview/social-post-service`

Branch: `main`

Remote: no remote configured at last check.

Recent commit:

```text
470b4ac Add standalone verification path
```

## Role

This is a companion service, not currently a standalone flagship.

It is valuable because it strengthens the `music-release-agent` and `youtube-podcast-translator` stories when those repos can prove a real handoff into this service.

## Verified Commands

```bash
npm test
npm run demo:verify
```

The demo verifier:

- starts the service
- checks `/healthz`
- posts to `/api/posts`
- expects `202` with `jobId`
- polls `/api/posts/:id`
- verifies completion in mock mode

## Next Useful Work

Only do this when needed by a parent repo:

- add a remote if the user wants it published
- keep payload contract stable for parent verifiers
- document expected request/response examples
- avoid overbuilding platform-specific Meta Graph API behavior unless a parent repo needs it
