# Example 01: NOT FEASIBLE — Replacing PostgreSQL With a Local JSON File

**Prompt:** `/overmind Replace PostgreSQL with a single local JSON file for our SaaS handling 100,000 concurrent users.`

## VERDICT

**NOT FEASIBLE**

A single local JSON file cannot safely or reliably support 100,000 concurrent users due to lack of ACID transactions, file-locking contention, full-file rewrite overhead, and zero horizontal scaling.

## HONEST EXPLANATION

- `[FACT]` JSON flat files provide no native concurrency control, MVCC, indexing, crash recovery, or row-level locking. Every write typically serializes and rewrites the entire document.
- `[FACT]` Even if all 100,000 concurrent users only generate modest read/write traffic, concurrent writers race to overwrite the file, risking lost updates and partial-write corruption.
- `[ESTIMATE]` A database holding millions of user records in JSON would rapidly exceed comfortable memory/parse latency per request, turning routine lookups into O(n) scans.

## WHAT WORKS

- JSON files work well for **static configuration**, small read-only fixtures, or single-user local desktop tools with rare writes.
- Eliminating unnecessary infrastructure is a good instinct when scale is genuinely tiny.

## WHAT DOES NOT WORK

- Concurrent writes without transactions cause silent data loss or corruption.
- Single-host file storage creates a hard single point of failure with no automatic replication or point-in-time recovery.
- Query latency degrades sharply as dataset size grows without B-tree or hash indexes.

## COST AND RESOURCES

- Switching away from PostgreSQL saves modest hosting fees early `[ESTIMATE]` but introduces severe outage, debugging, and data-recovery costs that dwarf database hosting expenses.

## RELIABILITY

Very poor under concurrent load. A single crash mid-write without atomic temp-file-and-fsync patterns corrupts the entire store; even atomic rename does not solve lost concurrent updates.

## FAILURE RISKS

| Failure Scenario | Trigger Mechanism | Severity | Likelihood | Mitigation |
| --- | --- | --- | --- | --- |
| Silent data loss | Two writers read old state and overwrite each other | Critical | High | Use ACID database (PostgreSQL / SQLite for single-node) |
| Latency collapse | Full-file JSON parse/serialize on every request | High | High | Indexed storage engine |
| Total store corruption | Process crash during unbuffered write | Critical | Medium | WAL / transactional engine + automated backups |

## FUTURE OUTLOOK

- **1 Month:** Works only in low-traffic local testing; breaks immediately under load testing.
- **6 Months:** Emergency rollback to a real database after data corruption incidents.
- **1 Year:** Unsustainable at target scale; full rewrite required.
- **Best Case:** Never reaches production because load testing catches it in week 1.
- **Realistic Case:** Severe write contention and lost updates force migration back to PostgreSQL.
- **Worst Case:** Irreversible user data corruption and customer churn.

## BETTER ALTERNATIVE

Keep **PostgreSQL** (or managed Postgres with connection pooling via PgBouncer). For genuinely small single-node prototypes with low write concurrency, **SQLite in WAL mode** gives zero-ops simplicity with real ACID guarantees.

## REALITY SCORES (Analytical Estimates, Not Measurements)

| Dimension | Score (0-100) | Evidence Grade / Tag | Reason |
| --- | --- | --- | --- |
| Technical Feasibility | 10 | Grade A | Lacks concurrency control, indexing, and crash-safe transactions at target scale |
| Practical Feasibility | 10 | Grade A | Operational corruption risk makes it unshippable for multi-user SaaS |
| Reliability | 10 | Grade A | High likelihood of lost updates and full-file corruption |
| Cost Efficiency | 20 | [ESTIMATE] | Recovery and engineering rework costs vastly exceed Postgres hosting |
| Scalability | 5 | Grade A | Cannot scale beyond a single host and fails under concurrent writes |
| Evidence Strength | 95 | Grade A | Well-established computer science and database systems fundamentals |
| Overall Confidence | 94 | Grade A | Clear structural mismatch between storage primitive and stated workload |

## FINAL JUDGMENT

**Do Not Proceed.** Keep PostgreSQL (with indexing and connection pooling) rather than adopting a flat JSON store for concurrent multi-user traffic.

## CONFIDENCE

- **Confidence:** 94/100 — Grounded in core database concurrency mechanics.
- **Execution Mode:** Sequential fallback in single runtime.
