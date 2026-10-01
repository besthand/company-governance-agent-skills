#!/usr/bin/env python3
from pathlib import Path
import os,re,argparse,sys
ap=argparse.ArgumentParser(); ap.add_argument('--mode',choices=['structure','readiness'],default='structure'); args=ap.parse_args()
root=Path(os.environ.get('COMPANY_GOVERNANCE_ROOT','./company-governance')).resolve(); errors=[]; warnings=[]
required=['README.md','governance/information-security-policy.md','governance/risk-methodology.md','governance/risk-treatment-process.md','registers/organization.yaml','registers/risks.yaml','registers/soa.yaml','registers/agents.yaml','registers/document-register.yaml','records/isms-scope.md','records/security-objectives.yaml','records/competence-register.yaml','records/risk-treatment-plan.yaml','records/monitoring-measurement.yaml','records/internal-audit-program.yaml','records/management-review-record.md','records/nonconformity-capa.yaml']
for r in required:
    if not (root/r).exists(): errors.append('missing '+r)
if (root/'registers/soa.yaml').exists():
    txt=(root/'registers/soa.yaml').read_text(errors='ignore'); ids=re.findall(r'control_id:\s*["\']?(A\.[5-8]\.\d+)',txt)
    if len(set(ids))!=93: errors.append(f'SoA distinct control IDs={len(set(ids))}, expected 93')
if args.mode=='readiness':
    for p in root.rglob('*'):
        if p.is_file() and p.suffix.lower() in {'.md','.yaml','.yml','.json'}:
            txt=p.read_text(errors='ignore')
            if re.search(r'\b(TBD|TO_BE_CONFIRMED)\b',txt): warnings.append('placeholder: '+str(p.relative_to(root)))
    if warnings: errors.append('readiness mode: unresolved placeholders exist')
print('governance_root='+str(root)); print('status=' + ('FAIL' if errors else 'PASS'))
for e in errors: print('ERROR:',e)
for w in warnings[:50]: print('WARN:',w)
sys.exit(1 if errors else 0)
