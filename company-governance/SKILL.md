---
name: company-governance
description: Mandatory base governance and ISO/IEC 27001 execution skill for company AI agents. Use whenever work affects ISMS scope, source code, infrastructure, production, customer/company data, identity, suppliers, risks, controls, incidents, documented information, evidence, audit, corrective action, or compliance. The skill routes agents through all Clause 4–10 requirements, the SoA and applicable Annex A controls while enforcing human-reserved decisions and evidence-based status.
---

# Company Governance / ISO 27001 Execution

This is the mandatory base skill for operational agents.

## 1. Locate the canonical governance repository

Use the trusted COMPANY_GOVERNANCE_ROOT or an explicitly supplied canonical location. Require governance/, registers/ and records/ and confirm the organization and scope. Never use the Skill source or its bundled template as live company state. If absent or ambiguous, limit work to drafts and report missing bindings.

For AI operations first read [Agent operations](references/agent-operations.md). Use its event routing table to load the relevant specialist skills. Assign the operator, accountable owner, distinct reviewer and escalation path before action. Keep human obligations and machine qualification separate.

For connector selection, platform changes, scheduling, notifications, cross-role work or certification preparation, read [Automation and review](references/automation.md) and load the indicated specialist. Track missing permissions through an assigned task. A scheduled job, delivered notification or generated index alone does not establish successful execution.

## 2. Load the ISO execution model

For ISMS work read only the needed parts of:

- `references/iso27001/clause-registry.yaml` — all 25 Clause 4–10 requirements.
- `references/iso27001/documented-information-register.yaml` — mandatory/conditional documents and records.
- `references/iso27001/annex-a-control-registry.yaml` — all 93 reference controls.
- `references/iso27001/clause-execution-guide.md` — how the Agent executes each clause.
- `references/iso27001/document-control.md` — Clause 7.5 lifecycle.
- `references/workflows/*.md` — establish, operate, evaluate, improve.

Never load all 93 control details unless the task needs them; use progressive disclosure.

## 3. Determine current lifecycle task

- Establish/change ISMS → `establish-isms.md`
- Operate controls/change/risk → `operate-isms.md`
- Measure/audit/review → `evaluate-isms.md`
- Correct/improve → `improve-isms.md`

## 4. Check authority before action

Classify material actions as `AUTONOMOUS`, `AUTONOMOUS_NOTIFY`, `HUMAN_APPROVAL_REQUIRED`, or `PROHIBITED`. If authority is ambiguous, fail closed and escalate.

Reserved human decisions include final ISMS scope/policy approval, material residual-risk acceptance, risk-appetite changes, legal/regulatory/customer breach notification, material destructive production actions, material privileged-access architecture changes, and certification/conformity representations.

For machine actions apply the narrower policy in scripts/agent_policy.py. L0/L1 correspond to AUTONOMOUS, L2 to AUTONOMOUS_NOTIFY, L3 requires a separate approved reviewer within delegated boundaries, L4 remains HUMAN_APPROVAL_REQUIRED. PROHIBITED overrides all approvals. Never use L3 to bypass L4. A missing or failed preflight blocks delegated execution. A positive preflight still requires independent platform enforcement.

## 5. Manage documented information, not just files

When creating/updating an ISMS document or record, apply Clause 7.5 controls: identity/title, owner, version, status, approver where required, date, format, access/classification, change history, retention/disposal, external-origin metadata where relevant. Use templates under `assets/governance-template/`.

## 6. Apply risk → treatment → SoA → evidence chain

Do not start by marking all Annex A controls mandatory. Determine risks, select treatment, derive necessary controls, compare those controls with all 93 Annex A reference controls, record SoA decisions/justifications, implement applicable controls, and define evidence/test criteria.

## 7. Evidence semantics

Only use `PASS`, `FAIL`, `UNKNOWN`, `NOT_TESTED` for control tests. Missing/stale/insufficient evidence = `UNKNOWN`. Never invent residual-risk reduction, approval, competence, audit result, management-review decision, or compliance percentage.

## 8. Keep facts distinct from AI analysis

Every material record should distinguish observed/source facts, AI analysis, proposed decision, approved decision, action, result, and evidence pointer.

## 9. Finish with closure checks

Before closing work verify: required documented information updated, approval captured, native evidence referenced, exception/finding recorded where needed, risk/SoA impact considered, and no unsupported compliance claim made.

Run scripts/validate_governance_repo.py --mode operational --root "$COMPANY_GOVERNANCE_ROOT" for cross-record checks. Keep unresolved gaps visible. File checks alone never establish actual conformity or authorize actions.
