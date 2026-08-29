---
phase: 04-run-orchestration
plan: 06
subsystem: testing
tags: [pytest, jsonschema, aa4, golden-fixture, sealed-run-record]

# Dependency graph
requires:
  - phase: 04-run-orchestration (04-01, 04-02, 04-03, 04-04, 04-05)
    provides: the widened check enum, the sealed-run-record schema, the six governed-envelope
      fixtures plus the synthetic consumed authorization, the write-capability sink module, and
      the pure seal_blocked_run decision module this plan behaviourally proves
provides:
  - "tests/test_aa4_run_orchestration.py: the _seal/_launcher/_runtime/_evidence/_committed_authorization/_consumed_authorization
    harness (reused unchanged by plan 04-07), and the ORCH-01/02/03 behavioural suite (16 tests)"
  - "tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json: the one committed
    golden sealed record, D4-03's central claim as a runnable artifact"
  - "A bugfix to src/hayes_verify/aa4_run_orchestration.py, discovered while proving ORCH-01/D4-04,
    so the record now seals even at the worst authorization stop (absent or malformed)"
affects: [04-07, 04-08, 06-d8-gate-closure]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Golden-fixture generation via the test module's own harness function
      (t._seal(tmp_path=...)) piped through the shipped serializer, never a hand-typed JSON
      literal, so the fixture and the sink can never diverge on formatting while agreeing on
      content"
    - "Byte-for-byte golden comparison via text (not raw bytes) so the assertion is immune to
      git's own autocrlf checkout conversion, with a first-differing-line diagnostic on failure"
    - "One dedicated test per governed stop, each asserting the codes it must NOT produce
      absent alongside the code it expects (T-3-38 convention, carried from Phase 3)"

key-files:
  created:
    - tests/test_aa4_run_orchestration.py
    - tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json
  modified:
    - src/hayes_verify/aa4_run_orchestration.py

