# Platform Adapters & Universal Harness Guide

`NULLBIAS` is built in pure Markdown + Draft 2020-12 JSON Schema so it works identically across **any** AI model or agent harness — cloud or local — with zero vendor lock-in.

## Quick Matrix

| Harness / Model | Native Entrypoint | Recommended Setup |
| --- | --- | --- |
| **Gemini** | `SKILL.md` | Place folder at `skills/nullbias/` |
| **Claude / Claude Code** | `SKILL.md` or `CLAUDE.md` | Copy to `.claude/skills/nullbias/` or reference from `CLAUDE.md` |
| **OpenCode** | `AGENTS.md` | Keep repo root `AGENTS.md` readable or copy to `.opencode/` |
| **Qwen / Qwen Code** | `AGENTS.md` / System Prompt | Paste `SKILL.md` as system prompt or point agent workspace to `AGENTS.md` |
| **DeepSeek (Chat / API / R1)** | `AGENTS.md` / System Prompt | Load `SKILL.md` as `system` message; load `agents/*.md` on demand |
| **Codex CLI / Cursor / Windsurf** | `AGENTS.md` / Rules | Copy `AGENTS.md` + `SKILL.md` into project root or rules folder |
| **Custom API / LangGraph / CrewAI** | JSON Schemas | Enforce `schemas/agent-brief.schema.json` and `schemas/final-verdict.schema.json` |

## 1. Gemini / Standard Agent Skills Directory

Copy the repository into a kebab-case directory matching `SKILL.md`'s `name` field:

```text
skills/nullbias/
├── SKILL.md
├── AGENTS.md
├── agents/
├── workflows/
├── frameworks/
├── domains/
├── schemas/
├── templates/
├── examples/
└── tests/
```

## 2. Claude Code

- Copy the folder to `.claude/skills/nullbias/` (or global `~/.claude/skills/nullbias/`).
- Alternatively, add one line to your project's `CLAUDE.md`:
  `Follow NULLBIAS/SKILL.md when invoked with /overmind, /truth, /reality-check, or audit requests.`

## 3. OpenCode

- OpenCode reads `AGENTS.md` from the repository root automatically. Keep `AGENTS.md` and `SKILL.md` together in the same directory so OpenCode resolves relative paths (`agents/`, `frameworks/`, `domains/`).

## 4. Qwen / Qwen Code & DeepSeek (API or Local Models)

For harnesses or OpenAI-compatible APIs (Qwen, DeepSeek, Ollama, vLLM, LM Studio):

1. Set the contents of `SKILL.md` as your **system prompt** (concise, under 150 lines, works smoothly even on smaller context windows).
2. Use `--quick` mode (`TRUTHCORE` + `REALITYCHECK`) for smaller local models to avoid context dilution.
3. For reasoning models (for example, DeepSeek-R1 or QwQ), avoid duplicating verbose instructions; pass `SKILL.md` + only the matching agent file from `agents/`.
4. Always disclose `Execution Mode: sequential_fallback` when running on a single-threaded model loop.

## 5. Custom Multi-Agent Orchestrators (Python, LangGraph, CrewAI)

1. Load `agents/truthcore.md` through `agents/optimizer.md` as separate system prompts for parallel workers.
2. Enforce structured JSON outputs validated against `schemas/agent-brief.schema.json`.
3. Pass all 7 validated JSON briefs into `agents/finaljudge.md`.
4. Validate `FINALJUDGE` output against `schemas/final-verdict.schema.json` and run `python3 scripts/run_evals.py <verdict.json>` to enforce anti-sycophancy invariants.
