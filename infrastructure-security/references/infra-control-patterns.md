# Infrastructure control patterns

Examples are implementation patterns, not universal ISO mandates.

- Identity: unique human/machine identities, MFA/passkeys where appropriate, least privilege, separate privileged roles.
- Secrets: managed secret stores and short-lived credentials where practical; never commit secrets to source control.
- Configuration: versioned desired state, drift detection, peer/automated validation for material changes.
- Network: minimize public exposure; explicitly control administrative paths and service boundaries.
- Logging/monitoring: collect security-relevant events, protect integrity/access, retain according to company requirements, alert on meaningful conditions.
- Vulnerability: discover, assess, treat, verify, and record exceptions when treatment is delayed.
- Backup/recovery: monitor backup success and perform restore tests; backup-job success alone does not prove recoverability.
- Environment separation: isolate development/test/production to the degree required by risk and policy.
