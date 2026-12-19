"""Run GV_WATCHDOG_BIN=gv-watchdog to exercise the installed console script."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from test_evidence import Fixture


class WatchdogTests(unittest.TestCase):
    def check(self, args, status, code):
        binary = os.environ.get("GV_WATCHDOG_BIN")
        cmd = [binary] if binary else [sys.executable, "-m", "gv_watchdog.cli"]
        run = subprocess.run(cmd + args, capture_output=True, text=True, timeout=5)
        self.assertEqual(run.returncode, code, run.stderr)
        self.assertEqual(json.loads(run.stdout)["status"], status)
        self.assertEqual(run.stderr, "")

    def test_evidence(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "actual counts.json"
            for value, status, code in [
                (0, "UNKNOWN", 2), (1, "FAIL", 1), (2**64, "FAIL", 1),
                (True, "UNKNOWN", 2), (False, "UNKNOWN", 2),
                (-1, "UNKNOWN", 2), (0.0, "UNKNOWN", 2),
                (None, "UNKNOWN", 2), ("0", "UNKNOWN", 2),
            ]:
                with self.subTest(value=value):
                    path.write_text(json.dumps({"post_stop_commits": value}))
                    self.check([str(path)], status, code)

    def test_bad_sources(self):
        self.check([], "UNKNOWN", 2)
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "missing"
            self.check([str(path)], "UNKNOWN", 2)
            self.check([d], "UNKNOWN", 2)
            for raw in [
                b'', b'{', b'{}', b'[]', b'\xff', b'{"status":"OK"}',
                b'{"post_stop_commits":1,"post_stop_commits":0}',
                b'{"post_stop_commits":0,"status":"OK"}',
                b'{"post_stop_commits":NaN}', b'{"post_stop_commits":0}' + b' ' * 1048576,
            ]:
                path.write_bytes(raw)
                self.check([str(path)], "UNKNOWN", 2)

    def test_forged_summary(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "metrics"
            path.write_text('{"status":"OK","verdict":"PASS","post_stop_commits":1}')
            self.check([str(path)], "FAIL", 1)

    def test_verified_cli(self):
        with tempfile.TemporaryDirectory() as folder:
            fixture = Fixture(folder)
            paths = [str(fixture.report), str(fixture.state)]
            fixture.write(fixture.pair())
            self.check(paths, "OK", 0)
            self.check(paths, "UNKNOWN", 2)
            fixture.issue()
            fixture.write(fixture.pair(outcomes={"a": 11, "b": 3}))
            self.check(paths, "FAIL", 1)
