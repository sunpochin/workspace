#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PARENT_DIR="$(cd "$ROOT_DIR/.." && pwd)"

declare -a REPOS=(
  "appscript"
  "caregiver-clinic-queue-notifier"
  "dashboard-trilou"
  "mcp-trilou"
  "music-release-agent"
  "nanoclaw-markdown-agent"
  "social-dancing-notes"
  "social-post-service"
  "trilou"
  "trilou-vue-backup"
  "youtube-podcast-translator"
)

for name in "${REPOS[@]}"; do
  target="$PARENT_DIR/$name"
  echo "## $name"

  if [[ ! -d "$target" ]]; then
    echo "missing: $target"
    echo
    continue
  fi

  if [[ ! -d "$target/.git" ]]; then
    echo "not a git repo"
    echo
    continue
  fi

  git -C "$target" status --short --branch | head -n 8
  echo
done
