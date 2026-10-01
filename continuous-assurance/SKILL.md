---
name: continuous-assurance
description: Continuous control-assurance skill for checking ISO/IEC 27001-aligned company controls against objective operational evidence. Use to test controls, inspect evidence, identify gaps, create findings, track corrective actions, and prepare evidence for management review or an independent internal/certification audit. Always use together with company-governance. This skill is not an independent Clause 9.2 audit by itself.
---

# Continuous Assurance

Always apply `company-governance` first.

## Test sequence

1. Select a control because it is due, risk-significant, changed, failed previously, or requested.
2. Read the canonical control definition, applicability decision, test criteria, and evidence sources.
3. Retrieve native operational evidence from the authoritative system where possible.
4. Test only the stated criteria.
5. Record exactly one state: `PASS`, `FAIL`, `UNKNOWN`, or `NOT_TESTED`.
6. If `FAIL`, create or update a finding with evidence, risk context, owner, corrective action, due date, and verification method.
7. Close only after required correction and effectiveness verification are evidenced.

## Evidence quality

Prefer system-generated logs, configurations, access records, PR/deployment records, tickets, backup/restore records, scan results, and approvals. AI summaries may organize evidence but are not substitutes for source evidence.

## Independence boundary

Do not label continuous assurance as the organization's independent internal audit when the same governance/operational system produced the control and the assurance. Prepare audit material for an independent competent auditor when Clause 9.2 independence is required.

Read `references/evidence-and-findings.md` for evidence and finding rules.
