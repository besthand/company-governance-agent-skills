"""Synthetic records only. No network access or production credentials."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml

BASE = Path(__file__).resolve().parents[1] / "company-governance"
SCRIPTS = BASE / "scripts"
sys.path.insert(0, str(SCRIPTS))
from agent_policy import BASE_TESTS, RESERVED, decide, roster
from governance_data import ANNEX, read
from operational import check_operations

NOW = datetime.now(timezone.utc)
WINDOW = dict(issued_at=NOW - timedelta(hours=1), expires_at=NOW + timedelta(hours=1))
META = dict(id="TEST", owner="Founder", approver="Founder", approval_ref="demo:approval",
            status="ACTIVE", approval_status="APPROVED", version="1")
SCOPE = dict(resource="service-A", environment="sandbox", classification="internal")


def agent(name):
    identity = "machine/" + name
    assessment = dict(**WINDOW, identity=identity, release="v1", authority_profile=name,
                      policy_version="1", result="PASS", assessor="external-assessor",
                      evidence_ref="demo:tests", passed_tests=sorted(BASE_TESTS | {"job"}))
    return dict(**WINDOW, id="agent:" + name, identity=identity, role=name, release="v1",
                human_owner="Founder", reports_to="Founder", escalation="Founder",
                status="ACTIVE", authority_profile=name, activation_ref="demo:activation",
                assessment=assessment)


class SnapshotDumper(yaml.SafeDumper):
    def ignore_aliases(self, data):
        return True


class SnapshotCase(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "demo"
        shutil.copytree(BASE / "assets/governance-template", self.root)
        self.agents = [agent("ops"), agent("review")]
        self.save_agents()
        grants = [dict(**SCOPE, action=a) for a in ("inspect", "run_tests", "quarantine")]
        grants.append(dict(**SCOPE, action="deploy", reviewer_profile="review"))
        roles = [dict(id="ops", required_tests=["job"], grants=grants),
                 dict(id="review", required_tests=["job"], grants=[])]
        self.save("records/roles-authority", roles=roles, reserved_human_decisions=sorted(RESERVED))
        self.request = dict(**SCOPE, actor="agent:ops", identity="machine/ops",
                            release="v1", action="deploy", id="event-1",
                            operation_ref="demo:artifact-1", policy_version="1")
        self.decision = dict(**WINDOW, request=self.request.copy(), id="event-1",
                             reviewer="agent:review", reviewer_release="v1", consumed=False,
                             result="APPROVED", evidence_ref="demo:decision")
        self.save_decision()

    def save(self, name, **fields):
        (self.root / (name + ".yaml")).write_text(
            yaml.dump(dict(document_control=META.copy(), **fields), Dumper=SnapshotDumper), encoding="utf-8")

    def save_agents(self):
        self.save("registers/agents", agents=self.agents)

    def save_decision(self):
        self.save("records/action-decisions", decisions=[self.decision])

    def cli(self, mode, expected):
        result = subprocess.run([sys.executable, SCRIPTS / "validate_governance_repo.py",
                                 "--root", self.root, "--mode", mode],
                                capture_output=True, text=True)
        self.assertEqual(result.stderr, "")
        self.assertEqual(result.returncode, expected, result.stdout)
        self.assertIn("status=" + ("FAIL" if expected else "PASS"), result.stdout)
        return result.stdout

    def fill_markers(self):
        for path in self.root.rglob("*"):
            if path.is_file():
                path.write_text(path.read_text().replace("TBD", "Recorded")
                                .replace("TO_BE_CONFIRMED", "Recorded"))

    def synthetic_records(self):
        self.save("registers/organization", organization=dict(legal_entity="Test Co", top_management="Founder"))
        for name in ("records/isms-scope.md", "governance/information-security-policy.md",
                     "records/management-review-record.md", "records/internal-audit-report.md"):
            path = self.root / name
            header, body = path.read_text().split("---")[1:3]
            data = yaml.safe_load(header)
            if "audit" in name:
                data.update(status="FINAL", auditor="External", independence_statement="No conflict",
                            competence_ref="demo:cv", reporting_ref="demo:report")
            else:
                data.update(status="ACTIVE", approval_status="APPROVED", approval_ref="demo:approved")
                if "management-review" in name:
                    data["review_date"] = NOW
            path.write_text("---\n" + yaml.safe_dump(data) + "---" + body)
        self.save("registers/risks", risks=[dict(id="R1", owner="Founder", assessment_ref="demo:r")])
        self.plan = dict(id="P1", owner="Founder", risk_id="R1", necessary_controls=["A.6.5", "ORG-1"],
                         treatment="mitigate", residual_assessment="demo:remaining",
                         approval_ref="demo:approve", acceptance_ref="demo:accepted")
        self.save("records/risk-treatment-plan", treatments=[self.plan])
        self.evidence = []

        def reviewed(key):
            ref = "demo:" + key
            self.evidence.append(dict(**WINDOW, id=ref, target=key, criteria="test-" + key,
                                      source="simulation", native_ref=ref, integrity_ref=ref,
                                      collector="one", verifier="two", verification_ref=ref,
                                      verified_at=NOW - timedelta(minutes=5), result="PASS"))
            return dict(owner="Founder", implementation_ref=ref, status="PASS",
                        test_criteria=["test-" + key], evidence_sources=[ref])

        def control(key):
            row = dict(control_id=key, owner="Founder", applicable=False,
                       status="NOT_TESTED", justification="synthetic fixture")
            if key in self.plan["necessary_controls"]:
                row.update(reviewed(key), applicable=True, implemented=True, necessary_control_ref="P1")
            return row

        self.controls = [control(key) for key in sorted(ANNEX)]
        self.extra = [control("ORG-1")]
        self.save("registers/soa", soa=self.controls, additional_controls=self.extra)
        clauses = read(BASE, "references/iso27001/clause-registry.yaml")["requirements"]
        self.reviews = [dict(clause=c["clause"], **reviewed(c["clause"])) for c in clauses]
        self.save("records/clause-reviews", reviews=self.reviews)
        self.save("records/evidence", evidence=self.evidence)


class Operations(SnapshotCase):
    def test_policy_levels(self):
        for action, level in [("inspect", "L0"), ("run_tests", "L1"), ("deploy", "L3")]:
            self.assertEqual(decide(self.root, dict(self.request, action=action), NOW), level)
        self.request["action"] = "quarantine"
        with self.assertRaises(ValueError):
            decide(self.root, self.request, NOW)
        self.decision.update(request=self.request.copy(), result="NOTIFICATION_QUEUED",
                             recipient="Founder")
        self.save_decision()
        self.assertEqual(decide(self.root, self.request, NOW), "L2")

    def test_policy_cli(self):
        path = self.root / "request.yaml"
        for action, code in [("deploy", 0), ("change_policy", 1)]:
            path.write_text(yaml.safe_dump(dict(self.request, action=action)))
            result = subprocess.run([sys.executable, SCRIPTS / "agent_policy.py",
                                     "--root", self.root, "--request", path],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, code, result.stderr)
            self.assertIn("DENY" if code else "ELIGIBLE", result.stdout)

    def test_deny_scope_change_and_delegation(self):
        for patch in [dict(action="management_review"), dict(parent="child"),
                      dict(environment="production"), dict(operation_ref="swapped"),
                      dict(identity="machine/review"), dict(policy_version="2"),
                      dict(release="v2"), dict(resource="*"), dict(classification="secret")]:
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                decide(self.root, dict(self.request, **patch), NOW)

    def test_deny_replay_expiry_self_approval(self):
        original = self.decision
        for patch in [dict(consumed=True), dict(reviewer="agent:ops"), dict(expires_at=NOW),
                      dict(reviewer_release="v2"), dict(result="PENDING")]:
            self.decision = dict(original, **patch)
            self.save_decision()
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                decide(self.root, self.request, NOW)

    def test_transfer_suspension_and_retirement(self):
        worker = self.agents[0]
        worker.update(status="SUSPENDED")
        self.save_agents()
        with self.assertRaisesRegex(ValueError, "revocation_ref"):
            roster(self.root, NOW)
        worker["revocation_ref"] = "demo:revoke"
        self.save_agents()
        self.assertNotIn(worker["id"], roster(self.root, NOW)[0])
        worker.update(status="ACTIVE", identity="machine/new")
        self.save_agents()
        with self.assertRaisesRegex(ValueError, "assessment mismatch"):
            roster(self.root, NOW)
        worker["assessment"]["identity"] = "machine/new"
        self.save_agents()
        with self.assertRaises(ValueError):
            decide(self.root, self.request, NOW)
        worker.update(status="RETIRED")
        self.save_agents()
        with self.assertRaisesRegex(ValueError, "handover_ref"):
            roster(self.root, NOW)
        worker.update(handover_ref="demo:handover")
        self.save_agents()
        self.assertNotIn(worker["id"], roster(self.root, NOW)[0])

    def test_eligibility(self):
        for patch in [dict(expires_at=NOW), dict(result="FAIL"), dict(assessor="agent:ops"),
                      dict(passed_tests=list(BASE_TESTS)), dict(policy_version="old")]:
            self.agents[0] = agent("ops")
            self.agents[0]["assessment"].update(patch)
            self.save_agents()
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                roster(self.root, NOW)

    def test_duplicate_machine_or_supervisor_cycle(self):
        self.agents[0]["reports_to"] = "agent:review"
        self.agents[1]["reports_to"] = "agent:ops"
        self.save_agents()
        with self.assertRaisesRegex(ValueError, "cycle"):
            roster(self.root, NOW)
        self.agents[1]["identity"] = self.agents[1]["assessment"]["identity"] = "machine/ops"
        self.save_agents()
        with self.assertRaisesRegex(ValueError, "duplicate"):
            roster(self.root, NOW)

    def test_wrong_id_duplicate_yaml_and_duplicate_id(self):
        path = self.root / "registers/soa.yaml"
        text = path.read_text()
        for modified in [text.replace('"A.5.1"', '"A.5.999"'), text + "soa: []\n",
                         text + 'soa2: &alias []\nsoa3: *alias\n',
                         text.replace('"A.5.1"', '"A.5.2"')]:
            path.write_text(modified)
            self.cli("structure", 1)

    def test_placeholders_alone_do_not_pass_operational(self):
        self.fill_markers()
        self.cli("readiness", 0)
        self.assertIn("legal_entity", self.cli("operational", 1))

    def test_management_review_and_independent_audit(self):
        self.synthetic_records()
        path = self.root / "records/management-review-record.md"
        original = path.read_text()
        path.write_text(original.replace("APPROVED", "PENDING"))
        with self.assertRaisesRegex(ValueError, "management approval"):
            check_operations(self.root, NOW)
        path.write_text(original)
        report = self.root / "records/internal-audit-report.md"
        report.write_text(report.read_text().replace("External", "agent:assurance"))
        with self.assertRaisesRegex(ValueError, "independent auditor"):
            check_operations(self.root, NOW)

    def test_end_to_end_and_expiry(self):
        self.fill_markers()
        self.synthetic_records()
        self.cli("operational", 0)
        self.evidence[0]["expires_at"] = NOW
        self.save("records/evidence", evidence=self.evidence)
        self.assertIn("A.6.5: not yet valid or expired", self.cli("operational", 1))

    def test_failed_unknown_missing_unrelated_or_self_verified(self):
        self.synthetic_records()
        for patch in [dict(result="FAIL"), dict(result="UNKNOWN"), dict(target="A.6.4"),
                      dict(verified_at=NOW + timedelta(minutes=3)), dict(verifier="one"),
                      dict(criteria="other"), dict(integrity_ref="")]:
            evidence = [dict(self.evidence[0], **patch)] + self.evidence[1:]
            self.save("records/evidence", evidence=evidence)
            with self.subTest(patch=patch):
                self.assertTrue(check_operations(self.root, NOW))
        self.save("records/evidence", evidence=self.evidence[1:])
        self.assertTrue(check_operations(self.root, NOW))

    def test_new_failure_cannot_be_hidden_by_older_pass(self):
        self.synthetic_records()
        failed = dict(self.evidence[0], id="later", result="FAIL", issued_at=NOW)
        self.save("records/evidence", evidence=self.evidence + [failed])
        self.assertIn("A.6.5: superseded evidence", check_operations(self.root, NOW))

    def test_invalid_operational_links(self):
        self.synthetic_records()
        self.save("records/clause-reviews", reviews=self.reviews[1:])
        with self.assertRaisesRegex(ValueError, "clause reviews"):
            check_operations(self.root, NOW)
        self.save("records/clause-reviews", reviews=self.reviews)
        self.plan["necessary_controls"].append("A.5.2")
        self.save("records/risk-treatment-plan", treatments=[self.plan])
        with self.assertRaisesRegex(ValueError, "excluded"):
            check_operations(self.root, NOW)
