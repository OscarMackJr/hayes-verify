---
phase: 06-d8-gate-closure
plan: 02
subsystem: testing
tags: [jsonschema, golden-comparison, pin-vs-derived-divergence, d8-gate-closure, volatility-guard]

# Dependency graph
requires:
  - phase: 06-d8-gate-closure
    plan: 01
    provides: "schemas/aa4_d8_closure_record.schema.json and tests/d8_closure_structural_map.py (GOLDEN_PATH, build_d8_closure_record, serialize_d8_closure_record, counters_from_note, strip_exempt_keys, REVIEWED_MODULES, PINNED_LEDGER_COUNTERS, VOLATILE_GUARD_EXEMPT_KEYS)"
provides:
  - "schemas/aa4_d8_closure_record.json — the committed D8 closure record: derived module scope, derived authorization fields, pinned gap dispositions, pinned scope confirmation, pinned counters, prior checkpoint states"
  - "tests/test_d8_closure_structural_map.py — golden byte comparison with first-diverging-line report, schema conformance, the four GATE-03 structural properties, the GATE-04 pin-vs-note divergence gate, the volatility guard, and every negative control (14 tests)"
affects: [06-03-implementation-review-record, 06-04-corrected-readiness-declaration, 06-05-records-gate, 06-06-checkpoint-classifiers, 06-07-corrected-readiness-declaration]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "golden byte comparison with first-diverging-line diagnostic, copied verbatim from tests/test_aa4_suite_structural_map.py"
    - "pin-vs-derived divergence gate: drive counters_from_note against three known-offending synthetic notes before trusting it against the real frozen note text"
    - "schema-rejection negative controls built as in-memory dict literals via json.loads(json.dumps(_record())) deep copies, never a fixture file, for a single-artifact schema"

key-files:
  created:
    - schemas/aa4_d8_closure_record.json
  modified:
    - tests/test_d8_closure_structural_map.py

key-decisions:
  - "Widened the empty-enforcing_evidence schema-rejection assertion to also accept jsonschema's actual minLength-violation message ('should be non-empty') alongside the plan's literal 'minLength'/'is too short' wording, since the installed jsonschema (Draft202012Validator) version emits neither of those two literal substrings for this constraint"

requirements-completed: [GATE-03, GATE-04]

# Metrics
duration: 35min
completed: 2026-08-31
---

# Phase 6 Plan 2: D8 Closure Committed Artifact and Gates Summary

**Generated and committed `schemas/aa4_d8_closure_record.json`, then built every gate that keeps it honest in `tests/test_d8_closure_structural_map.py`: golden byte comparison with a first-diverging-line diagnostic, schema conformance, the four GATE-03 non-vacuous structural properties read against the committed file, the GATE-04 pin-versus-frozen-note counter divergence gate, and the volatility guard — 14 tests, each gate shipping its own negative control in the same commit.**

## Performance

- **Duration:** ~35 min
- **Completed:** 2026-08-31
- **Tasks:** 3
- **Files modified:** 2 (one newly created, one grown across three commits)

## Accomplishments

- `schemas/aa4_d8_closure_record.json` generated via the generator's own quoted command and committed: derived module scope for five reviewed modules, derived authorization fields, four pinned gap dispositions, three pinned scope-confirmation claims, four pinned ledger counters, and two prior checkpoint states (D4-15, D5-13 — both `NOT PERFORMED`). Its last byte is a newline; regeneration is idempotent (`git diff --quiet` exits 0 both immediately after generation and again at final verification).
- `tests/test_d8_closure_structural_map.py` (14 tests) built across three atomic commits:
  1. Golden byte-for-byte comparison (build twice for determinism, then compare against the committed file) with two diagnostic negative controls proving the divergence message names a trailing-byte-only case and a genuine differing-line case rather than merely detecting inequality; plus schema self-validity and committed-record-conformance tests.
  2. The GATE-03 structural-property test, read against the committed file directly (never a fresh build): the fixed four-gap identifier set, the two-value disposition vocabulary with a non-vacuity guard, non-empty `enforcing_evidence`, the mandatory `residuals` key, the pinned `sealed_blocked_record_persistence` disposition, the module-scope reconciliation against `REVIEWED_MODULES`, the scope-confirmation key set, the two-entailment-only-module claim, and the checkpoint-state vocabulary — plus three schema-rejection negative controls (near-miss disposition, empty `enforcing_evidence` + missing `residuals`, unlisted top-level key).
  3. The GATE-04 pin-vs-note divergence gate (`counters_from_note(note) == PINNED_LEDGER_COUNTERS`, with a three-case non-vacuity control driven against synthetic notes before the real file is trusted) and the volatility guard (`contains_volatile_measurement(strip_exempt_keys(_record())) is False`, plus a control proving the un-exempted record IS flagged and a control proving a genuinely new volatile value outside the exemption is caught).
- Every gate this plan created ships its own negative control in the same commit that created it, per this plan's own objective and CLAUDE.md's mitigation-enforcement rule.

## Task Commits

Each task was committed atomically:

