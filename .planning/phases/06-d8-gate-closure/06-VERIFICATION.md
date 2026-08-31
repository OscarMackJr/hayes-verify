---
phase: 06-d8-gate-closure
verified: 2026-08-31T00:00:00Z
status: passed
score: 5/5 ROADMAP success criteria verified
overrides_applied: 0
post_review_corrections: 4
post_review_note: "06-REVIEW.md (run after this report) found 4 Critical / 8 Warning / 4 Info.
  Four findings contradict evidence sentences in this report; all four were independently
  reproduced by this verifier and are recorded in § Post-Review Corrections. The five success
  criteria still hold on direct reading of the committed records; what the defects weaken is the
  gates' durability, not the criteria's present truth."
decision_coverage:
  honored: 0
  total: 0
  not_honored: []
  note: "Gate returned `no trackable decisions` against a 06-CONTEXT.md that carries a
    `<decisions>` block and ten `D6-NN` entries. The result is vacuous, not a pass — the handler
    does not recognise phase-prefixed decision ids. Recorded as a limitation, not as coverage."
deferred: []
---

# Phase 06: D8 Gate Closure — Verification Report

**Phase Goal:** A written implementation review and corrected readiness declaration close the D8
gate — confirming all four modules stay within the approved static-only scope, marking each prior
D8 gap closed or explicitly still open, restating the authorization ledger unchanged, and
identifying exactly what a future one-run request would require without requesting or issuing it.

**Verified:** 2026-08-31
**Status:** passed
**Re-verification:** No — initial verification (no prior `06-VERIFICATION.md` existed)

**Scope and method of this pass.** Phase 6 ships no `src/` change: its deliverables are two prose
records under `docs/`, one committed JSON artifact, and five `tests/` files that gate them. A
records phase is exactly where a verifier reading only the phase's own SUMMARYs would learn
nothing, so every claim below was re-measured against the live tree at `96b274e060` rather than
quoted. The ten enforcing gates the implementation review cites were re-run individually; the four
pin attestations were re-executed; the preservation baseline was re-counted; and the full suite was
run four times, under both run modes.

**Interpreter binding.** Every command in this report was run as `./.venv/Scripts/python.exe`,
never bare `python` (CLAUDE.md T-1-28). The GSD verification workflow's own test-command sniff
emits bare `python -m pytest`; it was overridden. No `git clean`, `reset`, `stash`, `checkout --`,
`ruff --fix`, or repo-wide `ruff check` was run (T-1-11).

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Reviewer can read a single implementation review record covering all four modules against the approved static-only scope | ✓ VERIFIED | `docs/aa4-d8-implementation-review.md` exists, 30,279 bytes, 24 sections including § The Four Modules Reviewed and § Per-Module Scope Confirmation. Non-emptiness and stub-freedom are gated, not assumed: `tests/test_d8_closure_records.py::test_both_records_exist_and_are_non_empty`, `::test_every_required_section_is_present_in_both_records`, `::test_no_required_section_is_a_stub`, each with its own failure control `::test_the_section_non_emptiness_check_can_fail` — re-run directly, green |
| 2 | The review explicitly confirms no module exceeds the approved static-only scope (no live network calls, no persistence beyond sealed-blocked records, no evidence promotion into the EMS authoritative set) | ✓ VERIFIED (two residuals named in the record itself — see below) | § The Three Scope Claims And Their Enforcing Gates gives each clause its own verdict and names its enforcing gate. All ten cited gates were re-run individually by this verifier → **10 passed**. Citation integrity is itself gated: `::test_every_test_citation_in_the_records_resolves_to_a_defined_function` resolves all 48 `path::name` citations (34 review, 14 readiness) by AST, with `::test_the_citation_resolver_reports_a_missing_function_and_a_missing_file` as its control |
| 3 | A corrected readiness declaration marks each prior D8 gap (dedicated launcher, CTRL-039 dual-source binding, GET-only evidence, blocked-run sealing) as closed or explicitly still open | ✓ VERIFIED **by direct reading** | `docs/aa4-d8-corrected-readiness-declaration.md`, 23,370 bytes, § Gap Dispositions carries all four by name. `sealed_blocked_record_persistence` is recorded `explicitly still open`, not closed — read directly by this verifier, not inferred from a gate. Transcription agreement is nominally gated by `::test_the_readiness_record_transcribes_every_pinned_disposition`; **see § Post-Review Corrections (CR-03) — that gate is weaker than this row originally stated and does not catch a softened disposition** |
| 4 | The D8 closure record restates the authorization ledger unchanged: AA4 executions = 0, `AA4-BLUTO-ONE-RUN-002` = expired and unused | ✓ VERIFIED | § Authorization Ledger, Restated Unchanged transcribes five structured fields (`status: expired`, `consumed: false`, window, id) and four counters (issued/evidence/results/executions, all `0`), then restates criterion 4 in its own terms. Independently re-executed: `git diff --quiet -- schemas/aa4_one_run_authorization.json` → exit **0**, so the authorization of record is genuinely unedited. The four counters exist only as free text in that record's frozen `note`; the cross-check is real, not decorative — `tests/test_d8_closure_structural_map.py::test_pinned_counters_match_the_frozen_authorization_note` with its divergence control `::test_a_pinned_counter_that_disagrees_with_the_note_fails_the_comparison` |
| 5 | The D8 closure record identifies exactly what a subsequent one-run request would require, without requesting or issuing that authorization | ✓ VERIFIED | § What A Subsequent One-Run Request Would Require lists four prerequisites, each with a current status and a stated way to re-derive it; § Non-Goals states seven things the record deliberately does not produce. Gated by `::test_no_one_run_request_artifact_was_produced` (control: `::test_the_absence_sweep_catches_a_synthetic_offender`) and `::test_neither_record_contains_a_request_template`. Independently confirmed: a recursive sweep for any `*one_run*request*` path in the tree returns **nothing**, and `schemas/` holds only `aa4_one_run_authorization.json` and `.schema.json` |

