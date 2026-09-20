---
phase: 23-supported-control-profile-its-approval-gate
verified: 2026-09-20T00:00:00Z
verifier: gsd-verifier
head_commit: e3ab18236a2e5cc91b37b28dd8525726fd602930
branch: planning/aa4-d8-milestone
status: human_needed
verdict: GOAL ACHIEVED, WITH DISCLOSED FORWARD-LOOKING LIMITS
score: 4/4 success criteria verified; 4/4 requirements satisfied
criteria_total: 4
criteria_verified: 4
requirements_total: 4
requirements_satisfied: 4
blockers: 0
new_findings: 2
overrides_applied: 0
porcelain_baseline: 265
porcelain_at_entry: 265
disclosures:
  - id: AR-4 / T-23-105
    kind: accepted-risk
    summary: "The Phase 24-27 declared path set is honoured by the predicate and is still inert
      through the composed walk, because the Phase 21 walker narrows before this module's filter
      runs. Ships empty, pinned at zero."
    verdict: "Accurately scoped. The module docstring states it plainly and the named test does
      not assert it away. Carried to Phase 24."
  - id: LIMIT-load-approved-profile-working-tree
    kind: stated-limit
    summary: "`load_approved_profile` reads the working tree, not a committed object, while every
      other Phase 23 read is commit-bound."
    verdict: "Accurately scoped and fully bounded. Every one of the seventeen field positions in
      the approved profile was mutated in this verification and every one refuses."
  - id: SEC-23-01
    kind: security-warning
    summary: "The routing and consumer sweeps iterate a `demo1a_*.py` glob, so a later-phase module
      named without that prefix is invisible to both. Not carried in threat rows T-23-43 / T-23-50."
    verdict: "Real and reproduced independently here. Not wider than recorded. Exposure today is
      zero outside-glob profile consumers. Carried to Phase 24."
  - id: SEC-23-02
    kind: security-info
    summary: "`PROFILE_RULED_OPTION_NOT_APPROVING` is inert in the shipped configuration, because
      the commit pin makes the record the chain reads immutable and fully approving."
    verdict: "Confirmed. Correct by construction, not a fail-open."
  - id: SEC-23-03
    kind: security-info
    summary: "`PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE` is masked in this repository by the
      stronger Phase 21 refusal."
    verdict: "Reproduced. Masking is in the safe direction."
  - id: LIMIT-phase23-governance-declared-sets
    kind: stated-limit
    summary: "`tests/test_demo1a_phase23_governance.py` declares eight plans and fourteen records;
      the live glob now reaches thirty-six `23-*.md` documents. Only the reach checks are stale;
      the interpreter and raw-byte sweeps run over the live glob."
    verdict: "Accurately scoped and stated in the file itself. This report is the thirty-seventh
      swept-but-undeclared document."
  - id: IN-02, IN-03, IN-05, IN-07
    kind: code-review-info-left-open
    summary: "Four informational review findings deliberately not closed under plan override 40."
    verdict: "Recorded as information in 23-10..23-13 SUMMARYs. Correct disposition."
  - id: VER-23-01
    kind: new-verifier-finding-warning
    summary: "The consumer sweep's detection predicate keys on approved-profile and profile-schema
      tokens only, so a later module that reads `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json`
      directly and takes an unruled rule's controls (for example R3's sixty-six) as scope is
      detected by neither the sweep nor any gate."
    verdict: "Not covered by any threat row, any sweep or SEC-23-01. Exposure today is zero.
      Needs a developer disposition before Phase 24 adds a consumer."
  - id: VER-23-02
    kind: new-verifier-finding-info
    summary: "The ruling record's closing line promises a `profile_branch` value 'recorded by the
      orchestrator below' and nothing follows it."
    verdict: "Not a fail-open and not a ruling defect. The value is recorded, mechanically and
      under a named test, in 23-RULING-OUTCOME.md. MUST NOT be fixed: the record is byte-frozen by
      the gate's commit pin and by the ancestry test's blob-equality assertion."
human_verification:
  - test: "Decide the disposition of VER-23-01 (the candidate-record read path). Options: register
      it as an `accept` row in the first Phase 24 plan with the rationale AR-4 carries; or widen
      `_consumes_a_profile` to treat the candidate record path and an unruled rule id as consumption
      and add the named test; or rule it out of scope."
    expected: "A recorded disposition, so that Phase 24's first consumer is written against a
      decided rule rather than against an undisclosed gap."
    why_human: "It is a scoping decision about what a later phase may read, not a fact a test can
      settle. No agent may decide it."
---

# Phase 23: Supported-Control Profile & Its Approval Gate — Verification Report

**Phase goal (ROADMAP § Phase 23).** A bounded candidate supported-control profile is derived per
control from the developer-confirmed EMS pin, every EMS-side authority gap is written as a request
rather than set by Hayes, and only a developer-approved profile can be consumed by any later phase.

