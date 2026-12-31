"""Offline consistency checks for the historical EP-CONTROL-01 research snapshot."""

from collections import Counter
from hashlib import sha256
from pathlib import Path
import unittest

from commons_engine import encode, parse
from jsonschema import Draft202012Validator, ValidationError


ROOT = Path(__file__).resolve().parents[1]
RECORDS = ROOT / "sces/records"
CAMPAIGN = "EP-CONTROL-01"
PROCEDURES = {
    "079": ("5.1.2", "configuration-plan"),
    "080": ("5.1.3", "product-change-tracking-and-evaluation"),
    "081": ("5.1.4", "controlled-item-and-version-identification"),
    "082": ("5.1.5", "change-control-procedures"),
    "083": ("5.1.6", "configuration-status-records"),
}


def load(path):
    return parse(path.read_bytes())


def rows(path):
    return [parse(line) for line in path.read_bytes().splitlines()]


def record(ref):
    return RECORDS / ref["kind"] / f"{ref['id']}--{ref['revision']}.json"


def candidates():
    for path in (ROOT / "registry/candidates").rglob("*.json"):
        lead = load(path)
        if lead.get("campaign") == CAMPAIGN:
            yield path, lead


class ChangeAuthorityTests(unittest.TestCase):
    def test_population_and_identity(self):
        schema = load(ROOT / "schemas/domain/procedure-candidate.v1.schema.json")
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema)
        snapshot = load(ROOT / "registry/coverage/snapshots/ep-control-01.json")
        self.assertEqual(snapshot["campaign"], CAMPAIGN)
        cells = Counter()
        keys = Counter()
        for path, lead in candidates():
            validator.validate(lead)
            ident = lead["id"]
            self.assertEqual(path, ROOT / "registry/candidates" / ident[:2] / f"{ident}.json")
            target = record(lead["claim"])
            self.assertEqual(sha256(target.read_bytes()).hexdigest(), lead["claim_sha256"])
            claim = load(target)
            self.assertEqual(claim["subject"], "candidate-" + ident)
            self.assertEqual((claim["predicate"], claim["category"], claim["modality"]),
                             ("identity", "normative", "conditional"))
            scope = claim["scope"]
            keys[scope["revision"], scope["procedure"]] += 1
            number = scope["procedure"].removeprefix("SWE-")
            self.assertEqual((scope["section"], claim["value"]), PROCEDURES[number])
            self.assertEqual((scope["role"], scope["baseline"]), ("project-manager", "untailored"))
            cutoff = {"NPR-7150.2C": "2004-09-27", "NPR-7150.2D": "2022-03-08"}
            self.assertEqual(scope["nonretroactivity-reference"], cutoff[scope["revision"]])
            self.assertEqual((scope["matrix-authority-a-to-e"], scope["matrix-authority-f"]),
                             ("Center", "CIO"))
            cells.update(scope[f"class-{col}"] for col in "abcdef")
            if number == "082":
                self.assertEqual(scope["part-a"], "control-levels-per-identified-item")
                self.assertEqual(scope["part-b"], "change-authorizers")
                self.assertEqual(scope["part-c"], "change-makers-per-level")
                self.assertEqual(scope["actor-kind"], "persons-or-groups")
            with self.assertRaises(ValidationError):
                validator.validate(dict(lead, status="admitted"))
        expected = {(f"NPR-7150.2{ed}", f"SWE-{n}"): 1 for ed in "CD" for n in PROCEDURES}
        self.assertEqual(keys, expected)
        self.assertEqual(cells, {"invoked": 50, "optional": 10})
        self.assertEqual(snapshot["counts"]["candidate_status"], {"pending-review": len(keys)})
        self.assertEqual(snapshot["counts"]["class_cells"], cells.total())
        self.assertEqual(snapshot["counts"]["marked"], cells["invoked"])
        self.assertEqual(snapshot["counts"]["blank"], cells["optional"])

    def test_chapter_and_matrix(self):
        log = load(ROOT / "research/change-authority/acquisitions.json")
        events = [entry["event"] for entry in log["events"]]
        passes = {(e["edition"], e["page"]): e for e in events if "rows" in e and "ranges" not in e}
        for _, lead in candidates():
            scope = load(record(lead["claim"]))["scope"]
            ed = scope["revision"][-1]
            number = scope["procedure"][-3:]
            table = passes[ed, "AppendixC"]
            self.assertTrue(table["header_checked"])
            row = table["rows"][number]
            body = passes[ed, "Chapter5"]["rows"][number]
            self.assertEqual(row["section"], scope["section"])
            self.assertEqual(row["marks"], ["X", "X", "X", "X", "", "X"])
            for col, mark in zip("abcdef", row["marks"], strict=True):
                self.assertEqual(scope[f"class-{col}"], "invoked" if mark == "X" else "optional")
            self.assertEqual(row["folded_sha256"], body["folded_sha256"])
            self.assertEqual(len(body["sections"]), 4 if number == "082" else 1)
            for page in ("AppendixC", "Chapter5"):
                original, = [e for e in events if (e["edition"], e["page"]) == (ed, page)
                             and "ranges" in e]
                self.assertEqual(original["sha256"], passes[ed, page]["sha256"])
                if page == "AppendixC":
                    self.assertEqual(original["rows"][number]["marks"], row["marks"])
                    self.assertEqual(original["rows"][number]["authorities"], ["Center", "CIO"])

    def test_receipts_and_role_boundaries(self):
        log = load(ROOT / "research/change-authority/acquisitions.json")
        acquired = {}
        for row in log["events"]:
            event = row["event"]
            self.assertEqual(sha256(encode(event)).hexdigest(), row["sha256"])
            if "ranges" in event:
                key = "/".join([event["tool"], event["edition"], event["page"]])
                self.assertNotIn(key, acquired)
                acquired[key] = event
        trace = rows(ROOT / "sces/artifacts/change-authority/research.jsonl")
        self.assertEqual(len(trace), 12)
        self.assertEqual({r["capture"] for r in trace}, set(acquired))
        for r in trace:
            event = acquired[r["capture"]]
            for field in ("execution", "locator", "sha256", "retrieved_at"):
                self.assertEqual(r[field], event[field])
            self.assertEqual(load(record(r["source"]))["captured_sha256"], r["sha256"])

        edges = [load(p) for p in (RECORDS / "dependency").glob("*.json")]
        for _, lead in candidates():
            claim = load(record(lead["claim"]))
            scope = claim["scope"]
            pages = {}
            for edge in edges:
                if edge["claim"] != lead["claim"]:
                    continue
                source = load(record(edge["basis"]))
                receipt, = [r for r in trace if r["source"] == edge["basis"]]
                self.assertEqual(source["locator"], receipt["locator"])
                self.assertEqual(source["scope"]["revision"], scope["revision"])
                self.assertEqual(source["origin"], "nasa-npr-7150-2")
                page = acquired[receipt["capture"]]["page"]
                self.assertNotIn(page, pages)
                pages[page] = edge["relation"]
                if page in ("Chapter5", "AppendixC"):
                    self.assertIn(scope["section"], edge["citation"]["locator"])
            expected = dict.fromkeys(["Chapter5", "AppendixC", "Preface", "Chapter2", "Chapter3"], "support")
            if scope["procedure"] == "SWE-082":
                expected["Chapter4"] = "context"
            self.assertEqual(pages, expected)
