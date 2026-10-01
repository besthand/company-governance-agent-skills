# Governance repository integration contract

The canonical governance repository should expose, at minimum:

- `governance/information-security-policy.md`
- `governance/risk-methodology.md`
- `governance/authority.md`
- `registers/organization.yaml`
- `registers/assets.yaml`
- `registers/requirements.yaml`
- `registers/risks.yaml`
- `registers/controls.yaml`
- `registers/soa.yaml`
- `registers/agents.yaml`
- `registers/suppliers.yaml`
- `registers/exceptions.yaml`
- `registers/findings.yaml`

The repository is the source of truth for governance state. Agent memory, chat history, local notes, and role-specific skills must not silently become an alternate Risk Register, SoA, approval store, or finding register.

When the canonical repository and an Agent's memory conflict, the canonical repository wins. If a required governance record is missing or ambiguous, report `UNKNOWN` or escalate rather than inventing state.
