# AGENTS.md — Universal AI Harness Entrypoint

This repository implements **NULLBIAS**, a portable, harness-agnostic multi-agent truth and reality analysis skill.

## Instructions for Any AI Harness (Claude, Gemini, OpenCode, Qwen, DeepSeek, Codex, Cursor, etc.)

1. Read `SKILL.md` first for core anti-sycophancy rules, command routing (`/overmind`, `/truth`, `/reality-check`, `/deep-research`, `/failure-test`, `/futurecast`, `/devils-advocate`, `/optimize`, `/cost-audit`, `/final-verdict`, `/fact-check`), and depth modes (`--quick`, `--standard`, `--deep`).
2. Load only the files required for the active command:
   - Matching agent spec(s) from `agents/`
   - Matching workflow from `workflows/`
   - Matching rubric(s) from `frameworks/`
   - Matching domain playbook from `domains/` (when applicable)
3. **Runtime Honesty:**
   - If your harness supports parallel subagents/tool-use workers, run Agents `01-07` in parallel and synthesize with Agent `08` (`FINALJUDGE`).
   - If your harness runs in a single thread (common in standalone chat or local models like Qwen/DeepSeek), run the roles sequentially in clearly separated sections and explicitly state `Execution Mode: sequential_fallback`.
4. **No Fake Tool Claims:** If live web search or browsing is unavailable in your harness, state `LIVE RESEARCH UNAVAILABLE: relying on general knowledge and provided documents only.` and never invent URLs or citations.
5. **Structured Output (Optional):** Validate JSON agent briefs against `schemas/agent-brief.schema.json` and final verdicts against `schemas/final-verdict.schema.json`.
