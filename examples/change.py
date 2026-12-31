"""Follow one fictional requirement change through three independent fixture checks."""

import argparse
import sys

from commons_engine import Engine, VERSION, encode
from . import refactor, trace


# This invented ticket is the only link between source r7 and the build label.
TICKET = dict(id="returns-30", requirement="accept-return", criterion="criterion-v2",
              tree="r7", build="build-8", previous="build-7", author="ash")
PINS = {
    "review-change": refactor.PINS["review-change"],
    "trace-criterion": trace.PINS["trace-criterion"],
    "apply-revision": "29d27988225f41a163dc8e5fd8f13fe660c47d053393c9bc6cc6b8e5125065d6",
}


def examples():
    """Each case has its own log. No identifiers carry across cases."""
    def log(**edits):
        entries = {
            "review": dict(id="sign-1", step=1, ticket="returns-30", record="premise",
                           reviewer="brook", day=10, tree="r7"),
            "test": dict(id="run-2", step=2, ticket="returns-30", record="premise",
                         tree="r7", check="receipt-age", revision="2", passed=True),
            "approval": dict(id="decision-4", step=4, ticket="returns-30", build="build-8",
                             review="sign-1", test="run-2", exception=None),
            "rollback": dict(id="plan-5", step=5, ticket="returns-30", build="build-8",
                             restore="build-7"),
            "application": dict(step=6, day=17, ticket="returns-30", record="premise",
                                build="build-8", approval="decision-4", rollback="plan-5"),
        }
        for name, edits_for_entry in edits.items():
            if edits_for_entry is None:
                entries[name] = None
            else:
                entries[name].update(edits_for_entry)
        return entries

    def exception(**edits):
        waiver = dict(id="exc-3", step=3, ticket="returns-30", test="run-2", tree="r7",
                      check="receipt-age", revision="2", criterion="criterion-v2")
        waiver.update(edits)
        return dict(log(test=dict(passed=False), approval=dict(exception="exc-3")), exception=waiver)

    return {
        "matched": log(),
        "other-review": log(review=dict(id="sign-9")),
        "other-run": log(test=dict(id="run-9")),
        "other-plan": log(rollback=dict(id="plan-9")),
        "other-decision": log(approval=dict(id="decision-9")),
        "other-ticket": log(approval=dict(ticket="returns-29")),
        "wrong-build": log(application=dict(build="build-9")),
        "wrong-restore": log(rollback=dict(restore="build-6")),
        "late-test": log(test=dict(step=3), approval=dict(step=2)),
        "late-plan": log(rollback=dict(step=6)),
        "self-review": log(review=dict(reviewer="ash-build")),
        "stale": log(application=dict(day=18)),
        "old-test": log(test=dict(revision="1")),
        "unmapped": log(test=dict(revision="3")),
        "failed": log(test=dict(passed=False)),
        "exception": exception(),
        "old-exception": exception(revision="1"),
        "disputed": log(test=dict(record="conflict")),
        "missing-plan": log(rollback=None),
        "withdrawn": log(review=dict(record="withdrawn")),
    }


def inspect(entries):
    """Compare trusted example entries. Keep local results separate from cross-entry gaps."""
    if VERSION != "1.1.1":
        raise ValueError("Use Commons Engine 1.1.1")
    review, test, decision, plan, event = (entries[k] for k in
                                          ("review", "test", "approval", "rollback", "application"))
    gaps = [name + " ticket" for name, row in entries.items() if row and row["ticket"] != TICKET["id"]]
    for key, required, actual in [
        ("review link", decision["review"], review["id"]),
        ("run link", decision["test"], test["id"]),
        ("approval link", event["approval"], decision["id"]),
    ]:
        if required != actual:
            gaps.append(key)
    if not review["tree"] == test["tree"] == TICKET["tree"]:
        gaps.append("source tree")
    if not decision["build"] == event["build"] == TICKET["build"]:
        gaps.append("target build")
    if plan is not None:
        if plan["id"] != event["rollback"] or plan["build"] != event["build"]:
            gaps.append("rollback link")
        if plan["restore"] != TICKET["previous"]:
            gaps.append("restore target")
    if not 0 < review["step"] < test["step"] < decision["step"]:
        gaps.append("review, test and approval order")

    waiver = entries.get("exception")
    scoped = bool(waiver and waiver["id"] == decision["exception"]
                  and waiver["ticket"] == test["ticket"] == TICKET["id"]
                  and waiver["test"] == test["id"] and waiver["criterion"] == TICKET["criterion"]
                  and all(waiver[k] == test[k] for k in ("tree", "check", "revision"))
                  and test["step"] < waiver["step"] < decision["step"])
    if (waiver or decision["exception"]) and not scoped:
        gaps.append("exception scope")

    def run(name, record, **inputs):
        if record == "withdrawn":
            return dict(gaps=["withdrawn premise"])
        request = dict(id=record, **inputs)
        reader = Engine.open(trace.FIXTURES / name, sha256=PINS[name])
        return dict(request=request, result=reader.run(name, **request))

    signed = refactor.review(dict(author=TICKET["author"], reviewer=review["reviewer"],
                                  reviewed=review["tree"], signedDay=review["day"],
                                  today=event["day"], reviewRecord=review["record"]))
    covered = trace.COVERAGE.get((test["check"], test["revision"]))
    if covered is None:
        tested = dict(gaps=["unmapped test revision"])
    else:
        tested = run("trace-criterion", test["record"], requirement=TICKET["requirement"],
                     criterion=TICKET["criterion"], tested=test["tree"], testedCriterion=covered,
                     passed=test["passed"], scopedException=scoped)
    if plan is None:
        applied = dict(gaps=["missing rollback plan"])
    else:
        applied = run("apply-revision", event["record"], approved=decision["build"],
                      rollback=plan["build"], approvalStep=decision["step"],
                      rollbackStep=plan["step"], applyStep=event["step"])

    checks = {"review-change": signed, "trace-criterion": tested, "apply-revision": applied}
    linked = not gaps and all(item.get("result", {}).get("status") == "unqualified"
                              and item["result"]["value"] is True for item in checks.values())
    return dict(entries=entries, checks=checks, gaps=gaps, linked=linked,
                usedException=linked and scoped and not test["passed"])


def label(check):
    if "gaps" in check:
        return ", ".join(check["gaps"])
    result = check["result"]
    if result["status"] != "unqualified":
        return result["status"]
    return "true" if result["value"] is True else "false"


def main():
    cases = examples()
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("case", nargs="?", choices=cases, help="one case, default all")
    parser.add_argument("--full", action="store_true", help="show the ticket, log and full reader traces")
    args = parser.parse_args()
    try:
        results = {k: inspect(v) for k, v in cases.items() if args.case in (None, k)}
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if args.full:
        sys.stdout.buffer.write(encode(dict(synthetic=True, qualified=False, ticket=TICKET, cases=results)))
        return
    print("Synthetic only. All Boolean results are unqualified. No release decision.")
    print("case | review | regression | application | links")
    for name, item in results.items():
        cells = [label(item["checks"][op]) for op in PINS]
        state = "linked by exception" if item["usedException"] else "linked" if item["linked"] else "held"
        print(" | ".join([name, *cells, ", ".join([state, *item["gaps"]])]))


if __name__ == "__main__":
    main()
