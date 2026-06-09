# Setup

This workspace is intentionally multi-repo.

Sibling repos live one level above this meta repo:

- `../music-release-agent`
- `../social-post-service`
- `../trilou`
- `../dashboard-trilou`
- `../mcp-trilou`
- and other standalone projects

## First Steps

1. Run `./scripts/doctor.sh`
2. Run `./scripts/status.sh`
3. Pick one stack or one flagship repo
4. Follow the relevant runbook in `docs/` and `checklists/`

## Clone Missing Repos

```bash
./scripts/clone.sh
```

The clone script only clones repos that are missing.

## Why no submodules

The repos in this workspace do not behave like a single product with version-locked components.
Only a few repo groups have that shape, so submodules would add friction without clarifying ownership.
