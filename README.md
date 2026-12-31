# Engineering Practice Index

Compare repeatable ways to develop, review, test and maintain software.

The [adopted review process](ADOPTION.md) includes executable, synthetic examples for review-change, trace-regression, classify-refactor, apply-revision, trace-criterion. The charter below describes intended coverage. Scientific review, qualification and distribution remain open.

The tree-level example cannot distinguish successive criteria. Use the separate criterion check when the requirement changes. See [the new cases](fixtures/trace-criterion/cases.json).

## Trace a test across a requirement change

From a checkout with [Commons Engine 1.1.1](ADOPTION.md#records-and-replay) on the Python path, run these offline examples.

```sh
python -B -m examples.trace
python -B -m examples.trace --full
```

In this synthetic return policy, `criterion-v1` checks for a receipt. The current `criterion-v2` also requires a return within 30 days. Both rules expect requirement `accept-return` and tree `r7`. The example maps the exact test name and revision to what the test exercised.

| Test | Revision | Exercised | Tree check | Criterion check |
| --- | --- | --- | --- | --- |
| `receipt-age` | `1` | v1 | true | false |
| `receipt-age` | `2` | v2 | true | true |
| `receipt-only` | `2` | v1 | true | false |
| `receipt-age` | `3` | unmapped | true | no request |

The table assumes a passing run on `r7`, a request for `criterion-v2` and both premise records. The first test can pass on the current tree without exercising the new limit. A scoped exception on that older test cannot supply the missing coverage.

Try one report by saving the following as `report.json` and running `python -B -m examples.trace report.json`. Change `revision` to `"2"` to change the test. Change `criterion` to `"criterion-v1"` to request an obsolete criterion even with that newer test.

```json
{
  "requirement": "accept-return",
  "tested": "r7",
  "criterion": "criterion-v2",
  "check": "receipt-age",
  "revision": "1",
  "passed": true,
  "scopedException": false,
  "regressionRecord": "premise",
  "criterionRecord": "premise"
}
```

Supply exactly those fields in UTF-8 JSON up to 64 KiB. Identifiers are case sensitive and revisions are strings. The pass and exception flags are supplied observations. This example runs no tests of a real return policy and verifies no authorization.

Use `"conflict"` for `regressionRecord` to dispute the requirement in the tree check or for `criterionRecord` to dispute the current criterion in the other check. Inspect each status and unknown field even if another condition settles the Boolean result. An unmapped test leaves a gap outside the Engine. A disputed premise can produce a null value inside it. Add `--full` for exact requests, original results, traces and fixture identities. These examples issue no approval or release decision.

## Does the build match the reviewed change?

A review and a passing test both name tree `r7`. The change log names
`build-8`. What connects them? Run `python -B -m examples.change other-run`
to see three true fixture answers alongside a missing link to the exact
test run. The [change log exercise](examples/change.md) also checks a
scoped exception and the rollback plan for that build.

## Does the refactor preserve the saved account name?

A reviewer signs the proposed revision on day 10. On day 17 that review
can still meet the age limit, even when the new implementation reports
success and loses the update. Conversely, a second account belonging to
the author cannot supply independent review even when all samples agree.

Run `python -B -m examples.refactor` with the same Engine setup. See
[the refactor exercise](examples/refactor.md) for the inputs, ten scenarios
and a way to inspect the two checks separately.

## What changed between two editions?

The [SWE-052 comparison](research/swe-052/findings.md) follows the
fifth traceability pair through two editions of NASA's software
engineering requirements. The identifier stays the same, but the
named endpoint changes. Compare the [independent reading](research/swe-052/independent-review.md)
and its boundary cases before reusing either historical finding.

These two claims remain provisional. Neither determines current
applicability, approves a project or supplies evidence for the
synthetic return policy above.

## Who may change an item?

A plan names a group that can approve a change. Does it also identify
who can make the change at each level? Follow one item through
[five historical procedures](research/change-authority/findings.md)
in two editions. The [independent reading](research/change-authority/independent-review.md)
checks how the class table applies and where the procedure leaves a
project decision open.

The [coverage assessment](registry/coverage/current.json) keeps the ten
leads open. The author’s findings record the state before the separate
review. Neither reading establishes current authority over a project or
affects the synthetic examples.

## Intended coverage

Objectives, steps, roles, artifacts and conditions for requirements work, code review, testing, refactoring and change management.

Project outcomes, a specific team's handoffs and the resulting software structure are outside scope.

## Illustrative questions

- What evidence does a reviewer inspect before accepting a refactor?
- Which artifacts connect a changed requirement to its regression tests?

## Evidence and limitations

Process standards, published review protocols and maintenance guides should identify context and exceptions. A documented practice alone cannot establish adoption or effectiveness.

[Software Commons knowledge architecture](https://github.com/software-commons/.github/blob/main/docs/KNOWLEDGE_ARCHITECTURE.md)

## License and attribution

For authorized original contributions, [Apache-2.0](LICENSE) covers code and tests. [CC BY 4.0](LICENSE-DATA) covers data and documentation. Credit Software Commons Engineering Practice Index contributors and retain individual credits. See [NOTICE](NOTICE) for attribution, exclusions and upstream terms. Existing grants and specific notices remain in effect.
