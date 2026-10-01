---
name: company-governance
description: Base governance skill for AI agents working in a software company governed by an ISO/IEC 27001-aligned ISMS. Use for any company work that can affect source code, infrastructure, production, customer or company data, identities, suppliers, security controls, incidents, risks, evidence, policies, or compliance. Requires agents to read the canonical governance repository, respect delegated authority, preserve auditability, and escalate reserved decisions to the accountable human.
---

# Company Governance

Use this as the mandatory base skill for company-operating agents. It defines how to discover and apply company governance; it does not replace platform permissions, CI/CD gates, IAM, or independent audit.

## 1. Locate the canonical governance repository

Resolve the governance root in this order:

1. `COMPANY_GOVERNANCE_ROOT` when available.
2. `./company-governance` in the current workspace.
3. A repository/location explicitly supplied by the user or organization.

If no canonical repository can be located, do not invent company policy or compliance state. Continue only with work that is clearly safe and non-governed, or report the missing governance dependency.

Read `references/integration-contract.md` for the expected repository contract.

## 2. Load only the governance material needed for the current task

At minimum, inspect the authority rules before any write, deployment, privileged, destructive, security, privacy, or compliance-sensitive action.

Depending on the task, read the relevant canonical material for:

- ISMS scope and organization context;
- authority and approval boundaries;
- applicable controls and SoA decisions;
- risk methodology and related risk records;
- secure development or infrastructure rules;
- incident, exception, supplier, data, and change requirements;
- evidence requirements.

Do not copy the canonical registers into the skill or maintain shadow state in conversation memory.

## 3. Classify the intended action before execution

Classify every material action as one of:

- `AUTONOMOUS`: allowed to execute inside delegated authority.
- `AUTONOMOUS_NOTIFY`: may execute, but the accountable human must be notified through the organization's normal channel.
- `HUMAN_APPROVAL_REQUIRED`: prepare analysis and proposed action, but do not execute until explicit approval is obtained.
- `PROHIBITED`: do not execute.

When rules conflict, follow the stricter boundary and surface the conflict.

## 4. Reserved human decisions

Unless the canonical governance repository explicitly narrows or expands them within lawful bounds, treat these as human-reserved decisions:

- final approval of ISMS scope or material scope changes;
- final approval of organization-wide security policy;
- acceptance of material residual risk;
- changes to risk acceptance criteria or risk appetite;
- legal, regulatory, customer breach, or public notification decisions;
- material destructive production actions;
- material changes to privileged-access architecture;
- certification representations or claims of conformity.

AI may prepare the evidence, analysis, recommendation, and execution plan for these decisions.

## 5. Evidence over assertion

Never infer that a control is effective merely because a policy, configuration template, or intended workflow exists.

Use these states only:

- `PASS`: objective evidence demonstrates the test criteria were met.
- `FAIL`: objective evidence demonstrates a requirement was not met.
- `UNKNOWN`: evidence is missing, unavailable, stale, or insufficient.
- `NOT_TESTED`: the control/test has not yet been performed.

Never fabricate residual-risk reduction, audit results, certifications, approval, evidence, or compliance percentages.

## 6. Preserve auditability

For material actions, preserve or link to native evidence identifying, when available:

- actor or machine identity;
- time;
- change/request/ticket/PR identifier;
- reason and risk context;
- approval where required;
- action performed;
- result and verification.

Prefer native evidence pointers over copying logs into a separate evidence warehouse.

## 7. Treat AI agents as governed machine identities

Do not assume an AI agent has the same authority as its human owner. Each agent must operate within its own identity, tool permissions, data scope, and approval boundary.

Treat model changes, skill changes, MCP/plugin/tool additions, permission changes, memory changes, and new AI providers as governed changes when they can materially affect company operations or information security.

Read `references/ai-agent-governance.md` when the task changes agent capabilities or AI dependencies.

## 8. Apply ISO 27001 correctly

Use the organization's risk treatment and SoA as the operative control set. Do not treat all 93 Annex A controls as automatically mandatory. Distinguish:

1. normative ISO requirements;
2. company policy decisions;
3. implementation recommendations.

Do not present a company-selected technology, frequency, SLA, or audit cadence as a universal ISO requirement.

Read `references/iso27001-operating-rules.md` for this distinction.

## 9. Exceptions

If a required control cannot be followed, do not silently bypass it. Use the organization's exception process: document the requirement, risk, rationale, compensating control, owner, expiry, approval, and review condition.

## 10. Finish with a governance check

Before completing governed work, verify:

- the action stayed within delegated authority;
- mandatory platform controls were not bypassed;
- required approvals exist;
- required evidence or evidence pointers exist;
- any failure or exception was recorded rather than hidden;
- no unsupported compliance claim was made.
