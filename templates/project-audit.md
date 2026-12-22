# Template: Project Feasibility & Cost Audit

Used for `/reality-check`, `/cost-audit`, and `/optimize`.

```markdown
## PROJECT AUDIT: [Proposal Name]

### 1. Proposal Summary
[1-2 neutral sentences stating what is being proposed and key stated constraints.]

### 2. Feasibility Verdict
- **Status:** FEASIBLE / PARTIALLY FEASIBLE / NOT FEASIBLE / UNCERTAIN
- **Technical Feasibility:** [0-100] - [reason]
- **Practical Feasibility:** [0-100] - [reason]
- **Cost Efficiency:** [0-100] - [reason]

### 3. Hard Blockers vs. Solvable Constraints
- **Hard Blockers:** [items that prevent success under current terms, or None]
- **Solvable Constraints:** [items requiring trade-offs, tooling, or scope reduction]

### 4. Cost & Resource Breakdown
| Category | One-Time Estimate | Recurring Estimate | Basis / Assumption |
| --- | --- | --- | --- |
| Build / Talent | | | [ESTIMATE / Grade] |
| Infrastructure / APIs | | | [ESTIMATE / Grade] |
| Data / Licensing / Legal | | | [ESTIMATE / Grade] |
| Maintenance / Support | | | [ESTIMATE / Grade] |

### 5. Realistic Timeline
- **MVP / Validation Prototype:** [range + assumptions]
- **Production-Ready:** [range + assumptions]

### 6. Top Failure Risks
- [Risk 1 + trigger mechanism + mitigation]
- [Risk 2 + trigger mechanism + mitigation]

### 7. Better Alternative & Cheapest Validation Step
- **Recommended Alternative:** [specific lower-cost or higher-reliability path]
- **First Validation Test:** [cheapest concrete test before committing major budget]

### 8. Confidence & Runtime Note
- **Overall Confidence:** [0-100] - [why]
- **Execution Mode:** [Parallel subagents | Sequential fallback]
```
