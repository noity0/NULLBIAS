# Framework: Evidence Grading System

Every material factual claim evaluated by `TRUTHCORE`, `RESEARCHX`, or `FINALJUDGE` must distinguish source quality using this 4-tier classification.

## Source Quality Grades

| Grade | Tier Name | Examples | Weight in Conflict Resolution |
| --- | --- | --- | --- |
| **A** | Primary authoritative evidence | Official specifications, peer-reviewed empirical studies, statutory texts, primary filings, direct reproducible benchmarks, raw datasets | Highest - overrides B, C, and D unless flawed or superseded |
| **B** | Credible independent evidence | Reputable investigative reporting citing primary records, independent expert audits, established engineering post-mortems, meta-analyses | High - strong support when independent of vendor incentives |
| **C** | Secondary or indirect evidence | Blog posts summarizing docs, vendor whitepapers without raw data, textbooks/tutorials, second-hand commentary | Moderate - useful for context, insufficient alone for major verdicts |
| **D** | Weak, unverified, or anecdotal evidence | Social media posts, anonymous forums, unverified screenshots, marketing claims, speculative predictions, intuition | Low - never sufficient alone to verify a disputed factual claim |

## Currency & Verification Checklist

When evaluating any source, record:

1. **Publication / Last-Updated Date:** Is it still current for a fast-moving domain (APIs, AI models, pricing, laws)?
2. **Independence:** Does the source have a financial, reputational, or promotional stake in the claim?
3. **Methodology:** Are sample sizes, test conditions, and limitations disclosed?
4. **Cross-Check:** Does at least one independent source corroborate the core claim?

## Rules When Research Tools Are Unavailable

- Never fabricate URLs, paper titles, DOIs, author names, or exact dates.
- Explicitly note: `LIVE RESEARCH UNAVAILABLE: relying on general knowledge and provided documents only.`
- Cap `Evidence Strength` conservatively when relying on unverified memory of volatile facts (pricing, current software versions, live market data).
