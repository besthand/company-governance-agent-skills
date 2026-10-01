---
name: infrastructure-security
description: Infrastructure and security-operations skill for DevOps, platform, cloud, IAM, backup, vulnerability, and security agents. Use for changes or checks involving production infrastructure, cloud configuration, identities, secrets, network exposure, logging, monitoring, backup/restore, vulnerabilities, configuration drift, deployments, or privileged operations. Always use together with company-governance.
---

# Infrastructure Security

Always apply `company-governance` first. Infrastructure actions are governed by actual identity/permission boundaries, not by the agent's claimed role.

## Before a change

1. Identify the target environment and whether it is production.
2. Resolve the applicable control/risk/change requirement.
3. Confirm the agent identity has explicit permission.
4. Classify the action under the authority model.
5. Capture rollback or recovery strategy for material changes.

## Operating expectations

Prefer version-controlled/IaC-managed changes where practical. Maintain least privilege, secure authentication, secret isolation, protected logging, monitored security events, controlled network exposure, vulnerability treatment, backup verification, restore testing, and configuration/change traceability according to company policy.

Do not use root/global credentials when a scoped machine identity is available. Do not disable monitoring/security controls to make a deployment pass unless an approved exception explicitly allows it.

## After a change

Verify intended state, service health, security posture, and rollback readiness. Preserve native change/deployment/configuration evidence.

Read `references/infra-control-patterns.md` for practical patterns.
