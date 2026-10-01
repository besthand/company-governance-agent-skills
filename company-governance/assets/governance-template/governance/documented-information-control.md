# Clause 7.5 — Documented Information Control

Every controlled ISMS document/record should have enough metadata to establish identity, currency, ownership and authority. Use native platform metadata when it provides the same assurance.

## Create/update

- unique ID or stable path;
- title/purpose;
- owner;
- version/revision or immutable record ID;
- created/updated/effective date;
- status (`DRAFT`, `APPROVED`, `SUPERSEDED`, `RETIRED` or record-specific status);
- reviewer/approver where adequacy approval is required;
- format/media and classification/access rule;
- change summary/reference.

## Control

- make the current version available where needed;
- prevent unauthorized modification/disclosure/loss;
- control distribution/access/retrieval/use;
- define storage, preservation and readability expectations;
- define retention/disposal where required by business/legal/audit needs;
- identify necessary documents of external origin (laws, contracts, supplier terms, standards, certifications, security advisories) and keep the relied-on version/source traceable;
- prevent unintended use of obsolete/superseded material while retaining it when required.

## Agent rules

AI may draft and update documents, but may not invent approval. When a document requires human approval, leave `approval.status: PENDING` until attributable approval exists. Records should preserve facts separately from AI analysis.