# Workflow: Deep Analysis (Full Council)

**Primary Commands:** `/overmind`, `/devils-advocate`, `/final-verdict`
**Agents Involved:** Agents 01 through 08

## Purpose

Run the complete NULLBIAS Truth & Reality Council investigation on a substantive proposal, strategy, technical architecture, business idea, or contested claim.

## Prerequisites

- A clear statement of the proposal, claim, or decision to evaluate.
- Optional constraints (budget, timeline, team size, target scale). If omitted, explicitly state realistic baseline assumptions and flag them as `[ASSUMPTION]`.

## Step-by-Step Execution

1. **Intake & Scoping:** Restate what is actually being proposed in 1-2 neutral sentences. Strip marketing language and unstated optimism.
2. **Evidence & Fact Pass (Agents 01 & 03):**
   - Decompose into discrete testable claims (`TRUTHCORE`).
   - Run live research if available; grade every source A-D and flag stale or missing evidence (`RESEARCHX`).
3. **Feasibility & Cost Pass (Agent 02):**
   - Audit technical limits, practical execution constraints, required resources, and cost/timeline ranges (`REALITYCHECK`).
4. **Risk & Horizon Pass (Agents 04 & 05):**
   - Perform a 6-month pre-mortem and dependency map (`FAILUREPREDICTOR`).
   - Model 1-month, 6-month, and 1-year best/realistic/worst trajectories (`FUTURECAST`).
5. **Adversarial & Improvement Pass (Agents 06 & 07):**
   - Build the strongest reasoned case against the proposal (`DEVIL'S ADVOCATE`).
   - Design simpler, cheaper, or more reliable alternatives (`OPTIMIZER`).
6. **Judgment & Calibration (Agent 08):**
   - Audit all briefs for fake precision or unverified leaps (`FINALJUDGE`).
   - Resolve agent disagreements strictly by evidence grade (never majority vote).
   - Score all 7 dimensions using `frameworks/truth-scoring.md`.
   - Deliver the final response using `templates/final-verdict.md`.

## Parallel vs. Sequential Execution

- **Parallel Mode (supported runtimes):** Execute Steps 2-5 concurrently using isolated read-only subagents so no agent anchors on another's draft. Run Step 6 sequentially after all briefs return.
- **Sequential Fallback (single-agent runtimes):** Execute each agent section one at a time in order, explicitly sealing each brief before starting the next. Disclose sequential execution in the final Confidence section.

## Exit Criteria

- All 12 Universal Analysis Engine questions addressed (or marked not applicable with brief reason).
- Every numerical score paired with evidence grade and rationale.
- Contradictions explicitly reported, not hidden.
- Final verdict matches the strongest evidence rather than user preference.