**Verified at** HEAD `e3ab18236a`, branch `planning/aa4-d8-milestone`.
**Verdict: the goal holds end to end.** Every link of the chain was traced by execution, not by
reading a claim about it. Two forward-looking enforcement limits are disclosed below; neither is
reachable today and neither should have blocked the phase. One of the two (VER-23-01) is new and
needs a developer disposition.

**Re-verification:** No. This is the initial verification; no prior `23-VERIFICATION.md` existed.

---

## Method, and what separates measurement from inference

Every figure in this report marked **measured** was produced during this verification, with the
bound interpreter `./.venv/Scripts/python.exe` only (T-1-28), read-only, against this working tree.
Nothing was quoted from a SUMMARY as evidence. No file under `src/`, `tests/`, `schemas/` or
`docs/demo1a/`, and no `STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md` or
`23-CHECKPOINT-PROFILE-REVIEW.md`, was modified. No `git clean`, `reset`, `stash`, `checkout --` or
`restore` was run. No `--basetemp` was passed. The full suite and the DEMO-0 regression were not
re-run; the validation audit's `195 passed in 231.58s` over the eight-file phase surface is cited
rather than repeated.

**Test runs performed here** (narrow, one at a time, each with the network guard):

| Run | Result |
|---|---|
| The three CR-02 closure items in `tests/test_demo1a_profile_conditions.py` | `3 passed in 0.15s` |
| The two CR-01 closure items plus `::test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record` | `3 passed in 2.79s` |
| The fast subset: `test_demo1a_phase23_governance.py`, `test_demo1a_profile_boundaries.py`, `test_demo1a_profile_checkpoint_record.py` | `41 passed in 1.57s` |
| Four candidate and outcome-record items across three files | `4 passed in 0.24s` |

The fast-subset run is new evidence rather than a repeat: the validation audit ran at
`a9ed729cbe`, before `23-VALIDATION.md` existed, and the governance sweep runs over the live
`23-*.md` glob. It is green with all thirty-six documents present.

**The human checkpoint was read read-only.** `23-CHECKPOINT-PROFILE-REVIEW.md` records a genuinely
performed ruling. It is not re-asked, not re-ruled, not re-interpreted and not treated as suspect
here (CLAUDE.md § Human checkpoints; § Never re-open a genuinely-performed checkpoint). What this
report does with it is read its committed blob and confirm the machinery downstream of it behaves
as the phase claims. Whether the developer should have selected what the record says is not a
question this report asks or may ask.

---

## Goal Achievement — the chain, traced

The question is not whether thirteen plans completed. It is whether a later phase can consume
something the developer did not approve. The chain was walked in both directions.

| # | Link | Measured here | Status |
|---|------|---------------|--------|
| 1 | Confirmed EMS pin -> condition map | `DEMO_1A_PROFILE_CONDITION_MAP.json` carries `ems_commit` `62a8955dc2`, 80 rows x 10 conditions, statuses D/N/F recomputed per condition and equal to the cross-check's table | VERIFIED |
| 2 | Condition map -> candidate | All six rules partition the 80 controls exactly (R0 0+80, R1 21+59, R2 17+63, R2P 15+65, R3 66+14, R4 0+80); 361 excluded entries checked, every one naming exactly its non-DEMONSTRATED cells with owners, 0 discrepancies | VERIFIED |
| 3 | Candidate -> review packet -> ruling | Two commits touch the record: the unruled skeleton `2e3b25972e`, then `3c8e899f0c` which touches that file and nothing else; `ruling_record_problems` over the committed blob is `[]`; seven verbatim selections read back | VERIFIED |
| 4 | Ruling -> branch | `profile_branch` over the committed blob returns `PROFILE_APPROVED`; `approved_on_from_record` returns `2026-09-19` | VERIFIED |
| 5 | Ruling -> approved profile | `approved_profile_from_candidate(candidate, rule="R1", ...)` rebuilt byte-for-byte the committed profile; its 21 controls equal R1's members; control dicts equal the candidate's minus the ruled `control_version` fill | VERIFIED |
| 6 | Approved profile -> consumption | `load_approved_profile(reachable_from=HEAD)` returns the 21-control document; all seventeen mutated field positions refuse | VERIFIED |
| 7 | Anything else -> consumption | The candidate is refused `PROFILE_APPROVAL_ABSENT` by the Phase 21 gate; a profile citing any of the 31 commits after the ruling is refused | VERIFIED |
| 8 | A later phase bypassing the gate entirely | The standing AST sweep detects it, but only for modules matching `demo1a_*.py`, and only for approved-profile-shaped consumption | LIMITED — see SEC-23-01 and VER-23-01 |

**Is there a path by which a later phase could consume something the developer did not approve?**
Not through the gate — the gate is exhaustive (see the field-mutation table below). Two paths exist
around it, both forward-looking, both with zero exposure today, and both requiring a Phase 24+
author to write code that the standing sweep does not see:

