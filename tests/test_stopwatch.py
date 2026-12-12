"""计时渲染、会话存储与 CLI 端到端测试。"""

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

from datetime import date, datetime
from pathlib import Path

from stopwatch import SessionStore, format_hms
from stopwatch.cli import main
from stopwatch.core.timer import elapsed_line


class FormatTest(unittest.TestCase):
    def test_hms(self):
        self.assertEqual(format_hms(0), "00:00:00")
        self.assertEqual(format_hms(3725), "01:02:05")
        self.assertEqual(format_hms(36000), "10:00:00")
        self.assertEqual(format_hms(-5), "00:00:00")

    def test_elapsed_line(self):
        self.assertEqual(elapsed_line(90, "写代码"), "[写代码] 00:01:30")
        self.assertEqual(elapsed_line(90), "00:01:30")


class SessionStoreTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "sessions.json"
        self.store = SessionStore(self.path)
        self.morning = datetime(2026, 11, 28, 9, 0, 0)
        self.yesterday = datetime(2026, 11, 27, 10, 0, 0)

    def test_add_and_persist(self):
        self.store.add(self.morning, 300, "写代码")
        again = SessionStore(self.path)
        records = again.records()
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["seconds"], 300)
        self.assertEqual(records[0]["label"], "写代码")

    def test_filters_and_stats(self):
        self.store.add(self.morning, 300, "写代码")
        self.store.add(self.morning, 120, "写代码")
        self.store.add(self.yesterday, 600, "会议")
        stats = self.store.stats(day=datetime(2026, 11, 28).date())
        self.assertEqual(stats["today"]["count"], 2)
        self.assertEqual(stats["today"]["seconds"], 420)
        self.assertEqual(stats["total"]["count"], 3)
        self.assertEqual(stats["total"]["by_label"]["会议"]["seconds"], 600)

    def test_validation(self):
        with self.assertRaises(ValueError):
            self.store.add(self.morning, 0)
        with self.assertRaises(ValueError):
            self.store.add(self.morning, -5)
        with self.assertRaises(ValueError):
            self.store.add(self.morning, 1.5)  # 必须为整数秒

    def test_corrupt_file(self):
        self.path.write_text("{broken", encoding="utf-8")
        with self.assertRaises(ValueError):
            SessionStore(self.path)


class CliTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store_path = str(Path(tmp.name) / "sessions.json")

    def run_cli(self, *args):
        stdout, stderr = io.StringIO(), io.StringIO()
        code = 0
        with contextlib.redirect_stdout(stdout), \
                contextlib.redirect_stderr(stderr):
            try:
                code = main(list(args))
            except SystemExit as exc:  # argparse 用法错误
                code = exc.code if isinstance(exc.code, int) else 1
        return code, stdout.getvalue(), stderr.getvalue()

    def test_instant_and_stats(self):
        code, out, _ = self.run_cli("start", "--label", "写代码", "--instant",
                                    "--seconds", "300", "--store", self.store_path)
        self.assertEqual(code, 0, out)
        self.assertIn("已直接记录", out)
        code, out, _ = self.run_cli("stats", "--store", self.store_path)
        self.assertEqual(code, 0)
        self.assertIn("1 次", out)
        self.assertIn("00:05:00", out)

    def test_stats_json(self):
        self.run_cli("start", "--instant", "--seconds", "90",
                     "--label", "会议", "--store", self.store_path)
        code, out, _ = self.run_cli("stats", "--store", self.store_path, "--json")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(data["total"]["count"], 1)
        self.assertEqual(data["total"]["seconds"], 90)

    def test_instant_requires_positive_seconds(self):
        for bad in ("0", "-5"):
            code, _, err = self.run_cli("start", "--instant", "--seconds", bad,
                                        "--store", self.store_path)
            self.assertEqual(code, 1, bad)
            self.assertIn("秒数", err)

    def test_instant_without_seconds_errors(self):
        code, _, err = self.run_cli("start", "--instant", "--store", self.store_path)
        self.assertEqual(code, 1)
        self.assertIn("--seconds", err)

    def test_non_numeric_seconds_is_argparse_error(self):
        code, _, err = self.run_cli("start", "--instant", "--seconds", "abc",
                                    "--store", self.store_path)
        self.assertEqual(code, 2)  # argparse 类型错误退出码 2

    def test_empty_stats_hint(self):
        code, out, _ = self.run_cli("stats", "--store", self.store_path)
        self.assertEqual(code, 0)
        self.assertIn("今天还没有记录", out)


class ConsoleEncodingTest(unittest.TestCase):
    def test_chinese_output_under_cp1252_console(self):
        """英文 Windows(cp1252)控制台下,中文按 UTF-8 输出且不崩溃。"""
        env = {**os.environ, "PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0",
               "PYTHONPATH": str(Path(__file__).resolve().parents[1] / "src")}

        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(
                [sys.executable, "-m", "stopwatch", "stats",
                 "--store", str(Path(tmp) / "sessions.json")],
                capture_output=True, env=env)
        self.assertEqual(result.returncode, 0,
                         result.stderr.decode("utf-8", "replace"))
        self.assertIn("累计:0 次", result.stdout.decode("utf-8"))



if __name__ == "__main__":
    unittest.main()
