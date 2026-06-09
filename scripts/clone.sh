#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PARENT_DIR="$(cd "$ROOT_DIR/.." && pwd)"

declare -a REPOS=(
  "git@github.com:sunpochin/mom-health-bot.git appscript"
  "git@github.com:sunpochin/caregiver-clinic-queue-notifier.git caregiver-clinic-queue-notifier"
  "git@github.com:sunpochin/dashboard-trilou.git dashboard-trilou"
  "git@github.com:sunpochin/mcp-trilou.git mcp-trilou"
  "git@github.com:sunpochin/music-release-agent.git music-release-agent"
  "git@github.com:sunpochin/nanoclaw-markdown-agent.git nanoclaw-markdown-agent"
  "git@github.com:sunpochin/social-dancing-notes.git social-dancing-notes"
  "git@github.com:sunpochin/trilou.git trilou"
)

for entry in "${REPOS[@]}"; do
  url="${entry% *}"
  name="${entry##* }"
  target="$PARENT_DIR/$name"

  if [[ -d "$target/.git" ]]; then
    echo "skip  $name"
    continue
  fi

  echo "clone $name"
  git clone "$url" "$target"
done

echo "done"
