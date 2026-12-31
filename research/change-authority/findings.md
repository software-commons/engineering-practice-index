# Who may change a software item?

**Provisional historical readings of NASA NPR 7150.2C and 7150.2D.**
These records await independent review and rights review. They confer no
approval and establish no current project obligations.

Suppose a configuration plan names a group that may approve changes. A
controlled item passes through two levels. The procedure identifies who
makes changes at the first level only. What is missing?

In [C §5.1.5](https://nodis3.gsfc.nasa.gov/displayCA.cfm?Internal_ID=N_PR_7150_002C_&page_name=Chapter5)
and [D §5.1.5](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter5),
SWE-082 assigns the project manager responsibility for establishing
and using the procedure. Part (a) ties the required levels to each
identified item. Part (b) identifies the people or groups with authority
to approve changes. Part (c) identifies who makes changes at **each**
level. In the example the second level still needs a change maker.
The text alone leaves open whether the same person can fill both roles
on a particular project.

## Five questions for the same change

Each link resolves to a separate historical claim. Read its conditions
and limitations with the statement. These are different kinds of evidence.
The order below follows the document and supplies no event timeline.

| Section | What to look for | C claim | D claim |
| --- | --- | --- | --- |
| 5.1.2 | Does the plan address functions, responsibilities and authority? | [079](../../sces/records/claim/eecb7859335a433590d1ab71371ba210--1.json) | [079](../../sces/records/claim/f7a5e726c7764251be1dd2b7497fd490--1.json) |
| 5.1.3 | What tracks the change, and what shows it was evaluated? | [080](../../sces/records/claim/d49552da1ebf41dab0097c6833cb1494--1.json) | [080](../../sces/records/claim/e878f8df7d0c43f69e17fd909cd6a551--1.json) |
| 5.1.4 | Which item and which versions are under control? | [081](../../sces/records/claim/f22434bf01ac42b2bb0050832372774c--1.json) | [081](../../sces/records/claim/ad69eb1d2d83483aa1d5b876551e0c66--1.json) |
| 5.1.5 | Which levels apply, who authorizes changes and who makes them at each level? | [082](../../sces/records/claim/aa4621968df545fe87197184fad792f1--1.json) | [082](../../sces/records/claim/fac6c3bd192449a19cb7df82f8104320--1.json) |
| 5.1.6 | What records show the item’s configuration status and how is that information maintained? | [083](../../sces/records/claim/e9e4370d87c04c8a8b4b65a74e350de8--1.json) | [083](../../sces/records/claim/f1b57d639e4545e7aac79d5d5404f2db--1.json) |

A file name shared by two versions leaves 081 open. A log of edits
alone leaves the evaluation in 080 open. A status record under 083
cannot by itself show that someone audited the item against its defining
records. See the adjacent §5.1.7 in each Chapter 5.

I also checked [C §4.6.4](https://nodis3.gsfc.nasa.gov/displayCA.cfm?Internal_ID=N_PR_7150_002C_&page_name=Chapter4)
and [D §4.6.4](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4)
for a possible stronger reading. A check before delivery that approved
changes have been implemented leaves the exact approval and application
times of an individual change unknown. Each 082 claim therefore records
this passage as context. These readings cannot settle rollback readiness,
a tested build’s identity or any synthetic operation.

## Scope and exceptions

- [C Appendix C](https://nodis3.gsfc.nasa.gov/displayCA.cfm?Internal_ID=N_PR_7150_002C_&page_name=AppendixC)
  and [D Appendix C](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=AppendixC)
  invoke all five rows by default for A, B, C, D and F. E is blank and
  optional under C.3. Read across the spacer and separate authority column
  before taking the F value. The Center and CIO columns concern mappings
  and tailoring. They cannot identify the approver of an item change.
- [C §2.2](https://nodis3.gsfc.nasa.gov/displayCA.cfm?Internal_ID=N_PR_7150_002C_&page_name=Chapter2)
  and [D §2.2](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter2)
  allow internal delegation. A request for relief from a marked row still
  needs the applicable approval. Check its coverage before applying it to
  another item or project. Approved tailoring can extend to several projects.
  No grant, transfer or expiration was verified here.
- [C §§3.1.11–13 and 3.5.1](https://nodis3.gsfc.nasa.gov/displayCA.cfm?Internal_ID=N_PR_7150_002C_&page_name=Chapter3)
  and [D, same sections](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter3)
  distinguish the highest applicable class for each system or subsystem,
  the default marks, documented tailoring and the mapping record. These
  findings assume no approved adjustment to the row.
- [C P.2](https://nodis3.gsfc.nasa.gov/displayCA.cfm?Internal_ID=N_PR_7150_002C_&page_name=Preface)
  and [D P.2](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Preface)
  preserve agreement, phase and stricter requirements. Similar wording in
  Chapter 5 does not settle a time question. For the activities listed in
  P.2(e), C uses 27 September 2004 as its nonretroactivity reference and D
  uses its own effective date, 8 March 2022. Neither date decides an
  existing project’s phase approval.

## Evidence and replay

The [brief](brief.md) fixes ten edition-specific procedures. The
[coverage snapshot](../../registry/coverage/snapshots/ep-control-01.json)
records ten pending candidates and all 60 class positions. No other
procedure is counted. The last direct inspection was 2026-12-31T13:44:27Z.

NASA searches combined both edition numbers with SWE-082, SWE-083,
§5.1.5, changes, correction, errata and change log. The [C history](https://nodis3.gsfc.nasa.gov/directive_history.cfm?Internal_ID=N_PR_7150_002C_&page_name=main)
and [D history](https://nodis3.gsfc.nasa.gov/directive_history.cfm?Internal_ID=N_PR_7150_002D_&page_name=main)
were checked for supersession. The interval from the cancellation shown
in the C archive to D’s effective date remains unresolved. No competing
correction surfaced in that search. A missed notice remains possible.
Handbook entries, mirrors and other copies supplied no independent support.

[Acquisition metadata](acquisitions.json) records one DNS failure,
twelve successful page inspections and four repeat reads by the author.
The [SCES trace](../../sces/artifacts/change-authority/research.jsonl)
uses the first successful inspection of each page. A capture combines the
tool event, edition and page. No upstream bytes accompany these records.

Reopen each recorded HTTPS route without redirects and with identity
encoding. Check the response SHA-256 before reading its numbered sections.
Use the original HTML byte ranges for the clause paragraphs and table row.
Recheck class positions against the header and C.3. The author read complete
table rows across line breaks, then rechecked them with Python 3.12.16
HTMLParser. C row 082 crosses two text lines within a single cell.
For the secondary text comparison, strip HTML markup, decode character
references, collapse whitespace, omit the chapter section number and
bracketed SWE tag, join the three lettered parts for 082 in order and
compare with the full requirement cell. The folded hash uses UTF-8 without
a final newline. All ten comparisons matched. Some surrounding punctuation
displayed as replacement characters. No reading relies on reconstructed
punctuation. A match checks transcription only.

To inspect the data offline, traverse [candidate files](../../registry/candidates/)
with campaign `EP-CONTROL-01` and validate them against the
[lead schema](../../schemas/domain/procedure-candidate.v1.schema.json).
Each filename is its opaque ID, sharded by the first two characters.
The SCES subject adds the fixed prefix `candidate-` so IDs beginning with
digits remain usable. Follow `claim` to
`sces/records/claim/ID--REVISION.json`, verify the file’s `claim_sha256`
and match dependency records by that exact claim reference. Each basis
references one source revision. Use the [adopted setup](../../ADOPTION.md#records-and-replay)
and run `python -B -m unittest discover -s tests -p test_change_authority.py -v`
from the root. These checks establish internal consistency only.
