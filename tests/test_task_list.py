"""Exercise the task list through its command-line interface."""

from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "task_list.py"


class TaskListTests(unittest.TestCase):
    def run_cli(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_without_cutoff_lists_all_open_tasks(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            [
                "Update help text",
                "Review onboarding copy",
                "Write release notes",
                "Triage feedback",
            ],
        )

    def test_cutoff_includes_tasks_due_on_that_date(self):
        result = self.run_cli("--due-by", "2026-01-12")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            ["Update help text", "Review onboarding copy"],
        )

    def test_cutoff_before_open_due_dates_returns_empty_output(self):
        result = self.run_cli("--due-by", "2026-01-09")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")

    def test_invalid_cutoff_has_clear_error(self):
        for invalid_date in ("yesterday", "2026-02-30", "20260112"):
            with self.subTest(cutoff=invalid_date):
                result = self.run_cli("--due-by", invalid_date)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("expected a valid date in YYYY-MM-DD format", result.stderr)


if __name__ == "__main__":
    unittest.main()
