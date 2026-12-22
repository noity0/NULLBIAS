## Summary

Describe what changed and why.

## Type of Change

- [ ] New or updated agent specification (`agents/`)
- [ ] Workflow or scoring rubric update (`workflows/`, `frameworks/`)
- [ ] Schema or script update (`schemas/`, `scripts/`)
- [ ] New test case or worked example (`tests/`, `examples/`)
- [ ] Documentation update

## Anti-Sycophancy Checklist

- [ ] Preserves core principle: never agree just to please, never disagree just to sound smart.
- [ ] Does not introduce fake precision, invented URLs, or unverified claims.
- [ ] Preserves honest runtime mode disclosure (parallel vs. sequential fallback).
- [ ] `python3 scripts/validate_repo.py` passes with 0 errors.
- [ ] `python3 scripts/run_evals.py --self-test` passes.
