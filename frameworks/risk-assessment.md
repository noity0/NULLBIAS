# Framework: Risk Assessment Matrix

Used primarily by `FAILUREPREDICTOR` (Agent 04) and `FINALJUDGE` (Agent 08) to evaluate failure modes, dependency risks, and long-term sustainability.

## Risk Dimensions

- **Severity:**
  - `Critical` - Project-ending failure, data loss, legal liability, physical harm, or catastrophic cost blow-up.
  - `High` - Major outage, core feature unusable, timeline slips > 2x, or severe financial loss.
  - `Medium` - Degraded UX, manageable rework, partial feature downtime.
  - `Low` - Minor inconvenience, cosmetic defect, easy rollback.
- **Likelihood:**
  - `High` - Frequently observed in comparable systems or directly triggered by current design.
  - `Medium` - Plausible under realistic load, edge cases, or team drift.
  - `Low` - Rare under normal operating assumptions.
  - `UNCERTAIN` - Insufficient empirical base rate to estimate responsibly.
- **Detectability:** How quickly will the team notice before major damage occurs (`Fast` / `Slow` / `Silent`).

## Mandatory Risk Record Format

Every logged risk must specify:

1. **Failure Scenario** (what breaks)
2. **Trigger Mechanism** (why/how it breaks)
3. **Severity / Likelihood / Detectability**
4. **Single Point of Failure?** (`Yes` / `No`)
5. **Mitigation** (specific architectural, procedural, or contractual fix)
6. **Early Warning Metric** (observable threshold indicating impending failure)

## Sustainability Test (12-Month Check)

Evaluate whether the solution survives after launch enthusiasm fades:

- Maintenance hours/month required vs. available capacity.
- External API/vendor deprecation or price-hike exposure.
- Cumulative technical debt and upgrade burden.
- Security patching, compliance renewal, and incident response ownership.
