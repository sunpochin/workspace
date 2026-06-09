# nanoclaw-markdown-agent

## Snapshot

- status: flagship
- maturity: 8.5 / 10
- best use in interview: architecture-heavy deep dive
- stack role: standalone system

## Architecture

This repo is a local-first AI memory system built around:

- Obsidian Markdown as the source of truth
- SQLite as a rebuildable read index
- Telegram / LINE ingestion
- Gemini / Ollama routing
- retrieval and reasoning without a vector database

Strong architectural signals:

- clear separation between canonical storage and fast read index
- explicit reliability work around concurrent file writes
- startup reconciliation before accepting traffic
- intentional rejection of heavy orchestration frameworks when they obscure core logic

## Test Signal

Test files exist, but the packaging is looser than in `music-release-agent`.

Observed test coverage areas:

- routing
- memory database
- local AI integration
- local vision integration
- markdown formatting behavior

Assessment:

- technically credible
- weaker than the repo deserves because the testing story is not packaged into one clean command and one obvious suite narrative

## Deploy And Run Signal

- local dev entrypoint exists: `npm run dev`
- PM2 guide exists
- ecosystem config exists
- interview and portfolio docs exist

Assessment:

- operational framing is good
- public-safe demo setup needs more curation than the music repo because the system is tied to personal-memory data

## Demo Status

This repo is excellent for a design interview, but the live demo must be curated.

Best demo posture:

1. explain the storage model
2. show Markdown as canonical truth
3. show rebuildable SQLite index
4. explain async mutex and startup reconcile
5. mention dual-brain routing and hybrid retrieval

Avoid treating it as a generic chatbot demo.
The value is in the data architecture and reliability model.

## README And Docs Quality

Documentation is strong and deliberate.

High-value docs present:

- `README.md`
- `PORTFOLIO_SUMMARY.md`
- `INTERVIEW_GUIDE.md`
- `DEMO_SCRIPT.md`
- `PM2_DAEMON_GUIDE.md`

Assessment:

- strong portfolio framing
- very good language for senior-level architecture discussion

## Interview Highlights

- local-first data ownership
- rebuildable index architecture
- per-file async mutex
- startup reconcile and fail-closed behavior
- hybrid RAG without vector infra
- cost, privacy, and observability tradeoffs

## Main Gaps

- live demo requires careful redaction or synthetic data
- test story should be consolidated into a cleaner evaluator path
- some of the most interesting strengths are subtle and need active narration to land well

## Recommendation

Use this as the second project after a more product-shaped demo, or first if the interviewer clearly values systems design, data architecture, and reliability over UI polish.
