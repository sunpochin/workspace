# AGENT

Rules for working in this workspace:

1. Treat sibling repos as independent git repos.
2. Do not move code into this repo.
3. Do not convert repos to submodules unless there is a deliberate parent-product decision.
4. Update `repos.yaml` first when adding, removing, or reclassifying a repo.
5. Use `docs/portfolio-map.md` as the canonical interview maturity assessment.
6. Prefer stack-level docs for systems that need multiple repos to demo well.

Primary stacks:

- `music`: `music-release-agent` + `social-post-service`
- `trilou`: `trilou` + `dashboard-trilou` + `mcp-trilou`

Portfolio posture:

- flagship: strong standalone interview project
- companion: meaningful only when attached to another project
- developing: promising but packaging is incomplete
- archive: historical, backup, or not worth featuring
