"""Check the local fixture answers separately from the synthetic change links."""

from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from commons_engine import DataError, digest, encode, parse
from examples import change


REVIEW, TEST, APPLY = "review-change", "trace-criterion", "apply-revision"


class ChangeTests(unittest.TestCase):
    def test_results_and_provenance(self):
        for name, log in change.examples().items():
            with self.subTest(case=name):
                item = change.inspect(log)
                self.assertEqual(item["linked"], name in {"matched", "exception"})
                self.assertEqual(item["usedException"], name == "exception")
                for op, check in item["checks"].items():
                    if "gaps" in check:
                        self.assertNotIn("request", check)
                        self.assertNotIn("result", check)
                        continue
                    result = check["result"]
                    self.assertEqual(result["operation"], op)
                    self.assertEqual(result["identity"]["sha256"], change.PINS[op])
                    self.assertIsNone(result["identity"]["approval"])
                    self.assertEqual(result["input_sha256"], digest(encode(check["request"])))
                    self.assertTrue(result["trace"])
                    if name != "disputed" or op != TEST:
                        self.assertEqual(result["status"], "unqualified")

    def test_three_true_values_do_not_establish_the_links(self):
        baseline = change.inspect(change.examples()["matched"])["checks"]
        for name, gap in [
            ("other-review", "review link"), ("other-run", "run link"),
            ("other-plan", "rollback link"), ("other-ticket", "approval ticket"),
            ("other-decision", "approval link"),
            ("wrong-build", "target build"), ("wrong-restore", "restore target"),
            ("late-test", "review, test and approval order"),
        ]:
            item = change.inspect(change.examples()[name])
            expected = [gap, "rollback link"] if name == "wrong-build" else [gap]
            self.assertEqual(item["gaps"], expected)
            for check in item["checks"].values():
                self.assertIs(check["result"]["value"], True)
            if name != "late-test":
                self.assertEqual(item["checks"], baseline)
        for entry in change.examples()["matched"]:
            log = change.examples()["matched"]
            log[entry]["ticket"] = "returns-31"
            self.assertFalse(change.inspect(log)["linked"])

    def test_local_failures_and_gaps(self):
        for name, op in [("self-review", REVIEW), ("stale", REVIEW), ("old-test", TEST),
                         ("failed", TEST), ("late-plan", APPLY)]:
            checks = change.inspect(change.examples()[name])["checks"]
            self.assertIs(checks[op]["result"]["value"], False)
        for name, op, reason in [("missing-plan", APPLY, "missing rollback plan"),
                                 ("unmapped", TEST, "unmapped test revision"),
                                 ("withdrawn", REVIEW, "withdrawn premise")]:
            checks = change.inspect(change.examples()[name])["checks"]
            self.assertEqual(checks[op]["gaps"], [reason])
        for entry, op in [("review", REVIEW), ("test", TEST), ("application", APPLY)]:
            log = change.examples()["matched"]
            log[entry]["record"] = "conflict"
            item = change.inspect(log)
            self.assertFalse(item["linked"])
            result = item["checks"][op]["result"]
            self.assertEqual(result["status"], "conflicting")
            self.assertIsNone(result["value"])
            self.assertTrue(result["unknown"])
            log[entry]["record"] = "withdrawn"
            self.assertEqual(change.inspect(log)["checks"][op]["gaps"], ["withdrawn premise"])

    def test_exception_scope_and_order(self):
        check = change.inspect(change.examples()["exception"])["checks"][TEST]
        self.assertFalse(check["request"]["passed"])
        self.assertTrue(check["request"]["scopedException"])
        self.assertIs(check["result"]["value"], True)
        for field, value in [
            ("id", "exc-4"), ("ticket", "other"), ("test", "run-3"), ("tree", "r6"),
            ("check", "receipt-only"), ("revision", "1"), ("criterion", "criterion-v1"),
            ("step", 2), ("step", 4),
        ]:
            log = change.examples()["exception"]
            log["exception"][field] = value
            item = change.inspect(log)
            self.assertIn("exception scope", item["gaps"])
            self.assertIs(item["checks"][TEST]["request"]["scopedException"], False)
            self.assertIs(item["checks"][TEST]["result"]["value"], False)
            self.assertFalse(item["linked"])
        old = change.examples()["exception"]
        old["test"]["revision"] = old["exception"]["revision"] = "1"
        self.assertFalse(change.inspect(old)["linked"])

    def test_day_limits_and_application_order(self):
        for day in (9, 10, 17, 18):
            for approval, rollback, end in [(4, 1, 6), (4, 5, 6), (4, 6, 6), (6, 4, 6), (4, 0, 6)]:
                log = change.examples()["matched"]
                log["application"].update(day=day, step=end)
                log["approval"]["step"] = approval
                log["rollback"]["step"] = rollback
                ok = 10 <= day <= 17 and 0 < approval < end and 0 < rollback < end
                self.assertEqual(change.inspect(log)["linked"], ok)
        with patch.object(change, "VERSION", "other"), self.assertRaises(ValueError):
            change.inspect(change.examples()["matched"])
        with patch.dict(change.PINS, {APPLY: "0" * 64}), self.assertRaises(DataError):
            change.inspect(change.examples()["matched"])

    def test_command(self):
        def run(*args):
            return subprocess.run([sys.executable, "-B", "-m", "examples.change", *args],
                                  cwd=Path(__file__).resolve().parents[1], capture_output=True,
                                  timeout=30)

        compact = run()
        self.assertEqual(compact.returncode, 0, compact.stderr)
        self.assertIn(b"other-plan | true | true | true | held, rollback link", compact.stdout)
        self.assertIn(b"linked by exception", compact.stdout)
        full = run("other-plan", "--full")
        self.assertEqual(full.returncode, 0, full.stderr)
        data = parse(full.stdout)
        self.assertTrue(data["synthetic"])
        self.assertFalse(data["qualified"])
        self.assertEqual(data["cases"], {"other-plan": change.inspect(change.examples()["other-plan"])})
        for args in [("unknown",), ("matched", "stale"), ("--fu",)]:
            bad = run(*args)
            self.assertEqual((bad.returncode, bad.stdout), (2, b""))
            self.assertNotIn(b"Traceback", bad.stderr)
