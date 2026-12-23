"""Check cross-record consistency, not the truth of external attestations."""
from datetime import datetime, timezone
from pathlib import Path

from agent_policy import roster, strings
from governance_data import ANNEX, approved, current, field, index, read, require, timestamp


def check_evidence(item, target, criteria, now):
    require(item.get("target") == target and item.get("criteria") == criteria,
            "wrong evidence scope or criteria")
    for key in ("source", "native_ref", "integrity_ref", "collector", "verifier", "verification_ref"):
        field(item, key)
    require(item["collector"] != item["verifier"], "self verification")
    current(item, now)
    require(timestamp(item, "issued_at") <= timestamp(item, "verified_at") <= now,
            "invalid verification time")
    require(item.get("result") == "PASS", "evidence does not support PASS")


def management_records(root, now):
    organization = read(root, "registers/organization.yaml").get("organization")
    manager = field(organization, "top_management")
    field(organization, "legal_entity")
    require(not manager.startswith("agent:"), "missing accountable manager")
    def management_approval(path):
        meta = read(root, path)
        require(meta.get("status") in ("ACTIVE", "FINAL")
                and meta.get("approval_status") == "APPROVED"
                and meta.get("approver") == manager, f"missing management approval: {path}")
        field(meta, "approval_ref")
        return meta

    management_approval("records/isms-scope.md")
    management_approval("governance/information-security-policy.md")
    review = management_approval("records/management-review-record.md")
    require(timestamp(review, "review_date") <= now, "future management review")
    report = read(root, "records/internal-audit-report.md")
    require(report.get("status") == "FINAL", "audit report not final")
    auditor = field(report, "auditor")
    require(auditor != field(review, "prepared_by") and not auditor.startswith("agent:"),
            "operational agent cannot substitute for independent auditor")
    for key in ("independence_statement", "competence_ref", "reporting_ref"):
        field(report, key)


def check_operations(root, now=None):
    now = now or datetime.now(timezone.utc)
    errors = []

    def document(name):
        doc = read(root, name + ".yaml")
        approved(doc)
        return doc

    def records(name, key):
        return index(document(name).get(key))

    roster(root, now)
    management_records(root, now)
    risks = records("registers/risks", "risks")
    plans = records("records/risk-treatment-plan", "treatments")
    evidence = records("records/evidence", "evidence")
    latest = {}
    unresolved = set()
    for item in evidence.values():
        pair = (field(item, "target"), field(item, "criteria"))
        issued = timestamp(item, "issued_at")
        latest[pair] = max(issued, latest.get(pair, issued))
        if item.get("result") != "PASS":
            unresolved.add((pair, issued))
    soa = document("registers/soa")
    controls = index(soa.get("soa"), "control_id")
    require(set(controls) == ANNEX, "wrong Annex A set")
    extra = index(soa.get("additional_controls", []), "control_id", allow_empty=True)
    require(all(k.startswith("ORG-") for k in extra), "use ORG- for additional controls")
    controls.update(extra)
    selected = {key for key, row in controls.items() if row.get("applicable") is True}
    require(selected, "no selected controls")
    require(selected >= extra.keys(), "additional controls must be applicable")

    covered = set()
    for plan in plans.values():
        risk_id = field(plan, "risk_id")
        require(risk_id in risks, "unknown risk")
        owner = field(risks[risk_id], "owner")
        field(risks[risk_id], "assessment_ref")
        require(field(plan, "owner") == owner and not owner.startswith("agent:"),
                "missing accountable risk owner")
        for key in ("treatment", "residual_assessment", "approval_ref", "acceptance_ref"):
            field(plan, key)
        required = plan.get("necessary_controls")
        require(isinstance(required, list) and set(required) <= selected,
                "unknown or excluded necessary control")
        covered.add(risk_id)
    require(covered == risks.keys(), "risk without treatment decision")

    registry = read(Path(__file__).resolve().parents[1], "references/iso27001/clause-registry.yaml")
    clauses = index(registry["requirements"], "clause")
    reviews = index(document("records/clause-reviews").get("reviews"), "clause")
    require(clauses.keys() == reviews.keys(), "clause reviews must cover all 25 entries")

    for key, row in {**controls, **reviews}.items():
        try:
            field(row, "owner")
            if key in controls:
                field(row, "justification")
                require(type(row.get("applicable")) is bool, "expected boolean applicability")
                if key not in selected:
                    require(row.get("status") == "NOT_TESTED", "excluded control claims result")
                    continue
                plan = plans.get(field(row, "necessary_control_ref"))
                require(plan and key in plan["necessary_controls"], "missing treatment link")
                require(row.get("implemented") is True, "not implemented")
            field(row, "implementation_ref")
            require(row.get("status") == "PASS", "not PASS")
            criteria = strings(row, "test_criteria")
            covered_criteria = set()
            for ref in strings(row, "evidence_sources"):
                require(ref in evidence, "missing evidence")
                item = evidence[ref]
                criterion = field(item, "criteria")
                require(criterion in criteria, "unrelated test")
                require(item["target"] == key, "wrong evidence target")
                require(timestamp(item, "issued_at") == latest[key, criterion], "superseded evidence")
                require(((key, criterion), latest[key, criterion]) not in unresolved, "conflicting result")
                check_evidence(item, key, criterion, now)
                covered_criteria.add(criterion)
            require(covered_criteria == criteria, "untested criteria")
        except ValueError as exc:
            errors.append(f"{key}: {exc}")
    return errors
