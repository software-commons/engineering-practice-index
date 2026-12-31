# Can the change log connect the reviewed tree to the proposed build?

A synthetic return rule used to require a receipt. The new criterion adds
a 30-day limit. A passing regression and a current review both name tree
`r7`. The application record names `build-8`. How do we know which test and
sign-off that record relied on?

With [Commons Engine 1.1.1](../ADOPTION.md#records-and-replay) on the
Python path, run these commands from the repository root.

```sh
python -B -m examples.change
python -B -m examples.change other-run
python -B -m examples.change other-run --full
```

The first command shows all 20 cases. The second isolates one break in
the chain.

```text
Synthetic only. All Boolean results are unqualified. No release decision.
case | review | regression | application | links
other-run | true | true | true | held, run link
```

In the JSON output, compare `cases.other-run.entries.approval.test` with
`cases.other-run.entries.test.id`. The fictional decision cites `run-2`,
but the supplied run is `run-9`. Both could use the same test on the
same tree. The criterion check has no input for the run ID. The example
therefore checks that link separately.

## Follow the matched case

Ticket `returns-30` pairs requirement `accept-return` and `criterion-v2`
with tree `r7`, intended build `build-8` and previous build `build-7`.
This pairing is an explicit assumption. No fixture proves how a binary
was built. Each example has a separate fictional log.

| Step | Entry | What the example checks |
| ---: | --- | --- |
| 1 | Review `sign-1` | Brook reviewed Ash’s tree on day 10. The [review rule](../fixtures/review-change/knowledge.json) checks role, independence, tree and age as of day 17. |
| 2 | Test `run-2` | The [test catalogue](trace.py) maps `receipt-age` revision `2` to the new criterion. The [criterion rule](../fixtures/trace-criterion/knowledge.json) checks the requirement, criterion, tree and pass or exception. |
| 3 | Optional exception `exc-3` | Only a matching exception between the test and the decision can supply the exception flag. The matched case needs none. |
| 4 | Decision `decision-4` | The decision names the review and test run and targets `build-8`. |
| 5 | Rollback `plan-5` | The plan is for `build-8` and names `build-7` as the restore target. |
| 6 | Proposed application | The log references the decision and plan. The [application rule](../fixtures/apply-revision/knowledge.json) checks their build labels and requires both steps to precede application. |

The example checks the common ticket, tree, build, restore target,
entry references and review → test → decision order outside the fixtures.
The rollback plan may precede the decision. A link is shown only when
these checks hold and all three unqualified fixture values are true.

## Try a different case

* `other-review`, `other-run`, `other-decision` and `other-plan` each
  replace one referenced entry. All three fixture results stay identical
  to `matched`. Try `wrong-build` to see both the target and rollback
  links fail together.
* `exception` keeps the failed test visible. Its exception matches
  the decision’s reference, ticket, run, tree, test name and revision,
  criterion and timing. `old-exception` cites revision `1`. That exception
  cannot cover revision `2`.
* `self-review` uses the author's other account. `stale` moves application
  to day 18, outside the inclusive seven-day review window.
* `disputed` returns a conflicting criterion with a null value.
  `unmapped`, `missing-plan` and `withdrawn` leave gaps outside the
  reader. For those gaps the example omits the affected request and
  keeps the other checks visible.

Add `--full` for the exact entries, requests, original responses and
traces. The command uses only built-in cases and pinned local fixtures.
It authenticates no identity, runs no return-policy test, grants no
exception and applies or restores no software. The results describe
the consistency of the fictional entries only.
