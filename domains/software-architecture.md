# Domain Playbook: Software Architecture & Engineering

Load these domain checks alongside `agents/realitycheck.md` and `agents/failurepredictor.md` when evaluating technical architectures, infrastructure migrations, or AI engineering systems.

## Mandatory Verification Checklist

1. **Concurrency & State:** Where does mutable state live? What happens with two simultaneous writes, race conditions, or process crashes mid-write?
2. **Complexity vs. Scale:** Is the team adopting distributed systems, microservices, or custom engines before hitting a proven single-node bottleneck?
3. **Failure Domains & Recovery:** What is the single point of failure? Are backups tested? What is the rollback plan and realistic RTO/RPO?
4. **Latency & Egress Budgets:** Check serialization overhead, cold starts, database N+1 queries, external API rate limits, and outbound bandwidth fees.
5. **Security & Secrets:** Authentication boundary, least-privilege IAM, secret rotation, input validation, and dependency supply-chain risk.
6. **Observability:** Can an on-call engineer detect a silent failure inside 5 minutes using logs, metrics, or alerts?
7. **Maintenance Ownership:** Who patches CVEs, upgrades runtimes, and fixes broken migrations 12 months after launch?
