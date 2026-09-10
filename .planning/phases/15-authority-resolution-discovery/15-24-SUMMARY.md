---
phase: 15-authority-resolution-discovery
plan: 24
subsystem: auth
tags: [json-schema, jsonschema-python, atomic-write, exit-code, gap-closure]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "15-15's WR-04/WR-05/WR-14/IN-06 schema invariants, 15-16's writer/main shape, 15-23's RED-observation shape"
provides:
  - "schemas/demo0_authority_record.schema.json rejects six of the eight GC-WR-04 contradictory shapes structurally (canonical ID set, READY corroborator count, classification/reason pairing on both source_ledger and discovered_path_classifications)"
  - "src/hayes_verify/demo0_authority_record.py::_semantic_contradictions rejects the remaining two (drift-vs-commit-pair, filtered-vs-raw dirty count) before any file is opened"
  - "write_authority_record writes atomically (.tmp + os.replace), so an interrupted write can never truncate the previously committed record (GC-IN-05)"
  - "main() returns EXIT_AUTHORITY_RECORD_INVALID and prints a one-line stderr message instead of an uncaught traceback (GC-IN-06)"
affects: [16-control-support-matrix, 19-report-and-terminal-state]

tech-stack:
  added: []
  patterns:
    - "Classification-to-reason allOf pairing (four if/then pairs keyed on classification) applied identically to source_ledger and discovered_path_classifications"
    - "Cross-field contradictions unexpressable in JSON Schema pushed to the writer, checked after schema validation and before any file is opened, in the same AuthorityRecordInvalidError channel as schema failures"
    - "Atomic write via .tmp sibling + os.replace, with unlink-and-reraise on any exception during the write"

key-files:
  created: []
  modified:
    - schemas/demo0_authority_record.schema.json
    - tests/test_demo0_authority_record_schema.py
    - src/hayes_verify/demo0_authority_record.py
    - tests/test_demo0_authority_record.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "MISSING_CONTROL_IDS' item pattern left unchanged (still ^EMS-CTRL-[0-9]{3}$) -- out of GC-WR-04's scope, which names only VALIDATED_CONTROL_IDS"
  - "The four classification/reason if/then pairs were duplicated onto discovered_path_classifications rather than factored into a shared $def, matching the existing schema's own un-factored style (each nested object already repeats the same enum vocabulary literally)"
  - "_semantic_contradictions returns a list in a fixed check order (drift first, then dirty count) so write_authority_record always names the same contradiction first for the same input, rather than a set with unspecified iteration order"

requirements-completed: [AUTH-01, AUTH-02, AUTH-03]

# Metrics
duration: 15min
completed: 2026-09-10
---

# Phase 15 Plan 24: GC-WR-04 (schema + writer), GC-IN-05, GC-IN-06 Summary

**Six of the eight GC-WR-04 contradictions closed structurally in the schema (canonical ID set, READY corroborator count, classification/reason pairing); the remaining two, plus atomic writes and a named exit code, closed in `write_authority_record`/`main`.**

## Performance

- **Duration:** ~15 min
- **Started:** 2026-09-10T23:16:58Z (baseline HEAD `1a25033f9f`)
- **Completed:** 2026-09-10T23:32:08Z
- **Tasks:** 2 completed
- **Files modified:** 5 (2 source, 2 test, 1 RED-observations log)

## Accomplishments

- The schema now pins `VALIDATED_CONTROL_IDS` to exactly `EMS-CTRL-001..080`
  (`^EMS-CTRL-(00[1-9]|0[1-7][0-9]|080)$`), rejects a READY `CORROBORATOR_DECLARED_COUNT` other
  than `80`, and rejects any `source_ledger` or `discovered_path_classifications` row whose
  `classification` and reason do not form one of the four permitted pairings.
- `write_authority_record` refuses the two contradictions the schema cannot express -- a
  `commit_drift_from_pin` flag that disagrees with its own two commit fields, and a filtered dirty
  count above the raw one -- via a new `_semantic_contradictions` helper, checked after schema
  validation and before any file is opened.
- `write_authority_record` now writes atomically: to a `.tmp` sibling, then `os.replace`d onto the
  target, with unlink-and-reraise on any exception. An interrupted write can no longer truncate the
  previously committed record (GC-IN-05).
- `main()` catches `AuthorityRecordInvalidError`, prints a one-line stderr message, and returns the
  new `EXIT_AUTHORITY_RECORD_INVALID = 3` instead of letting the exception propagate as an uncaught
  traceback (GC-IN-06).
- All eight GC-WR-04 shapes the review measured are now rejected: items 1-6 by the schema, items
  7-8 by the writer. The committed record `generated/demo/demo_0_authority_record.json` still
  validates unchanged and carries no semantic contradiction.

## Task Commits

Each task was committed atomically:

1. **Task 1: GC-WR-04 items 1-6 -- schema rejects canonical ID set, READY corroborator count,
   classification/reason contradictions** - `b855cb3f87` (test)
2. **Task 2: GC-WR-04 items 7-8, GC-IN-05, GC-IN-06 -- writer refuses semantic contradictions,
   writes atomically, main exits by name** - `ac7def3c26` (feat)

