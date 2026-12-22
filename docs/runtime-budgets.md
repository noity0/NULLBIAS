# Runtime Budgets & Execution Modes

Running all 8 specialized agents on trivial questions wastes tokens and latency. Choose the smallest mode that still catches real errors.

## Depth Modes

| Mode | Active Agents | When to Use | Relative Cost |
| --- | --- | --- | --- |
| `--quick` | `TRUTHCORE` + `REALITYCHECK` (2 agents) | Fast sanity check, single claim check, small feature audit | Low (1x) |
| `--standard` | `TRUTHCORE`, `REALITYCHECK`, `FAILUREPREDICTOR`, `OPTIMIZER`, `FINALJUDGE` (5 agents) | Everyday technical decisions, project audits, cost checks | Medium (2-3x) |
| `--deep` (default for `/overmind`) | All 8 agents (01-08) | Major bets, expensive builds, contested claims, high-stakes plans | High (4-6x) |

## Context & Token Discipline

- **Load only needed files:** Never paste every Markdown file in the repository into context for a single `/truth` query. Load `SKILL.md` + the active agent(s) + matching domain playbook.
- **Seal briefs tightly:** Cap each intermediate agent brief at ~200-350 words so `FINALJUDGE` does not drown in repetitive prose.
- **Parallel vs. Sequential:**
  - When true parallel subagents are supported, run Agents 01-07 concurrently in read-only isolation, then run Agent 08 sequentially.
  - When only a single agent loop is available, use **sequential fallback** and explicitly state `Execution Mode: sequential_fallback` in the final output.
