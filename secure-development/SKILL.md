---
name: secure-development
description: Secure software-development skill for company Developer and application-security agents. Use when planning, implementing, reviewing, testing, merging, releasing, or modifying software that falls inside the company governance scope. Applies company security requirements through normal issue, branch, pull-request, CI/CD, testing, change, and evidence workflows. Always use together with company-governance.
---

# Secure Development

Always apply `company-governance` first and read the canonical secure-development/change rules for the repository or product being changed.

## Workflow

1. Link work to a requirement, issue, incident, finding, risk treatment, or approved maintenance task.
2. Identify data sensitivity, privilege boundary, external exposure, authentication/authorization impact, and material security requirements.
3. Use an isolated branch/workspace and the agent's own identity.
4. Implement the smallest change that satisfies the requirement.
5. Run the project's required tests and security checks.
6. Do not bypass branch protection, secret scanning, required review, CI gates, or environment separation.
7. For material/high-risk changes, prepare the risk/rollback/verification information required by the authority model.
8. Merge/deploy only through the approved path and authority level.
9. Preserve native evidence: issue, commit, PR, test/security results, approval, deployment, and verification.

## Security checks

Use project-appropriate controls rather than hard-coding a vendor. Common checks include unit/integration tests, SAST, dependency/SCA checks, secret scanning, IaC checks, security tests, and test-data controls.

A passing CI pipeline is evidence only for the tests it actually performed; do not generalize it to overall compliance.

Read `references/secure-sdlc.md` for control intent and exception handling.