**Plan metadata:** pending (this SUMMARY + STATE.md are orchestrator-owned per the round-2
overrides; this executor does not make the metadata commit -- see Deviations).

## Files Created/Modified

- `schemas/demo0_authority_record.schema.json` -- `VALIDATED_CONTROL_IDS` pattern tightened;
  `CORROBORATOR_DECLARED_COUNT` gains a READY `const: 80`; four classification/reason `if`/`then`
  pairs added to `source_ledger`'s `allOf`; the same four pairs added to
  `discovered_path_classifications`' own new `allOf`; root `description` rewritten to name every
  structurally-rejected shape and the two writer-side ones.
- `tests/test_demo0_authority_record_schema.py` -- five new/extended tests: the canonical-eighty
  test, the extended `test_a_non_canonical_validated_control_id_is_rejected` parametrisation (two
  new legs), the corroborator-count test, the ledger classification/reason test (four legs), and
  the component-path classification/reason test.
- `src/hayes_verify/demo0_authority_record.py` -- `_semantic_contradictions`,
  `EXIT_AUTHORITY_RECORD_INVALID`, atomic write in `write_authority_record`, `main`'s
  try/except around `write_authority_record`, updated docstrings; `import os`, `import sys` added.
- `tests/test_demo0_authority_record.py` -- four new tests (the two semantic-contradiction
  refusals, the interrupted-write test, the named-exit-code test) plus the positive control
  `test_the_committed_record_carries_no_semantic_contradiction`, added after GREEN.
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- `## Plan
  15-24` appended (append-only; the prior 209525-byte prefix is untouched).

## Decisions Made

- `MISSING_CONTROL_IDS`'s item pattern left at `^EMS-CTRL-[0-9]{3}$` -- GC-WR-04 names only
  `VALIDATED_CONTROL_IDS` in scope for the canonical-ID tightening.
- The four classification/reason `if`/`then` pairs are duplicated onto
  `discovered_path_classifications` rather than shared via a schema `$def`, consistent with the
  rest of the file's existing un-factored style (the same enum vocabularies are already repeated
  literally in both places).
- `_semantic_contradictions` returns problems in a fixed order (drift check first, then dirty-count
  check) so `write_authority_record` always names the same first contradiction for the same input.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Nested `if` combined per ruff SIM102, then one resulting line split for E501**
- **Found during:** Task 2, post-edit ruff check
- **Issue:** The initial `_semantic_contradictions` draft nested `if isinstance(...) and
  isinstance(...):` inside another `if dirty_filtered > dirty_raw:`, which ruff's SIM102 flagged;
  combining them into one boolean `and` chain then exceeded 100 columns (E501).
- **Fix:** Combined into a single `if` guarded by a named intermediate boolean
  (`both_counts_are_ints`), keeping both under 100 columns and satisfying ruff.
- **Files modified:** `src/hayes_verify/demo0_authority_record.py`
- **Verification:** `./.venv/Scripts/ruff.exe check src/hayes_verify/demo0_authority_record.py
  tests/test_demo0_authority_record.py` -> `All checks passed!`; the line-length sweep and
  `tests/test_lint_line_length_regression.py` both re-ran clean.
- **Committed in:** `ac7def3c26` (Task 2 commit)

---

**Total deviations:** 1 auto-fixed (1 bug -- a lint-only fix, no behavior change)
**Impact on plan:** No scope creep; purely a style/lint correction discovered while verifying
Task 2's own new code.

## Issues Encountered

None beyond the auto-fix above.

## Threat Flags

None. Every threat register row in the plan (`T-15-361` through `T-15-369`) names an enforcing
test, and no file this plan touched introduces network endpoints, auth paths, or new file-access
patterns outside what the plan's own threat model already scoped.

## Known Stubs

None. No hardcoded empty values, placeholder text, or unwired data sources were introduced.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- All eight GC-WR-04 contradictory shapes are now rejected (six by schema, two by writer); GC-IN-05
  (atomic write) and GC-IN-06 (named exit code) are closed.
- `generated/demo/demo_0_authority_record.json` is unchanged, still validates, and carries no
  semantic contradiction -- Phase 16 can read it as-is.
- Remaining Phase 15 gap-closure items (GC-WR-05 through GC-WR-09, and the INFO items other than
  IN-05/IN-06) are out of this plan's scope and untouched.
- **Flag for re-review #2:** the eight-shape closure and the two-new-guard writer contract
  (`_semantic_contradictions`, atomic write, named exit code) are new enough surface that a fresh
  pass confirming no fixture in `tests/test_demo0_authority_record.py` or
  `tests/test_demo0_authority_record_schema.py` accidentally depends on dict-key iteration order
  (Python 3.7+ guarantees insertion order, but `_semantic_contradictions`'s `list` return is the
  first place in this module iteration order becomes externally observable) would be worthwhile.

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*

## Self-Check: PASSED

All six claimed files exist (`schemas/demo0_authority_record.schema.json`,
`tests/test_demo0_authority_record_schema.py`, `src/hayes_verify/demo0_authority_record.py`,
`tests/test_demo0_authority_record.py`, `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md`,
this SUMMARY). Both claimed commits (`b855cb3f87`, `ac7def3c26`) exist in `git log --oneline --all`.
