# Domain Playbook: Financial & Cost Audits

Load these domain checks alongside `agents/realitycheck.md` and `agents/optimizer.md` for `/cost-audit` or any business/budget proposal.

## Mandatory Verification Checklist

1. **Fixed vs. Variable Costs:** Separate one-time build/setup expenses from recurring per-user, per-request, or per-token costs.
2. **Hidden Operational Expenses:** Always check hosting egress, observability/logging volume, payment-processing fees, taxes, refunds, compliance audits, support hours, and developer maintenance time.
3. **Unit Economics:** Does contribution margin stay positive per customer at realistic churn and acquisition costs?
4. **Pricing Verification Rule:** Never present stale or guessed cloud/SaaS prices as exact facts. Mark unverified prices `[ESTIMATE]` and specify what live vendor calculator must be checked.
5. **Sensitivity Check:** Test what happens to total cost if usage spikes 5x, API pricing increases 30%, or revenue takes 2x longer to arrive.
6. **Opportunity Cost:** Compare expected return against simply keeping capital/time in the next-best lower-risk option.
