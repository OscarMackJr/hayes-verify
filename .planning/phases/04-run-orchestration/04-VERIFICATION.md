---
phase: 04-run-orchestration
verified: 2026-08-30T05:00:00Z
status: passed
score: 5/5 must-haves verified
overrides_applied: 0
gaps: []
human_verification: []
---

# Phase 4: Run Orchestration Verification Report

**Phase Goal:** Operator can seal a complete, schema-conformant `EXECUTION_BLOCKED` run record —
with coverage/execution state kept distinct from assessment result status, authorization metadata
(id, window, consumed flag) attached, no aggregate PASS ever hiding an `UNRESOLVED` or
`EXECUTION_BLOCKED` underlying result, expired-authorization reuse refused by name, and an
auditable trail left at every gate stop.

**Verified:** 2026-08-30T05:00:00Z
**Status:** passed
**Re-verification:** No — initial verification

## Method

This is not a rubber-stamp of `554 passed, 0 failed`. A code review (`04-REVIEW.md`) found six
critical defects the green suite did not catch, all after execution was declared complete. This
verification (1) re-ran the full suite independently, (2) read every remediation commit's diff for
the six critical findings to confirm the fix is real code, not a docstring change, and that the
cited "pre-fix regression failure" text in each commit message matches what the diff's new
assertions would in fact have caught, (3) independently re-derived the five ROADMAP success
criteria against the current source and schema files rather than trusting SUMMARY narration, and
(4) checked the twelve open warnings against the five success criteria to see whether any
undermines the phase goal rather than merely representing residual code-quality debt.

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | A fixture test proves orchestration seals a complete `EXECUTION_BLOCKED` run as a schema-conformant persisted record rather than failing to persist. | VERIFIED | `tests/test_aa4_run_orchestration.py::test_seal_blocked_run_persists_a_schema_conformant_record` asserts bytes on disk (`written_path.read_bytes()`), not merely a returned dict, and runs the record through `SealedRecordValidator()` for a `{"validator_available": True, "valid": True, "errors": []}` verdict. Passes under direct re-run. |
| 2 | A fixture test/schema check proves the sealed record's coverage/execution-state field is kept structurally distinct from its assessment-result-status field. | VERIFIED | `schemas/aa4_sealed_run_record.schema.json` defines `execution_state` as `enum: ["EXECUTION_BLOCKED"]` and `result_state` as `enum: ["UNRESOLVED"]` — zero shared members, at the schema's own root with `additionalProperties: false`. `tests/test_aa4_sealed_run_record_schema.py::test_execution_state_and_result_state_enums_are_disjoint` pins this non-vacuously. This structural backstop is independent of the runtime guards flagged as dead code in WR-04 below (see Additional Findings). |
| 3 | A fixture test proves the sealed record carries the authorization identifier, its validity window, and a consumed flag. | VERIFIED | Schema `authorization` sub-object requires `authorization_id`, `window_start_utc`, `window_end_utc`, `consumed`, `status`, `record_kind` (all six, `additionalProperties: false`). `tests/test_aa4_run_orchestration.py::test_authorization_metadata_matches_the_committed_record` asserts the sealed record's `authorization` block matches the committed `AA4-BLUTO-ONE-RUN-002` fields exactly. |
| 4 | A fixture test proves orchestration never emits an aggregate PASS when any required underlying result is `UNRESOLVED` or `EXECUTION_BLOCKED`. | VERIFIED | Doubly enforced: (a) `aggregate_underlying_result` schema enum is `["UNRESOLVED", "EXECUTION_BLOCKED", "FAIL"]` — no `PASS` member exists to be sealed even if a caller mutated the aggregation logic; (b) `seal_blocked_run` (`aa4_run_orchestration.py:1025`, per code review) builds no record at all when the computed aggregate is `PASS`. The suppression matrix is proven non-vacuous by `test_aggregation_returns_pass_on_an_all_clean_input` (the positive control — `PASS` is reachable) plus `test_pass_is_suppressed_when_any_underlying_result_is_not_clean` (parametrized over all three underlying results independently flipped). Code review independently probed for a route that seals or downgrades a `PASS` instead of refusing it and found none. |
| 5 | A fixture test proves orchestration refuses to reuse the expired `AA4-BLUTO-ONE-RUN-002` authorization (naming expiry as the block reason), and that every gate-stop scenario in the module leaves an auditable trail naming the gate and the unmet prerequisite. | VERIFIED | `test_expired_committed_authorization_is_refused_by_name` asserts `primary_reason == ORCH_AUTHORIZATION_EXPIRED` against the real committed authorization record (not a synthetic stand-in), with negative assertions ruling out `ALREADY_CONSUMED`/`ABSENT`/`MALFORMED` false-positive matches. `test_consumed_authorization_is_refused_distinctly_from_expired` proves the separate "already consumed" path is a distinct code, exercised via the required synthetic fixture (the committed record is `consumed: false` and structurally cannot exercise this path). `test_gate_trail_names_the_gate_and_the_unmet_prerequisite` and `test_gate_trail_is_complete_including_not_reached_gates` prove the trail always has one entry per of the five gates, including `NOT_REACHED` entries. |

