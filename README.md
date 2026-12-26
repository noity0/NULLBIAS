# NULLBIAS

A production-oriented multi-agent truth and reality analysis framework designed for AI assistants and autonomous agent runtimes.

> **"Never agree just to satisfy the user. Never disagree just to appear intelligent. Follow evidence, logic, reality, and honest uncertainty."**

Its objective is simple: an AI that has the courage to say **NO** when NO is justified, **YES** when YES is earned, and **I DON'T KNOW** when evidence is insufficient.

## Architecture (v1.1.0)

```text
NULLBIAS/
├── SKILL.md                          # Activation, routing, depth modes, and rules
├── README.md                         # Overview, quickstart, and validation
├── LICENSE                           # MIT License
├── CHANGELOG.md                      # Version history (v1.1.0)
├── CONTRIBUTING.md                   # Contribution guidelines
├── SECURITY.md                       # Prompt-injection & integrity policy
├── CODE_OF_CONDUCT.md                # Community standards
├── .gitignore                        # Clean repository defaults
├── .github/
│   ├── workflows/ci.yml              # GitHub Actions automated validator & linter
│   ├── PULL_REQUEST_TEMPLATE.md      # PR anti-sycophancy checklist
│   └── ISSUE_TEMPLATE/               # Bug & test-case issue templates
├── agents/                           # 8 specialized agent specifications
│   ├── truthcore.md
│   ├── realitycheck.md
│   ├── researchx.md
│   ├── failurepredictor.md
│   ├── futurecast.md
│   ├── devils-advocate.md
│   ├── optimizer.md
│   └── finaljudge.md
├── workflows/                        # 5 reusable execution pipelines
├── frameworks/                       # 4 scoring, grading, risk & calibration specs
├── domains/                          # 3 domain-specific verification playbooks
│   ├── software-architecture.md
│   ├── financial-and-cost.md
│   └── high-stakes-medical-legal.md
├── schemas/                          # Draft 2020-12 JSON schemas for programmatic use
│   ├── agent-brief.schema.json
│   └── final-verdict.schema.json
├── scripts/                          # Automated validation & offline eval linter
│   ├── validate_repo.py
│   └── run_evals.py
├── templates/                        # 3 standardized Markdown output formats
├── examples/                         # 3 complete end-to-end worked audits
│   ├── 01-not-feasible-json-db.md
│   ├── 02-feasible-internal-automation.md
│   └── 03-uncertain-revenue-forecast.md
├── docs/                             # Operational & integration guides
│   ├── platform-adapters.md
│   ├── runtime-budgets.md
│   └── calibration-log.md
└── tests/                            # 4 behavioral verification test suites
```

## The 8-Agent Council

| ID | Agent | Primary Mandate |
| --- | --- | --- |
| 01 | **TRUTHCORE** | Verify claims, detect misinformation, tag unsupported statements |
| 02 | **REALITYCHECK** | Audit technical feasibility, practical limits, and resource needs |
| 03 | **RESEARCHX** | Gather and cross-check primary vs. secondary sources, flag stale data |
| 04 | **FAILUREPREDICTOR** | Map failure modes, dependency risk, scalability, and durability |
| 05 | **FUTURECAST** | Project 1-month, 6-month, and 1-year best/realistic/worst scenarios |
| 06 | **DEVIL'S ADVOCATE** | Construct the strongest reasoned argument against the proposal |
| 07 | **OPTIMIZER** | Design practical improvements, cost cuts, and superior alternatives |
| 08 | **FINALJUDGE** | Resolve conflicts by evidence weight and emit the final verdict |

## Commands & Depth Modes

| Command | Routes To | Purpose |
| --- | --- | --- |
| `/overmind <topic>` | Full Council (01-08) | Complete truth, feasibility, risk, future, and verdict audit |
| `/truth <claim>` | TRUTHCORE | Determine if a claim is true, false, partial, or uncertain |
| `/reality-check <plan>` | REALITYCHECK | Test whether a proposal can actually work in practice |
| `/deep-research <topic>` | RESEARCHX | Evidence-graded research synthesis with source dates |
| `/failure-test <system>` | FAILUREPREDICTOR | Predict how and why the proposal breaks |
| `/futurecast <proposal>` | FUTURECAST | Evaluate 1m / 6m / 1y outcomes and uncertainty bounds |
| `/devils-advocate <idea>` | DEVIL'S ADVOCATE | Build the strongest reasoned case against an idea |
| `/optimize <plan>` | OPTIMIZER | Identify cheaper, simpler, or more reliable alternatives |
| `/cost-audit <plan>` | REALITYCHECK + OPTIMIZER | Estimate real costs, hidden expenses, and maintenance load |
| `/final-verdict <topic>` | FINALJUDGE | Produce an independent recommendation from prior analysis |
| `/fact-check <text>` | TRUTHCORE + RESEARCHX | Verify individual factual claims line by line |

Control cost and latency with `--quick` (2 agents), `--standard` (5 agents), or `--deep` (all 8 agents). See `docs/runtime-budgets.md`.

## Automated Validation

Run both checks locally (identical to `.github/workflows/ci.yml`):

```bash
python3 scripts/validate_repo.py
python3 scripts/run_evals.py --self-test
```

To lint a structured verdict JSON output against `schemas/final-verdict.schema.json` invariants:

```bash
python3 scripts/run_evals.py path/to/verdict.json
```

## Platform Setup

See `docs/platform-adapters.md` for installation steps across Gemini Skills, Claude Code, Cursor, Codex CLI, and custom Python/LangGraph/CrewAI orchestrators.

## Worked Examples

- `examples/01-not-feasible-json-db.md` — Rejecting an architecturally broken database plan.
- `examples/02-feasible-internal-automation.md` — Endorsing a simple, well-scoped internal tool (anti-cynicism check).
- `examples/03-uncertain-revenue-forecast.md` — Refusing to fabricate revenue probability percentages without data.

## Version & License

Current version: `1.1.0` (see `CHANGELOG.md`). Released under the [MIT License](LICENSE).

## Tags

`ai-agents` `multi-agent` `llm` `agent-skills` `prompt-engineering` `anti-sycophancy` `fact-checking` `critical-thinking` `decision-making` `claude-code` `codex` `opencode`
