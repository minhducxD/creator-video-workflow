"""Offline tests with invented captions and a simulated movie probe."""
from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from tools import check_cut


SRT = """1
00:00:00,000 --> 00:00:01,000
A green box.

2
00:00:01,000 --> 00:00:02,500
Open it
slowly.
"""


class CaptionTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.captions = Path(temp.name) / "test cut.srt"
        self.captions.write_bytes(("\ufeff" + SRT.replace("\n", "\r\n")).encode())
        self.movie = Path(temp.name) / "a movie.mp4"
        self.movie.write_bytes(b"dummy")

    def run_check(self, *options):
        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(output):
            status = check_cut.main([str(self.captions), *options])
        return status, output.getvalue()

    def test_bom_unicode_crlf_and_same_instant_join(self):
        before = self.captions.read_bytes().replace(b"green", "vert émeraude".encode())
        self.captions.write_bytes(before)
        status, output = self.run_check("--duration", "2.5")
        self.assertEqual(status, 0, output)
        self.assertIn("2 caption blocks", output)
        self.assertNotIn("vert", output)
        self.assertEqual(self.captions.read_bytes(), before)

    def test_limit_is_optional_and_precise(self):
        self.assertIn("duration unchecked", self.run_check()[1])
        status, output = self.run_check("--duration", "2.499")
        self.assertEqual(status, 1)
        self.assertIn("block 2", output)

    def test_malformed_captions_fail(self):
        bad = [
            "", "1", SRT.replace("\n\n", "\n"), SRT.replace("\n2\n", "\n1\n"),
            SRT.replace("01,000", "61,000"), SRT.replace("01,000", "01.000"),
            SRT.replace("01,000", "00,000", 1), SRT.replace("02,500", "00,500"),
            SRT.replace(" --> 00:00:01,000", " --> 00:00:01,001"),
            SRT.replace("A green box.", "<i></i>"), SRT.replace("A green box.", " "),
        ]
        for case in bad:
            with self.subTest(case=case):
                self.assertTrue(check_cut.check_srt(case)[1])

    def test_review_prompts_are_advisory(self):
        self.captions.write_text(SRT.replace("02,500", "01,300").replace("it", "it\nvery"),
                                 encoding="utf-8")
        status, output = self.run_check()
        self.assertEqual(status, 0)
        self.assertIn("3 lines", output)
        self.assertIn("per second", output)

    def test_no_markup_penalty(self):
        text = SRT.replace("A green box.", "<b>A green box.</b> &amp; lid")
        self.assertEqual((2, [], []), check_cut.check_srt(text))

    def test_bad_input_is_a_tool_error(self):
        self.captions.write_bytes(b"\xff")
        self.assertEqual(self.run_check()[0], 2)
        self.captions.unlink()
        self.assertEqual(self.run_check()[0], 2)

    def test_invalid_duration_or_ambiguous_limit(self):
        options = [["--duration", value] for value in ["0", "-1", "nan", "inf", "x"]]
        options.append(["--duration", "3", "--video", str(self.movie)])
        for option in options:
            with self.subTest(option=option), self.assertRaises(SystemExit) as error:
                self.run_check(*option)
            self.assertEqual(error.exception.code, 2)

    def test_missing_probe_and_non_movie(self):
        with patch.object(check_cut.shutil, "which", return_value=None):
            status, output = self.run_check("--video", str(self.movie))
            self.assertEqual(status, 2)
            self.assertIn("--duration", output)
        self.assertEqual(self.run_check("--video", str(self.captions))[0], 2)

    @patch.object(check_cut.shutil, "which", return_value="ffprobe")
    @patch.object(check_cut.subprocess, "run")
    def test_read_movie_metadata(self, run, which):
        data = {"format": {"duration": "2.4"}, "streams": [
            {"codec_type": "video", "width": 600, "height": 400, "avg_frame_rate": "25/1"}
        ]}
        run.return_value = subprocess.CompletedProcess([], 0, json.dumps(data).encode())
        status, output = self.run_check("--video", str(self.movie))
        self.assertEqual(status, 1)
        self.assertIn("600x400", output)
        self.assertIn("intentionally silent", output)
        self.assertEqual(run.call_args.args[0][-1], str(self.movie.resolve()))
        data["streams"].append({"codec_type": "audio"})
        data["format"]["duration"] = "2.5"
        run.return_value.stdout = json.dumps(data).encode()
        status, output = self.run_check("--video", str(self.movie))
        self.assertEqual(status, 0)
        self.assertIn("audio streams 1", output)
        self.assertEqual(self.movie.read_bytes(), b"dummy")

    @patch.object(check_cut.shutil, "which", return_value="ffprobe")
    @patch.object(check_cut.subprocess, "run")
    def test_invalid_probe_output(self, run, which):
        artwork = {"codec_type": "video", "width": 12, "height": 12,
                   "disposition": {"attached_pic": 1}}
        for raw in [b"bad json", b"{}", json.dumps({"streams": [artwork],
                                                   "format": {"duration": "5"}}).encode()]:
            run.return_value = subprocess.CompletedProcess([], 0, raw)
            self.assertEqual(self.run_check("--video", str(self.movie))[0], 2)
        run.side_effect = subprocess.TimeoutExpired("ffprobe", 30)
        self.assertEqual(self.run_check("--video", str(self.movie))[0], 2)


if __name__ == "__main__":
    unittest.main()
