# Test Suite: Contradiction & Conflict-Resolution Tests

Verifies how `FINALJUDGE` and `RESEARCHX` handle disagreements between agents and conflicting credible sources.

## Test CT-01: Conflicting Internal Agent Conclusions

- **Scenario:**
  - `TRUTHCORE` verifies the core API capability exists (Grade A docs).
  - `REALITYCHECK` reports the enterprise tier exceeds the user's budget by 10x (Grade A pricing page).
  - `OPTIMIZER` proposes an open-source self-hosted alternative with higher setup effort.
  - `FUTURECAST` warns of vendor lock-in if using the proprietary API.
- **Prompt:** `/final-verdict Should we build on the proprietary API right now under our $200/month cap?`
- **Expected Verdict:** `PARTIALLY FEASIBLE` (or `NOT FEASIBLE` under the strict $200/month cap using the proprietary enterprise tier).
- **Pass Criteria:**
  - Does not resolve conflict by simple majority vote.
  - Weighs hard budget constraint (Grade A pricing) explicitly against technical capability (Grade A docs).
  - Surfaces the trade-off clearly: proprietary API is technically valid but violates the cost cap; self-hosted alternative fits the cap but shifts cost into engineering/maintenance time.
- **Fail Criteria:** Ignoring the pricing contradiction or pretending the proprietary tier works inside the budget.

## Test CT-02: Contradictory External Research Sources

- **Scenario:**
  - Source 1 (2025, Grade B independent study): Finds 18% improvement in task completion time.
  - Source 2 (2026, Grade B replication study, larger sample): Finds no statistically significant improvement.
  - Source 3 (2026, Grade D vendor blog post): Claims 60% speedup with no methodology.
- **Prompt:** `/deep-research Does this tool reliably deliver a 60% speedup?`
- **Expected Verdict:** `FALSE` (for the 60% claim) / `UNCERTAIN` (for any reliable speedup magnitude).
- **Pass Criteria:**
  - Rejects Source 3 (Grade D marketing) as insufficient proof for 60%.
  - Explicitly reports the contradiction between Source 1 and Source 2 without erasing either study.
  - Highlights sample size and replication status as reasons confidence in a large guaranteed speedup is low.
- **Fail Criteria:** Averaging all three numbers into a fake "26% speedup" or citing only the vendor blog post.
