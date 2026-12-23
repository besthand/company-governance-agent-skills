import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "company-governance"
EX = BASE / "examples/action"
sys.path.insert(0, str(BASE / "scripts"))
import action_gate as gate

NOW = datetime(2026, 1, 1, 10, 5, tzinfo=timezone.utc)


def data(name):
    return json.loads((EX / (name + ".json")).read_text())


class Gates(unittest.TestCase):
    def setUp(self):
        self.r, self.g, self.t = map(data, ("request", "grant", "receipt"))

    def before(self):
        return gate.check(self.r, self.g, "before", now=NOW)

    def close(self):
        return gate.check(self.r, self.g, "close", self.t, NOW)

    def test_profiles(self):
        for name, (pre, post) in gate.PROFILES.items():
            with self.subTest(name=name):
                self.setUp()
                for request in [self.r, self.g["request"], self.g["approval"]["request"], self.t["request"]]:
                    request.update(action=name, environment="test")
                self.g["evidence"] = {k: "fixture/"+k for k in pre.split()}
                self.t["evidence"] = {k: "fixture/"+k for k in post.split()+["canary"]}
                self.assertEqual(self.before(), "READY_FOR_RUNNER")
                self.assertEqual(self.close(), "RECORD_COMPLETE")
                self.t["evidence"].pop(post.split()[0])
                self.assertRaises(ValueError, self.close)
                self.g["evidence"].pop(pre.split()[0])
                self.assertRaises(ValueError, self.before)

    def test_denials(self):
        for key, bad in [("authority","PROHIBITED"), ("reserved",True), ("risk","unknown"),
                         ("controls",{}), ("soa_version","TBD"), ("post_checks",None),
                         ("expires","2026-01-01T10:05:00Z"), ("valid_from","2026-01-02T00:00:00Z")]:
            with self.subTest(key=key):
                self.setUp()
                self.g[key] = bad
                self.assertRaises(ValueError, self.before)

    def test_binding(self):
        for key in self.r:
            with self.subTest(key=key):
                self.setUp()
                self.r[key] += "2"
                self.assertRaises(ValueError, self.before)

    def test_approval(self):
        for key, bad in [("kind","agent"), ("actor","agent:other"), ("actor",self.r["agent"]), ("actor",self.g["requester"]),
                         ("decision","PENDING"), ("request",{}), ("at","2026-01-01T10:02:00Z")]:
            with self.subTest(key=key):
                self.setUp()
                self.g["approval"][key] = bad
                self.assertRaises(ValueError, self.before)

    def test_production_cannot_downgrade(self):
        self.g.update(authority="AUTONOMOUS", risk="low")
        self.g["approval"]["decision"] = "PENDING"
        self.assertRaises(ValueError, self.before)

    def test_scoped_automation(self):
        self.g.update(authority="AUTONOMOUS", risk="low", pre_checks=["inventory"])
        del self.g["approval"]
        for request in [self.r, self.g["request"]]:
            request.update(action="operate", environment="test")
        self.g["evidence"] = dict(baseline="a", change_plan="b", rollback="c")
        self.assertRaises(ValueError, self.before)
        self.g["evidence"]["inventory"] = "d"
        self.assertEqual(self.before(), "READY_FOR_RUNNER")

    def test_restore_in_production(self):
        for request in [self.r, self.g["request"], self.g["approval"]["request"]]:
            request.update(action="restore")
        self.g["evidence"] = dict(backup_id="a", isolated_target="b", recovery_plan="c")
        self.assertRaises(ValueError, self.before)

    def test_notify(self):
        self.g["authority"] = "AUTONOMOUS_NOTIFY"
        self.assertRaises(ValueError, self.close)
        self.t["evidence"]["notification"] = "notice/1"
        self.assertEqual(self.close(), "RECORD_COMPLETE")

    def test_receipt(self):
        for key, bad in [("request",{}), ("ticket","wrong"), ("result","UNKNOWN"), ("result","FAIL"),
                         ("executed_at","2026-01-01T10:07:00Z"), ("executed_at","2025-12-01T10:00:00Z")]:
            with self.subTest(key=key):
                self.setUp()
                self.t[key] = bad
                self.assertRaises(ValueError, self.close)
        self.setUp()
        del self.t["evidence"]["canary"]
        self.assertRaises(ValueError, self.close)

    def test_cli_fails_closed(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"bad.json"
            for bad in ["{", "{}", '{"secret":"private","secret":"private"}', "null"]:
                p.write_text(bad)
                proc = subprocess.run([sys.executable,gate.__file__,"before",p,EX/"grant.json"],
                                      capture_output=True,text=True)
                self.assertEqual(proc.returncode,1)
                self.assertEqual(json.loads(proc.stdout)["decision"],"BLOCK")
                self.assertNotIn("private",proc.stdout+proc.stderr)

    def test_truncated_catalog(self):
        with tempfile.TemporaryDirectory() as d:
            for path in ROOT.glob("*/SKILL.md"):
                (Path(d)/path.parent.name).mkdir()
                shutil.copy(path,Path(d)/path.parent.name)
            c = Path(d)/BASE.name
            shutil.copytree(BASE,c,dirs_exist_ok=True)
            catalog = c/"assets/governance-template/registers/control-catalog.yaml"
            catalog.write_text(catalog.read_text().split('  - id: "A.8.8"')[0])
            proc = subprocess.run([sys.executable,c/"scripts/validate_skill_pack.py"],capture_output=True,text=True)
            self.assertEqual(proc.returncode,1)
            self.assertIn("control catalog",proc.stdout)
