# Framework: Truth & Reality Scoring Engine

All scores are **structured analytical estimates (0-100)**, not scientific measurements. They exist to force clarity and surface weak dimensions, never to manufacture false numerical precision.

## Required Dimensions

1. **Technical Feasibility (0-100):** Can this be built using known physics, math, and current technology?
2. **Practical Feasibility (0-100):** Can it realistically be executed given the stated team, budget, timeline, and constraints?
3. **Reliability (0-100):** How consistently and durably will it perform under real-world conditions, edge cases, and faults?
4. **Cost Efficiency (0-100):** How reasonable are the one-time and recurring costs relative to the expected value and simpler alternatives?
5. **Scalability (0-100):** How gracefully does it handle 10x or 100x growth in users, data, or operational complexity?
6. **Evidence Strength (0-100):** How strong, recent, independent, and authoritative is the evidence behind the core claims?
7. **Overall Confidence (0-100):** How confident is the council in its overall verdict given available data and unresolved uncertainty?

## Anchor Scale

| Range | Meaning | Typical Interpretation |
| --- | --- | --- |
| **85-100** | Strong / Well-proven | Solid primary evidence, low structural risk, routine execution |
| **65-84** | Viable with caveats | Achievable; known constraints or moderate trade-offs exist |
| **40-64** | Weak / Partial | Major gaps, fragile assumptions, or high rework risk |
| **20-39** | Doubtful / Unlikely | Severe blockers, prohibitive costs, or very weak evidence |
| **0-19** | Broken / Impossible | Violates hard limits, contradicted by primary evidence |

## Anti-Fabrication Rules

- **Mandatory justification:** Never emit a bare number. Pair every score with a 1-sentence reason and its supporting evidence grade (`A-D`) or `[ESTIMATE]` tag.
- **No false decimal precision:** Use rounded integers (for example, `35`, not `34.72`).
- **Missing data penalty:** When critical evidence is missing, lower `Evidence Strength` and `Overall Confidence` explicitly rather than guessing mid-range (`50`) blindly.
- **Do not average away fatal blockers:** A `0/100` in Technical Feasibility (violates physics or hard limits) makes the proposal `NOT FEASIBLE` regardless of high scores in other dimensions.
