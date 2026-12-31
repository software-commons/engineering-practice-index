"""Exercise the two synthetic rules independently at the same tree and across gaps."""

import itertools
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from commons_engine import DataError, Engine, digest, encode, parse
from examples import trace


ROOT = Path(__file__).resolve().parents[1]
BASE = dict(requirement="accept-return", tested="r7", criterion="criterion-v2",
            check="receipt-age", revision="2", passed=True, scopedException=False,
            regressionRecord="premise", criterionRecord="premise")


class TraceTests(unittest.TestCase):
    def test_catalogue_and_independent_results(self):
        endpoints = (("receipt-age", "1", "criterion-v1"),
                     ("receipt-age", "2", "criterion-v2"),
                     ("receipt-only", "2", "criterion-v1"))
        records = ("premise", "conflict")
        flags = (True, False)
        for endpoint, requirement, tree, current, passed, exception, first, second in itertools.product(
            endpoints, ("accept-return", "accept-Return"), ("r7", "r07"),
            ("criterion-v2", "criterion-v1"), flags, flags, records, records
        ):
            name, revision, actual = endpoint
            report = dict(check=name, revision=revision, tested=tree, requirement=requirement,
                          criterion=current, passed=passed, scopedException=exception,
                          regressionRecord=first, criterionRecord=second)
            with self.subTest(report=report):
                item = trace.compare(report)
                self.assertEqual(item["testedCriterion"], actual)
                valid_run = tree == "r7" and (passed or exception)
                same = requirement == "accept-return"
                regression = same if first == "premise" else None
                criterion = current == actual == "criterion-v2" if second == "premise" else None
                self.check_result(item, "trace-regression", first, valid_run and regression,
                                  "requirement")
                self.check_result(item, "trace-criterion", second, valid_run and same and criterion,
                                  "currentCriterion")

    def check_result(self, item, op, record, value, field):
        result = item[op]["result"]
        disputed = record == "conflict"
        self.assertIs(result["value"], value)
        self.assertEqual(result["status"], "conflicting" if disputed else "unqualified")
        self.assertEqual(result["unknown"], [{"id": record, "field": field}] if disputed else [])
        self.assertEqual(result["input_sha256"], digest(encode(item[op]["request"])))
        self.assertIsNone(result["identity"]["approval"])

    def test_unmapped_revision_has_only_a_tree_check(self):
        for change in ({"check": "Receipt-age"}, {"revision": "02"},
                       {"check": "receipt-only", "revision": "1"}):
            report = dict(BASE, **change)
            item = trace.compare(report)
            report["passed"] = False
            self.assertTrue(item["report"]["passed"])
            self.assertIsNone(item["testedCriterion"])
            self.assertEqual(item["trace-criterion"], {"gap": "unmapped test revision"})
            self.check_result(item, "trace-regression", "premise", True, "requirement")

    def test_invalid_input_and_reader(self):
        for change in ({"regressionRecord": "Premise"}, {"criterionRecord": "absent"},
                       {"revision": 2}, {"passed": 1}, {"scopedException": None},
                       {"tested": ""}, {"testedCriterion": "criterion-v2"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                trace.compare(dict(BASE, **change))
        for field in BASE:
            with self.assertRaises(ValueError):
                trace.compare({k: v for k, v in BASE.items() if k != field})
        with patch.object(trace, "VERSION", "1.2.1"), self.assertRaises(ValueError):
            trace.compare(BASE)
        for op in trace.PINS:
            with patch.dict(trace.PINS, {op: "0" * 64}), self.assertRaises(DataError):
                trace.compare(BASE)

    def test_cli_and_full_replay(self):
        def invoke(*args):
            return subprocess.run([sys.executable, "-B", "-m", "examples.trace", *args],
                                  cwd=ROOT, capture_output=True, timeout=30)

        compact = json.loads(invoke().stdout)
        run = invoke("--full")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(run.stdout, invoke("--full").stdout)
        full = parse(run.stdout)
        self.assertTrue(full["synthetic"])
        self.assertFalse(full["published"])
        self.assertEqual(len(full["comparisons"]), 7)
        for name, case in full["comparisons"].items():
            brief = compact["comparisons"][name]
            self.assertEqual(brief["report"], case["report"])
            for op in trace.PINS:
                if "gap" in case[op]:
                    self.assertEqual(brief[op], case[op])
                    continue
                doc = parse((ROOT / "fixtures" / op / "knowledge.json").read_bytes())
                replay = Engine(doc).run(op, **case[op]["request"])
                self.assertEqual(encode(replay), encode(case[op]["result"]))
                self.assertEqual(brief[op], {k: replay[k] for k in ("status", "value", "unknown")})

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "report.json"
            path.write_bytes(encode(BASE))
            self.assertEqual(parse(invoke(path, "--full").stdout)["comparisons"]["supplied"],
                             full["comparisons"]["current"])
            for raw in (b'{"passed":false,' + encode(BASE)[1:], b" " * 65536 + encode(BASE)):
                path.write_bytes(raw)
                bad = invoke(path)
                self.assertEqual(bad.returncode, 2)
                self.assertEqual(bad.stdout, b"")