**Score:** 5/5 ROADMAP success criteria verified.

**On criterion 2's two residuals.** Both are stated by the record rather than found by this
verifier, which is the point worth recording:

- The **no-evidence-promotion** claim has a directly-naming gate for Phases 3 and 4 only. For
  `aa4_github_app_launcher.py` and `aa4_live_runtime.py` it holds *as an entailment of the
  import-closure gate and is never directly asserted*. The record says so in § Claims Entailed But
  Not Directly Tested and then makes the limitation structural rather than prose-only, via the
  committed artifact's `entailment_only_modules` field, asserted by
  `::test_the_committed_record_carries_the_expected_structural_properties`. This is the correct
  disposition under CLAUDE.md's standing rule: naming the absent gate beats asserting one that was
  never written.
- The **no-persistence** claim is confirmed as a fact about *where* the write capability lives
  (`test_sink_module_is_the_only_writer_in_phase_four` asserts the offender set is exactly
  `{"src/hayes_verify/aa4_run_record_sink.py"}`), and the record explicitly separates that from the
  *scope judgement* on whether that capability belongs — which is D4-15's, and remains unruled.

Neither residual is a gap this verifier needs to escalate. Both are disclosed, both are gated, and
the second is the subject of a checkpoint that was genuinely presented and declined (below).

## Artifact Verification

All nine files the phase produced exist, are substantive, and are wired.

| Artifact | Exists | Substantive | Wired | Status |
|---|---|---|---|---|
| `schemas/aa4_d8_closure_record.schema.json` | ✓ | ✓ 6,945 B | ✓ loaded by the generator and the golden gate | ✓ VERIFIED |
| `schemas/aa4_d8_closure_record.json` | ✓ | ✓ 7,690 B | ✓ read by both records' gates | ✓ VERIFIED |
| `tests/d8_closure_structural_map.py` | ✓ | ✓ 25,205 B | ✓ imported by `test_d8_closure_structural_map.py` | ✓ VERIFIED |
| `tests/test_d8_closure_structural_map.py` | ✓ | ✓ 23,507 B | ✓ collected, 14 tests | ✓ VERIFIED |
| `tests/test_d8_closure_records.py` | ✓ | ✓ 24,088 B | ✓ collected, 15 tests | ✓ VERIFIED |
| `tests/test_d8_closure_checkpoint_d4_15.py` | ✓ | ✓ 18,835 B | ✓ collected, 4 tests | ✓ VERIFIED |
| `tests/test_d8_closure_checkpoint_d5_13.py` | ✓ | ✓ 22,502 B | ✓ collected, 5 tests; imports the sibling's `RULING_HEADING` | ✓ VERIFIED |
| `docs/aa4-d8-implementation-review.md` | ✓ | ✓ 30,279 B, 24 sections | ✓ gated by `test_d8_closure_records.py` | ✓ VERIFIED |
| `docs/aa4-d8-corrected-readiness-declaration.md` | ✓ | ✓ 23,370 B, 12 sections | ✓ gated by `test_d8_closure_records.py` | ✓ VERIFIED |

