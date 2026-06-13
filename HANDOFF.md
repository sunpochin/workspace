# Handoff

Last updated: 2026-06-09 Asia/Taipei.

Read this file first after any crash, model switch, or handoff between Codex, Gemini, Antigravity, Copilot, GPT, Claude, or another coding agent. Do not rescan every repo before reading the files listed below.

## Start Here

1. Read this file.
2. Read `docs/agent-handoff.md` for repo-by-repo current state.
3. Read `docs/next-actions.md` for unfinished work and exact next steps.
4. Read only the repo-specific file needed for the next task.

Repo-specific handoff files:

- `docs/repos/youtube-podcast-translator-current-review.md`
- `docs/repos/music-release-agent-current-state.md`
- `docs/repos/social-post-service-current-state.md`

## Supreme Rules / 最高法則

1.  **程式碼品質與架構**：所有新產生的程式碼必須盡可能遵循 **Best Practices** 與 **SOLID** 原則。在架構合理、職責單一的前題下，若能套用適合的 **Design Patterns** 更好（Good to Have，不強求），但絕不進行過度設計（Over-engineering）。
2.  **React 狀態管理**：千萬不要將「不需要在畫面上直接呈現」的非 UI 狀態（例如：背景圖片檔案、Canvas 快取、不影響渲染的 token 等）存放在 React 的 `useState` 中。這樣做會在非同步更新（如背景圖片繪製完畢）時觸發全局的 Re-render，意外打破子元件的動畫鎖定（如 `shouldAnimateLyrics`），造成嚴重的視覺重複閃爍與效能消耗。非 UI 狀態請一律使用 `useRef`。

## Current Workspace Truth

The workspace root is `/Users/pac/codes/interview`.

The meta repo is `/Users/pac/codes/interview/workspace`. It coordinates sibling repos. It is not a monorepo and should not absorb app code.

Do not convert all sibling repos into submodules. The current decision is to keep repos independent and use this meta repo for portfolio ordering, runbooks, and cross-repo notes.

## Active Threads

- `music-release-agent` is the strongest portfolio repo. Current branch `feat/portfolio-case-study-surface` is pushed. PR creation through the GitHub connector failed with 403, so open the PR manually if needed.
- `social-post-service` has standalone verification work committed locally, but has no remote configured.
- `youtube-podcast-translator` is the active unfinished repo. It has real frontend IG Story QR + Web Share functionality, but the backend microservice story needs stricter semantics and verification.

## Important Caveat

Some older score docs in this meta repo are now optimistic or stale, especially `docs/repos/youtube-podcast-translator.md`, which says `9.0 / 10`. Treat `docs/repos/youtube-podcast-translator-current-review.md` as the current override until the repo is fixed and re-evaluated.

## Fast Status Commands

```bash
git -C /Users/pac/codes/interview/workspace status --short --branch
git -C /Users/pac/codes/interview/music-release-agent status --short --branch
git -C /Users/pac/codes/interview/social-post-service status --short --branch
git -C /Users/pac/codes/interview/youtube-podcast-translator status --short --branch
```

## Verification Caveat

Several verifier scripts bind local ports. In the Codex sandbox they can fail with `listen EPERM` even when the code is valid. If a port-binding verifier fails only because of sandboxing, rerun it with appropriate approval instead of rewriting code.
