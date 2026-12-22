# Calibration & Verdict Correction Log

Use this log to track baseline evaluation runs, known failure patterns, and verdict corrections whenever prompts, agents, or rubrics change.

## Version Baseline History

| Version | Date | Repo Validator | Verdict Linter Self-Test | Known Notes |
| --- | --- | --- | --- | --- |
| `1.0.0` | 2026-12-21 | Manual check (30 files, 0 broken refs) | Not yet available | Pure Markdown spec; lacked schemas, CI, worked examples, and domain playbooks |
| `1.1.0` | 2026-12-21 | `scripts/validate_repo.py` (49 files, 0 errors) | `scripts/run_evals.py --self-test` (3/3 passed) | Added JSON schemas, CI workflow, domain playbooks, 3 worked examples, and runtime budget docs |

## Recording Verdict Corrections

When an audit verdict is later proven wrong by new evidence, log an entry with:

1. Date and version.
2. Original verdict and confidence score.
3. New Grade A/B evidence that overturned it.
4. Root cause (missing domain check, stale assumption, sycophancy leak, or insufficient data).
5. Matching regression test added under `tests/`.
