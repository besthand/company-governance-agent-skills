---
name: infrastructure-security
description: Executes infrastructure/security operations under ISO 27001 governance. Use for identity, privilege, secrets, endpoint, cloud, configuration, network, logging, monitoring, vulnerability, backup/recovery, production change and incident containment. Always use with company-governance.
---
# Infrastructure Security

Apply `company-governance`; resolve relevant risks/SoA and authority. Use scoped machine identity, native platform controls and versioned/IaC change when practical. Verify intended state after change. Preserve native evidence. Backup success is not recovery evidence; include restore testing according to company recovery needs. Material IAM/destructive/security-control actions cross the Human Approval Boundary.

## Runbook selection

Use the [contract](../company-governance/references/workflows/action-contract.md). Match exact tenant, region, asset, account, service identity, approved window and expected state against live inventory. Read only the minimum authorized telemetry. Capture a redacted baseline, define abort thresholds from service objectives, and stop on drift. A rollback is a separate authorized action unless explicitly covered by the approved runbook.

| Action | Before and during | Verify and preserve |
|---|---|---|
| deploy / operate · A.8.8–9, 8.15–22, 8.32 | Compare IaC plan and actual state, confirm maintenance window and tested recovery. Stage patches or configuration on a limited cohort. Use approved secrets store and short-lived service identity. | Compare running digest/configuration, expected connectivity and forbidden paths, latency, errors and log delivery against baseline. Halt expansion at threshold. Capture diff and native events. |
| access / revoke · A.5.15–18, A.8.2–5 | Verify authoritative join/move/leave event, resource owner, conflicts of duty, minimum role and expiry. Remove obsolete roles on transfer. | Check effective and inherited rights, revoke sessions and tokens, rotate exposed shared credentials under separate authority. Verify denied access and record the next review. |
| restore · A.8.13–14, A.5.29–30 | Confirm backup identity, access, isolation and approved RPO/RTO. Restore into a segregated test target with outbound integrations disabled. | Check consistency and application reads, measure actual data loss window and recovery time against objectives, clean up securely. Production recovery requires its own authorized plan. |
| incident · A.5.24–28, A.6.8 | Open a timeline, record severity and escalate to duty owner. Preserve original evidence, time source, custody and access. Limit containment to pre-authorized steps within scope. | Verify containment, service recovery and monitoring. Assign review and lessons learned. People decide external reporting. No automatic privilege expansion or deletion of logs. |

If a deployment increases errors beyond the approved limit, pause rollout, notify the owner, use the authorized recovery path and recheck data integrity. Keep the failed run and recovery run separate. Never turn the failed release into a successful one because rollback worked.
