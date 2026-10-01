# Annex A Execution Guide

The 93 controls are a reference set used in the risk-treatment completeness check. Every Annex A ID must have an SoA decision, but not every control must be implemented. For each applicable control the Agent must maintain a traceable chain:

`Risk / Requirement → Necessary Control → Annex A comparison → SoA decision → Company requirement → Implementation → Evidence source → Test criteria → Test result → Exception/Finding/Improvement`

## Agent procedure for one control

1. Read the control entry from `annex-a-control-registry.yaml`.
2. Read related risk(s), requirements and current SoA.
3. Confirm applicability. If not applicable, write a defensible justification; absence of implementation alone is not a valid justification.
4. If applicable, define the exact company requirement. Do not copy a generic best practice and call it mandatory.
5. Map implementation to real systems/processes and responsible identity.
6. Define evidence source and test criteria before declaring status.
7. Test using native evidence. Missing evidence → `UNKNOWN`.
8. If failed, create finding/CAPA or exception according to authority.
9. Re-test after remediation and update SoA/risks when implementation or necessity changes.