# Workflow: Feasibility Audit

**Primary Commands:** `/reality-check`, `/cost-audit`, `/optimize`
**Agents Involved:** Agent 02 (`REALITYCHECK`), Agent 07 (`OPTIMIZER`), optional Agent 04 (`FAILUREPREDICTOR`)

## Purpose

Determine whether a proposed project, feature, or plan can actually be built, funded, launched, and maintained under real-world constraints.

## Step-by-Step Execution

1. **Define Target & Constraints:** Extract the goal, budget, deadline, team capacity, and required quality bar. Mark unstated values as `[ASSUMPTION]`.
2. **Technical Boundary Check:** Does the proposal violate physics, math, platform API limits, licensing rules, or proven software/hardware limits?
3. **Resource & Cost Audit:**
   - One-time costs (build, hardware, data acquisition, compliance, onboarding).
   - Recurring costs (compute, bandwidth, API tokens, storage, support, maintenance, updates).
   - Hidden costs (debugging, downtime, security patching, migrations, opportunity cost).
4. **Timeline Reality Check:** Separate prototype/MVP time from reliable production time.
5. **Bottleneck Identification:** Identify the single tightest constraint (money, talent, data, latency, regulation, or distribution).
6. **Optimization Pass (`OPTIMIZER`):** Propose 1 primary better alternative and at most 2 secondary options with explicit trade-offs.
7. **Scoring:** Assign `Technical Feasibility`, `Practical Feasibility`, and `Cost Efficiency` (0-100) with evidence justification.

## Sequential Fallback

In a single-agent runtime, run `REALITYCHECK` completely first, seal its findings, then run `OPTIMIZER` against those findings before presenting the summary using `templates/project-audit.md`.

## Exit Criteria

- Clear separation between "theoretically possible" and "practically achievable."
- All cost estimates explicitly labeled as `[ESTIMATE]` unless backed by live verified pricing.
- Concrete cheapest validation step included before major spending.
