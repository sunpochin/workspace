# Agent Handoff

Last updated: 2026-06-09 Asia/Taipei.

This file is the compact workspace state for future agents. It is intentionally redundant with repo docs so the next agent can resume without scanning all sibling folders.

## Operating Rules

- Work from `/Users/pac/codes/interview`.
- Treat each sibling directory as an independent repo unless explicitly told otherwise.
- Use `/Users/pac/codes/interview/workspace` only as the meta repo.
- Do not move application code into `workspace`.
- Do not create submodules unless the user explicitly changes the architecture decision.
- Before editing a repo, check its branch and dirty state.
- **[Supreme Rule 1 / 最高法則一：程式設計原則]** 程式碼品質與架構：所有新產生的程式碼必須盡可能遵循 **Best Practices** 與 **SOLID** 原則。在架構合理、職責單一的前題下，若能套用適合的 **Design Patterns** 更好（Good to Have，不強求），但絕不進行過度設計（Over-engineering）。
- **[Supreme Rule 2 / 最高法則二：React 狀態管理]** React 狀態反模式：千萬不要將「不需要在畫面上直接呈現」的非 UI 狀態（例如：背景圖片檔案、Canvas 快取、不影響渲染的 token 等）存放在 React 的 `useState` 中。這樣做會在非同步更新（如背景圖片繪製完畢）時觸發全局的 Re-render，意外打破子元件的動畫鎖定（如 `shouldAnimateLyrics`），造成嚴重的視覺重複閃爍與效能消耗。非 UI 狀態請一律使用 `useRef`。

## Portfolio Order

Current practical interview order:

1. `music-release-agent`
2. `nanoclaw-markdown-agent`
3. `youtube-podcast-translator`
4. `trilou` stack
5. `caregiver-clinic-queue-notifier`

## music-release-agent

Path: `/Users/pac/codes/interview/music-pipeline/music-release-agent`

Current branch: `feat/portfolio-case-study-surface`

Remote state: branch pushed to `origin/feat/portfolio-case-study-surface`.

Manual PR URL:

```text
https://github.com/sunpochin/music-release-agent/pull/new/feat/portfolio-case-study-surface
```

PR creation through the GitHub connector failed with `403 Resource not accessible by integration`. The branch itself was pushed successfully.

Recent meaningful commits:

- `2987208 Add portfolio hero image and website case study`
- `64a1b32 Add hero image brief and spec`
- `2f936ce Add portfolio case study surface`
- `f13a577 Add readiness and demo walkthrough artifacts`
- `5974726 Tighten README landing page`
- `06362c5 Add social service failure-mode verification`
- `ad3094b Add social handoff integration proof`
- `034adc6 Improve evaluator quickstart and demo verification`

Verified commands:

```bash
npm run demo:verify
npm run demo:verify:social
npm run demo:verify:social:down
```

Current assessment: around `9.5 / 10`. Remaining lift is mostly external presentation: live deployment, recorded demo, or public portfolio case study page.

## social-post-service

Path: `/Users/pac/codes/interview/music-pipeline/social-post-service`

Current branch: `main`

Remote state: no remote configured at last check.

Recent commit:

- `470b4ac Add standalone verification path`

Verified commands:

```bash
npm test
npm run demo:verify
```

Current assessment: solid companion service. It supports the `music-release-agent` story, but it is not a standalone flagship.

## youtube-podcast-translator

Path: `/Users/pac/codes/interview/content-tools/youtube-podcast-translator`

Current branch at last check: `feature/microservice-maturity`

Dirty state at last check:

```text
 M README.md
 M dashboard/src/App.jsx
 M dashboard/src/utils/canvasRenderer.js
 M docs/interview_guide.md
 M package.json
 M server.js
 M src/services/ai.service.js
 M test/slug.test.js
?? scripts/
```

Interpretation:

- Do not assume this repo is clean.
- These changes appear related to microservice maturity and IG Story sharing work.
- Inspect the diff before editing.

Current technical judgment:

- The frontend IG Story QR card and mobile Web Share API are real user-facing functionality.
- The backend `social-post-service` integration is not yet mature enough to justify strong microservice claims.
- Returning `success: true` when the downstream service is unavailable is the main architectural flaw.
- Current fair score is around `8.4 / 10` until backend semantics and cross-service verification are fixed.

Use `docs/repos/youtube-podcast-translator-current-review.md` as the source of truth for this repo's current evaluation.

## workspace-meta

Path: `/Users/pac/codes/interview/workspace`

Branch: `main`

Purpose:

- portfolio repo inventory
- maturity assessments
- cross-repo runbooks
- handoff files
- no app code
- no default submodules

When adding new handoff facts, update:

- `HANDOFF.md` for the fast entry point
- `docs/agent-handoff.md` for detailed repo state
- `docs/next-actions.md` for unfinished work
- repo-specific current-state file when relevant
