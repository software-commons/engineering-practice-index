# Check the review and the stored effect separately

Suppose a refactor reorganizes a rename operation in revision `r7`. A
successful reply can hide a lost update. An unchanged set of examples
can also hide a self-review under another account. This exercise uses
fictional observations and two independent [fixture rules](../ADOPTION.md#proposed-operations).
It issues no approval and cannot establish general equivalence.

Run these from the repository root with [Commons Engine 1.1.1](../ADOPTION.md#records-and-replay)
on the Python path. The second command includes the supplied observations,
full Engine results, evidence, identities and traces.

```sh
python -B -m examples.refactor
python -B -m examples.refactor --full
```

| Scenario | Review | Refactor | What changes |
| --- | --- | --- | --- |
| `at-limit` | true | true | Three pairs agree, signed seven days ago |
| `self-review` | false | true | Two accounts resolve to A |
| `shared-alias` | gap | true | Reviewer could be A or B |
| `observer` | false | true | C lacks the required role |
| `late` | false | true | The signature is eight days old |
| `other-revision` | false | true | Even today's signature covers r6 |
| `lost-update` | true | false | Pair 0 returns the same reply and stores the old name |
| `behavioral` | true | false | The change declares behavioral intent |
| `disputed` | true | null | The contract premise is in dispute |
| `withdrawn` | gap | true | The review premise was withdrawn |

Each row is a separate hypothetical packet for the same target.
Do not transfer signatures or observations between rows.

## Reproduce a lost update

Save the following as `rename.json`. Run
`python -B -m examples.refactor rename.json --full`. Look under
`comparisons.supplied`. The first pair changes only `stored`. The result
lists that field at index 0, and counts one differing pair. Replace the
first `after.stored` with `"xyz"` and run again. Then change the reviewer
to `"ash-build"` while leaving the paired observations unchanged.

```json
{
  "author": "ash",
  "reviewer": "brook",
  "reviewed": "r7",
  "signedDay": 10,
  "today": 17,
  "tested": "r7",
  "contract": "account-v2",
  "intent": "structural",
  "reviewRecord": "premise",
  "contractRecord": "premise",
  "samples": [
    {
      "start": "abc", "requested": "xyz",
      "before": {"reply": "saved", "stored": "xyz"},
      "after": {"reply": "saved", "stored": "abc"}
    },
    {
      "start": "abc", "requested": "abc",
      "before": {"reply": "unchanged", "stored": "abc"},
      "after": {"reply": "unchanged", "stored": "abc"}
    },
    {
      "start": "abc", "requested": "reserved",
      "before": {"reply": "denied", "stored": "abc"},
      "after": {"reply": "denied", "stored": "abc"}
    }
  ]
}
```

## Read the packet

Supply exactly those fields in UTF-8 JSON up to 64 KiB. Text is nonblank,
case sensitive and compared exactly. Use synthetic data only.

* The directory assigns maintainer A both `ash` and `ash-build`, maintainer
  B `brook`, and observer C `cam`. A and B both use `team`. Review needs an
  unambiguous identity on each side. The reviewer must be a maintainer
  other than the author and must have reviewed `r7`. Use integer days from
  0 through 1,000,000 on one clock. Age is today minus the signed day,
  with 0 through 7 inclusive accepted by the synthetic rule.
* The example compares the old and proposed implementations on the same
  starting name and requested name. Supply up to 64 distinct input pairs.
  Each pair counts once even when both fields change. Use JSON `null` for
  an unobserved reply or stored name. Any missing observation or a tested
  revision other than `r7` leaves the behavior check open. The report
  still lists observed differences by zero-based index. The rule requires
  `account-v2`, `structural` intent and at least three pairs with no
  differences. Identical incorrect results can still agree.
* Each record selector accepts `premise`, `conflict` or `withdrawn`.
  A conflict disputes the reviewed revision or the required contract.
  Read `status` and `unknown` even when another predicate settles a
  Boolean. A gap prevents that request entirely, including for withdrawal.
  No gap, conflict or result in one operation changes the other operation.
  Ordinary fixture results are unqualified.

The directory, submitted observations, sampling decisions and dates are
assumptions. The client authenticates no identities, signatures or logs.
The historical studies in this repository supply no premises here.
