"""Independent expected predicates for the fictional r7 account review."""

from itertools import product
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from commons_engine import DataError, digest, encode, parse
from examples import refactor


REVIEW = "review-change"
BEHAVIOR = "classify-refactor"


def packet(**updates):
    return dict(refactor.examples()["at-limit"], **updates)


class RefactorTests(unittest.TestCase):
    def check(self, item, record, field, value):
        result = item["result"]
        disputed = record == "conflict"
        self.assertIs(result["value"], value)
        self.assertEqual(result["status"], "conflicting" if disputed else "unqualified")
        self.assertEqual(result["unknown"], [{"id": record, "field": field}] if disputed else [])
        self.assertEqual(result["input_sha256"], digest(encode(item["request"])))
        self.assertTrue(result["trace"])
        self.assertIsNone(result["identity"]["approval"])

    def test_review_roles_identity_time_and_revision(self):
        ids = {"ash": "A", "ash-build": "A", "brook": "B", "cam": "C"}
        same_samples = refactor.inspect(packet())[BEHAVIOR]
        for author, reviewer, today, revision, record in product(
            ids, ids, (9, 10, 17, 18), ("r7", "r6"), ("premise", "conflict")
        ):
            item = refactor.inspect(packet(author=author, reviewer=reviewer, today=today,
                                           reviewed=revision, reviewRecord=record))
            independent = ids[author] != ids[reviewer]
            self.assertIs(item[REVIEW]["request"]["independent"], independent)
            self.assertEqual(item[REVIEW]["request"]["ageDays"], today - 10)
            valid = independent and reviewer != "cam" and 10 <= today <= 17
            revision_ok = revision == "r7" if record == "premise" else None
            self.check(item[REVIEW], record, "revision", valid and revision_ok)
            self.assertEqual(item[BEHAVIOR], same_samples)

    def test_pair_count_effects_intent_and_contract(self):
        same_review = refactor.inspect(packet())[REVIEW]
        for count, change_reply, change_store, intent, contract, record in product(
            (2, 3, 4), (True, False), (True, False), ("structural", "behavioral"),
            ("account-v2", "account-v1"), ("premise", "conflict")
        ):
            report = packet(contract=contract, contractRecord=record, intent=intent)
            rows = report["samples"]
            rows.append(dict(rows[0], start="extra"))
            del rows[count:]
            changed = []
            if change_reply:
                rows[1]["after"]["reply"] = "saved"
                changed.append("reply")
            if change_store:
                rows[1]["after"]["stored"] = "xyz"
                changed.append("stored")
            item = refactor.inspect(report)
            self.assertEqual(item[REVIEW], same_review)
            result = item[BEHAVIOR]
            self.assertEqual(result["request"]["pairs"], count)
            self.assertEqual(result["request"]["differences"], int(bool(changed)))
            self.assertEqual(result["changes"], [dict(index=1, fields=changed)] if changed else [])
            valid = count >= 3 and intent == "structural" and not changed
            contract_ok = contract == "account-v2" if record == "premise" else None
            self.check(result, record, "contract", valid and contract_ok)

    def test_changes_keep_locations_and_original_observations(self):
        report = refactor.examples()["lost-update"]
        report["samples"][2]["after"]["reply"] = "saved"
        item = refactor.inspect(report)
        self.assertEqual(item[BEHAVIOR]["changes"], [
            dict(index=0, fields=["stored"]), dict(index=2, fields=["reply"])])
        self.assertEqual(item[BEHAVIOR]["request"]["differences"], 2)
        report["samples"].reverse()
        reversed_item = refactor.inspect(report)
        self.assertEqual(reversed_item[BEHAVIOR]["result"], item[BEHAVIOR]["result"])
        self.assertEqual(reversed_item[BEHAVIOR]["changes"][0], dict(index=0, fields=["reply"]))
        self.assertEqual(item["report"]["samples"][0]["after"]["stored"], "abc")

    def test_gaps_preserve_unrelated_checks(self):
        for side in ("author", "reviewer"):
            for alias, reason in (("Ash", "unknown"), ("team", "ambiguous")):
                item = refactor.inspect(packet(**{side: alias}))
                self.assertEqual(item[REVIEW]["gaps"], [f"{reason} {side}"])
                self.assertNotIn("request", item[REVIEW])
                self.assertTrue(item[BEHAVIOR]["result"]["value"])
        lost = refactor.examples()["lost-update"]
        lost["samples"][0]["after"]["reply"] = None
        lost["tested"] = "r6"
        result = refactor.inspect(lost)
        self.assertEqual(result[BEHAVIOR], {
            "changes": [dict(index=0, fields=["stored"])],
            "gaps": ["samples outside r7", "missing samples[0].after.reply"]})
        self.assertTrue(result[REVIEW]["result"]["value"])
        for field, held, other in (("reviewRecord", REVIEW, BEHAVIOR),
                                   ("contractRecord", BEHAVIOR, REVIEW)):
            item = refactor.inspect(packet(**{field: "withdrawn"}))
            self.assertEqual(item[held]["gaps"], ["withdrawn premise"])
            self.assertNotIn("result", item[held])
            self.assertTrue(item[other]["result"]["value"])

    def test_unusable_reports_and_pins(self):
        pair = packet()["samples"][0]
        for report in (None, {}, packet(today=True), packet(signedDay=-1), packet(today=1000001),
                       packet(author=""), packet(role="maintainer"), packet(tested=False),
                       packet(contractRecord="else"), packet(reviewRecord=None),
                       packet(samples=[pair, dict(pair)]), packet(samples=[pair] * 65),
                       packet(samples=[{}]), packet(samples=[dict(pair, after={})]),
                       packet(samples=[dict(pair, before=dict(pair["before"], stored=1))])):
            with self.assertRaises(ValueError):
                refactor.inspect(report)
        with patch.object(refactor, "VERSION", "1.2.0"), self.assertRaises(ValueError):
            refactor.inspect(packet())
        for name in (REVIEW, BEHAVIOR):
            with patch.dict(refactor.PINS, {name: "0" * 64}), self.assertRaises(DataError):
                refactor.inspect(packet())

    def test_reject_deeply_nested_sample_before_copy(self):
        cmd = [sys.executable, "-B", "-m", "examples.refactor"]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested.json"
            raw = encode(packet(samples=[]))
            for depth in (550, 1500):
                with self.subTest(depth=depth):
                    path.write_bytes(raw.replace(b"[]", b"[" * depth + b"]" * depth))
                    result = subprocess.run([*cmd, path, "--full"], capture_output=True, timeout=30)
                    self.assertEqual((result.returncode, result.stdout), (2, b""))
                    self.assertNotIn(b"Traceback", result.stderr)

    def test_command(self):
        cmd = [sys.executable, "-B", "-m", "examples.refactor"]
        examples = parse(subprocess.check_output(cmd, timeout=30))
        self.assertTrue(examples["synthetic"])
        self.assertFalse(examples["published"])
        self.assertEqual(len(examples["comparisons"]), 10)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "case.json"
            supplied = refactor.examples()["lost-update"]
            path.write_bytes(encode(supplied))
            out = parse(subprocess.check_output([*cmd, path, "--full"], timeout=30))
            self.assertEqual(out["comparisons"]["supplied"], refactor.inspect(supplied))
            for raw in (b'{"a":1,"a":2}', b"\xff", b" " * 65537):
                path.write_bytes(raw)
                error = subprocess.run([*cmd, path], capture_output=True, timeout=30)
                self.assertEqual((error.returncode, error.stdout), (2, b""))


if __name__ == "__main__":
    unittest.main()
