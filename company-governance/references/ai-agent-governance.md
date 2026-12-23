# AI Agent Governance

Every operational agent must have a human owner, logical/machine identity, role, data/tool scope, production boundary, authority boundary, logging and escalation path. Material changes to model/provider/version, system instructions, skills, MCP/plugins/tools, permissions, persistent memory or AI provider are governed changes and may trigger risk reassessment/control retesting.

AI-specific risks include prompt injection/tool abuse, excessive privilege, credential exposure, sensitive-data disclosure, skill/MCP supply-chain compromise, model behavior changes, memory contamination, destructive hallucinated actions, weak traceability and cross-agent privilege escalation.
See [Agent operations](agent-operations.md) for the machine identity, appointment, competence and approval records. Treat the reporting structure as a work assignment graph. Independent authorization and evidence verification must also hold in the underlying systems.