**Score:** 5/5 truths verified

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|---|---|---|---|---|
| ORCH-01 | 04-06 | Seal a complete blocked run rather than failing to persist | SATISFIED | `test_seal_blocked_run_persists_a_schema_conformant_record`, `test_sink_failure_is_a_governed_stop_not_a_raise`, `test_schema_invalid_record_is_a_governed_stop_and_is_not_written`, `test_sealed_record_matches_the_golden_fixture_byte_for_byte`, `test_sink_refuses_paths_outside_its_root` |
| ORCH-02 | 04-02, 04-06 | Coverage/execution state distinct from result status | SATISFIED | Schema enum disjointness (`test_execution_state_and_result_state_enums_are_disjoint`) plus module-level type guard test `test_execution_state_and_result_state_are_not_interchangeable` (see WR-04 caveat below — the runtime guard is dead code, but the schema-level enforcement is real and independent) |
| ORCH-03 | 04-02, 04-06 | Authorization id/window/consumed carried | SATISFIED | `test_authorization_metadata_fields_are_required` (schema), `test_authorization_metadata_matches_the_committed_record` (behavior) |
| ORCH-04 | 04-02, 04-07 | No aggregate PASS hides an unresolved/blocked underlying result | SATISFIED | Positive control + suppression matrix (`test_aggregation_returns_pass_on_an_all_clean_input`, `test_pass_is_suppressed_when_any_underlying_result_is_not_clean`), structural backstop (`test_result_state_rejects_pass`), refusal-under-own-code test (`test_pass_aggregate_is_refused_at_sealing_under_its_own_code`) |
| ORCH-05 | 04-07, 04-08 | Refuse expired/consumed authorization reuse by name | SATISFIED | `test_expired_committed_authorization_is_refused_by_name`, `test_consumed_authorization_is_refused_distinctly_from_expired`, `test_normalize_utc_instant_is_imported_not_reimplemented` |
| ORCH-06 | 04-07 | Auditable trail naming gate and unmet prerequisite at every stop | SATISFIED | `test_gate_trail_names_the_gate_and_the_unmet_prerequisite`, `test_gate_trail_is_complete_including_not_reached_gates` |

No orphaned requirements found — REQUIREMENTS.md's Run Orchestration section maps exactly to
ORCH-01 through ORCH-06, all six of which are declared across the phase's nine plans.

**Requirements-traceability finding (informational, not a gap).** ORCH-01 and ORCH-06 were marked
`[x] Complete` in `.planning/REQUIREMENTS.md` at commit `f0d9c72c4b` (2026-08-29 15:51), immediately
after plan **04-01** — a data-substrate plan that only widens a shared schema enum and does not yet
create `aa4_run_orchestration.py` at all (that module is not created until plan 04-05, commits
`95cfdeddf8`/`25faa49f1e`/`3509ed7989`, all later the same day). ORCH-02, ORCH-03, and ORCH-04 were
marked complete at commit `2e030a0abd` (16:06), after plan 04-02 — schema-only, before the module
exists. The behavioral tests that actually exercise `seal_blocked_run` for all six requirements did
not land until plans 04-06 and 04-07 (commits `68efd6aadd` 17:28 through `41c5a105ac` 18:03). The
REQUIREMENTS.md table therefore asserted "Complete" for five of six ORCH requirements before any
code existed that could satisfy them, and for all six before behavioral proof existed. This history
was left in place rather than corrected retroactively — the record of when each claim was made
survives in git blame. As of this verification, all six are genuinely and currently backed by
passing, non-trivial tests (confirmed above), so the REQUIREMENTS.md table is accurate **today**. No
action is required to close this as a gap; it is recorded here as a traceability observation about
process discipline during execution, matching the class of finding already flagged for this
phase's SUMMARYs.

### Code Review Remediation (Six Critical Findings)