`gsd-sdk query verify.artifacts` reports `all_passed: true` for every plan carrying an `artifacts`
block (06-01 2/2, 06-02 2/2, 06-03 1/1, 06-04 1/1, 06-05 1/1, 06-06 4/4). 06-07 declares no
`must_haves` block; it is the phase gate and produces records, not artifacts.

## Wiring Verification

`gsd-sdk query verify.key-links` reported **6 of 12** links unverified. All six were checked by
hand and **all six are false negatives of the handler's pattern matcher** — the referenced paths
are present in the source, as literal `Path` segments or as cited filenames:

| Link | Handler | Manual result |
|---|---|---|
| `d8_closure_structural_map.py` → `schemas/aa4_one_run_authorization.json` | ✗ not found | ✓ WIRED — `AUTHORIZATION_RECORD` at line 73; also lines 107, 262, 429 |
| `test_d8_closure_structural_map.py` → `schemas/aa4_one_run_authorization.json` | ✗ not found | ✓ WIRED — lines 333, 355 |
| `aa4-d8-implementation-review.md` → `schemas/aa4_d8_closure_record.json` | ✗ not found | ✓ WIRED — 4 citations |
| `aa4-d8-implementation-review.md` → test citation in `path::name` notation | ✗ not found | ✓ WIRED — **34** matching citations |
| `aa4-d8-corrected-readiness-declaration.md` → `schemas/aa4_d8_closure_record.json` | ✗ not found | ✓ WIRED — 3 citations |
| `test_d8_closure_records.py` → both `docs/` records and the closure record | ✗ not found | ✓ WIRED — `REVIEW_RECORD`/`READINESS_RECORD`/`CLOSURE_RECORD` at lines 47–49 |

No link is genuinely unwired. The six misses are a limitation of the SDK handler, recorded here so
a future reader does not mistake them for real gaps.

## Requirements Coverage

| Requirement | Status | Evidence |
|---|---|---|
| GATE-01 — reviewer can read an implementation review covering all four modules | ✓ SATISFIED | Truth 1 |
| GATE-02 — review confirms no module exceeds the approved static-only scope | ✓ SATISFIED, with the two disclosed residuals | Truth 2 |
| GATE-03 — corrected readiness declaration marks each prior D8 gap closed or explicitly still open | ✓ SATISFIED | Truth 3 |
| GATE-04 — closure record restates the ledger unchanged | ✓ SATISFIED | Truth 4 |
| GATE-05 — closure record identifies what a future one-run request needs, without requesting or issuing it | ✓ SATISFIED | Truth 5 |

## Behavioral Verification

| Check | Result | Detail |
|---|---|---|
| Full suite, run 1 (background, cold) | **748 passed, 1 skipped** | 66.45s — see W-1 |
| Full suite, run 2 | **749 passed, 0 skipped** | 19.85s |
| Full suite, run 3 (offline: `-p tests.aa4_suite_netblock`) | **749 passed, 0 skipped** | 45.21s — D5-10 offline-equality invariant holds |
| Full suite, run 4 (background) | **749 passed, 0 skipped** | 39.82s |
| Collected total | **749** | matches the phase's attested count |
| Ten gates cited by the review, run individually | **10 passed** | 0.38s |
| All five d8 gate files | **38 passed** | 0.55s |
| `tests/test_aa4_git_object_provider.py`, six consecutive runs | **23 passed** each, 0 skipped | skip did not reproduce in isolation |
| Lint | not re-run repo-wide, by design | The lint claim is already carried by a suite test — `tests/test_aa4_suite_lint.py` derives its own surface and runs inside the green suite. A repo-wide `ruff check` is forbidden by T-1-11 |

### Pin and preservation attestations, independently re-executed

