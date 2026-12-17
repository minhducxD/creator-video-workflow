"""Exercise the offline checker on an extracted copy, away from the checkout."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from tools import check_workflow


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.cwd = Path(temp.name)
        self.kit = self.cwd / "my video kit"
        for name in check_workflow.FILES:
            source = check_workflow.ROOT / name
            self.assertTrue(source.resolve().is_relative_to(check_workflow.ROOT))
            target = self.kit / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)

    def run_check(self):
        return subprocess.run(
            [sys.executable, "-B", "-S", self.kit / "tools/check_workflow.py"],
            cwd=self.cwd, capture_output=True, text=True, timeout=15,
        )

    def test_clean_kit_without_site_packages_or_git(self):
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("studio/index.html", result.stdout)

    def test_incomplete_download_lists_each_problem(self):
        (self.kit / "templates/episode-plan.md").unlink()
        (self.kit / "studio/index.html").write_bytes(b" ")
        (self.kit / "docs/editing.md").write_bytes(b"\xff")
        result = self.run_check()
        self.assertEqual(result.returncode, 1)
        for name in ("templates/episode-plan.md", "studio/index.html", "docs/editing.md"):
            self.assertIn(name, result.stderr)

    def test_misrouted_stage_and_wrong_skill_in_folder(self):
        entry = self.kit / "SKILL.md"
        original = entry.read_text(encoding="utf-8")
        edit = "skills/video-edit/SKILL.md"
        audio = "skills/audio-review/SKILL.md"
        entry.write_text(original.replace(edit, audio), encoding="utf-8")
        shutil.copyfile(self.kit / edit, self.kit / audio)
        result = self.run_check()
        self.assertEqual(result.returncode, 1)
        self.assertIn(edit, result.stderr)
        self.assertIn(audio, result.stderr)

    def test_guide_cannot_depend_on_an_existing_file_outside_the_kit(self):
        (self.cwd / "personal.md").write_text("private text", encoding="utf-8")
        with (self.kit / "SKILL.md").open("a", encoding="utf-8") as entry:
            entry.write("\n[Reference](../personal.md)\n")
        result = self.run_check()
        self.assertEqual(result.returncode, 1)
        self.assertIn("../personal.md", result.stderr)
        self.assertNotIn("private text", result.stderr)


if __name__ == "__main__":
    unittest.main()
