"""Offline tests. All observations, dates and identifiers are fictional."""

import csv
from datetime import datetime, timedelta
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from tools import compare


TOOL = Path(__file__).resolve().parents[1] / "tools" / "compare.py"


def run_tool(*args):
    return subprocess.run(
        [sys.executable, "-B", str(TOOL), *args],
        capture_output=True, text=True, timeout=10, check=False,
    )


def report(rows, pct="10", extra="2"):
    return "\n".join(compare.compare(rows, pct, extra))


def at_age(row, hours, minutes=0):
    start = datetime.fromisoformat(row["published_at"].replace("Z", "+00:00"))
    end = start + timedelta(hours=hours, minutes=minutes)
    row["observed_at"] = end.isoformat(timespec="minutes")


class CompareTests(unittest.TestCase):
    def test_demo_and_diagnostic_rate(self):
        result = run_tool("--demo")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("fictional", result.stdout.lower())
        self.assertIn("Retest B", result.stdout)
        self.assertIn("168h00m", result.stdout)
        self.assertIn("8.00", result.stdout)
        self.assertIn("10.00", result.stdout)

    def test_a_can_win_using_b_as_denominator(self):
        rows = compare.demo()
        for row in rows:
            row["reach"], row["shares"] = (
                ("110", "2") if row["variant"] == "A" else ("100", "0")
            )
        self.assertIn("Retest A", report(rows))
        self.assertIn("Keep open", report(rows, "10.00000000000000001"))
        self.assertIn("Keep open", report(rows, extra="3"))

    def test_never_pool_or_adjust_targets(self):
        for reach, shares in [("900", "7"), ("1500", "11"), ("800", "6")]:
            rows = compare.demo()
            rows[2].update(reach=reach, shares=shares)
            self.assertIn("Keep open", report(rows))

    def test_missing_zero_and_checks(self):
        for field, value in [
            ("shares", ""), ("reach", ""), ("reach", "0"), ("matched", ""),
            ("understood", "no"), ("published_at", ""), ("observed_at", ""),
            ("platform", "other"), ("account", "other"), ("format", "other"),
            ("mode", "boosted"), ("post", "p2"), ("lesson", "example3"),
        ]:
            with self.subTest(field=field, value=value):
                rows = compare.demo()
                rows[0][field] = value
                output = report(rows)
                self.assertIn("Keep open", output)
                self.assertNotIn("Retest", output)
        rows = compare.demo()
        for row in rows:
            row["mode"] = "Mixed"
        self.assertIn("Keep open", report(rows))

    def test_exact_window_edges_and_age_advantage(self):
        for hours, minutes, expected in [
            (162, 0, "Retest B"), (174, 0, "Retest B"),
            (161, 59, "Keep open"), (174, 1, "Keep open"),
        ]:
            rows = compare.demo()
            for row in rows:
                at_age(row, hours, minutes)
            self.assertIn(expected, report(rows))
        rows = compare.demo()
        at_age(rows[0], 162)
        at_age(rows[1], 174)
        self.assertIn("unequal elapsed time", report(rows))

    def test_time_zones_and_order(self):
        rows = compare.demo()
        rows[0]["observed_at"] = "2025-01-08T15:00+03:00"
        self.assertIn("Retest B", report(rows))
        rows[0].update(published_at=rows[1]["published_at"], observed_at=rows[1]["observed_at"])
        self.assertIn("Posting times", report(rows))
        with self.assertRaises(ValueError):
            report(list(reversed(rows)))

    def test_bad_input_is_not_a_result(self):
        for field, value in [
            ("reach", "-1"), ("shares", "1.5"), ("shares", "2,000"),
            ("published_at", "2025-02-01T09:30"), ("observed_at", "bad"),
            ("matched", "maybe"), ("understood", "true"), ("pair", "3"),
        ]:
            rows = compare.demo()
            rows[0][field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                report(rows)
        for pct, extra in [("0", "2"), ("5", "0"), ("10", "1.2"), ("NaN", "1"), ("", "2")]:
            with self.assertRaises(ValueError):
                report(compare.demo(), pct, extra)

    def test_rates(self):
        self.assertEqual(compare.rate(100, None), "n/a")
        self.assertEqual(compare.rate(0, 1), "n/a")
        self.assertEqual(compare.rate(5, 0), "0.00")
        self.assertEqual(compare.rate(120000, 1), "<0.01")
        self.assertEqual(compare.rate(100000, 1), "0.01")
        self.assertEqual(compare.rate(1600, 1), "0.63")

    def test_template_round_trip_and_refusal_to_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "my sample.csv"
            flags = ["--min-reach-pct", "10", "--min-shares", "2"]
            result = run_tool("--template", path)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Keep open", run_tool(path, *flags).stdout)
            with path.open("w", encoding="utf-8-sig", newline="") as stream:
                writer = csv.DictWriter(stream, compare.COLUMNS)
                writer.writeheader()
                writer.writerows(compare.demo())
            original = path.read_bytes()
            self.assertEqual(run_tool("--template", path).returncode, 2)
            self.assertIn("Retest B", run_tool(path, *flags).stdout)
            self.assertEqual(run_tool(path).returncode, 2)
            self.assertEqual(path.read_bytes(), original)
            path.write_text("pair,variant\n1,A\n", encoding="utf-8")
            self.assertEqual(run_tool(path, *flags).returncode, 2)


if __name__ == "__main__":
    unittest.main()
