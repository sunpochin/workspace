# TECHNICAL.md - AI Rules Architecture (AI 規則架構)

This repository implements a **"Single Source of Truth + Thin Adapters"** strategy for managing instructions across various AI agents, keeping rule management unified while respecting individual agent entry points.

本專案採用 **「單一真理來源 + 輕量級轉接器」** 策略來管理多個 AI Agent 的指令，在整合規則的同時，也配合了各個 Agent 的自訂讀取路徑。

---

## 1. Directory Structure / 目錄結構

```txt
workspace/
├── AGENTS.md                         # 核心憲法 / Canonical Source of Truth (80-150 lines)
├── CLAUDE.md                         # Claude Code 轉接器 / Thin Adapter
├── GEMINI.md                         # Gemini 轉接器 / Thin Adapter
├── .cursor/
│   └── rules/
│       └── project.mdc               # Cursor 轉接器 / Thin Adapter
├── .github/
│   └── copilot-instructions.md       # Copilot 轉接器 / Thin Adapter
├── docs/
│   └── ai/
│       └── devin-knowledge.md        # Devin 可攜式知識庫 / Onboarding Reference
└── skills/                           # 基於技能型 Agent 的工具包 (Manus, Antigravity)
    ├── eli5-teacher/
    ├── repo-onboarding/
    └── frontend-review/
```

---

## 2. Design Rationale / 設計理念

* **Prevent Rule Drift (防止規則漂移)**:
  - If each agent has a full rulebook, updating a rule requires modifying 5+ files, leading to out-of-sync instructions.
  - With this setup, all modifications happen **only in `AGENTS.md`**.
  - 若每個 Agent 都有完整規則，修改規則時需更動 5+ 個檔案，容易導致同步失效。在目前的架構下，所有變更都**只需在 `AGENTS.md` 進行**。
  
* **Short Rules, Strong Constraints (短規則、強約束)**:
  - Long rulebooks degrade agent performance and confuse weaker models. 
  - `AGENTS.md` is strictly capped (80-150 lines), and adapters are capped (20-40 lines) to keep contexts clean and responsive.
  - 冗長的規則書會降低 Agent 速度並混淆弱模型。因此 `AGENTS.md` 嚴格限制在 80-150 行內，轉接器則限制在 20-40 行，以維持上下文輕量且快速。

---

## 3. Maintenance & Installation / 維護與安裝

### Template-First Workflow (範本優先流程)
When you need to modify rules or skills:
當您需要修改規則或技能時：
1. **Modify the source** in the `templates/` folder (e.g., `templates/rules/AGENTS.md`).
   在 `templates/` 資料夾中**修改來源檔**。
2. **Deploy** changes to all interview repositories by running:
   執行以下指令將變更**部署**到所有面試專案：
   ```bash
   python3 scripts/install_prime_directive.py
   ```
3. **Verify** configurations using:
   使用以下指令**驗證**設定是否符合規範：
   ```bash
   bash scripts/check-ai-rules.sh
   ```