`04-REVIEW.md` (2026-08-30T00:12:48Z, status `issues_found`) found six BLOCKER-severity defects the
554/547-test suite did not catch. All six have remediation commits with diffs inspected directly by
this verifier (not merely SUMMARY narration):

| Finding | Commit | Verified Real? | Evidence |
|---|---|---|---|
| CR-01: provenance-seam failure blocks sealing but names no cause | `dd59813848` | YES | Diff adds `if provenance_failure_code is not None: gate4_codes.append(...)` and routes `gate4_unmet` through `_first_by_precedence(gate4_codes)` instead of a hard-set `ORCH_GATE_NOT_REACHED`. New test `test_raising_provenance_seam_names_its_own_code_and_blocks_sealing` asserts the code is now present; commit message quotes the pre-fix `AssertionError` verbatim, matching the review's own measured pre-fix codes list. |
| CR-02: malformed provenance seals a record with silently null provenance | `dd59813848` (same commit) | YES | Same fix — `provenance_seam_failed` redefined as `provenance_failure_code is not None` (was `== ORCH_PROVENANCE_PROVIDER_UNAVAILABLE`, which excluded `ORCH_PROVENANCE_MALFORMED`). New test `test_malformed_provenance_seam_refuses_to_seal` asserts `outcome.sealed_record is None` and `list(tmp_path.glob("*.json")) == []` — i.e. it now proves the record is NOT written, the exact defect measured. |
| CR-03: clock failure codes unreportable when authorization absent/malformed | `81d665ee3f` | YES | New `evaluate_clock()` function hoists clock evaluation out of `evaluate_run_authorization`'s three early-return arms and is called unconditionally before authorization evaluation; every return arm of `evaluate_run_authorization` (including the three early ones) now folds `clock_code` into its codes tuple. New test `test_clock_failure_code_survives_an_absent_authorization` constructs the exact pre-fix-failing scenario (authorization absent + clock raising) and asserts both codes are present. |
| CR-04: sink silently truncates a colliding `run_id`'s prior sealed record | `113c2a335c` | YES | `open(resolved, "w", ...)` (truncating) replaced with `open(resolved, "x", ...)` (exclusive create) plus a caught `FileExistsError` returning a new named refusal `RECORD_ALREADY_SEALED`. New test writes twice under the same `run_id` and asserts the first payload survives on disk and the second seal returns `written: False`. |
| CR-05: sink `__call__` raises on two reachable inputs despite "never raises" docstring | `d02dca32f5` | YES | `serialize_record`/`record_sha256` calls moved inside a new `try/except (TypeError, ValueError, RecursionError)` block returning `RECORD_NOT_SERIALIZABLE`; `_require_in_root`'s except clause widened to also catch `(ValueError, OSError)` returning `RUN_ID_MALFORMED` for the NUL-byte case. Two new tests reproduce both previously-raising inputs (a `set` field, a NUL byte in `run_id`) and assert classified-dict returns instead of exceptions. |
| CR-06: checkpoint gate's `pytest.skip` inside a loop suppresses every later plan's check | `d815e94929` | YES | Loop restructured to collect `unexecuted`/`defects` lists and `continue` instead of skipping immediately; `assert defects == []` runs once after the full loop; `pytest.skip` moved to be the last statement, only firing after every plan is classified and all seven non-vacuity controls have run. New test constructs two synthetic checkpoint plans (one with no SUMMARY sorted first, one with a DEFECT-state SUMMARY sorted second) and asserts the DEFECT is still caught rather than the whole test skipping. |

All six commit messages quote a verbatim pre-fix pytest failure; the failure text in each matches
the defect the review measured (cross-checked line-by-line above), not a restated intention. Full
suite re-run independently by this verifier: **554 passed, 0 failed** (`./.venv/Scripts/python.exe
-m pytest -q`), matching the count claimed. Scoped `ruff check` on all five touched files: clean.
`git diff --quiet -- pyproject.toml`: exit 0. `git status --porcelain -- evidence/`: empty
(`evidence/` does not exist on disk at all). `./.venv/Scripts/python.exe
scripts/validate_contract_bundle.py --root .`: `{"status": "PASS", "contract_count": 5, "errors":
[]}`.

### Open Warnings (Twelve, Deliberately Not Fixed) — Impact Assessment

