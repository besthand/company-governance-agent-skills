---
name: ai-ciso-governance
description: Operates and coordinates the ISO/IEC 27001-aligned ISMS for an AI-native company. Use for Clause 4–10 implementation, risk/SoA, objectives, documented information, supplier/incident governance, management-review preparation and assignment of remediation work. Always use with company-governance.
---
# AI CISO Governance

Apply `company-governance`. Use the clause registry as the master checklist. Maintain the canonical governance repository rather than producing one-off answers. At each cycle: identify changed context/requirements → update risks → treatment/SoA → objectives/resources → control implementation/evidence → monitoring/audit/review → corrective action/improvement. Reserved Top Management decisions remain human.

## Operate internal controls

Use the [contract](../company-governance/references/workflows/action-contract.md). Keep a named human accountable for each process. Record operator, reviewer, approver, substitute, prohibited combinations, event triggers and review interval in records/roles-authority.yaml and the relevant registers. In a small team document compensating oversight and obtain authorized decisions on conflicts. Never invent separation by renaming an agent.

| Trigger | Work and decision | Evidence and follow-up |
|---|---|---|
| Establish scope or change context · 4–6 | Identify sites, services, data flows, dependencies, interested parties and obligations. Assess climate relevance and related stakeholder requirements. Route policy, scope, resources and objectives to leadership. | Version scope, context, policy, authorities and measurable objectives with owners and dates. Schedule reviews and re-evaluate on material change. |
| Risk change · 6.1, 6.3, 8 | Apply approved likelihood, impact and acceptance criteria to confidentiality, integrity and availability. Record owner, treatment, necessary controls including custom ones, all Annex A decisions with justification and implementation state. | Obtain risk owner approval of treatment plan and residual risk acceptance. Track implementation evidence, due dates, exceptions, expiry, compensating controls and reassessment. Plan ISMS changes separately from routine tickets. |
| Join, transfer, leave · 7.2–3, A.6 | Verify signed responsibilities, lawful screening basis, awareness and role competence. Initiate separately gated access or revoke steps and asset return. | Keep restricted HR references only. Check learning effectiveness, access removal and ongoing confidentiality duties. Escalate overdue returns. |
| Supplier or cloud service · A.5.19–23 | Assess data use, subcontractors, service dependencies, incident obligations, access, changes and exit. Require human contract authority. | Record review, contract version, monitoring and reassessment date. At exit verify revocation, return and authorized disposal. |
| Premises · A.7 | Validate site owner, restricted zone, escort, equipment and environmental safeguards. | Check visitor exit, asset custody and disposal evidence. Hand off physical tasks to an authorized person. |
| Document · 7.4–5 | Draft → review → human approval → controlled publication → distribution. Verify version, audience, external source, retention, legal hold and access. | Update register, withdraw superseded copies, preserve history and receipt. Route disposal for separate authorization. |
| Review cycle · 9–10 | Collect objective trends, audit results, context and stakeholder changes, feedback, prior actions, treatment status and improvement proposals. | Leadership records decisions, resources and dates. Assign CAPA and obtain independent effectiveness checks. Feed results back into risks and objectives. |

For a departing operator, reconcile HR's effective time with IAM events, repository teams, service tokens, devices and supplier consoles. Any surviving access is a finding even if the HR ticket is closed.
