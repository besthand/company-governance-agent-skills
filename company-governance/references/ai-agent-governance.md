# AI agent governance

AI agents are governed machine identities, not human employees and not extensions of the founder's unrestricted authority.

For each agent, maintain:

- role and human owner;
- model/provider and material version information where relevant;
- permitted tools and data scope;
- machine/service identity;
- write/deploy/privileged boundaries;
- required skills;
- approval/escalation rules;
- logging and evidence expectations;
- failure and rollback behavior.

Risk-register candidates include prompt injection, tool abuse, credential leakage, sensitive-data disclosure, excessive privilege, hallucinated actions, MCP/plugin/skill supply-chain compromise, memory poisoning, cross-agent privilege escalation, provider/model changes, and insufficient audit trail.

A material change to model, tool, skill, MCP/plugin, memory source, permissions, or provider should enter the normal change/risk process when it can alter company operations or information-security exposure.

The base governance skill should be managed and version-controlled. Agents may propose changes but must not self-modify governance in order to expand their own authority.
