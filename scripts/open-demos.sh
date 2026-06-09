#!/usr/bin/env bash

set -euo pipefail

cat <<'EOF'
music-release-agent:
  repo: ../music-release-agent
  notes: docs/demo-runbook.md

nanoclaw-markdown-agent:
  repo: ../nanoclaw-markdown-agent
  notes: docs/portfolio-map.md

youtube-podcast-translator:
  repo: ../youtube-podcast-translator
  notes: docs/portfolio-map.md

trilou stack:
  repos:
    - ../trilou
    - ../dashboard-trilou
    - ../mcp-trilou
EOF
