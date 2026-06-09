# Music Stack

## Members

- `music-release-agent`: core product
- `social-post-service`: outbound posting boundary

## Why it is a stack

The core app discovers releases, generates commentary, and drives UI/publishing.
The companion service isolates write-heavy posting concerns from the read-heavy pipeline.

## Interview framing

Use this stack to talk about:

- service boundaries
- async job handling
- UI plus backend plus automation in one story
- why splitting responsibilities improved maintainability

## Meta repo stance

Keep both repos independent.
Coordinate them here with docs and scripts, not with submodules.
