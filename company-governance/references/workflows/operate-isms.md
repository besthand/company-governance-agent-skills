# Operate ISMS Workflow

For daily/recurring work:

1. Receive change/event/risk/control/supplier/task.
2. Resolve scope + relevant requirements + authority.
3. Determine whether risk reassessment is required.
4. Apply operational criteria (8.1) and applicable Annex A controls.
5. Execute via native platform controls; preserve evidence pointers.
6. For significant changes, run 6.3 planned-change record and update risk/SoA if needed.
7. Perform 8.2 reassessment at planned intervals or significant change.
8. Implement/track 8.3 treatment results and residual-risk decisions.
9. Incidents, exceptions, supplier changes and vulnerabilities update relevant records instead of remaining in chat history.

## Delegated operations

Read ../agent-operations.md before any machine action. Resolve the event to a specialist Skill, verify scope and the current machine identity, then require both the offline preflight and the independent platform decision. Use immutable operation references and prevent repeat execution in the gateway. Reconcile intended and observed state with a separate read. On partial failure stop dependent actions, notify the designated backup and preserve the event for reconciliation. Enforce emergency isolation independently of the affected agent.
