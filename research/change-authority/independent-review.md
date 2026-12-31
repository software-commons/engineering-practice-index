# Independent reading of EP-CONTROL-01

I found support for each of the ten conditional historical identities in the
[brief](brief.md). The findings cover only the two specified editions and five
procedures. They do not establish approval for any change or readiness to
apply it. This review assigns no disposition, publication permission or
operational authority.

## Boundaries tested

I checked every procedure separately in NPR 7150.2C and 7150.2D. Within each
edition the Chapter 5 instruction and its Appendix C statement agreed after
normalizing markup, whitespace and identifiers. The six class positions in
each row gave 50 invocations and 10 optional positions in all. E is optional
in every row. The adjacent blank divider is separate and F is invoked.

| Procedure | Reading challenged in both editions | Result |
| --- | --- | --- |
| SWE-079 | Give a plan only a list of tasks, or treat its author as the approver | The plan must cover responsibility and authority too. Authorship cannot decide a specific change. |
| SWE-080 | Keep a log and omit assessment, or assess without tracking | Each case loses one duty. |
| SWE-081 | Select one filename shared by two versions | Which version is subject to control remains open. An example in the note cannot supply that choice. |
| SWE-082 | Drop a level, swap approvers and implementers, exclude groups or require two individuals | The procedure must be established and used. It covers control levels for each identified item, authority to approve, and who makes changes at each level. Assignment to one function alone does not settle the other. The provision does not resolve personal overlap. |
| SWE-083 | Keep an initial snapshot, or assign identical status to histories with different approval orders | Maintenance matters. The same final status can hide a different order, tested build or rollback arrangement. |

The project manager is the named role in these sections. Section 2.2.3
allows delegation within the organization subject to the system’s scope
and scale. The Center and CIO columns concern review of mappings and relief.
A request alone leaves the default intact. Section 2.2.2 allows broader
tailoring, so the test is whether approval covers the affected scope.
An authorization limited to a different project fails that test. Sections
2.2.5–8 and 3.1.11–13 also make a change in classification or an approved
departure a reason to recheck the plans and mapping. I did not assess the
sufficiency of a particular set of approvals.

For SWE-082 I tested §4.6.4 as a possible constraint on order. It calls
for verification before delivery. D additionally allows disposition of
delivery requirements where C speaks of meeting them. Neither version
settles the chronology of authorizing and applying an individual change.
Both context bindings are insufficient on their own to prove that identity.
Sections 5.1.7–8 also distinguish an item’s status from an audit or release.

## Problems retained for replay

- The C table at lines 449–452 has a broken line break inside the
  requirement. A literal count gives 13 cell starts. CPython’s HTML parser
  gives 12 cells, treating the apparent extra start as part of the break.
  The last nine intact cells agree with that interpretation and the third
  subpart matches §5.1.5(c). Withhold this reading on any divergent parse.
- In P.2(e), an activity begun in 2010 falls on opposite sides of the two
  reference dates. C uses 27 September 2004 and D uses 8 March 2022. This
  comparison alone decides no project’s applicability. The
  [C archive](https://nodis3.gsfc.nasa.gov/displayCA.cfm?Internal_ID=N_PR_7150_002C_&page_name=Preface)
  header gives 20 August 2020 for cancellation, while
  [D, P.6(a)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Preface)
  lists C again at lines 299–302. I could not establish a continuous
  interval of effect. P.2 also preserves external instrument limits,
  stricter terms and distinct phase decisions for existing work.
- I searched NASA and NODIS for both revision identifiers with correction,
  amendment, cancellation, interim directive, successor and SWE-082 terms.
  I found no controlling correction changing these rows in that search.
  Search results served as leads only. Repeated statements have the same
  issuer lineage. There is no finding on current force or completeness.

## Inspection record

Codex execution `01a2cc5d-0f5c-7150-ab48-4cc9628606d8` used the brief
and the 74 frozen claim, binding and source files, before access to author
assessments. The blind manifest SHA-256 was
`eeb1e8c281f09de6a2322497fb71cd61271df58cedfaa27757f860afe0e3e307`.
The initial sandbox DNS attempt failed. Anonymous issuer-only HTTPS
retrieval then succeeded with all 12 registered response hashes. An initial
header check also rejected an extra width attribute in C. Checking the
separator position and color independently of width resolved that failure.
The [receipt excerpt](../../sces/artifacts/change-authority/review-01a2cc5d.jsonl)
identifies the successful reads used for computation. The last supplementary
inspection was 2026-12-31T13:53:50Z.

The [recomputation](../../sces/artifacts/change-authority/review-01a2cc5d.json)
gives byte offsets, hashes, two readings of the class positions and the
comparison method. It records 100 deliberately changed scopes, including
60 single-class reversals. Each produced an observable mismatch. Those
comparisons test the field mapping. The interpretation tests above were
separate. The ten verification records assess all 52 bindings.

Issuer text was handled transiently. Retain the rights hold and repeat
inspection on corrections, changed bytes, terms or other triggers in the
brief. None of the results establishes a project’s compliance or supplies
a premise to a reader operation.