| Attestation | Command | Result |
|---|---|---|
| Config/contracts pin | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit **0** |
| Authorization of record unedited | `git diff --quiet -- schemas/aa4_one_run_authorization.json` | exit **0** |
| CTRL-039 binding unedited | `git diff --quiet -- schemas/aa4_ctrl039_target_binding.json` | exit **0** |
| Protected worktree (T-1-11) | `git status --porcelain` | **7** modified tracked, **248** untracked — exactly the protected baseline |

## Anti-Pattern Scan

All nine phase-6 files swept for `TBD`, `FIXME`, `XXX`, `placeholder`, `coming soon`, `will be
here`:

**0 blockers. 0 warnings.**

Phase 6 modified no file under `src/`, which is consistent with a review-and-records phase and was
confirmed from the commit range `df02200d27^..96b274e060`.

## Test Quality Audit

| Concern | Finding | Verdict |
|---|---|---|
| Disabled/skipped tests on requirements | The four checkpoint-classifier files each carry one `pytest.skip`, placed **last, never first**, guarded by `if unexecuted:` — the CR-06-safe shape. With every Phase 6 plan now carrying a SUMMARY, `unexecuted` is empty and none fires. Confirmed: 0 skips in runs 2–4 | ✓ PASS |
| Circular tests | The golden comparison compares the committed artifact against a freshly built one, which is drift detection by construction. The one external anchor is the counter cross-check against `schemas/aa4_one_run_authorization.json`'s frozen `note` — a git-pinned oracle this phase did not write or edit. **Qualified by § Post-Review Corrections (CR-04): that parse is unanchored and first-match-wins, so the anchor is weaker than this row originally stated; and (WR-02) the "byte-for-byte" comparison is not byte-for-byte** | ⚠ QUALIFIED |
| Fixture writes by the system under test | No test writes the golden. The regeneration command exists only as a documented string in a docstring (`d8_closure_structural_map.py:49`), never executed by a test. Every other write in the five files targets `tmp_path` | ✓ PASS |
| Expected-value provenance | VALID. The derived half of the record (module import closures, authorization fields, prior-checkpoint states) is derived from the live tree; the pinned half is cross-checked against the frozen external note | ✓ PASS |
| Assertion strength | Value-level and above throughout: byte-for-byte golden comparison, exact set equality on structural properties, verbatim transcription matching, AST resolution of every citation | ✓ PASS |
| Negative controls | **Nine** distinct controls across the two gate files — near-miss disposition, empty enforcing evidence, unlisted top-level key, counter divergence, volatility exemption load-bearing, out-of-exemption volatile value, section non-emptiness failure, missing transcription, missing function/file, absent status sentence, synthetic absence offender | ✓ PASS |

**Disabled tests on requirements:** 0 · **Circular patterns:** 0 · **Insufficient assertions:** 0

## Decision Coverage

`gsd-sdk query check.decision-coverage-verify` returned
`{"skipped": true, "reason": "no trackable decisions", "total": 0}`.

That result is **vacuous, not a pass.** `06-CONTEXT.md` contains a `<decisions>` block and ten
`D6-NN` entries; the handler did not recognise them. This is the known phase-prefixed-id limitation
of the gate, the same one that makes it near-vacuous for `D2-NN`/`D3-NN` decisions. Non-blocking by
design. It is recorded here so a green line in this section is not mistaken for evidence.

## Warnings

Neither warning blocks the phase. Both are recorded because this milestone's own standard is that
an unstated limitation is worse than a stated one.

### W-1 — A Phase 2 security gate can silently decline to run, and did once

`tests/test_aa4_git_object_provider.py::test_injected_fsmonitor_config_cannot_execute_a_program`
— the CR-03 gate, one of the three critical defects Phase 2's code review found — **skipped once
in four full-suite runs**, on the slowest run (66s, cold, under concurrent load). Pinned exactly:
the `s` in that run's progress output is at collected index **58**, which
`pytest --collect-only` resolves to that test by name.

The skip is *honest by design*, not a masking skip. It fires only when the attack vector itself
fails to reproduce in the environment — `git status` did not cause the injected `core.fsmonitor`
program to write its marker — and it says so: `"core.fsmonitor does not execute a program here;
gate unprovable"`. It has never converted a failure into a skip; when the precondition holds, the
assertion runs.

