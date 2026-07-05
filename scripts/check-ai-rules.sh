#!/bin/bash

# 繁體中文註解：定義要檢查的專案根目錄
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "=== Running AI Agent Rules Verification ==="
echo "Checking directory: $REPO_DIR"

FAILED=0

# 繁體中文註解：輔助韓式，用來驗證檔案是否存在
assert_file_exists() {
  if [ ! -f "$1" ]; then
    echo "❌ Error: File missing -> $1"
    FAILED=1
  else
    echo "✅ Found: $1"
  fi
}

# 繁體中文註解：輔助函式，確保特定檔案不可存在（避免冗餘與漂移）
assert_file_absent() {
  if [ -f "$1" ]; then
    echo "❌ Error: Forbidden file exists -> $1"
    FAILED=1
  else
    echo "✅ Correctly absent: $1"
  fi
}

# 繁體中文註解：輔助函式，檢查檔案行數限制以避免內容過度膨脹
assert_line_count() {
  local file="$1"
  local min="$2"
  local max="$3"
  if [ -f "$file" ]; then
    local lines=$(wc -l < "$file" | tr -d ' ')
    if [ "$lines" -lt "$min" ] || [ "$lines" -gt "$max" ]; then
      echo "❌ Error: Line count of $file is $lines (expected: $min-$max)"
      FAILED=1
    else
      echo "✅ Line count of $file is $lines (within $min-$max)"
    fi
  fi
}

# 繁體中文註解：輔助函式，檢查轉接器檔案是否包含指向 AGENTS.md 的引用
assert_mentions_agents() {
  local file="$1"
  if [ -f "$file" ]; then
    if ! grep -q "AGENTS.md" "$file"; then
      echo "❌ Error: Adapter $file does not mention AGENTS.md"
      FAILED=1
    else
      echo "✅ Adapter $file correctly points to AGENTS.md"
    fi
  fi
}

# 1. 驗證必要檔案存在
assert_file_exists "$REPO_DIR/AGENTS.md"
assert_file_exists "$REPO_DIR/CLAUDE.md"
assert_file_exists "$REPO_DIR/GEMINI.md"
assert_file_exists "$REPO_DIR/.cursor/rules/project.mdc"
assert_file_exists "$REPO_DIR/.github/copilot-instructions.md"
assert_file_exists "$REPO_DIR/docs/ai/devin-knowledge.md"
assert_file_exists "$REPO_DIR/skills/eli5-teacher/SKILL.md"
assert_file_exists "$REPO_DIR/skills/repo-onboarding/SKILL.md"
assert_file_exists "$REPO_DIR/skills/frontend-review/SKILL.md"

# 2. 驗證禁止的檔案不存在
assert_file_absent "$REPO_DIR/MANUS.md"
assert_file_absent "$REPO_DIR/DEVIN.md"
assert_file_absent "$REPO_DIR/ANTIGRAVITY.md"
assert_file_absent "$REPO_DIR/CODEX.md"

# 3. 驗證轉接器正確引用主規則
assert_mentions_agents "$REPO_DIR/CLAUDE.md"
assert_mentions_agents "$REPO_DIR/GEMINI.md"
assert_mentions_agents "$REPO_DIR/.cursor/rules/project.mdc"
assert_mentions_agents "$REPO_DIR/.github/copilot-instructions.md"

# 4. 驗證檔案行數限制
assert_line_count "$REPO_DIR/AGENTS.md" 20 150
assert_line_count "$REPO_DIR/CLAUDE.md" 5 45
assert_line_count "$REPO_DIR/GEMINI.md" 5 45
assert_line_count "$REPO_DIR/.cursor/rules/project.mdc" 5 45
assert_line_count "$REPO_DIR/.github/copilot-instructions.md" 5 45

if [ $FAILED -ne 0 ]; then
  echo "❌ Verification failed. Please fix the errors above."
  exit 1
else
  echo "🎉 All AI Agent Rules verified successfully!"
  exit 0
fi
