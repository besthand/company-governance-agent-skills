"""Offline integration with the existing mock governance snapshot."""
from datetime import timedelta
import json
import subprocess
import sys
import zipfile

from tests.test_agent_operations import NOW, SCOPE, SCRIPTS, WINDOW, SnapshotCase
from automation_review import review


class Automation(SnapshotCase):
    def setUp(self):
        super().setUp()
        self.fill_markers()
        self.synthetic_records()
        self.evidence[0].update(event_ref="event-1")
        self.save("records/evidence", evidence=self.evidence)
        self.cap = dict(**SCOPE, **WINDOW, id="C", actor="agent:ops", identity="machine/ops",
                        release="v1", connector="mock", action="inspect", check_ref="probe-1",
                        status="VERIFIED")
        self.op = dict(**SCOPE, id="O", actor="agent:ops", event_ref="event-1", action="inspect",
                       result="VERIFIED", native_ref="private:never-export-raw")
        self.schedule = dict(id="J", trigger="role-change", owner="Founder", capability="C",
                             status="ENABLED", job_ref="scheduler", watchdog_ref="monitor",
                             next_due_at=WINDOW["expires_at"], heartbeat_due_at=WINDOW["expires_at"])
        self.task = dict(id="T", event_ref="event-1", mode="PLATFORM", capability="C", schedule="J",
                         actor="agent:ops", verifier="two", owner="Founder", target="A.6.5",
                         criteria="test-A.6.5", status="CLOSED", due_at=WINDOW["expires_at"],
                         operation_ref="O", notification_required=True, closed_at=NOW,
                         evidence_ref=self.evidence[0]["id"])
        self.alert = dict(id="N", task="T", channel="primary", recipient="Founder", fallback="backup",
                          status="ACKNOWLEDGED", ack_due_at=WINDOW["expires_at"], ack_at=NOW,
                          delivery_ref="sent", ack_ref="received")

    def snapshot(self):
        self.save("records/operational-control-record", operations=[self.op])
        self.save("records/automation", capabilities=[self.cap], schedules=[self.schedule],
                  tasks=[self.task], notifications=[self.alert] if self.alert else [])

    def check_gap(self, what):
        self.snapshot()
        self.assertIn(what, str(review(self.root, NOW)))

    def export(self, output, code):
        run = subprocess.run([sys.executable, SCRIPTS / "automation_review.py",
                              "--root", self.root, "--index-zip", output],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, code, run.stdout + run.stderr)

    def test_index_roundtrip_and_no_overwrite(self):
        self.snapshot()
        output = self.root.parent / "draft.zip"
        self.export(output, 0)
        with zipfile.ZipFile(output) as archive:
            self.assertEqual(len({p.split("/")[0] for p in archive.namelist()}), 9)
            self.assertNotIn(b"private:never-export-raw", b"".join(archive.read(p) for p in archive.namelist()))
            rows = json.loads(archive.read("05-Control-Implementation/coverage.json"))
            self.assertEqual(len(rows), 93 + 1 + 25)
            self.assertEqual(next(r for r in rows if r["target"] == "A.6.5")["evidence_ids"],
                             [self.task["evidence_ref"]])
        original = output.read_bytes()
        self.export(output, 2)
        self.assertEqual(original, output.read_bytes())
        self.export(self.root / "no.zip", 2)
        self.assertFalse((self.root / "no.zip").exists())

    def test_capability_expiry_and_scope(self):
        self.cap.update(expires_at=NOW)
        self.check_gap("expired")
        self.cap.update(expires_at=WINDOW["expires_at"], environment="production")
        self.check_gap("no matching grant")

    def test_schedule_missed_or_unmonitored(self):
        self.schedule.update(next_due_at=NOW)
        self.check_gap("run overdue")
        self.schedule.update(heartbeat_due_at=NOW)
        self.check_gap("watchdog overdue")
        self.schedule.update(watchdog_ref="scheduler")
        self.check_gap("separate watchdog")

    def test_delivery_is_not_ack(self):
        self.alert.update(status="DELIVERED")
        self.check_gap("outstanding")
        self.alert["ack_due_at"] = NOW
        self.check_gap("escalate to fallback")
        self.alert = None
        self.check_gap("missing notification")

    def test_partial_or_mismatched_operation(self):
        self.op["result"] = "QUEUED"
        self.check_gap("unverified platform result")
        self.op.update(result="VERIFIED", resource="other")
        self.check_gap("platform scope mismatch")

    def test_manual_handoff_requires_independent_proof(self):
        self.task.update(mode="MANUAL", handoff_ref="checklist")
        self.snapshot()
        self.assertEqual(review(self.root, NOW), [])
        self.task["verifier"] = self.task["actor"]
        self.check_gap("self verification")
        self.task.update(verifier="two", event_ref="other")
        self.check_gap("unrelated evidence")

    def test_blocker_export_records_gap(self):
        self.task.update(status="BLOCKED", blocker="grant", resume_when="verified", follow_up_at=NOW)
        self.check_gap("blocked follow-up overdue")
        output = self.root.parent / "gaps.zip"
        self.export(output, 1)
        with zipfile.ZipFile(output) as archive:
            summary = json.loads(archive.read("09-Certification-Readiness/review.json"))
            self.assertEqual(summary["status"], "GAPS")

    def test_acknowledgement_after_closure(self):
        self.task.update(closed_at=NOW - timedelta(minutes=1))
        self.check_gap("closure before acknowledgement")

    def test_unlinked_pass_is_not_evidence_for_closure(self):
        extra = dict(self.evidence[0], id="unlinked", issued_at=NOW - timedelta(minutes=10))
        self.save("records/evidence", evidence=self.evidence + [extra])
        self.task["evidence_ref"] = extra["id"]
        self.check_gap("unlinked evidence")

    def test_newer_failure_reopens_task(self):
        failed = dict(self.evidence[0], id="newer", result="FAIL", issued_at=NOW - timedelta(minutes=1))
        self.save("records/evidence", evidence=self.evidence + [failed])
        self.check_gap("newer or conflicting evidence")
