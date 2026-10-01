#!/usr/bin/env python3
from pathlib import Path
import argparse
import re
import sys

parser = argparse.ArgumentParser()
parser.add_argument('--mode', choices=['structure', 'readiness'], default='structure')
parser.add_argument('--root', default='./company-governance')
args = parser.parse_args()
root = Path(args.root).resolve()
errors = []
warnings = []

required = [
    'README.md',
    'governance/information-security-policy.md',
    'governance/risk-methodology.md',
    'governance/risk-treatment-process.md',
    'registers/organization.yaml',
    'registers/risks.yaml',
    'registers/soa.yaml',
    'registers/agents.yaml',
    'registers/document-register.yaml',
    'records/isms-scope.md',
    'records/security-objectives.yaml',
    'records/competence-register.yaml',
    'records/risk-treatment-plan.yaml',
    'records/monitoring-measurement.yaml',
    'records/internal-audit-program.yaml',
    'records/management-review-record.md',
    'records/nonconformity-capa.yaml',
]

for rel in required:
    if not (root / rel).exists():
        errors.append('missing ' + rel)

soa_path = root / 'registers/soa.yaml'
if soa_path.exists():
    text = soa_path.read_text(encoding='utf-8', errors='ignore')
    ids = re.findall(r'control_id:\s*["\']?(A\.[5-8]\.\d+)', text)
    if len(set(ids)) != 93:
        errors.append(f'SoA distinct control IDs={len(set(ids))}, expected 93')

if args.mode == 'readiness':
    for rel in required:
        path = root / rel
        if not path.exists():
            continue
        text = path.read_text(encoding='utf-8', errors='ignore')
        if re.search(r'\b(TBD|TO_BE_CONFIRMED)\b', text):
            warnings.append('placeholder: ' + rel)
    if warnings:
        errors.append('readiness mode: unresolved placeholders exist in required ISMS records')

print('governance_root=' + str(root))
print('status=' + ('FAIL' if errors else 'PASS'))
for item in errors:
    print('ERROR:', item)
for item in warnings:
    print('WARN:', item)
sys.exit(1 if errors else 0)
