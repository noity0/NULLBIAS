# Changelog

All notable changes to **NULLBIAS** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.1] - 2026-12-21

### Added

- Universal root `AGENTS.md` entrypoint for auto-discovery across OpenCode, Codex CLI, Qwen Code, Cursor, and any `AGENTS.md`-compatible harness.
- Expanded `docs/platform-adapters.md` with explicit setup guidance and quick matrix for Gemini, Claude/Claude Code, OpenCode, Qwen, DeepSeek (API/R1/local), Cursor, Codex, and custom orchestrators.

## [1.1.0] - 2026-12-21

### Added

- Machine-readable Draft 2020-12 JSON schemas in `schemas/`:
  - `schemas/agent-brief.schema.json`
  - `schemas/final-verdict.schema.json`
- Executable validation and evaluation scripts in `scripts/`:
  - `scripts/validate_repo.py` (checks required files, frontmatter, dashes, links, commands, and JSON schema syntax)
  - `scripts/run_evals.py` (verdict invariant & anti-sycophancy linter with `--self-test`)
- GitHub Actions CI workflow (`.github/workflows/ci.yml`), `.gitignore`, `CODE_OF_CONDUCT.md`, PR template, and Issue templates.
- Three full end-to-end worked audits in `examples/`:
  - `examples/01-not-feasible-json-db.md`
  - `examples/02-feasible-internal-automation.md`
  - `examples/03-uncertain-revenue-forecast.md`
- Three domain-specific verification playbooks in `domains/`:
  - `domains/software-architecture.md`
  - `domains/financial-and-cost.md`
  - `domains/high-stakes-medical-legal.md`
- Operational docs in `docs/`:
  - `docs/platform-adapters.md`
  - `docs/runtime-budgets.md`
  - `docs/calibration-log.md`
- Depth modes (`--quick`, `--standard`, `--deep`) in `SKILL.md`.

## [1.0.0] - 2026-12-21

### Added

- Core skill specification in `SKILL.md` with command routing, runtime honesty rules, sequential fallback protocol, and handoff standards.
- Eight specialized agent specifications under `agents/`.
- Five execution workflows under `workflows/`.
- Four analytical frameworks under `frameworks/`.
- Three standardized output templates under `templates/`.
- Four behavioral test suites under `tests/`.
- Initial root docs: `README.md`, `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`, and `CHANGELOG.md`.