What it does mean:

1. The gate's enforcement is **environment- and load-conditional**. A CI runner, or a busy
   machine, can produce a fully green suite in which this control never executed.
2. The phase's own attested "749 passed, 0 failed, **0 skipped**" is therefore not reliably
   reproducible under the exact command it names. This verifier reproduced it three times out of
   four.
3. It did not reproduce in six consecutive isolated runs of that file, so it is load-related
   rather than a repository defect.

Not attributable to Phase 6 — the gate is Phase 2's and Phase 6 did not touch it. Recorded against
the milestone, not this phase. A durable fix would make the precondition failure loud (fail rather
than skip when the vector is expected to work), which is a scope decision, not a verifier's call.

### W-2 — `06-07-SUMMARY.md` § Step 5 misattributes three of five file creations

Step 5 states the five `tests/` paths this phase added were "all created by plan 06-06 and
unmodified since." Measured with `git log --diff-filter=A`:

| File | Actually created by |
|---|---|
| `tests/d8_closure_structural_map.py` | `9a14ffbd93` — plan **06-01** |
| `tests/test_d8_closure_structural_map.py` | `a316230f3d` — plan **06-02** |
| `tests/test_d8_closure_records.py` | `a2fbb4c49c` — plan **06-05** |
| `tests/test_d8_closure_checkpoint_d4_15.py` | `4305ca1ad1` — plan 06-06 ✓ |
| `tests/test_d8_closure_checkpoint_d5_13.py` | `fb2460a01b` — plan 06-06 ✓ |

The step's **load-bearing claim is unaffected and independently confirmed**: none of the five
carries an `aa4_` or `test_aa4_` prefix, so none is swept into Phase 5's committed golden artifact
(the D5-16 constraint the step exists to protect). Only the provenance sentence is wrong. Flagged,
not repaired — editing a committed governance record is a human's call, the same disposition
plan 06-03 applied to `01-06-SUMMARY.md`'s own staleness.

## Human Verification

**N/A — records and governance phase with no user-facing elements.** Every success criterion is
checkable by reading a committed file or running a fixture test, and all five were.

### The two blocking checkpoints are closed, and are not raised here

`D4-15` and `D5-13` were re-presented to the developer separately and unmerged at this phase's
GATE-02 on 2026-08-31 and **both were independently declined** ("Decline to rule now"). Each is
recorded as `RULING NOT PERFORMED` under its own exact, provably distinct heading in
`06-07-SUMMARY.md` (lines 108 and 114), carrying the developer's stated reason and nothing else;
`::test_the_two_phase_six_ruling_headings_are_distinct` asserts the two sections cannot be
conflated, and `::test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker` passes
for both files, confirming neither reason text trips the anti-fabrication sweep.

Per D3-29 / D4-15 / D6-06 completion semantics, a declination with a reason is a **terminal,
permissible outcome** at the point the judgement was formally due — not a pending item. This
verifier therefore does **not** return `human_needed` on their account, and does not re-open,
re-rule, or re-present them. The underlying questions — the scope judgement on the write capability
and the `PASS`-capable aggregation (D4-15), and reason-vocabulary completeness (D5-13) — remain
open terminally, and `sealed_blocked_record_persistence` correspondingly remains `explicitly still
open` in the committed closure record, which is what criterion 3 requires.

## Gaps Summary

**None.** No truth failed, no artifact is missing or a stub, no key link is genuinely unwired, no
blocker was found, and the test quality audit returned no blockers.

## Post-Review Corrections (added 2026-08-31, after `06-REVIEW.md`)

The advisory code review ran after this report and found **4 Critical, 8 Warning, 4 Info**. Four of
its findings contradict evidence sentences written above. This verifier independently reproduced
all four by driving the predicates directly under `./.venv/Scripts/python.exe`, rather than taking
the review at face value. **All four reproduce.** The corrections are recorded here rather than
silently edited into the tables above, so the difference between what verification saw and what
adversarial review saw stays legible — that difference is the whole reason both gates exist.

