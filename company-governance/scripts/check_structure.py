#!/usr/bin/env python3
"""Lightweight governance-repository structure check. No external dependencies."""

from pathlib import Path
import os
import sys

root = Path(os.environ.get("COMPANY_GOVERNANCE_ROOT", "./company-governance")).resolve()
required = [
    "README.md",
    "governance/information-security-policy.md",
    "governance/risk-methodology.md",
    "governance/authority.md",
    "registers/organization.yaml",
    "registers/risks.yaml",
    "registers/controls.yaml",
    "registers/soa.yaml",
    "registers/agents.yaml",
]

missing = [p for p in required if not (root / p).exists()]
print(f"governance_root={root}")
if missing:
    print("status=INCOMPLETE")
    for p in missing:
        print(f"missing={p}")
    sys.exit(2)
print("status=READY_FOR_CONTENT_VALIDATION")
