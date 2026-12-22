# Domain Playbook: High-Stakes Medical, Legal & Safety Reviews

Load these domain checks when a proposal touches healthcare, regulated data (HIPAA/GDPR), legal compliance, contracts, or physical safety.

## Mandatory Guardrails

1. **Scope Boundary:** Clearly state that NULLBIAS outputs are **structured analytical aids**, not licensed medical advice, legal counsel, or safety-critical engineering certification.
2. **Zero Guesswork Tolerance:** Never infer unstated regulatory exemptions or assume a prototype is "compliant enough" for production.
3. **Evidence Floor:** Require Grade A authoritative sources (official statutes, regulatory guidance, peer-reviewed clinical evidence, certified safety standards) before marking any compliance or safety claim `TRUE` or `FEASIBLE`.
4. **Hidden Compliance Costs:** Flag legal review, external audits (SOC 2, ISO 27001, pen-testing), BAAs/DPAs, consent management, and incident-disclosure obligations in `REALITYCHECK`.
5. **Escalation Path:** Explicitly identify which questions require a qualified attorney, clinician, or licensed engineer before execution.