key-decisions:
  - "Fixed a bug in seal_blocked_run's clock derivation (Rule 1): sealed_at_utc/clock_instant was
    sourced from auth_outcome.detail.get('normalized_instant'), which evaluate_run_authorization
    only populates on its own success path, making record-building silently unreachable whenever
    authorization was absent or malformed -- backwards from ORCH-01 and D4-04. Fixed by deriving
    clock_instant directly from the clock seam's own raw result, independent of authorization
    outcome; measured empirically before writing the fix, and the existing 482-test baseline is
    unaffected before and after."
  - "The plan's literal scenario for test_sink_path_refusal_is_named_distinctly_from_a_write_failure
    (\"an authorization_id containing a path separator\") is always caught earlier as
    ORCH_AUTHORIZATION_MALFORMED by evaluate_run_authorization's own _is_safe_identifier check,
    which rejects every character outside letters/digits/./_/- -- including '/'. Used
    'AA4-BLUTO-..' instead: built entirely from characters _is_safe_identifier accepts
    individually, so the authorization gate does not classify it malformed, but the derived
    run_id's embedded '..' segment trips the sink's own traversal guard, producing
    ORCH_SINK_PATH_REFUSED distinctly -- the scenario the test's docstring actually needs to
    demonstrate."
  - "Split the single cohesively-authored test file into three task-aligned commits rather than
    one, by verifying each task's test subset against the appropriate pre/post-fix state of the
    source module (Task 1's six tests pass unchanged against both the original and the fixed
    src/hayes_verify/aa4_run_orchestration.py; the bugfix is staged together with Task 2 because
    only Task 2's absent/malformed-authorization tests require it)."

requirements-completed: [ORCH-01, ORCH-02, ORCH-03]

# Metrics
duration: ~50min
completed: 2026-08-29
---

# Phase 4 Plan 6: ORCH-01/02/03 Behavioural Suite and the Golden Sealed Record Summary

**16-test behavioural suite proving `seal_blocked_run` persists bytes on disk (not merely a returned dict), enforces field-disjoint execution/result state types with exact-identity guards, and carries the committed `AA4-BLUTO-ONE-RUN-002` authorization through sealing intact — plus one byte-pinned golden sealed record (`aggregate_underlying_result: FAIL`) that turns D4-03's central claim into a runnable command, and a bugfix that made the record seal at the worst authorization stop.**

## Performance

- **Duration:** ~50 min
- **Tasks:** 3
- **Files modified:** 3 (2 created, 1 modified)

## Accomplishments

- `tests/test_aa4_run_orchestration.py` created with the harness plan 04-07 will reuse unchanged
  (`_seal`, `_launcher`/`_runtime`/`_evidence`, `_committed_authorization`,
  `_consumed_authorization`, `_codes`/`_gate`/`_check` helpers) and 16 passing tests.
- ORCH-01 proved by bytes on disk: the written file's bytes equal
  `serialize_record(sealed_record).encode("utf-8")`, and the envelope's `record_sha256` matches
  the record's own digest — not merely a returned dict.
- A real `OSError` at write time (directory collision, never a monkeypatched `open`) is proved a
  governed stop, never a raise, with the complete record still returned in memory
  (`test_sink_failure_is_a_governed_stop_not_a_raise`) — and proved distinct from a verified
  containment refusal (`test_sink_path_refusal_is_named_distinctly_from_a_write_failure`).
- A schema-invalid record and an unavailable validator are proved distinct codes, with nothing
  written when either stops but the record still returned in memory
  (`test_schema_invalid_record_is_a_governed_stop_and_is_not_written`) — demonstrated non-vacuous
  by temporarily reordering gate 5 before gate 4 in the source module and observing the test fail.
- ORCH-02 proved in four arms: field-disjoint `ExecutionState`/`ResultState` types, refusal in
  both directions by name, a mandatory reach control, and exact type identity (not `isinstance`)
  against both a same-shaped anonymous tuple and a subclass — demonstrated non-vacuous by
  temporarily weakening the guard to `isinstance` and observing the subclass sub-case fail.
- ORCH-03 proved field-by-field against the committed `AA4-BLUTO-ONE-RUN-002` record (read from
  the same committed JSON in the test, never hard-coded twice), and proved to survive as explicit
  nulls even when authorization is entirely absent — which required the bugfix below.
- `tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json` committed: generated
  via the test module's own harness and the shipped `serialize_record`, byte-compared against a
  fresh seal — demonstrated non-vacuous by perturbing `PINNED_INSTANT` by one second and observing
  the comparison fail, naming the exact diverging line.
- D4-05's frozen-vocabulary mapping asserted by reading
  `contracts/registry/evaluation_status_vocabulary.json` directly, with `scripts/validate_contract_bundle.py --root .`
  confirmed still exiting 0 afterwards.
- No committed sealed record depicts a successful AA4 run, proved with a synthetic offender
  control on the identical predicate.

## Task Commits

1. **Task 1: The harness and ORCH-01** - `68efd6aadd` (test)
2. **Task 2: ORCH-02 and ORCH-03 (+ source bugfix)** - `cd3c17246c` (fix)
3. **Task 3: The golden sealed record and the frozen-vocabulary mapping** - `86599d6960` (test)

**Plan metadata:** committed alongside this SUMMARY.

## Files Created/Modified

- `tests/test_aa4_run_orchestration.py` - harness + 16-test ORCH-01/02/03 behavioural suite
- `tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json` - the one committed
  golden sealed record
- `src/hayes_verify/aa4_run_orchestration.py` - one bugfix (clock-derivation decoupling), see
  Deviations below

## Decisions Made

See `key-decisions` in frontmatter for the three substantive decisions (bugfix, sink-path-refusal
scenario choice, commit-splitting approach). No other deviations from the plan's stated action
text.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] `seal_blocked_run` failed to seal a record when authorization was absent or malformed**

- **Found during:** Task 2, writing `test_absent_authorization_still_seals_a_complete_record`
- **Issue:** `clock_instant` was derived from `auth_outcome.detail.get("normalized_instant")`.
  `evaluate_run_authorization` only populates that key on its own success path (authorization
  present, well-formed) — when authorization was absent or malformed, the function returns early
  without ever touching the clock, so `clock_instant` came back `None`, `clock_usable` was
  `False`, and gates 4/5 were forced `NOT_REACHED` with `record` staying `None`. This is exactly
  backwards from ORCH-01 ("persists ... rather than failing to persist") and D4-04, both of which
  require the record to seal even at the worst authorization stop. Measured directly before
  writing any fix: a `seal_blocked_run` call with an absent-authorization stub returned
  `sealed_record is None: True`.
- **Fix:** Derive `clock_instant` directly from the clock seam's own raw result
  (`clock_raw.get("instant_utc")`, normalized via the already-imported `normalize_utc_instant`),
  independent of `auth_outcome`. The authorization-window comparison inside
  `evaluate_run_authorization` is untouched — plan 04-07's clock-vs-window tests still exercise
  that same code path unchanged.
- **Files modified:** `src/hayes_verify/aa4_run_orchestration.py`
- **Verification:** Re-ran the same absent-authorization probe after the fix:
  `sealed_record is None: False`, `authorization` sub-object carries all six keys as explicit
  `None`, and `SealedRecordValidator()` reports zero errors. Full suite before the fix: 482
  passed; after: 482 passed (unaffected) — no existing test exercised this path, since this is
  the first plan to write behavioural tests against `aa4_run_orchestration.py`. Also re-verified
  the malformed-authorization and committed-authorization (happy-path) scenarios produce
  identical `sealed_at_utc`/`run_id` values before and after the fix.
- **Committed in:** `cd3c17246c` (Task 2 commit)

---

**Total deviations:** 1 auto-fixed (Rule 1 — bug in code from a prior plan, blocking this plan's
required proof of ORCH-01/D4-04 at the worst authorization stop).
**Impact on plan:** Necessary for `test_absent_authorization_still_seals_a_complete_record` (an
explicitly required test in this plan's action text) to be true rather than merely written. No
scope creep — the fix is four lines, touches only the clock-derivation site, and leaves
`evaluate_run_authorization`'s own window-comparison logic (which plan 04-07 depends on)
byte-identical.

## Issues Encountered

None beyond the bugfix above. Two prose docstring mentions of the literal string
`EVIDENCE_RUNS_DIR` were caught by this plan's own required deletion-code sweep
(`./.venv/Scripts/python.exe -c "... print([w for w in (...) if w in t])"` printing `[]`) before
the first commit and rephrased to avoid the literal name — the D3-13/CR-03 lesson restated: a
docstring mentioning a forbidden name in prose trips the same sweep as a real reference.

## Non-Vacuity Demonstrations (all three required, each observed failing then green again)

**1. Task 1 — gate 5 called before gate 4 (validate after write).** Temporarily reordered
`seal_blocked_run` so the sink write happened before record validation. Ran
`test_schema_invalid_record_is_a_governed_stop_and_is_not_written`; observed failure:

```
AssertionError: assert 'PASSED' == 'NOT_REACHED'
  - NOT_REACHED
  + PASSED
```

(at `assert _gate(outcome.envelope, "record_persistence")["outcome"] == "NOT_REACHED"` — one
assertion earlier than the "nothing was written" glob check, since the persistence gate's
outcome value itself already diverges once write-before-validate lets the sink succeed). Restored
the original gate 4-then-5 ordering by re-editing the same lines directly (never `git checkout --`
or any destructive git verb); re-ran the full new test file: 16 passed.

**2. Task 2 — `describe_execution_state`'s guard weakened from exact identity to `isinstance`.**
Ran `test_execution_state_and_result_state_are_not_interchangeable`; observed failure on arm (d)'s
subclass sub-case (the anonymous same-shaped tuple sub-case still passed under `isinstance`, since
it shares no inheritance relationship with `ExecutionState` — only the subclass genuinely
distinguishes `isinstance` from exact-type-identity):

```
AssertionError: assert True is False
  at: assert subclass_refusal["accepted"] is False
```

Restored `type(value) is ExecutionState` by re-editing the same line directly; re-ran the full
suite: 498 passed.

**3. Task 3 — `PINNED_INSTANT` perturbed by one second (`...T00:00:00+00:00` → `...T00:00:01+00:00`).**
Ran `test_sealed_record_matches_the_golden_fixture_byte_for_byte`; observed failure naming the
first differing line:

```
AssertionError: golden fixture diverged at line 47:
  produced:   "run_id": "AA4-RUN-AA4-BLUTO-ONE-RUN-002-20260829T000001",
  golden:     "run_id": "AA4-RUN-AA4-BLUTO-ONE-RUN-002-20260829T000000",
```

Restored `PINNED_INSTANT` by re-editing the same line directly; re-ran the full new test file: 16
passed.

## Golden Record's Governed Properties (verbatim, per this plan's `<output>` requirement)

```
./.venv/Scripts/python.exe -c "import json, pathlib; r = json.loads(pathlib.Path('tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json').read_text(encoding='utf-8-sig')); print(r['record_kind'], r['execution_state'], r['result_state'], r['aggregate_underlying_result']); print(r['primary_reason']); print(r['run_id']); print(r['authorization'])"
```

```
SEALED_RUN_RECORD EXECUTION_BLOCKED UNRESOLVED FAIL
ORCH_AUTHORIZATION_EXPIRED
AA4-RUN-AA4-BLUTO-ONE-RUN-002-20260829T000000
{'authorization_id': 'AA4-BLUTO-ONE-RUN-002', 'consumed': False, 'record_kind': 'AUTHORIZATION_OF_RECORD', 'status': 'expired', 'window_end_utc': '2026-08-27T17:29:37Z', 'window_start_utc': '2026-08-27T16:29:37Z'}
```

The observed `aggregate_underlying_result` is `FAIL` — not predicted by the plan, and not `PASS`
(the milestone-invariant this plan's own test enforces). It derives from the evidence
tier-2-blocked fixture's `EVIDENCE_PROMOTION_MARKER_PRESENT` classification (plan 04-03), which
aggregates ahead of `EXECUTION_BLOCKED`/`UNRESOLVED` in `AGGREGATE_PRECEDENCE`.

## Committed-Authorization Ledger Attestation

```
./.venv/Scripts/python.exe -c "import json, pathlib; r = json.loads(pathlib.Path('schemas/aa4_one_run_authorization.json').read_text(encoding='utf-8-sig')); print(r['authorization_id'], r['status'], r['consumed'], r['window_start_utc'], r['window_end_utc'])"
```

```
AA4-BLUTO-ONE-RUN-002 expired False 2026-08-27T16:29:37Z 2026-08-27T17:29:37Z
```

Unchanged. `git diff --quiet -- schemas/aa4_one_run_authorization.json` exits 0.

## Boundary Verification

- `./.venv/Scripts/python.exe -m pytest -q` (baseline before this plan): **482 passed**
- `./.venv/Scripts/python.exe -m pytest -q` (plan end state): **498 passed, 0 failed, 0 errors**
- `./.venv/Scripts/python.exe -m ruff check tests/test_aa4_run_orchestration.py`: **All checks passed**
- `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .`: **exit 0**,
  `git status --porcelain contracts/` empty
- `git diff --quiet -- schemas/aa4_one_run_authorization.json pyproject.toml src/hayes_verify/contracts.py`: **exit 0**
- `./.venv/Scripts/python.exe -c "import pathlib; print(pathlib.Path('evidence').exists())"`: `False`
- `git status --porcelain evidence/`: empty
- `./.venv/Scripts/python.exe -c "... print([w for w in ('rmtree','shutil','unlink','rmdir','EVIDENCE_RUNS_DIR') if w in t])"`: `[]`
- `./.venv/Scripts/python.exe -c "... 'FIXTURE-NOT-A-GRANT-' in t; '\r' in t; t.endswith('\n')"`: `False`, `False`, `True`

## Phase-Boundary Attestation

No live run, live evidence acquisition, result persistence against the target repository, GitHub
App use, workflow dispatch, push, merge, or binding activation occurred in this plan. Every
`RunRecordSink` constructed by this file's tests is rooted at pytest's own `tmp_path` fixture or a
`tmp_path`-derived subdirectory (the harness's `_seal(*, tmp_path, **overrides)` names the
parameter literally `tmp_path` so its one `RunRecordSink(tmp_path)` construction satisfies
`tests/test_aa4_run_record_sink.py::test_full_suite_never_writes_the_real_evidence_root`'s own AST
sweep, confirmed by that test still passing in the full-suite run above). The committed
`AA4-BLUTO-ONE-RUN-002` authorization was read, never mutated or consumed — every test reading it
asserts the run is refused, and the ledger byte-diff above confirms it. The authorization ledger
is unchanged: AA4 executions `0`; `AA4-BLUTO-ONE-RUN-002` remains expired and unused.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Plan 04-07 can append ORCH-04/05/06 to `tests/test_aa4_run_orchestration.py`, reusing the
  harness (`_seal`, `_launcher`/`_runtime`/`_evidence`, `_committed_authorization`,
  `_consumed_authorization`) exactly as established here.
- `src/hayes_verify/aa4_run_orchestration.py`'s clock-derivation bugfix is now load-bearing for
  plan 04-07's own absent/malformed-authorization scenarios, if any — the fix leaves
  `evaluate_run_authorization`'s window-comparison codes (which 04-07's clock-vs-window tests
  target) untouched.
- No blockers.
- Per the orchestrator directive, `.planning/REQUIREMENTS.md` was **not** modified — ORCH-01/02/03
  completion is recorded in this SUMMARY's frontmatter only, for the orchestrator to reconcile
  centrally at phase close.

---
*Phase: 04-run-orchestration*
*Completed: 2026-08-29*

## Self-Check: PASSED

All created/modified files found on disk:
- `tests/test_aa4_run_orchestration.py` FOUND
- `tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json` FOUND
- `src/hayes_verify/aa4_run_orchestration.py` FOUND (modified)

All three task commits found in `git log --oneline --all`: `68efd6aadd`, `cd3c17246c`,
`86599d6960`.
