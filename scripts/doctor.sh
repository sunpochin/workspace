#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PARENT_DIR="$(cd "$ROOT_DIR/.." && pwd)"

declare -a REPOS=(
  "music-release-agent"
  "social-post-service"
  "trilou"
  "dashboard-trilou"
  "mcp-trilou"
  "nanoclaw-markdown-agent"
  "youtube-podcast-translator"
  "caregiver-clinic-queue-notifier"
)

problems=0

for name in "${REPOS[@]}"; do
  target="$PARENT_DIR/$name"

  if [[ ! -d "$target" ]]; then
    echo "missing dir: $name"
    problems=$((problems + 1))
    continue
  fi

  if [[ -d "$target/.git" ]]; then
    echo "ok git: $name"
  else
    echo "warn not-git: $name"
  fi

  if [[ -f "$target/package.json" ]]; then
    echo "ok package.json: $name"
  else
    echo "warn no-package.json: $name"
  fi
done

if [[ $problems -gt 0 ]]; then
  echo "doctor found $problems missing directories"
  exit 1
fi

echo "doctor passed"