1. **A module named without the `demo1a_` prefix** that reads
   `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` directly. Recorded as SEC-23-01.
   Reproduced here: the sweep's own predicate flags the source
   (`['4: approved-profile literal outside a pinned collection', '8: call .loads',
   '8: call .read_text']`), but `_all_module_names` is `directory.glob("demo1a_*.py")`, so the file
   is never handed to it. Planting the same source under two names in a temporary directory:
   `_gate_bypassing_consumers` over the glob-scoped names reports only the `demo1a_` one; over all
   `.py` files it reports both.
2. **A module of any name** that reads `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json` and takes an
   unruled rule's controls — R3's sixty-six, say — as scope. **This is new.** It is covered by no
   threat row, no sweep and no gate; `_consumes_a_profile` over such a source returns `False`,
   because none of the six consumer tokens, the approved-profile path token or the profile schema
   name appears in it. What stands against it today is the candidate record's own prose
   (`not_a_profile`: "nothing may consume it as one") — which is the shape CLAUDE.md § Threat
   models exists to stop. Filed as VER-23-01.

Neither path is reachable now. Measured: **0** modules outside the `demo1a_` glob consume a
profile, and **0** modules anywhere read the candidate path (the only two source references are the
ancestry module's declared path set and the derivation module's `not_a_profile` constant).

---

## Success Criteria

### Criterion 1 — the condition map

> The ten DEMO-0 eligibility conditions are re-derived per control against the developer-confirmed
> EMS pin, producing a per-control condition map that uses DEMO-0's matrix only as a cross-check,
> never as authority.

**Promised.** A per-control condition map at the confirmed pin; DEMO-0 subordinate.

**Delivered and measured.** `docs/demo1a/DEMO_1A_PROFILE_CONDITION_MAP.json`, `record_kind`
`DEMO1A_PROFILE_CONDITION_MAP`, `ems_commit` `62a8955dc2...`, 80 rows, conditions `1`..`10`, each
cell `{status, reason_codes, evidence, owner}`. Owner distribution across all 800 cells: HAYES_BUILD
480, EMS_AUTHORITY 94, TARGET_GATE 80. Condition 6 is NOT_DEMONSTRATED for all 80, as O6's question
stated. Recomputed D/N/F per condition here and compared with
`DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md`'s table: identical on all ten rows. Walked the cross-check's
per-control letter table: 80 rows read, **0** rows where the map column disagrees with the committed
map, **0** rows where map and DEMO-0 disagree. 104 reason-level divergences are stated with their
explanations and the document says plainly "No disagreement is resolved toward DEMO-0".

**DEMO-0 never authority.** `tests/test_demo1a_profile_boundaries.py::test_the_derivation_module_never_reads_the_demo0_matrix_or_a_working_tree_source`
ran green here as part of the fast subset, with its planted-read leg.

**Hardened by gap closure (CR-02).** Reproduced the review's fail-open and confirmed it closed:

```
_condition_two({"applicability": "SOMETHING_ELSE_ENTIRELY", "code": "EMS_CONTROL_ENTRY_ABSENT", ...})
  -> ProfileConditionError: unknown resolver applicability 'SOMETHING_ELSE_ENTIRELY' for 'EMS-CTRL-901'
_condition_two({"applicability": "APPLICABLE", "code": "EMS_CONTROL_ENTRY_ABSENT", ...})
  -> ProfileConditionError: resolved applicability 'APPLICABLE' carries the non-resolving reason ...
_condition_two({"applicability": "APPLICABLE", "code": "RESOLVED_APPLICABLE", ...})
  -> {'status': 'DEMONSTRATED', 'reason_codes': ['RESOLVED_APPLICABLE'], 'evidence': []}
```

The vocabulary is imported from the Phase 22 resolver, not retyped:
`EXPECTED_APPLICABILITY_VOCABULARY` = {APPLICABILITY_UNRESOLVED, APPLICABLE, NOT_APPLICABLE},
`_RESOLVED_APPLICABILITIES` = {APPLICABLE, NOT_APPLICABLE}, `_UNRESOLVED_APPLICABILITIES` the
complement. The DEMONSTRATED branch is now reached only through the vocabulary check and a resolving
reason code.

**Verdict: VERIFIED.**

### Criterion 2 — the candidate, the checkpoint, and approved-only consumption

> A bounded candidate profile, naming the failing conditions of every excluded control, is put to
> the developer at a human checkpoint; a check proves only a developer-approved profile can be
> consumed by Phase 24 onward, and the checkpoint is never auto-approved.

**Clause A — a bounded candidate naming every exclusion. VERIFIED.** Measured over
`DEMO_1A_PROFILE_CANDIDATE.json`: six pre-registered rules, each partitioning the 80 controls
exactly, 361 excluded entries in total. For every one, the `blocking` string equals exactly the
control's non-DEMONSTRATED cells rendered `"<key> <status> <owner>"` in condition order — **0**
discrepancies against the committed condition map. R1's 21 members satisfy R1's own pinned text
(no FAILED cell, every NOT_DEMONSTRATED cell owned): **0** violations.

**Clause B — put to the developer at a human checkpoint, never auto-approved. VERIFIED by the
record plus the plan metadata plus the named tests, as the phase claims, and by no test alone.**

