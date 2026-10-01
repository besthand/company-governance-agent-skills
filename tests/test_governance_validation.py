"""CLI regressions for the skill pack and canonical governance repository."""

from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / "company-governance"
TEMPLATE = SKILL / "assets/governance-template"
VALIDATOR = SKILL / "scripts/validate_governance_repo.py"
PLACEHOLDER = re.compile(r"\b(TBD|TO_BE_CONFIRMED)\b")


class GovernanceValidationTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tempdir.cleanup)
        self.root = Path(self.tempdir.name) / "canonical-governance"
        shutil.copytree(TEMPLATE, self.root)

    def validate(self, mode, expected_status):
        result = subprocess.run(
            [sys.executable, str(VALIDATOR), "--root", str(self.root), "--mode", mode],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.stderr, "")
        self.assertIn("status=" + expected_status, result.stdout.splitlines())
        self.assertEqual(result.returncode, 0 if expected_status == "PASS" else 1)
        return result.stdout

    def complete_records(self):
        """Resolve markers in synthetic test data, without asserting compliance."""
        for path in self.root.rglob("*"):
            if path.is_file():
                text = path.read_text(encoding="utf-8")
                path.write_text(PLACEHOLDER.sub("Recorded", text), encoding="utf-8")

    def test_original_template_passes_structure(self):
        self.validate("structure", "PASS")

    def test_original_template_fails_readiness(self):
        self.validate("readiness", "FAIL")

    def test_completed_records_pass_readiness(self):
        self.complete_records()
        self.validate("readiness", "PASS")

    def test_missing_required_record_still_fails_both_modes(self):
        self.complete_records()
        (self.root / "records/isms-scope.md").unlink()
        for mode in ("structure", "readiness"):
            with self.subTest(mode=mode):
                output = self.validate(mode, "FAIL")
                self.assertIn("ERROR: missing records/isms-scope.md", output)

    def test_directory_at_soa_path_fails_both_modes(self):
        self.complete_records()
        soa = self.root / "registers/soa.yaml"
        soa.unlink()
        soa.mkdir()
        for mode in ("structure", "readiness"):
            with self.subTest(mode=mode):
                output = self.validate(mode, "FAIL")
                self.assertIn("ERROR: missing registers/soa.yaml", output)

    def test_supporting_record_placeholders_fail_readiness(self):
        self.complete_records()
        for rel in (
            "records/context-register.yaml",
            "records/interested-parties.yaml",
            "records/roles-authority.yaml",
        ):
            path = self.root / rel
            completed = path.read_text(encoding="utf-8")
            for marker in ("TBD", "TO_BE_CONFIRMED"):
                with self.subTest(record=rel, marker=marker):
                    path.write_text(completed + "\npending_decision: " + marker + "\n", encoding="utf-8")
                    output = self.validate("readiness", "FAIL")
                    self.assertIn("WARN: placeholder: " + rel, output)
                    self.validate("structure", "PASS")
            path.write_text(completed, encoding="utf-8")

    def test_selected_topic_policy_placeholders_fail_readiness(self):
        self.complete_records()
        rel = "governance/topics/access-control.md"
        path = self.root / rel
        completed = path.read_text(encoding="utf-8")
        for marker in ("TBD", "TO_BE_CONFIRMED"):
            with self.subTest(marker=marker):
                path.write_text(completed + "\nCompany requirement: " + marker + "\n", encoding="utf-8")
                output = self.validate("readiness", "FAIL")
                self.assertIn("WARN: placeholder: " + rel, output)

    def test_topic_policies_are_optional(self):
        self.complete_records()
        shutil.rmtree(self.root / "governance/topics")
        self.validate("structure", "PASS")
        self.validate("readiness", "PASS")

    def test_new_formal_records_are_scanned_recursively(self):
        self.complete_records()
        for rel in (
            "records/legal/compliance-decision.md",
            "registers/department/decisions.yml",
            "governance/department/process.yaml",
        ):
            with self.subTest(record=rel):
                path = self.root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("decision: TBD\n", encoding="utf-8")
                output = self.validate("readiness", "FAIL")
                self.assertIn("WARN: placeholder: " + rel, output)
                path.unlink()

    def test_readme_instruction_placeholders_are_ignored(self):
        self.complete_records()
        for rel in ("README.md", "records/README.md", "governance/topics/README.md"):
            path = self.root / rel
            path.write_text("Replace TBD and TO_BE_CONFIRMED before use.\n", encoding="utf-8")
        self.validate("readiness", "PASS")

    def test_instructional_assets_and_templates_are_ignored(self):
        self.complete_records()
        for rel in (
            "assets/governance-template/records/context-register.yaml",
            ".agents/skills/example/assets/template.yaml",
            "templates/legal-agreement.md",
            "references/example.md",
        ):
            path = self.root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("decision: TBD\nowner: TO_BE_CONFIRMED\n", encoding="utf-8")
        self.validate("readiness", "PASS")

    def test_symlinked_formal_files_fail_without_reading_the_target(self):
        self.complete_records()
        # This valid UTF-8 marker must not be reported as a placeholder: the
        # link itself is rejected before the external file is opened.
        target = Path(self.tempdir.name) / "outside.yaml"
        target.write_text("decision: TBD\n", encoding="utf-8")
        rel = "records/external.yaml"
        (self.root / rel).symlink_to(target)
        output = self.validate("readiness", "FAIL")
        self.assertIn("ERROR: symlink not allowed in live ISMS state: " + rel, output)
        self.assertNotIn("WARN: placeholder: " + rel, output)

    def test_symlinked_formal_directories_fail(self):
        self.complete_records()
        target = Path(self.tempdir.name) / "outside-records"
        target.mkdir()
        (target / "decision.yaml").write_text("approval: TBD\n", encoding="utf-8")
        rel = "records/legal"
        (self.root / rel).symlink_to(target, target_is_directory=True)
        output = self.validate("readiness", "FAIL")
        self.assertIn("ERROR: symlink not allowed in live ISMS state: " + rel, output)
        self.assertNotIn("WARN: placeholder:", output)

    def test_symlinked_top_level_formal_directories_fail(self):
        self.complete_records()
        for directory in ("governance", "registers", "records"):
            with self.subTest(directory=directory):
                path = self.root / directory
                target = Path(self.tempdir.name) / ("outside-" + directory)
                path.rename(target)
                path.symlink_to(target, target_is_directory=True)
                # A bad external SoA would produce a different diagnostic if
                # the validator read through the top-level registers link.
                if directory == "registers":
                    soa = target / "soa.yaml"
                    saved_soa = soa.read_text(encoding="utf-8")
                    soa.write_text("decision: TBD\n", encoding="utf-8")
                output = self.validate("readiness", "FAIL")
                self.assertIn("ERROR: symlink not allowed in live ISMS state: " + directory, output)
                self.assertNotIn("SoA distinct control IDs", output)
                self.assertNotIn("WARN: placeholder:", output)
                if directory == "registers":
                    soa.write_text(saved_soa, encoding="utf-8")
                path.unlink()
                target.rename(path)

    def test_broken_formal_symlinks_fail(self):
        self.complete_records()
        rel = "records/missing.yaml"
        (self.root / rel).symlink_to(Path(self.tempdir.name) / "missing.yaml")
        output = self.validate("readiness", "FAIL")
        self.assertIn("ERROR: symlink not allowed in live ISMS state: " + rel, output)


class AuthorityReferenceTests(unittest.TestCase):
    def test_all_control_approval_triggers_use_existing_canonical_authority(self):
        authority = "records/roles-authority.yaml"
        self.assertTrue((TEMPLATE / authority).is_file())
        for path in (
            SKILL / "references/iso27001/annex-a-control-registry.yaml",
            TEMPLATE / "registers/control-catalog.yaml",
        ):
            with self.subTest(path=path.relative_to(REPO)):
                text = path.read_text(encoding="utf-8")
                triggers = re.findall(r'^    human_approval_trigger: "([^"]+)"', text, re.M)
                self.assertTrue(triggers)
                if path.name == "annex-a-control-registry.yaml":
                    self.assertEqual(len(triggers), 93)
                for trigger in triggers:
                    self.assertIn(authority, trigger)
                    self.assertNotRegex(trigger, r"(?<![\w/-])authority\.yaml\b")


if __name__ == "__main__":
    unittest.main()