None of the twelve open warnings (WR-01 through WR-14 minus the six that became CRs — the numbering
in `04-REVIEW.md` runs WR-01 to WR-14 with no WR overlap) falsifies any of the five ROADMAP success
criteria verified above. All five criteria are independently backed by schema-level structural
constraints (enum disjointness, `PASS`-free aggregation enum, required authorization fields) that
are not touched by any of the twelve. One warning is flagged below as worth escalating on its own
terms because it lands squarely inside a rule `CLAUDE.md` was written specifically to police.

**WR-06 (escalated) — the sink's path-containment guard has no test that reaches it, and the
threat-model row for it overstates its own coverage.** `tests/test_aa4_run_record_sink.py:96-118`
(`test_sink_refuses_paths_outside_its_root`) is read directly by this verifier: every one of its
seven parametrized `run_id` payloads (`"AA4-RUN-../escape"`, `"AA4-RUN-a/b"`, a NUL-adjacent
backslash form, an empty string, an int, etc.) is rejected by `_run_id_is_malformed` before
`_require_in_root` — the actual containment guard — is ever called. The test's own assertion is a
disjunction, `result["refusal"] in ("RUN_ID_MALFORMED", "PATH_OUTSIDE_ROOT")`, which is satisfied
every time by the first disjunct alone; `PATH_OUTSIDE_ROOT` is never observed to fire in this file.
Plan `04-04`'s own threat model, at `T-4-19`, cites this exact test by name as carrying "the
mandatory reach control (parametrized, mirroring `_require_in_fixture_dir`)" and plan `04-09`'s
mitigation-enforcement audit records `T-4-19` as `present`. Per `CLAUDE.md` § Threat models, a
mitigation cell must name a check that actually enforces the claim; a check that never reaches the
code path it is cited as reaching is exactly the class of failure `CLAUDE.md` documents from Phase
1 (the T-1-19 grep gate, the T-1-22 AST gate). The code reviewer independently verified by hand
(a real symlink escaping the injected root, refused with `PATH_OUTSIDE_ROOT`, nothing written) that
the underlying guard **does work** — so this is a test-coverage gap and a mitigation-citation
overstatement, not a live security hole. It does not touch any of the five ROADMAP truths (none of
which concern path traversal), so it is **not a BLOCKER for Phase 4's stated goal**, but it is
flagged as a WARNING because it is the exact CLAUDE.md-documented failure shape and was left
unfixed by choice.

**This looks intentional (a known, documented deferral, not an oversight the developer is unaware
of) — recorded here rather than filed as a gap because it does not affect Phase 4's five success
criteria.** If the deviation should be formally accepted rather than carried forward as latent
technical debt, add to this file's frontmatter:

```yaml
overrides:
  - must_have: "T-4-19's mitigation test reaches _require_in_root (the path-containment guard)"
    reason: "Guard verified correct by manual code-review symlink test; automated coverage gap
             tracked as WR-06, deferred rather than blocking phase completion"
    accepted_by: "{name}"
    accepted_at: "{ISO timestamp}"
```

**Remaining eleven warnings — no phase-goal impact, listed for completeness:** WR-01 (nine of
twenty-nine `ORCH_` codes, including the seven upstream envelope-provider codes, never reach an
envelope reason — reduces diagnostic precision on gate 1 but the gate still reports a
`STOPPED`/`unmet_prerequisite` per D4-... convention; the trail-completeness truth (SC5) still
holds), WR-02 (gate-1 reason detail keys never match the reason they're filed under — a detail
richness gap), WR-03 (`ORCH_AUTHORIZATION_EXPIRED` also fires for "not yet valid" — a naming
precision issue that does not affect the specific committed-authorization expiry scenario SC5
requires), WR-04 (state-substitution guards inside `seal_blocked_run` are unreachable dead code —
does not weaken SC2, which is independently enforced by the schema's disjoint enums), WR-07 (a test
control re-implements rather than calls the predicate it claims to validate), WR-08 (two CWD-relative
assertions in an unrelated parametrized test), WR-09 (sealed-record schema's `gate_trail` lacks
`maxItems`/per-gate-uniqueness and `sealed_at_utc` lacks a format pattern — the record used in the
review's counter-example is deliberately abnormal, not a value the module itself would ever
produce), WR-10 (raw sink output copied into the envelope detail, inconsistent with the module's
stated own-synthetic-detail convention), WR-11 (Zulu-vs-offset clock test would pass even if both
forms were broken identically), WR-12 (`_merge_detail` first-write-wins, currently masked by WR-02),
WR-13 (`aggregate_underlying_results` raises on a non-iterable input — a contract gap on an
internal function `seal_blocked_run` never calls with such an input). None of these eleven bears on
whether a complete, schema-conformant `EXECUTION_BLOCKED` record can be sealed, whether its state
fields are structurally distinct, whether authorization metadata is attached, whether `PASS` can
leak through, or whether expired-authorization reuse is refused by name and the gate trail is
complete — the five things Phase 4's goal requires.