- The record: `23-CHECKPOINT-PROFILE-REVIEW.md` carries seven items, each with its question as
  asked, its options in order, its verbatim selection and a provenance line stating the answer came
  through the orchestrator's own `AskUserQuestion` in the main session and was not relayed. Read
  read-only from its committed blob.
- The plan metadata: `23-07-PLAN.md` is `autonomous: false`; Task 3 is
  `<task type="checkpoint:human-verify" gate="blocking">`; the objective states the checkpoint is
  never auto-approvable whatever `workflow.auto_advance`, `workflow._auto_chain_active` or
  `workflow.human_verify_mode` says.
- The history, measured here and not quoted: `git log --format=%H` over the record path lists
  **exactly two** commits — `2e3b25972e` "the unruled ruling-record skeleton", then `3c8e899f0c`
  "record the developer's verbatim ruling", whose parent is `cac9dfe77f` and whose diff touches
  that one file. The executor wrote the skeleton; the orchestrator wrote the ruling; they are
  separate commits. That split is the process evidence.
- The parser: `ruling_record_problems` over the committed blob is `[]`; `profile_branch` is
  `PROFILE_APPROVED`; all seven `ruled_options` read back verbatim.

**Clause C — a check proves only a developer-approved profile can be consumed by Phase 24 onward.
VERIFIED at the gate; the standing sweep is narrower than the criterion's prose.**

The gate half was tested exhaustively. Every field position of the committed profile was mutated
one at a time and the refusal recorded:

| Mutated field | Refusal |
|---|---|
| (baseline, unmutated) | `None` — consumed |
| `schema_version` | `PROFILE_SCHEMA_INVALID` |
| `profile_kind` | `PROFILE_SCHEMA_INVALID` |
| an extra top-level field | `PROFILE_SCHEMA_INVALID` |
| `profile_id` | `PROFILE_ID_NOT_AS_RULED` |
| `profile_version` | `PROFILE_VERSION_FILL_NOT_AS_RULED` |
| `ems_pin.ems_commit` | `PROFILE_EMS_PIN_NOT_CONFIRMED` |
| `evidence_source_classes` | `PROFILE_SEMANTICALLY_INVALID` |
| `approval.approval_kind` | `PROFILE_APPROVAL_MALFORMED` |
| `approval.approved_on` | `PROFILE_APPROVED_ON_NOT_AS_RULED` |
| `approval.ruling_record.path` | `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT` (Phase 21, first) |
| `approval.ruling_record.commit` | `PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT` |
| `controls[0].control_id` | `PROFILE_SEMANTICALLY_INVALID` |
| `controls[0].control_version` | `PROFILE_VERSION_FILL_NOT_AS_RULED` |
| `controls[0].collector_id` | `PROFILE_CONTROLS_DIGEST_NOT_AS_RULED` |
| `controls[0].evaluator_id` | `PROFILE_CONTROLS_DIGEST_NOT_AS_RULED` |
| `controls[0].when_authority_absent` | `PROFILE_CONTROLS_DIGEST_NOT_AS_RULED` |
| `controls[0].human_review_triggers` | `PROFILE_CONTROLS_DIGEST_NOT_AS_RULED` |
| `controls[0].evidence_source_classes` | `PROFILE_CONTROLS_DIGEST_NOT_AS_RULED` |
| a control dropped | `PROFILE_CONTROLS_DIGEST_NOT_AS_RULED` |

**No unbound field was found.** That is the measurement that bounds the
`load_approved_profile`-reads-the-working-tree limit.

The sweep half is scoped to `demo1a_*.py` (SEC-23-01) and to approved-profile-shaped consumption
(VER-23-01). Both are disclosed, both have zero exposure today, and both are enforcement gaps in the
standing check rather than defects in what exists. **The criterion's prose is wider than the check
it names.** That is recorded, not asserted away: `tests/test_demo1a_profile_boundaries.py`'s own
docstring says "Every `demo1a_*.py` module that consumes...". It is *not* restated in
`demo1a_profile_ancestry.py:3-6`, which tells a reader that "half of that check is the standing
consumer sweep" without naming the sweep's scope — confirmed by reading it, and exactly SEC-23-01's
point.

**Verdict: VERIFIED, with SEC-23-01 and VER-23-01 disclosed.**

### Criterion 3 — the EMS request register and the no-write proof

> Every EMS-side authority gap blocking a candidate control is written as a request to EMS
> governance naming the control, the condition, the missing authority and the evidence, and a named
> check proves Hayes writes nothing to `../ems`.

