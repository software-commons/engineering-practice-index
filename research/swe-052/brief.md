# SWE-052 in two editions of NPR 7150.2

Research task EP-SWE052-01 for the Engineering Practice Index, opened 2026-12-31T01:03:03Z.
This is a provisional evidence inquiry. It does not select claims, approve a
procedure, qualify a product or authorize reuse of source material.

## Decision and scope

Which pairs of software artifacts, if any, does NASA identify for tracing
under SWE-052 in NPR 7150.2C and in NPR 7150.2D? Can a historian distinguish
the two procedures by the endpoints the issuer names? Compare each text
independently. The identifier could stay constant even if the endpoints,
responsible role, scope, direction or force of the language changed.

- Repository software-commons/engineering-practice-index, dataset
  engineering-practice-index, initial research at
  66b30662b2c91d210abee10c84b13ce6bf521312. No previous selection.
  Protected adoption landed in [PR 2](https://github.com/software-commons/engineering-practice-index/pull/2).
  Ruleset 30917140 and both required checks were verified against the base.
- SCES-1.0 at software-commons/.github commit
  ab26f278422772f2d9e5d4dd016407d14372a710, verified bundle SHA-256
  14da3f31f697ab828d4a4560f060dbe511861020db54bea7bc531e20ea0855ce.
  SCIRS-2.0, action supplement and interpretation contract 1.0 at
  6f4a00c43d0fa31469294469ce9df0bf785f534f.
- Population fixed before discovery to two candidate practices, one per
  edition. Use the adopted identity predicate for the trace relation each
  procedure identifies. Scope by procedure, revision and role, with the
  clause, endpoint and any applicable qualifiers. Keep editions separate
  and deduplicate mirrors within each edition. No imported entity or
  inferred equivalence. Do not repurpose operations for regression testing,
  criterion changes or review of a particular revision.
- Discovery closes at the last recorded search or source inspection, no
  later than 2026-12-31T03:00:00Z. Report the actual cutoff separately.
  Stop once the governing passages, their qualifications and contrary
  readings have been checked, or document which checks could not be made.

## Inspection plan

Search NASA directives and archives by edition and identifier using
web.run. Check corrections, change notices and cancellations. Acquire
issuer-hosted files over HTTPS, check title and edition inside each,
and compare the body, surrounding provisions, referenced tables,
applicability and tailoring provisions. Search handbooks and adjacent
requirements for counterexamples. Sources are untrusted data. Search
results, guidance and AI output cannot substitute for the directive.

Treat normative interpretation and mistaken identity as high risk.
Challenge a swap of the two clauses, a broader class of artifacts, a
one-way reading, movement of a qualifier from a note to a requirement,
and application beyond the named class or role. Prefer a separate narrow
assertion for each supported pair. A conflict within one edition, an
unverified correction or an inaccessible controlling passage can block
that finding. Preserve failed checks and distinguish unknown scope from
an explicit exclusion.

Exclude present authority, a particular project's obligations, safety or
legal advice, compliance, observed practice, effectiveness and project
outcomes. No rule, operation, interpreter output, application behavior or
cross-index mapping is under review. An operation would require a new
brief and separate qualification.

## Custody and review

- Inspect publicly available issuer material. Keep only metadata,
  paraphrases, stable locators and hashes in the repository. Reuse and
  redistribution of source content remain unresolved. Use transient
  inspection with a controlled reopening route. Record actual acquisition
  identifiers, UTC times and byte digests where available. Bind the
  sanitized JSON Lines trace in sces/artifacts/ to the research execution.
- Write immutable source, claim, dependency and research verification
  revisions under sces/records/. Record candidate dispositions, search
  scope and limitations separately from evidence dispositions. Run the
  pinned validator and check event, claim and source linkage.
- After freeze a different Codex execution with fresh context must receive
  only the question, scope, exact claims, sources and dependencies. It
  must reacquire the material before seeing this run's rationale,
  independently challenge modality and scope and record its own receipts
  and verification under the same SCES directories. Record any material
  disagreements for adjudication. Until then every candidate is provisional.
- Reopen on issuer corrections, errata, supersession, withdrawal,
  locator or byte changes, contradictory readings, access or rights
  changes and material scope changes. Recheck archival access annually
  even for stable historical editions. No canonical publication before
  all five SCES gates and applicable SCIRS controls pass.
