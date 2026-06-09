#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PARENT_DIR="$(cd "$ROOT_DIR/.." && pwd)"
LOG_DIR="$ROOT_DIR/.meta-logs/trilou-stack"
EXECUTE="${1:-}"

run_or_print() {
  local repo_dir="$1"
  local name="$2"
  local command="$3"

  if [[ "$EXECUTE" == "--exec" ]]; then
    mkdir -p "$LOG_DIR"
    (
      cd "$repo_dir"
      nohup bash -lc "$command" > "$LOG_DIR/$name.log" 2>&1 &
      echo "$!" > "$LOG_DIR/$name.pid"
    )
    echo "started $name"
  else
    echo "[$name]"
    echo "cd $repo_dir"
    echo "$command"
    echo
  fi
}

run_or_print "$PARENT_DIR/mcp-trilou" "mcp-trilou" "npm run dev"
run_or_print "$PARENT_DIR/trilou" "trilou" "npm run dev"
run_or_print "$PARENT_DIR/dashboard-trilou" "dashboard-trilou" "npm run dev"

if [[ "$EXECUTE" != "--exec" ]]; then
  echo "pass --exec to run the stack in the background"
fi