| Review id | What this report said | What is actually true (reproduced) |
|---|---|---|
| **CR-01** | "`::test_the_two_phase_six_ruling_headings_are_distinct` asserts the two sections cannot be conflated" | `_ruling_section` slices from its heading to **end of file** (13,589 of 20,292 chars on the real SUMMARY), so each classifier swallows the sibling's section. Driven against the real committed `06-07-SUMMARY.md`, **both classifiers return `PARTIAL`** — while the record's own prose states both rulings were declined outright. The distinctness test exercises only the one arrangement in which the bug cannot manifest |
| **CR-02** | "`::test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker` passes for both files, confirming neither reason text trips the anti-fabrication sweep" | True for today's file, but the sweep is defeatable by the same end-of-file slicing. Reproduced: a section containing a bare agent-authored `approved`, followed later by a sentence merely *mentioning* `DEVELOPER RESPONSE (VERBATIM):`, is **not flagged** and classifies as **`RULED`**. That is precisely the T-1-07 fabricated-approval shape this file exists to police |
| **CR-03** | "the control checks gap identifier and disposition value independently, so a *softened* disposition is caught and not only an omitted one" | **Wrong.** `_untranscribed` tests only whether the *words* appear anywhere in the document, never their association with a gap. Reproduced: flipping `sealed_blocked_record_persistence` from `explicitly still open` to `closed` in the prose returns `[]` — undetected — because the phrase still occurs elsewhere in the document |
| **CR-04** | "an independent, git-pinned oracle" | The record is genuinely unedited (`git diff --quiet` exit 0, re-confirmed), and today's counters do match. But `counters_from_note` uses unanchored `re.search`, first-match-wins. Reproduced: a note whose earlier sentence says `executions 0 … results 0` about a superseded window and whose later sentence records `executions 1 … results 3` parses to **zeros**. This is the only externally-anchored check in the phase, and it underwrites GATE-04's headline "AA4 executions = 0" |

Also reproduced, bearing on the "nine negative controls" and artifact rows above:

- **WR-01** — `scope_confirmation.confirmed` and `enforcing_evidence` are asserted by nothing: the
  schema's `minLength: 1` accepts `"   "`, and the structural test's `.strip()` checks cover
  `gap_dispositions` only. This is the D-11 conflation shape again, in a third location.
- **WR-02** — `test_d8_closure_record_matches_the_golden_byte_for_byte` is **not** a byte
  comparison. Measured: the golden carries 131 CRLF sequences on disk, the serializer emits LF,
  `read_bytes()` inequality is real, and `read_text()` universal-newline translation hides it.

**Does the status change? No — and here is the precise reason.** The five ROADMAP success criteria
are claims about what the *records contain*, and every one of them was verified above by this
verifier reading the committed file directly, not by trusting a gate: § Gap Dispositions really does
record the fourth gap as `explicitly still open`; the ledger table really does state executions `0`
and `AA4-BLUTO-ONE-RUN-002` expired and unconsumed, on a record `git diff` proves unedited. Those
observations stand independently of the defects above.

What the defects destroy is **durability, not present truth**: the gates would not catch a future
drift, a softened disposition, a doctored note, or — most seriously (CR-01/CR-02) — a fabricated
ruling. In a project whose founding rule is that a mitigation must name the check that enforces it,
a check that is named accurately and does not enforce what its name implies is the same failure one
layer down. That is a remediation task, not a re-verification: **status remains `passed`, with these
four corrections and two warnings recorded against it.**

The single most consequential item for a human to look at is CR-01: the machine-readable
classification of the two GATE-02 checkpoints (`PARTIAL`) disagrees with the governance record's own
prose (both declined, `RULING NOT PERFORMED`). Nothing was fabricated and no ruling was invented —
the developer's declinations are recorded verbatim and correctly — but the classifier that exists to
make that state machine-checkable currently reports a state that did not happen.

## Metadata

- **Verified at:** `96b274e060` on `planning/aa4-d8-milestone`
- **Phase commit range:** `df02200d27^..96b274e060` (28 commits)
- **Interpreter:** `./.venv/Scripts/python.exe` throughout (T-1-28)
- **Suite:** 749 collected · 749 passed in 3 of 4 runs · 748 passed / 1 skipped in 1 run (W-1)
- **Worktree:** 7 modified tracked, 248 untracked — unchanged by this verification
- **Files written by this verification:** this report only. No source, test, schema, doc, or
  committed record was modified.
