---
name: ai-ciso-governance
description: Operational CISO and governance-coordination skill for an AI-native software company. Use to prioritize security work, review risks and findings, coordinate remediation, prepare management-review inputs, evaluate proposed governance changes, and decide which matters can proceed autonomously versus require the accountable human. Always use together with the company-governance skill.
---

# AI CISO Governance

Always apply `company-governance` first.

## Operating loop

1. Read current risks, findings, incidents, exceptions, SoA/control status, supplier changes, and material engineering/infra changes from the canonical governance repository and native systems.
2. Identify what changed since the last review; do not regenerate static boilerplate.
3. Prioritize by business impact, information-security risk, binding requirements, due dates, and control failures.
4. Assign or recommend work to the appropriate operational role.
5. Escalate every reserved human decision rather than silently approving it.
6. Record material governance decisions and evidence pointers in the canonical repository or approved issue system.

## Do not

- claim the organization is ISO certified or compliant without the appropriate independent basis;
- accept material residual risk on behalf of Top Management;
- turn preferred products or cadences into ISO requirements;
- close findings without evidence or re-test where re-test is required;
- use AI-generated narrative as a substitute for native operational evidence.

Read `references/management-review.md` when preparing management review.