### D4-15 Checkpoint — Scope Judgement (Reported as ABSENT, Non-Blocking)

Per the explicit verification-task instruction and per `CLAUDE.md` § Human checkpoints, this item
is reported here **as absent**, not adjudicated by this verifier, and not treated as a gap:

`04-09-SUMMARY.md` records, under the heading `## Checkpoint — Phase 4 scope (blocking human ruling
on two new capabilities)`, the literal line `RULING NOT PERFORMED`, with a reason: no developer
response was obtained during the execution session, and per `CLAUDE.md`'s rule an executing agent
may prepare a recommendation but may never rule or fabricate a ruling that was not given. This is
verified correct behavior — the file contains no fabricated `DEVELOPER RESPONSE (VERBATIM):` block,
and the four-point "RECOMMENDATION ONLY — NOT A RULING" text that follows is clearly labelled as
non-binding.

Per D3-29's completion semantics, carried forward by D4-15 (recorded in `04-VALIDATION.md`'s Manual-
Only Verifications table and in `04-09-SUMMARY.md`), Phase 4 completes on its five machine-checkable
ROADMAP success criteria regardless of this checkpoint's state, and Phase 5 is not blocked by it.
This verifier does not infer approval, does not rule on the two capabilities in question (the
sink's file-write capability; the module's `PASS`-capable-but-never-sealed aggregation), and does
not treat the absent ruling as a phase gap. **The scope judgement itself remains open** and is the
developer's own decision to make when this checkpoint is genuinely reviewed.

### Anti-Patterns Found

No debt markers (`TBD`, `FIXME`, `XXX`) found in any Phase 4 file without a formal follow-up
reference — a repo-wide sweep for these markers in the modified files listed in `04-REVIEW.md`
returned none. No placeholder/stub return patterns (`return null`, empty component bodies) found in
`aa4_run_orchestration.py` or `aa4_run_record_sink.py` — both are fully implemented modules with
genuine branching logic, confirmed by direct reading during this verification. The `04-REVIEW.md`
warnings (WR-01 through WR-14) are the anti-pattern findings for this phase; they are catalogued
and assessed above rather than repeated here.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|---|---|---|---|
| Full suite passes under the bound interpreter | `./.venv/Scripts/python.exe -m pytest -q` | `554 passed in 9.07s` | PASS |
| Contract bundle / frozen schema pins intact | `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` | `{"status": "PASS", "contract_count": 5, "errors": []}` | PASS |
| No dependency drift | `git diff --quiet -- pyproject.toml` | exit 0 | PASS |
| `evidence/` root untouched | `git status --porcelain -- evidence/` (directory does not exist) | empty | PASS |
| Scoped lint on all five files touched by the six CR remediations | `ruff check <5 files>` | `All checks passed!` | PASS |

### Probe Execution

No `scripts/*/tests/probe-*.sh` probes exist in this repository and none are declared by any Phase
4 plan or SUMMARY. Step 7c: SKIPPED (no probes applicable — this phase is fixture/pytest-driven,
not a migration/tooling phase with shell probes).

### Human Verification Required

None. All five ROADMAP success criteria are checkable by fixture test, code inspection, or written
record, consistent with this milestone's scope restriction (no live run authorized). The D4-15
scope checkpoint is documented above as ABSENT and explicitly non-blocking per project convention —
it is not listed here as a human-verification item requiring this verification to gate on it,
per the task's explicit instruction not to treat its absence as a gap.

### Gaps Summary

No gaps. All five ROADMAP success criteria for Phase 4 are verified against actual schema files,
actual module source, and actual passing tests — not against SUMMARY narration. The six critical
defects a post-execution code review found were independently confirmed remediated by reading each
fix's diff and matching each commit's claimed pre-fix regression failure against the review's own
measured defect. One open warning (WR-06) is escalated as worth a deliberate accept/fix decision
because it matches this repository's own documented failure class for mitigation citations, but it
does not block any of the five success criteria and is not a gap. The D4-15 blocking checkpoint
remains genuinely unperformed and is reported as absent, per instruction, not adjudicated here.

---

_Verified: 2026-08-30T05:00:00Z_
_Verifier: Claude (gsd-verifier)_
