# SWE-052 and the fifth trace pair

Provisional author findings for EP-SWE052-01. Discovery closed at
2026-12-31T01:05:54Z. Independent review, rights review, admission and
qualification remain open.

Both editions use the same requirement identifier. Read the fifth data
row of Table 1 in §3.12.1 to identify what the project manager must trace
in both directions with software requirements. Counting starts below
the header.

| Edition and controlling location | Other endpoint | Provisional subject | SCES claim |
| --- | --- | --- | --- |
| [C, archived full text](https://nodis3.gsfc.nasa.gov/displayAll.cfm?Internal_ID=N_PR_7150_002C_&page_name=ALL) | Software test procedures | d6627048e7b14464934267d996e76193 | [C revision 1](../../sces/records/claim/c17ce06705dd423e97d686ebadbf65af--1.json) |
| [D, page 31](https://nodis3.gsfc.nasa.gov/npg_img/N_PR_7150_002D_/N_PR_7150_002D_.pdf#page=31) | Software verification, singular or plural | b246a4a0046a42d1804b871729e6fa18 | [D revision 1](../../sces/records/claim/bd6949062fb04cb29628c09be9777d77--1.json) |

The two subjects represent separate candidates in this inquiry. Of two
planned editions, two were inspected and two have a proposed claim. Neither
has an admission decision. All six data rows in each table were read.
Only row five in each was selected for investigation as a distinct claim
because its endpoint differed. Rows one through four and row six served
as context. Ten of twelve edition-specific rows have no proposed claim.
These counts describe this task alone.

## Scope and challenges

- Both tables group software classes A, B and C in one column and show D
  and F separately. The fifth row is marked in all three columns.
  Appendix C, Table 2, row 052 and the class legend provide a second
  check within each directive. Class E is outside these two claims.
- The section heading and the numbered clause control direction. Reading
  the row from left to right alone loses the return link. The note below
  the table addresses hazards. It supplies no condition on the fifth row.
- The actor named in the clause can delegate under §2.2.3. Approved
  tailoring can alter the baseline. The class marks alone cannot establish
  applicability to an existing program, phase, agreement or individual.
  Each claim retains its edition’s distinct P.2(e) time boundary.
- An old [handbook entry](https://swehb.nasa.gov/spaces/7150/pages/16450285/SWE-052%2B-%2BBidirectional%2BTraceability%2BBetween%2BHigher%2BLevel%2BRequirements%2Band%2BSoftware%2BRequirements)
  refers to §3.1.1.4. Applying that narrower scope to C would miss the
  fifth row. The [C handbook](https://swehb.nasa.gov/spaces/SWEHBVC/pages/50888903/SWE-052%2B-%2BBidirectional%2BTraceability)
  also focuses on higher-level requirements in §3 before listing sources
  of requirements. Its own §1 table includes the fifth pair. The governing
  directive settles the identity of that pair regardless of the breadth of
  the guidance. The [D handbook](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability)
  and [history](https://swehb.nasa.gov/spaces/SITE/pages/81691034/SWE-052%2BHistory)
  are discovery aids from the same lineage.
- D still discusses test procedures under a separate requirement,
  SWE-065 in §4.5.2, p. 35. Treating it as the fifth endpoint would
  conflate two clauses. No equivalence, exclusion of tests, particular
  regression technique or mapping to an index operation follows here.
- The C archive header reports cancellation on 2020-08-20. D lists C
  under P.6(a) on p. 7. The authority in any intervening period remains
  unassessed. The historical claims require no inference of continuity.

## Discovery and replay

On 2026-12-31 UTC, web.run searches began at 01:03:10 on the NASA NODIS
domain with each edition, SWE-052 and traceability. Further searches used
change, correction, errata, cancellation and the other edition’s endpoint.
The handbook search tested the reading against edition-specific guidance
and older uses of the identifier. No competing correction to the cited
row surfaced in this search. This leaves open the possibility of a missed
notice. Mirrors and chapter views do not count as independent evidence.

The C PDF path tried during discovery was inaccessible in the web tool.
The first direct network attempt could not resolve the host. A subsequent
request retrieved the issuer’s C archive. The D full-page HTML route
returned only a pointer to the PDF. The pointer supplied no substantive
evidence. [Acquisition metadata](acquisitions.json) distinguishes these
events from the final pair of [SCES receipts](../../sces/artifacts/swe-052/research.jsonl).

To repeat the inspection, request each source record’s HTTPS locator with
identity encoding and no redirects. Hash the unmodified response body,
then verify the title, edition, effective date and cited passages. For C,
locate the first HTML table after the bracketed SWE-052 marker and include
the closing table tag in the recorded byte range. For D, inspect p. 31
and compare Appendix C on pp. 55–56 and 69. The author used Python
3.12.16 and pypdf 6.21.4 layout extraction for D. Check the displayed
columns as well as extracted text. Keep any discrepant bytes out of
the existing revision pending investigation.

The run uses its Codex execution identifier and one tool call with
separately logged C and D requests. Event hashes cover the original
metadata objects. The trace hash in each verification covers both receipt
lines. These digests identify the bytes inspected. Evaluation of the
actual invocation history and a fresh source inspection remain necessary.

Recheck the obsolete C archive within a year for locator changes.
Recheck D by the expiration date printed on the inspected cover,
2027-03-08, even though this inquiry is historical. Act sooner on the
triggers in each record. No source captures, release selection, domain
entities, rule branches, dependent releases or active decisions are
included.
