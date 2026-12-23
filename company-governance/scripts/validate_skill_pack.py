#!/usr/bin/env python3
from pathlib import Path
import re,sys
root=Path(__file__).resolve().parents[2]
errors=[]
# 5 skill files
for d in ['company-governance','ai-ciso-governance','secure-development','infrastructure-security','continuous-assurance']:
    p=root/d/'SKILL.md'
    if not p.exists(): errors.append(f'missing {p}')
# 25 clause entries
ct=(root/'company-governance/references/iso27001/clause-registry.yaml').read_text()
clauses=re.findall(r'^  - clause: "([0-9.]+)"',ct,re.M)
if len(clauses)!=25 or len(set(clauses))!=25: errors.append(f'clause registry count={len(clauses)}, expected 25')
# 93 controls
at=(root/'company-governance/references/iso27001/annex-a-control-registry.yaml').read_text()
ids=re.findall(r'^  - id: "(A\.[5-8]\.\d+)"',at,re.M)
if len(ids)!=93 or len(set(ids))!=93: errors.append(f'annex controls count={len(ids)}, expected 93')
expected=[f'A.5.{i}' for i in range(1,38)]+[f'A.6.{i}' for i in range(1,9)]+[f'A.7.{i}' for i in range(1,15)]+[f'A.8.{i}' for i in range(1,35)]
if set(ids)!=set(expected): errors.append('Annex A ID set mismatch')
catalog=(root/'company-governance/assets/governance-template/registers/control-catalog.yaml').read_text()
if not catalog.startswith('document_control:') or catalog.partition('\nversion: ')[2].strip() != at.removeprefix('version: ').strip():
    errors.append('control catalog differs from Annex A registry')
if at.count('    human_approval_trigger:') != 93:
    errors.append('incomplete approval triggers')
# 16 documented info entries
di=(root/'company-governance/references/iso27001/documented-information-register.yaml').read_text()
dids=re.findall(r'^  - id: "(DI-\d+)"',di,re.M)
if len(dids)!=16: errors.append(f'documented info entries={len(dids)}, expected 16')
for extra in ['internal-audit-plan.md','internal-audit-report.md','management-review-record.md','monitoring-measurement.yaml']:
    if not (root/'company-governance/assets/governance-template/records'/extra).exists(): errors.append('missing '+extra)
# SoA template 93
soa=(root/'company-governance/assets/governance-template/registers/soa.yaml').read_text()
soids=re.findall(r'^  - control_id: "(A\.[5-8]\.\d+)"',soa,re.M)
if len(soids)!=93 or set(soids)!=set(expected): errors.append('SoA template must contain all 93 control IDs')
# templates exist for clause registry refs
for m in re.finditer(r'template: "records/([^"]+)"',ct):
    if not (root/'company-governance/assets/governance-template/records'/m.group(1)).exists(): errors.append('missing record template '+m.group(1))
print('FAIL' if errors else 'PASS')
for e in errors: print('ERROR:',e)
if not errors: print('clauses=25 controls=93 catalog=93 documented_information=16 soa=93')
sys.exit(1 if errors else 0)
