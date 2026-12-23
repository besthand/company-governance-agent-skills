---
name: secure-development
description: Executes secure software development under the company's ISO 27001 governance. Use for requirements, design, coding, source control, testing, release, test information, outsourced development, change and evidence. Always use with company-governance.
---
# Secure Development

Apply `company-governance`; read related risks/SoA/control entries, especially applicable A.5.8, A.8.4, A.8.8, A.8.25–A.8.33. Work through issue/change → security requirements → design → branch → code → tests/security checks → PR/review → authority gate → deploy → verify → evidence. Never bypass platform gates or self-approve a reserved/high-risk change.

## Execute by stage

Read the base [contract](../company-governance/references/workflows/action-contract.md). Consult A.5.8, A.8.4, A.8.8 and A.8.25–33 against the live SoA. For each stage record the work item, immutable inputs and evidence links. Resolve any extra contractual, legal or risk controls before proceeding.

1. **Develop.** Identify who may access which object and which data leaves each trust boundary. Write acceptance tests for the intended operation and denial cases, including another tenant, missing authorization, malformed data, failure without leaking secrets and log redaction. Document the data flow, assumptions, abuse cases and mitigations. Use a scoped branch and synthetic data in an isolated workspace. Run untrusted builds without production credentials. Pin dependencies, inspect lockfile changes, use approved sources and check licensing and vulnerability findings. Outsourced code requires agreed acceptance criteria and independent review.
2. **Review and merge.** Compare the final diff against the agreed design. Check server-side authorization, input validation, safe data access, secret management and error handling. Run relevant unit, integration, regression, static, dependency and secret checks. Attach native results for this exact revision. Block unresolved findings beyond policy tolerance, disabled jobs or missing reviews. A new commit invalidates the old decision. Use protected merge and record the resulting commit.
3. **Release handoff.** Link build provenance, immutable artifact digest, test environment and migration rehearsal. Verify backward compatibility and an actual recovery path for data changes. No reversible path means stop for a separately controlled migration. Give the operator the target, release criteria, monitoring window and rollback triggers. Never rebuild the artifact during promotion.

Example — an invoice export change needs a test rejecting a different customer's invoice ID. A successful export for the owner alone leaves the authorization requirement unverified. Return the failing test reference to the developer without exporting customer data.
