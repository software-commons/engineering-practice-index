"""Inspect sign-off and paired observations for a fictional account change at r7."""

import argparse
from copy import deepcopy
import json
from pathlib import Path
import sys

from commons_engine import Engine, VERSION, encode, parse

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
PINS = {
    "review-change": "e3b4aa4d96a1cfd983afb710bfe6ab07c3302b8bd815828a7b639a16f400f42a",
    "classify-refactor": "ef2711aeb25cc7550cd94bdbbc298407eb0353795cf6202b53361736ee892e28",
}
PEOPLE = {
    "A": ("maintainer", {"ash", "ash-build", "team"}),
    "B": ("maintainer", {"brook", "team"}),
    "C": ("observer", {"cam"}),
}
FIELDS = {"author", "reviewer", "reviewed", "signedDay", "today", "tested", "contract",
          "intent", "samples", "reviewRecord", "contractRecord"}
EFFECTS = ("reply", "stored")


def text(value):
    if type(value) is not str or not value.strip():
        raise ValueError("Expected a nonempty string")
    return value


def run(name, record, gaps, **inputs):
    if record == "withdrawn":
        gaps.append("withdrawn premise")
    elif record not in ("premise", "conflict"):
        raise ValueError("Choose premise, conflict or withdrawn")
    if gaps:
        return dict(gaps=gaps)
    reader = Engine.open(FIXTURES / name, sha256=PINS[name])
    request = dict(id=record, **inputs)
    return dict(request=request, result=reader.run(name, **request))


def review(report):
    people = {}
    gaps = []
    for side in ("author", "reviewer"):
        alias = text(report[side])
        matches = [person for person, (_, aliases) in PEOPLE.items() if alias in aliases]
        people[side] = matches
        if len(matches) != 1:
            gaps.append(f"ambiguous {side}" if matches else f"unknown {side}")
    for day in ("signedDay", "today"):
        if type(report[day]) is not int or not 0 <= report[day] <= 1000000:
            raise ValueError("Day numbers must be integers in 0 through 1000000")
    reviewed = text(report["reviewed"])
    inputs = {}
    if not gaps:
        inputs = dict(reviewed=reviewed, ageDays=report["today"] - report["signedDay"],
                      independent=people["author"] != people["reviewer"],
                      role=PEOPLE[people["reviewer"][0]][0])
    return dict(people=people, **run("review-change", report["reviewRecord"], gaps, **inputs))


def behavior(report):
    samples = report["samples"]
    if type(samples) is not list or len(samples) > 64:
        raise ValueError("Expected a list of up to 64 pairs")
    seen = set()
    changes = []
    gaps = []
    if text(report["tested"]) != "r7":
        gaps.append("samples outside r7")
    for i, pair in enumerate(samples):
        if type(pair) is not dict or pair.keys() != {"start", "requested", "before", "after"}:
            raise ValueError("Expected start, requested, before and after in each pair")
        key = text(pair["start"]), text(pair["requested"])
        if key in seen:
            raise ValueError("Repeated starting name and requested name")
        seen.add(key)
        for side in ("before", "after"):
            values = pair[side]
            if type(values) is not dict or values.keys() != set(EFFECTS):
                raise ValueError("Expected reply and stored in each observation")
            for field, value in values.items():
                if value is None:
                    gaps.append(f"missing samples[{i}].{side}.{field}")
                else:
                    text(value)
        differing = [field for field in EFFECTS
                     if pair["before"][field] is not None and pair["after"][field] is not None
                     and pair["before"][field] != pair["after"][field]]
        if differing:
            changes.append(dict(index=i, fields=differing))
    result = run("classify-refactor", report["contractRecord"], gaps,
                 pairs=len(samples), differences=len(changes),
                 contract=text(report["contract"]), intent=text(report["intent"]))
    return dict(changes=changes, **result)


def inspect(report):
    """Keep the two fixture results separate, including their unresolved inputs."""
    if VERSION != "1.1.1":
        raise ValueError("Use Commons Engine 1.1.1")
    if type(report) is not dict or report.keys() != FIELDS:
        raise ValueError("Expected exactly the documented refactor report fields")
    # Validate the bounded packet shape before copying any caller-supplied structure.
    reviewed = review(report)
    classified = behavior(report)
    return {"report": deepcopy(report), "review-change": reviewed, "classify-refactor": classified}


def examples():
    samples = []
    for start, requested, reply, stored in (("abc", "xyz", "saved", "xyz"),
                                             ("abc", "abc", "unchanged", "abc"),
                                             ("abc", "reserved", "denied", "abc")):
        response = dict(reply=reply, stored=stored)
        samples.append(dict(start=start, requested=requested, before=response, after=response.copy()))
    base = dict(author="ash", reviewer="brook", reviewed="r7", signedDay=10, today=17,
                tested="r7", contract="account-v2", intent="structural", samples=samples,
                reviewRecord="premise", contractRecord="premise")
    lost = deepcopy(base)
    lost["samples"][0]["after"]["stored"] = "abc"
    scenarios = {
        "at-limit": base,
        "self-review": dict(base, reviewer="ash-build"),
        "shared-alias": dict(base, reviewer="team"),
        "observer": dict(base, reviewer="cam"),
        "late": dict(base, today=18),
        "other-revision": dict(base, reviewed="r6", today=10),
        "lost-update": lost,
        "behavioral": dict(base, intent="behavioral"),
        "disputed": dict(base, contractRecord="conflict"),
        "withdrawn": dict(base, reviewRecord="withdrawn"),
    }
    return {name: deepcopy(report) for name, report in scenarios.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", nargs="?", type=Path, help="one synthetic JSON report")
    parser.add_argument("--full", action="store_true", help="include input and full Engine evidence")
    args = parser.parse_args()
    try:
        reports = examples()
        if args.report:
            if not args.report.is_file():
                raise ValueError("Expected a regular file")
            with args.report.open("rb") as stream:
                raw = stream.read(65537)
            if len(raw) > 65536:
                raise ValueError("Report exceeds 64 KiB")
            reports = {"supplied": parse(raw)}
        items = {name: inspect(report) for name, report in reports.items()}
    except (OSError, ValueError) as error:
        parser.error(str(error))
    output = dict(synthetic=True, published=False, proposal="r7", comparisons=items)
    if args.full:
        sys.stdout.buffer.write(encode(output))
        return
    for item in items.values():
        del item["report"]
        for name in PINS:
            if "result" in item[name]:
                result = item[name]["result"]
                item[name]["result"] = {k: result[k] for k in ("value", "status", "unknown")}
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
