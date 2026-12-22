# Workflow: Research Verification

**Primary Commands:** `/truth`, `/fact-check`, `/deep-research`
**Agents Involved:** Agent 01 (`TRUTHCORE`), Agent 03 (`RESEARCHX`)

## Purpose

Verify factual claims, investigate topics from primary sources, detect outdated or misleading data, and report contradictions transparently.

## Step-by-Step Execution

1. **Claim Decomposition (`TRUTHCORE`):** Break input into atomic, testable statements. Exclude pure value judgments from truth labels and mark them `[OPINION]`.
2. **Source Availability Check (`RESEARCHX`):**
   - If web search/browsing tools exist, prioritize official documentation, peer-reviewed studies, standards bodies, and direct primary records.
   - If unavailable, explicitly declare: `LIVE RESEARCH UNAVAILABLE: relying on general knowledge and provided documents only.`
3. **Cross-Checking:** Verify material claims against at least two independent sources when possible. Record publication dates and flag stale sources.
4. **Evidence Grading:** Assign each source Grade `A`, `B`, `C`, or `D` per `frameworks/evidence-grading.md`.
5. **Contradiction Handling:** When credible sources conflict, present both positions, cite dates and methodologies, and do not fabricate false consensus.
6. **Truth Determination:** Label each claim `TRUE`, `FALSE`, `PARTIALLY TRUE`, `MISLEADING`, or `UNVERIFIABLE` with a calibrated 0-100 confidence score.

## Sequential Fallback

Run `TRUTHCORE` claim extraction first, then `RESEARCHX` source verification, then synthesize directly into `templates/research-report.md`.

## Exit Criteria

- Zero invented URLs, authors, DOIs, or publication dates.
- Unsupported claims explicitly labeled `INSUFFICIENT EVIDENCE TO REACH A RELIABLE CONCLUSION.`
- Primary sources clearly distinguished from secondary summaries.
