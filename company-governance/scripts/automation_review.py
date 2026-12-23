"""Read a trusted snapshot and prepare an internal index. Never call external services."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
import zipfile

from agent_policy import ACTIONS, roster
from governance_data import approved, current, field, index, read, require, timestamp
from operational import check_evidence

HERE = Path(__file__).resolve().parent
SECTIONS = {
    "01-Organization": ["registers/organization.yaml", "records/isms-scope.md",
                        "records/interested-parties.yaml", "records/context-register.yaml"],
    "02-Leadership": ["governance/information-security-policy.md", "records/roles-authority.yaml",
                      "records/leadership-evidence.yaml", "records/security-objectives.yaml"],
    "03-Risk-Management": ["governance/risk-methodology.md", "registers/risks.yaml",
                           "records/risk-treatment-plan.yaml", "registers/soa.yaml"],
    "04-Agent-Management": ["registers/agents.yaml", "records/competence-register.yaml",
                            "records/action-decisions.yaml"],
    "05-Control-Implementation": ["registers/control-catalog.yaml", "records/clause-reviews.yaml"],
    "06-Operational-Evidence": ["records/automation.yaml", "records/evidence.yaml",
                                "records/operational-control-record.yaml", "records/monitoring-measurement.yaml"],
    "07-Internal-Audit": ["records/internal-audit-program.yaml", "records/internal-audit-plan.md",
                          "records/internal-audit-report.md", "registers/findings.yaml",
                          "records/nonconformity-capa.yaml"],
    "08-Management-Review": ["records/management-review-record.md", "records/improvement-register.yaml"],
}


def review(root, now):
    data = read(root, "records/automation.yaml")
    approved(data)
    agents, roles, _ = roster(root, now)
    capabilities = index(data.get("capabilities"), allow_empty=True)
    schedules = index(data.get("schedules"), allow_empty=True)
    tasks = index(data.get("tasks"))
    alerts = index(data.get("notifications"), allow_empty=True)
    evidence = index(read(root, "records/evidence.yaml").get("evidence"), allow_empty=True)
    operations = index(read(root, "records/operational-control-record.yaml").get("operations"),
                       allow_empty=True)
    soa = read(root, "registers/soa.yaml")
    controls = index(soa.get("soa"), "control_id")
    controls.update(index(soa.get("additional_controls", []), "control_id", allow_empty=True))
    clauses = index(read(root, "records/clause-reviews.yaml").get("reviews"), "clause", allow_empty=True)
    gaps = []

    def check(group, rows, validate):
        for key, row in rows.items():
            try:
                validate(row)
            except ValueError as exc:
                gaps.append(f"{group}/{key}: {exc}")

    valid = set()

    def capability(row):
        field(row, "connector")
        require(row.get("status") == "VERIFIED", "recheck capability or request access")
        current(row, now)
        field(row, "check_ref")
        actor = agents.get(field(row, "actor"))
        require(actor and all(field(row, k) == actor[k] for k in ("identity", "release")),
                "inactive or changed identity/release")
        require(field(row, "action") in ACTIONS, "unsupported action")
        scope = ("action", "resource", "environment", "classification")
        grants = roles[actor["authority_profile"]]["grants"]
        require(any(all(field(row, k) == grant[k] for k in scope) for grant in grants),
                "no matching grant")
        valid.add(row["id"])

    def schedule(row):
        for key in ("trigger", "job_ref", "watchdog_ref", "owner"):
            field(row, key)
        require(row["job_ref"] != row["watchdog_ref"], "separate watchdog required")
        require(field(row, "capability") in valid, "capability unavailable")
        require(row.get("status") == "ENABLED", "scheduler not enabled")
        require(now < timestamp(row, "heartbeat_due_at"), "watchdog overdue")
        require(now < timestamp(row, "next_due_at"), "run overdue")

    def alert(row):
        require(field(row, "task") in tasks, "unknown task")
        for key in ("channel", "recipient", "fallback"):
            field(row, key)
        require(row["channel"] != row["fallback"], "no distinct fallback")
        deadline = timestamp(row, "ack_due_at")
        if row.get("status") != "ACKNOWLEDGED":
            require(now < deadline and row.get("status") != "FAILED", "escalate to fallback")
            raise ValueError("acknowledgement outstanding")
        field(row, "delivery_ref")
        field(row, "ack_ref")
        received = timestamp(row, "ack_at")
        require(received <= now, "future acknowledgement")
        if received > deadline:
            field(row, "escalation_ref")

    def task(row):
        for key in ("owner", "actor", "verifier", "target", "criteria", "event_ref"):
            field(row, key)
        require(row["actor"] != row["verifier"], "self verification")
        deadline = timestamp(row, "due_at")
        if row.get("status") == "BLOCKED":
            field(row, "blocker")
            field(row, "resume_when")
            require(now < min(deadline, timestamp(row, "follow_up_at")), "blocked follow-up overdue")
            raise ValueError("blocked")
        if row.get("status") != "CLOSED":
            require(now < deadline, "task overdue")
            raise ValueError("unfinished task")
        if row.get("mode") == "PLATFORM":
            cap = field(row, "capability")
            require(cap in valid and capabilities[cap]["actor"] == row["actor"], "capability mismatch")
            if "schedule" in row:
                job = schedules.get(field(row, "schedule"))
                require(job and job.get("capability") == cap, "schedule mismatch")
            operation = operations.get(field(row, "operation_ref"))
            require(operation and operation.get("result") == "VERIFIED", "unverified platform result")
            for key in ("actor", "action", "resource", "environment", "classification"):
                require(field(operation, key) == capabilities[cap][key], "platform scope mismatch")
            require(field(operation, "event_ref") == row["event_ref"], "wrong platform event")
            field(operation, "native_ref")
            if capabilities[cap]["action"] in ("quarantine", "revoke_sessions"):
                require(row.get("notification_required") is True, "L2 notification required")
        else:
            require(row.get("mode") == "MANUAL", "unknown task mode")
            field(row, "handoff_ref")
        closed = timestamp(row, "closed_at")
        if row.get("notification_required") is True:
            related = [a for a in alerts.values() if a.get("task") == row["id"]]
            require(related, "missing notification")
            require(all(a.get("status") == "ACKNOWLEDGED" and timestamp(a, "ack_at") <= closed
                        for a in related), "closure before acknowledgement")
        else:
            require(row.get("notification_required") is False, "declare notification requirement")
        item = evidence.get(field(row, "evidence_ref"))
        require(item and item.get("event_ref") == row["event_ref"], "missing or unrelated evidence")
        require(item.get("verifier") == row["verifier"], "wrong verifier")
        check_evidence(item, row["target"], row["criteria"], now)
        for other in evidence.values():
            if other is not item and all(other.get(k) == item[k] for k in ("event_ref", "target", "criteria")):
                require(timestamp(other, "issued_at") < timestamp(item, "issued_at"),
                        "newer or conflicting evidence")
        target = row["target"]
        if target in controls:
            require(controls[target].get("applicable") is True, "excluded control")
        record = controls.get(target) or clauses.get(target)
        require(record and record.get("status") == "PASS"
                and isinstance(record.get("evidence_sources"), list)
                and row["evidence_ref"] in record["evidence_sources"], "unlinked evidence")
        require(timestamp(item, "verified_at") <= closed <= now,
                "closure outside verification window")
        if closed > deadline:
            field(row, "escalation_ref")

    check("capabilities", capabilities, capability)
    check("schedules", schedules, schedule)
    check("notifications", alerts, alert)
    check("tasks", tasks, task)
    return gaps


def inventory(root):
    """Only fixed relative paths; never copy document contents or dereference evidence URLs."""
    sections = {}
    for name, paths in SECTIONS.items():
        rows = []
        for rel in paths:
            path = root / rel
            present = not path.parent.is_symlink() and not path.is_symlink() and path.is_file()
            rows.append({"path": rel, "present": present})
        sections[name] = rows
    return sections


def coverage(root):
    """Project only control IDs, declared outcomes and evidence IDs into the internal index."""
    rows = []
    for name, key, identifier in (("registers/soa.yaml", "soa", "control_id"),
                                   ("registers/soa.yaml", "additional_controls", "control_id"),
                                   ("records/clause-reviews.yaml", "reviews", "clause")):
        try:
            records = read(root, name).get(key, [])
            for target, record in index(records, identifier, allow_empty=True).items():
                refs = record.get("evidence_sources", [])
                status = record.get("status")
                rows.append({"target": target,
                             "applicable": record.get("applicable") if type(record.get("applicable")) is bool else None,
                             "declared_result": status if status in ("PASS", "FAIL", "UNKNOWN", "NOT_TESTED") else None,
                             "evidence_ids": [r for r in refs if isinstance(r, str)] if isinstance(refs, list) else []})
        except (ValueError, OSError):
            rows.append({"unavailable": key})
    return rows


def write_index(root, output, summary):
    require(not output.resolve().is_relative_to(root.resolve()), "choose output outside live state")
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for section, rows in inventory(root).items():
            archive.writestr(section + "/index.json", json.dumps(rows, indent=2))
        archive.writestr("05-Control-Implementation/coverage.json",
                         json.dumps(coverage(root), indent=2, ensure_ascii=False))
        archive.writestr("09-Certification-Readiness/review.json",
                         json.dumps(summary, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--index-zip", type=Path, help="New internal-only archive outside the ISMS root")
    args = parser.parse_args()
    root = args.root.absolute()
    require(root.is_dir() and not root.is_symlink(), "invalid root")
    now = datetime.now(timezone.utc)
    result = subprocess.run([sys.executable, str(HERE / "validate_governance_repo.py"),
                             "--root", str(root), "--mode", "operational"],
                            capture_output=True, text=True)
    try:
        gaps = review(root, now)
    except (ValueError, TypeError, OSError, AttributeError, OverflowError) as exc:
        gaps = [f"automation snapshot invalid: {exc}"]
    if result.returncode:
        gaps.append("run validate_governance_repo.py --mode operational for details")
    summary = {"scope": "INTERNAL_INDEX_ONLY", "generated_at": now.isoformat(),
               "operational_exit": result.returncode, "gaps": gaps,
               "status": "GAPS" if gaps else "RECORD_CHECKS_PASSED"}
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    if args.index_zip:
        write_index(root, args.index_zip, summary)
    return int(bool(gaps))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print(f"review error: {exc}", file=sys.stderr)
        sys.exit(2)
