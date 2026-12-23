#!/usr/bin/env python3
from pathlib import Path
import argparse
import re
import sys

from governance_data import ANNEX, index, read, require
from operational import check_operations

parser = argparse.ArgumentParser()
parser.add_argument('--mode', choices=['structure', 'readiness', 'operational'], default='structure')
parser.add_argument('--root', default='./company-governance')
args = parser.parse_args()
root = Path(args.root).absolute()
errors = []
warnings = []
if root.is_symlink():
    parser.error("symlink root not allowed")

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
    if not (root / rel).is_file():
        errors.append('missing ' + rel)

readiness_paths = []
if args.mode != 'structure':
    # Structure requirements are a minimum, not the set of live ISMS records.
    # Present topic policies are in scope; absent, unselected topics are optional.
    # Instructional README files and assets/templates outside these live-state
    # directories are not organization decisions or evidence.
    for directory in ['governance', 'registers', 'records']:
        directory_path = root / directory
        if directory_path.is_symlink():
            errors.append('symlink not allowed in live ISMS state: ' + directory)
            continue
        # rglob does not descend into directory symlinks. Reject them explicitly
        # rather than silently omitting records, and never open file symlinks.
        for path in sorted(directory_path.rglob('*')):
            if path.is_symlink():
                errors.append('symlink not allowed in live ISMS state: ' + path.relative_to(root).as_posix())
                continue
            if not path.is_file() or path.suffix.lower() not in {'.md', '.yaml', '.yml'}:
                continue
            if path.name.lower() == 'readme.md':
                continue
            readiness_paths.append(path)

soa_path = root / 'registers/soa.yaml'
# In readiness mode, only read a SoA admitted by the no-symlink traversal.
if soa_path.is_file() and (args.mode == 'structure' or soa_path in readiness_paths):
    try:
        rows = read(root, "registers/soa.yaml").get("soa")
        require(index(rows, "control_id").keys() == ANNEX, "SoA Annex A ID set mismatch")
    except (ValueError, OSError) as exc:
        errors.append(str(exc))

if args.mode != 'structure':
    for path in readiness_paths:
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            errors.append(f"unreadable: {path.relative_to(root)}")
            continue
        if re.search(r'\b(TBD|TO_BE_CONFIRMED)\b', text):
            warnings.append('placeholder: ' + path.relative_to(root).as_posix())
    if warnings:
        errors.append('readiness mode: unresolved placeholders exist in live ISMS documents or records')

if args.mode == 'operational' and not errors:
    try:
        errors.extend(check_operations(root))
    except (ValueError, TypeError, OSError, AttributeError, OverflowError) as exc:
        errors.append(f"operational: {exc}")

if args.mode != "operational":
    print("operational=NOT_CHECKED")
print(f"mode={args.mode} scope=record_checks_only")
print('governance_root=' + str(root))
print('status=' + ('FAIL' if errors else 'PASS'))
for item in errors:
    print('ERROR:', item)
for item in warnings:
    print('WARN:', item)
sys.exit(1 if errors else 0)
