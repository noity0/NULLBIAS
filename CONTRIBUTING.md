# Contributing to NULLBIAS

Thank you for helping improve evidence-based, anti-sycophantic AI reasoning systems.

## Core Contribution Standard

Every change must preserve the fundamental principle:

> "Never agree just to satisfy the user. Never disagree just to appear intelligent. Follow evidence, logic, reality, and honest uncertainty."

Changes that introduce fake certainty, hide uncertainty, soften factual verdicts to please users, or claim parallel multi-agent execution when none exists will not be accepted.

## How to Contribute

1. Fork the repository and create a branch from `main` (for example, `feat/add-medical-evidence-rubric` or `fix/clarify-score-calibration`).
2. Follow the repository's Markdown conventions:
   - Use clear headings and consistent terminology (`Grade A/B/C/D`, `[FACT]`, `[ESTIMATE]`, `[ASSUMPTION]`, `[OPINION]`).
   - Keep `SKILL.md` concise (under 500 lines) and free of duplicate prose.
   - Include a blank line before every list.
3. Add or update matching test cases under `tests/` whenever modifying agent logic, scoring rubrics, or conflict-resolution rules.
4. Validate there are no broken internal file references or contradictory instructions between `SKILL.md`, `agents/`, `workflows/`, and `frameworks/`.
5. Update `CHANGELOG.md` under an `## [Unreleased]` section with concise entries.
6. Open a pull request describing what problem the change solves and which test scenarios verify it.

## Adding a New Agent or Workflow

- Place new agents in `agents/<kebab-case-name>.md` following the standard agent structure (Mandate, Inputs, Core Checks, Behavioral Rules, Output Handoff Schema, Good/Bad Examples).
- Place new workflows in `workflows/<kebab-case-name>.md` with explicit prerequisites, step sequence, exit criteria, and sequential fallback instructions.
- Register new commands in `SKILL.md` and `README.md`.

## Reporting Ambiguity or Contradictions

Open an issue describing:

- The exact file and section containing the ambiguity or contradiction.
- A minimal prompt that triggers the undesirable behavior.
- The expected honest behavior vs. the observed output.