**Clause A — completeness. VERIFIED by an independent bijection.** Computed the set of
EMS_AUTHORITY-owned blocking cells in the condition map: **94** (80 on condition 2, 14 on condition
3). Parsed the register's per-control tables: **94** `(control, condition)` pairs, 80 under
`EMSREQ-APPLIC-RULES` and 14 under `EMSREQ-SCOPE-EVIDENCE`. Set difference in **both** directions is
empty: **0** EMS-owned blocking cells without a row, **0** rows that are not an EMS-owned blocking
cell. Each request names its gap, its missing authority, its evidence as
`<ems_commit>:<path>:<blob>` citations, and its EMS facts at the pin. Every row carries a "candidate
of" column naming the rules the control is a member of. Three further requests
(`EMSREQ-CONTROL-VERSION` 80 rows, `EMSREQ-CATALOG-STATUS` 1, `EMSREQ-CATALOG-LINEAGE` 1) bring the
header's stated 176 rows, which reconciles exactly.

**Clause B — a request, never a setting. VERIFIED by reading.** The register opens "A request is a
written ask. Hayes sets no EMS value anywhere, and this register sets none"; the two informational
requests state "changes no condition"; the Hayes-side contract fact is labelled "not an EMS ask".

**Clause C — a named check proves Hayes writes nothing to `../ems`. VERIFIED, with its scope
stated.** The named check is the write-and-spawn sweep in
`tests/test_demo1a_profile_boundaries.py` (docstring line 10: "This is ROADMAP criterion 3's named
check that Hayes writes nothing to `../ems`"): no Phase 23 module imports `subprocess`, `os`,
`shutil`, `importlib`, DEMO-0's git reader or a stream provider, calls `open` or `__import__`, or
calls a path-writing method; each reaches `subprocess` only through its measured sanctioned readers;
and the four-verb reader's allowlist is still `{cat-file, rev-parse, for-each-ref, merge-base}`.
It ran green here. Its declared scope is the explicit three-module list
`('demo1a_profile_ancestry.py', 'demo1a_profile_approval_gate.py', 'demo1a_profile_conditions.py')`,
guarded by `::test_every_phase_twenty_three_module_is_declared` — so unlike the routing and consumer
sweeps, this one cannot go stale by a name that does not match a glob.

**WR-03 closed.** The "empty reads as nothing wrong" shape is gone: `_require_admitted_sources`
raises `ProfileConditionError` naming each unadmitted path and its own refusal reason before any
fact is read, and `_parsed_controls`'s docstring now states why an empty return is honest. The
rendered fact reads "8 classification inputs ... (production, internet_exposed, ...)", not "0 ... ()".

**Verdict: VERIFIED.**

### Criterion 4 — the absent-authority fallback

> A control in the approved scope whose authority does not arrive resolves `UNSUPPORTED` or
> `HUMAN_REVIEW` in every run, proven never inferred by a named test.

**VERIFIED by exhaustive execution, not by sampling.** `AUTHORITY_ABSENT_REASONS` is derived at
import as the resolver's `RESOLUTION_CODES` less its two resolving codes — **14** reasons, listed
and checked here. `UNRESOLVED_FALLBACK_OUTCOMES` is read from the C2 defs schema, never retyped:
`{HUMAN_REVIEW_REQUIRED, UNSUPPORTED}`. Ran `outcome_when_authority_absent` over **all 21 approved
controls x all 14 absent reasons = 294 calls**: the result set is exactly `{'UNSUPPORTED'}`. Never
PASS, never FAIL, never NOT_APPLICABLE, never `None`. For the two `AUTHORITY_PRESENT_REASONS` the
result is `None` — the fallback declines to decide and a later evaluator does.

Nothing is inferred or defaulted:

```
when_authority_absent = "PASS"  -> ProfileApprovalPreconditionError: ... is outside the fallback subset
reason = "NOT_A_REASON"         -> AuthorityReasonUnknownError: reason is not a resolver code
```

and a profile whose `controls[0].when_authority_absent` is set to `PASS` is refused
`PROFILE_SCHEMA_INVALID` at the gate before consumption. All 21 profiled controls carry
`when_authority_absent: UNSUPPORTED` and an empty `human_review_triggers`, which is F1's ruling.

**Verdict: VERIFIED.**

---

## Requirements Coverage

| Requirement | Promised | Delivered | Evidence measured here | Status |
|---|---|---|---|---|
| **PROFILE-01** | Ten conditions re-derived per control at the confirmed pin; DEMO-0 a cross-check, never authority | `DEMO_1A_PROFILE_CONDITION_MAP.json` at `62a8955dc2`, 80x10; `DEMO_1A_PROFILE_DEMO0_CROSSCHECK.md` | Per-condition D/N/F recomputed and identical; 80 cross-check rows walked, 0 map-column disagreements, 0 status disagreements; boundaries sweep green; CR-02 closure reproduced | SATISFIED |
| **PROFILE-02** | Bounded candidate naming every exclusion, put to a human checkpoint, only an approved profile consumed | `DEMO_1A_PROFILE_CANDIDATE.json`, `23-CHECKPOINT-PROFILE-REVIEW.md`, `demo1a_profile_approval_gate.py` | 361 excluded entries, 0 discrepancies; two-commit record history with the ruling alone in `3c8e899f0c`; seventeen-field mutation table all refusing; 31/31 post-ruling commits refused | SATISFIED, with SEC-23-01 and VER-23-01 disclosed on the sweep half |
| **PROFILE-03** | Every EMS gap written as a request naming control, condition, missing authority, evidence; a named check proves no write to `../ems` | `DEMO_1A_EMS_AUTHORITY_REQUESTS.md`; the write-and-spawn sweep | 94-cell / 94-row bijection, empty in both directions; register fields read; sweep green over a declared three-module set | SATISFIED |
| **PROFILE-04** | A control in scope whose authority does not arrive resolves UNSUPPORTED or HUMAN_REVIEW, never inferred | `outcome_when_authority_absent` | 294 calls over 21 controls x 14 reasons -> `{'UNSUPPORTED'}`; `None` for the two present reasons; PASS and unknown-reason both raise | SATISFIED |

The `REQUIREMENTS.md` ticks were made by hand at `e3ab18236a`, with per-requirement derivations in
the commit message naming the earning checks — not by `requirements.mark-complete`, which fires on
every plan naming the requirement and all thirteen do. That is the correct handling.

---

## Was anything claimed as evidence that isn't?

This is the failure this project cares about most, so it was checked by measurement rather than by
reading.

**The threat registers: clean.** Parsed the **last** `<threat_model>` block of all thirteen plans
(a first-match parse reports zero rows, because the plans embed the literal tag inside verify
one-liners). Independently measured: **99 rows** (9, 10, 10, 10, 6, 6, 10, 8, 6, 6, 6, 6, 6),
**95 `mitigate`**, **4 `accept`**, **0** malformed. **138 distinct `::test_` names** cited across
160 citations; **0** absent from the tests tree, checked by AST against every top-level `def` in
`tests/` (3259 names). The 19 `mitigate` rows that cite no node id each name a specific runnable
command with its assertion — `git diff --quiet` printing `EXIT=0`, `git show --name-status --format=
HEAD` listing exactly a task's files, the 265-line porcelain check, the bound-interpreter one-liner.
Each satisfies CLAUDE.md's option (1). **No `mitigate` row asserts a control that does not exist.**
These row and disposition counts reproduce the security audit's independently.

**The documents: clean.** Swept all **36** `23-*.md` documents and the three Phase 23 source
modules for `::test_` citations. **0** cited names are absent from the tests tree (the modules cite
5, 7 and 0 respectively).

**The one prose-asserts-a-control shape IN-04 named was genuinely removed, not relocated into
silence.** `tests/test_demo1a_profile_ancestry.py` no longer claims "lists exactly two commits";
it argues, in the comment that replaced it, that blob equality at HEAD against the pinned commit is
the stronger claim and that no history-listing verb is available to the four-verb reader anyway.
The count claim still appears in `23-RULING-OUTCOME.md` line 13 as a stated measurement — and it is
**true**: measured here, `git log --format=%H` over the record path returns exactly two commits.

**Two new findings, both disclosed above.** VER-23-01 (the candidate-record read path) is the
closest thing in this phase to prose reading as a control: `not_a_profile` says "nothing may consume
it as one" and nothing enforces that for a direct read of `rules.<unruled>.controls`. VER-23-02 (the
record's unfilled trailing forward-reference) is a documentation gap whose value is recorded and
test-bound elsewhere.

---

## The two Criticals — closed at code level, reproduced here

### CR-01 — the gate pinned the record's path but not its commit

**Closed. Reproduced independently.** `PROFILE_RULING_RECORD_COMMIT` now lives in
`src/hayes_verify/demo1a_profile_approval_gate.py:145` (not only in the test tree), is read through
the module's own global at call time by `_record_commit_is_the_ruled_commit`, and sits third in
`_APPROVAL_CHECKS`, between the path check and the identity check, with its own code
`PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT`.

Taking the committed profile unchanged and substituting **every one of the 31 commits between the
ruling commit and HEAD** into `approval.ruling_record.commit`, then calling
`approved_profile_refusal(..., reachable_from=HEAD)`:

```
commits tried                  31
accepted (refusal None)         0        (the review measured 10 of 10 accepted)
distinct codes returned        ['PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT']
citing HEAD explicitly          PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT
citing the pre-ruling parent    PROFILE_APPROVAL_RECORD_NOT_RULED
the real committed profile      None  (consumed)
```

The named tests the review required exist and pass:
`::test_a_profile_citing_a_later_commit_of_the_same_record_is_refused`,
`::test_the_ruling_commit_check_is_load_bearing`, and
`::test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record`, which now
asserts **every** one of the seven items is ruled at the pinned commit (IN-04's `any` -> `all`),
that the parent is fully unruled, that the diff touches only the record, and that the record's blob
at HEAD equals its blob at the pin. `("PROFILE_RULING_RECORD_COMMIT",
"test_the_ruling_commit_check_is_load_bearing")` is in `CAPABILITY_CONTROL_GATES`.

Deliberately not done, with a stated rationale: the record's blob is not pinned in addition. The
module argues a commit id already determines the blob at a path, and that a history rewrite is
outside the threat model and fails this pin closed rather than open (AR-3 / T-23-84). Reading it,
that holds.

### CR-02 — condition 2 inferred DEMONSTRATED by negating one token

**Closed. Reproduced independently** — see Criterion 1 above. The three named tests exist and pass
(`3 passed in 0.15s`), including the load-bearing leg that rebinds `_applicability_recognised`.
The review's precise fix is what was implemented, including its instruction to import
`EXPECTED_APPLICABILITY_VOCABULARY` rather than restate the three tokens.

### The five Warnings

| ID | Closure | Reproduced here |
|---|---|---|
| WR-01 | Plan 23-11 | `profile_id` swapped -> `PROFILE_ID_NOT_AS_RULED`; `approved_on` swapped -> `PROFILE_APPROVED_ON_NOT_AS_RULED`; the document's `2026-09-19` equals `approved_on_from_record` over the pinned blob |
| WR-02 | Plan 23-12 | Four malformed candidate shapes -> `ProfileApprovalPreconditionError` ("the candidate carries no ems_commit", "not a candidate record"); a candidate pinned to `1111...` -> `ProfileApprovalPreconditionError: the candidate is pinned to ..., not the confirmed EMS pin`. No bare `KeyError` remains |
| WR-03 | Plan 23-12 | `_require_admitted_sources` raises at the boundary, naming each path with its own refusal reason |
| WR-04 | Plan 23-13 | The fourth limit is stated in `demo1a_profile_ancestry.py:32-46`; `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` exists and ships empty; its inertness through the composed walk is stated in the same docstring and accepted as T-23-105 |
| WR-05 | Plan 23-10 | A row whose condition 4 is NOT_DEMONSTRATED with `owner: None` is now refused by **all six** rules — `ProfileConditionError: UNOWNED_BLOCKING_CONDITION: EMS-CTRL-901 condition 4` — where R4 previously admitted it. R1's and R3's texts still read "exactly one owner"; the cell shape carries one `owner` scalar, so text and check coincide |

### The seven Infos

IN-01 closed (the chain is derived from `_APPROVAL_CHECKS`; `APPROVAL_GATE_REFUSAL_CODES` read back
here as the two loader codes plus the nine chain codes in enforced order). IN-04 and IN-06 closed
(the cardinality pins are `_require_cardinality` raises, not `assert`). **IN-02, IN-03, IN-05 and
IN-07 deliberately left open** under plan override 40, recorded as information in the 23-10 through
23-13 SUMMARYs. That is a correct disposition and is disclosed above so a re-verification does not
read them as missed.

---

## The three carried limits — are any wider than recorded?

**None is wider than recorded. None should have blocked the phase.**

**1. T-23-105 / AR-4 — the declared Phase 24-27 path set is inert through the composed walk.**
Read both filters end to end. `pre_profile_ruling_phase_artifact_commits` composes the Phase 21
walker, which builds `finding["paths"]` by keeping only what
`is_phase_twenty_two_to_twenty_seven_path` accepts *before* this module's filter runs; a downstream
filter can only narrow. So a declared path of one of the six measured shapes is honoured by the
predicate and still not surfaced by the walk. The module docstring states exactly this, in terms,
and adds "nothing here claims the coverage it would give". The named test proves the predicate half
and says in its own docstring that it is only half. **Accurately scoped. Correctly `accept` —
no check written in Phase 23 could enforce coverage of files nobody has written, and a `mitigate`
row naming one would be the shape CLAUDE.md forbids.** Carried to Phase 24.

**2. `load_approved_profile` reads the working tree.** Confirmed at the code: `Path(repository_root)
/ APPROVED_PROFILE_PATH`, `path.is_file()`, `path.read_bytes()`. The module records this as a limit
rather than a reassurance, and claims it is bounded because every field is pinned to something
outside the document. **That claim was tested, not taken.** Seventeen field positions plus an extra
key plus a dropped control were each mutated and each refused (table under Criterion 2). **No
unbound field exists.** The residual is availability and reader confusion, not integrity.
**Accurately scoped, and narrower than the prompt's paraphrase might suggest.**

**3. SEC-23-01 — the routing and consumer sweeps see only `demo1a_*` modules.** Re-measured here
independently: **46** modules under `src/hayes_verify` excluding `__init__.py`, **11** swept by the
`demo1a_*.py` glob, **35** outside, **0** outside-glob profile consumers. (The security audit's
47/11/36 counts `__init__.py` in the denominator; same module set, different bookkeeping — worth
recording so a later reader does not chase a phantom one-module drift.) Planting the same source
twice in a temporary directory confirmed the mechanism precisely: the sweep's *predicate* flags the
offending source, and the *glob* never hands it over. **Real, reproduced, and not wider than
recorded** — the boundaries file's own docstring says "Every `demo1a_*.py` module that consumes...".
What is not stated is in `demo1a_profile_ancestry.py:3-6`, which calls the sweep "half of that
check" without naming its scope; that is SEC-23-01's exact complaint and it is confirmed.

**Should any have blocked the phase? No.** All three are forward-looking: each becomes reachable
only when Phase 24+ writes a file that does not exist yet. Each is recorded in code, not only in a
report. Blocking Phase 23 on them would mean demanding coverage of files nobody has written —
which is the thing CLAUDE.md § Threat models forbids asserting.

---

## Anti-Pattern Scan

Scanned the three Phase 23 source modules and the seven Phase 23 test files.

| Pattern | Result |
|---|---|
| `TBD`, `FIXME`, `XXX` debt markers | **0** in any Phase 23 source or test file |
| `TODO`, `HACK`, `PLACEHOLDER` | **0** |
| "not yet implemented", "coming soon", "will be here" | **0** |
| Empty-implementation returns (`return None`/`{}`/`[]`) flowing to output | The two found (`_item_sections` -> `None`, `_ruling_record_text` -> `""`) are deliberate fail-closed paths: both make every item read unruled, which makes `profile_branch` read `PROFILE_NOT_APPROVED`. Verified by reading the call sites |
| Hardcoded empty collections | `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` ships empty **by design**, pinned at zero by its own named test, with the reason stated. Not a stub |
| Prose asserting a non-existent control | **0** in threat registers (99 rows audited), **0** in 36 documents, **0** in 3 modules. The one exception in spirit is VER-23-01, recorded above |

---

## Behavioural Spot-Checks

All run with the bound interpreter, read-only, no state mutated.

| Behaviour | Result | Status |
|---|---|---|
| The committed profile is consumable at HEAD | `approved_profile_refusal(...) -> None`; `load_approved_profile` returns 21 controls, `profile_id` `PROFILE-demo1a-supported-controls` | PASS |
| A profile citing any post-ruling commit is refused | 31/31 refused, one code | PASS |
| Every profile field is bound | 20 mutations, 20 refusals | PASS |
| The absent-authority fallback never infers | 294 calls -> `{'UNSUPPORTED'}` | PASS |
| The candidate cannot be consumed as a profile | `PROFILE_APPROVAL_ABSENT` | PASS |
| The builder reproduces the committed profile exactly | `built == on-disk` -> `True` | PASS |
| The EMS register covers every EMS-owned gap | 94 / 94, empty both ways | PASS |
| The cross-check is faithful to the committed map | 80 rows, 0 disagreements | PASS |
| The governance sweep is green with all 36 phase documents | `41 passed in 1.57s` | PASS |
| The CR-01 and CR-02 closure tests pass | `3 passed` + `3 passed` | PASS |

---

## Human Decision Required

One item. It is **not** about the checkpoint, which is a genuinely performed governance record and
is not re-opened here.

### 1. The disposition of VER-23-01

**What was found.** A later-phase module that reads `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json`
directly and uses an unruled rule's controls — R3's sixty-six, for instance — as its scope is
detected by nothing. `_consumes_a_profile` returns `False` for such a source because it matches none
of the six consumer tokens, the approved-profile path token or the profile schema name. The gate is
never called, so `PROFILE_APPROVAL_ABSENT` never fires. The only thing standing against it is the
candidate's own `not_a_profile` prose.

**Why it is not a blocker.** Exposure today is zero: the only two source references to the candidate
path are the ancestry module's declared path set and the derivation module's `not_a_profile`
constant. The developer's approved scope is the 21-control R1 profile and the gate that guards it is
exhaustive.

**The decision.** One of:
1. Register it as an `accept` row in the first Phase 24 plan, with the rationale AR-4 carries and
   the remedy SEC-23-01 names — the same treatment its sibling gap received.
2. Widen `_consumes_a_profile` to treat the candidate record path, or a reference to an unruled rule
   id, as consumption, and add the named test and the planted leg that makes it non-vacuous.
3. Rule it out of scope on the grounds that the candidate is a record and not a profile.

**Why a human.** It is a scoping decision about what a later phase may read. No test can settle it,
and no agent may decide it.

---

## Gaps Summary

**No gaps.** No success criterion failed, no requirement is blocked, no artifact is a stub, no key
link is unwired, and no blocking anti-pattern was found. The goal holds end to end: a bounded
candidate was derived per control from the confirmed pin, every EMS-side gap is a written request
and none is a Hayes-set value, and the only profile any later phase can consume through the gate is
the one the developer's recorded selections approve.

What is carried forward rather than closed is enforcement of that last clause against code that does
not exist yet. Two paths around the standing sweep were measured — a non-`demo1a_` module
(SEC-23-01, already recorded and carried) and a direct candidate read (VER-23-01, new). Both have
zero exposure today. Both should be decided before Phase 24 writes its first consumer.

**Porcelain.** `git status --porcelain` measured **265** at entry, matching the declared baseline,
with 7 modified tracked paths and 258 untracked. This report adds one untracked path, taking it to
**266** until the orchestrator commits it. Nothing else was created, modified or deleted.

---

_Verified: 2026-09-20 at HEAD `e3ab18236a`._
_Verifier: Claude (gsd-verifier)._
_Interpreter: `./.venv/Scripts/python.exe` throughout (T-1-28)._