1. **Task 1: Generate the artifact; build the golden gate, its two diagnostics controls, and schema conformance** - `a316230f3d` (feat)
2. **Task 2: The four GATE-03 structural properties, read against the committed file, with two schema-rejection controls** - `dc8dc273aa` (feat)
3. **Task 3: The GATE-04 pin-versus-frozen-note divergence gate and the volatility guard, each with its control** - `b169a27ca8` (feat)

## Files Created/Modified

- `schemas/aa4_d8_closure_record.json` - The committed D8 closure record (generated, never hand-edited)
- `tests/test_d8_closure_structural_map.py` - Golden comparison, schema conformance, GATE-03 structural properties, GATE-04 divergence gate, and the volatility guard — 14 tests total

## Decisions Made

- Widened `test_an_empty_enforcing_evidence_is_rejected_by_the_schema`'s message assertion to accept `"should be non-empty"` in addition to the plan's literal `"minLength"`/`"is too short"` wording. Discovered empirically: the installed `jsonschema` `Draft202012Validator` emits `"'' should be non-empty"` for a `minLength: 1` violation on an empty string, not either of the two literal substrings the plan's action text names. The assertion still requires the message to name the actual constraint that fired (never merely a non-empty error list), so the strengthening intent of the control is preserved; only the accepted literal wording was widened to match measured library behavior.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Widened the minLength rejection-message assertion to match the installed jsonschema library's actual wording**
- **Found during:** Task 2, first run of `test_an_empty_enforcing_evidence_is_rejected_by_the_schema`
- **Issue:** The plan's action text specifies asserting the rejection message mentions `minLength` or `is too short`. The installed `jsonschema` library instead emits `"'' should be non-empty"` for this exact constraint (`minLength: 1` on an empty string), so the test failed even though the schema correctly rejected the instance.
- **Fix:** Added `"should be non-empty"` as a third accepted substring in the same assertion, alongside the plan's original two. The test still fails if the rejection message names neither the constraint's identifier nor its behavioral description.
- **Files modified:** `tests/test_d8_closure_structural_map.py`
- **Verification:** `./.venv/Scripts/python.exe -m pytest tests/test_d8_closure_structural_map.py -q` — all 9 tests passing at that point in the plan, including this one.
- **Committed in:** `dc8dc273aa` (Task 2 commit)

---

**Total deviations:** 1 auto-fixed (bug, Rule 1)
**Impact on plan:** No scope creep — no new file, no new dependency, no change to any file outside this plan's declared `files_modified`. The control's strengthening intent (assert on the message, not merely on error-list non-emptiness) is fully preserved.

## Issues Encountered

None beyond the one auto-fixed deviation above.

## User Setup Required

None - no external service configuration required.

## Verification Results

All eight of the plan's own `<verification>` commands were re-run at the end of this plan, after the third task commit:

1. `./.venv/Scripts/python.exe -m pytest tests/test_d8_closure_structural_map.py -q` — **14 passed, 0 failed, 0 skipped** (floor was ≥14).
2. `./.venv/Scripts/python.exe -m pytest tests -q` — **725 passed, 0 failed** (floor was ≥711; 711 + 14 new = 725).
3. `./.venv/Scripts/python.exe -m pytest tests -q -p tests.aa4_suite_netblock` — **725 passed**, identical to the plain run.
4. `./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py tests/test_aa4_suite_credential_sweep.py tests/test_aa4_one_run_authorization_artifact.py -q` — **82 passed**, all green.
5. `./.venv/Scripts/python.exe -m ruff check tests/test_d8_closure_structural_map.py` — **exit 0**.
6. `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py schemas/aa4_one_run_authorization.json` — **exit 0**.
7. Re-ran the generation command; `git diff --quiet -- schemas/aa4_d8_closure_record.json` — **exit 0** (regeneration is idempotent).
8. `git status --porcelain | grep -c "^??"` — **248**, unchanged from the pre-plan baseline measured at plan start (not lower).

No prior phase's gate turned red. No live run, evidence acquisition, result persistence, GitHub App use, workflow dispatch, push, merge, or binding activation occurred at any point in this plan — every check above was a fixture test, a schema conformance check, or a git/ruff command against the local worktree.

## Next Phase Readiness

Plan 06-03 (implementation review record) and plan 06-04 (corrected readiness declaration) can now cite this plan's committed artifact and its enforcing gates:
- `schemas/aa4_d8_closure_record.json` is committed, schema-conformant, and reproducible byte for byte from the generator — the citable source for GATE-03's gap dispositions and GATE-04's pinned counters.
- Every gate in `tests/test_d8_closure_structural_map.py` (14 tests) is a real, discoverable `test_` function a citation-integrity gate (plan 06-06's `tests/test_d8_closure_records.py`) can resolve by AST parse.
- `requirements.mark-complete` was **not** run for GATE-03/GATE-04 in this plan, matching 06-01's own deliberate deferral — both requirement IDs are also claimed by later plans in this phase (06-05, 06-06) whose own gates complete the full requirement, and REQUIREMENTS.md traceability is left for the plan that closes the requirement's full scope.

## Self-Check: PASSED

- FOUND: schemas/aa4_d8_closure_record.json
- FOUND: tests/test_d8_closure_structural_map.py
- FOUND commit a316230f3d
- FOUND commit dc8dc273aa
- FOUND commit b169a27ca8

---
*Phase: 06-d8-gate-closure*
*Completed: 2026-08-31*
