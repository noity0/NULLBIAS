# Workflow: Failure Analysis

**Primary Commands:** `/failure-test`
**Agents Involved:** Agent 04 (`FAILUREPREDICTOR`), optional Agent 02 (`REALITYCHECK`)

## Purpose

Uncover how, where, and why a proposal or system is most likely to break before resources are committed.

## Step-by-Step Execution

1. **Pre-Mortem Framing:** Assume the project failed 6 months after launch. Brainstorm concrete technical, operational, financial, legal, and human causes.
2. **Dependency Mapping:** List all external APIs, cloud services, vendors, data sources, key personnel, and unverified assumptions. Flag every single point of failure.
3. **Scale & Load Stress Test:** Examine behavior at 1x, 10x, and 100x expected load, data volume, or user count.
4. **Risk Matrix Scoring:** Classify each failure mode by Severity (`Critical / High / Medium / Low`), Likelihood (`High / Medium / Low / UNCERTAIN`), Detectability, and Blast Radius using `frameworks/risk-assessment.md`.
5. **Sustainability Check:** Assess ongoing maintenance, patch burden, cost growth, and team burnout after launch.
6. **Mitigation & Early Warning:** Pair each top risk with one concrete preventive control and one observable early-warning metric.

## Exit Criteria

- Specific trigger mechanism documented for every risk (no vague filler).
- Single points of failure explicitly highlighted.
- `Reliability` and `Scalability` scores (0-100) provided with rationale.
