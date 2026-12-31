"""Compare the two synthetic trace rules using an explicit test catalogue."""

import argparse
import json
from pathlib import Path
import sys

from commons_engine import Engine, VERSION, encode, parse


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
PINS = {
    "trace-regression": "a064406336e08d72c30a11cdd26bbea1490317b3ddbecb9cdb87b47dd8bf7fe7",
    "trace-criterion": "d0ad05212cb39f67e9f2187b852aa8c6ef6ad25d64ff10fc9b649403c5b530e3",
}
# These synthetic bindings describe what a particular test revision exercised.
COVERAGE = {
    ("receipt-age", "1"): "criterion-v1",
    ("receipt-age", "2"): "criterion-v2",
    ("receipt-only", "2"): "criterion-v1",
}
TEXT = {"requirement", "tested", "criterion", "check", "revision"}
FLAGS = {"passed", "scopedException"}
RECORDS = {"regressionRecord", "criterionRecord"}


def compare(report):
    """Return both requests and complete results, with gaps outside the interpreter."""
    if VERSION != "1.1.1":
        raise ValueError("Use Commons Engine 1.1.1")
    if type(report) is not dict or report.keys() != TEXT | FLAGS | RECORDS:
        raise ValueError("Expected exactly the documented report fields")
    if any(type(report[k]) is not str or not report[k].strip() for k in TEXT | RECORDS):
        raise ValueError("Expected nonempty identifiers, including the test revision")
    if any(type(report[k]) is not bool for k in FLAGS):
        raise ValueError("Expected Boolean pass and exception flags")
    if any(report[k] not in ("premise", "conflict") for k in RECORDS):
        raise ValueError("Choose premise or conflict separately for each fixture")

    def run(name, **request):
        reader = Engine.open(FIXTURES / name, sha256=PINS[name])
        return dict(request=request, result=reader.run(name, **request))

    common = {k: report[k] for k in ("requirement", "tested", "passed", "scopedException")}
    tested = COVERAGE.get((report["check"], report["revision"]))
    output = {
        "report": dict(report),
        "testedCriterion": tested,
        "trace-regression": run("trace-regression", id=report["regressionRecord"], **common),
    }
    if tested is None:
        output["trace-criterion"] = {"gap": "unmapped test revision"}
    else:
        output["trace-criterion"] = run(
            "trace-criterion", id=report["criterionRecord"], criterion=report["criterion"],
            testedCriterion=tested, **common
        )
    return output


def examples():
    current = dict(requirement="accept-return", tested="r7", criterion="criterion-v2",
                   check="receipt-age", revision="2", passed=True, scopedException=False,
                   regressionRecord="premise", criterionRecord="premise")
    return {
        "current": current,
        "older-test": dict(current, revision="1"),
        "different-test": dict(current, check="receipt-only"),
        "older-request": dict(current, criterion="criterion-v1"),
        "older-exception": dict(current, revision="1", passed=False, scopedException=True),
        "current-in-dispute": dict(current, criterionRecord="conflict"),
        "missing-binding": dict(current, revision="3"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", nargs="?", type=Path, help="one synthetic JSON report")
    parser.add_argument("--full", action="store_true", help="keep exact requests and full evidence")
    args = parser.parse_args()
    try:
        reports = examples()
        if args.report:
            if not args.report.is_file():
                raise ValueError("Expected a regular report file")
            with args.report.open("rb") as stream:
                raw = stream.read(65537)
            if len(raw) > 65536:
                raise ValueError("Report exceeds 64 KiB")
            reports = {"supplied": parse(raw)}
        comparisons = {name: compare(report) for name, report in reports.items()}
    except (OSError, ValueError) as error:
        parser.error(str(error))

    output = dict(synthetic=True, published=False, comparisons=comparisons)
    if args.full:
        sys.stdout.buffer.write(encode(output))
        return
    for item in comparisons.values():
        for op in PINS:
            if "result" in item[op]:
                result = item[op]["result"]
                item[op] = {field: result[field] for field in ("value", "status", "unknown")}
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
