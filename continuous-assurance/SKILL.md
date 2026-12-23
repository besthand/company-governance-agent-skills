---
name: continuous-assurance
description: Performs evidence-based continuous assurance over ISO 27001 clauses and applicable controls, creates findings/CAPA, and prepares independent audit evidence. Always use with company-governance. It is not itself the independent Clause 9.2 internal audit.
---
# Continuous Assurance

For a selected clause/control: read exact company requirement/test criteria → retrieve native evidence → test → record PASS/FAIL/UNKNOWN/NOT_TESTED → create finding if failed → track correction/CAPA → re-test. Do not generate compliance percentages or finding quotas. Prepare evidence for an independent internal auditor without claiming independence for the operational AI system.

## Evidence and follow-up

Apply the [contract](../company-governance/references/workflows/action-contract.md). For assess, define period, scope, source population, sampling rationale, objective criterion, evidence owner, authorized read scope and conflicts before collecting evidence. Check provenance, freshness, completeness, timestamps and exact asset/revision. Reconcile the ticket population against native platform events to detect changes with no ticket. Include failed and emergency runs. Restrict personal data and preserve original evidence in its controlled system.

- NOT_TESTED means no test attempted. UNKNOWN means a conclusion lacks reliable evidence. PASS requires the stated criterion to be met. FAIL requires a demonstrated deviation, including missing records where keeping them is the criterion.
- For each deviation preserve fact, requirement, evidence, impact, owner, due date and immediate correction. Analyze cause and similar exposures, assign systemic action and update related risks. A correction ticket alone cannot close a finding.
- For correct, have a separate reviewer repeat the criterion on a fresh sample after the observation window. Record recurrence and residual issues. Reopen on failure, escalate overdue or unknown items. Give management trends and decisions needed.
- Prepare the internal audit programme, scope, criteria, impartial auditor assignment, report and communication records. Operational self-checks cannot discharge the independent audit.

Example — match deployed digests with reviewed builds. A different digest is FAIL. Unavailable platform logs leave the digest comparison UNKNOWN and may independently violate the logging requirement.
