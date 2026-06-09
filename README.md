# interview-meta

Workspace meta repo for the projects under `/Users/pac/codes/interview`.

This repo does not vendor application code and does not use Git submodules by default.
It exists to coordinate:

- repo inventory
- demo stacks
- setup and preflight checklists
- interview narrative and portfolio positioning
- lightweight cross-repo helper scripts

## Crash Recovery

Start with `HANDOFF.md` after any crash, model switch, or cross-agent handoff.
It records the current unfinished work so the next agent does not need to rescan every sibling repo.

## Layout

- `HANDOFF.md`: current cross-agent resume point
- `repos.yaml`: source of truth for the repo inventory
- `stacks/`: grouped systems that should be demoed together
- `scripts/`: cross-repo helper scripts
- `docs/`: positioning, setup, architecture, and decisions
- `checklists/`: fast demo and preflight lists

## Recommended showcase order

1. `music-release-agent`
2. `nanoclaw-markdown-agent`
3. `youtube-podcast-translator`
4. `trilou` stack
5. `caregiver-clinic-queue-notifier`

## Common commands

```bash
./scripts/status.sh
./scripts/doctor.sh
./scripts/start-music-stack.sh
./scripts/start-trilou-stack.sh
```

By default the start scripts print the commands you should run.
Pass `--exec` to launch services in the background with logs written to `.meta-logs/`.
