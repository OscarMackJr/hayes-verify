---
phase: 07-stream-evidence-readers
plan: 05
subsystem: evidence-readers
tags: [pure-adapter, PORT_RB, ADAPT-04, REF-01, D7-07, D7-12, D7-15, D7-16, read-dont-recompute]

requires:
  - phase: 07-stream-evidence-readers plan 01
    provides: schemas/stream_portfolio_envelope.schema.json, schemas/stream_manifest.json
  - phase: 07-stream-evidence-readers plan 02
    provides: src/hayes_verify/stream_git_object_provider.py (StreamObjectSnapshotProvider)
  - phase: 07-stream-evidence-readers plan 03
    provides: tests/test_stream_git_object_provider.py (real-git + confinement fixture suite), tests/test_stream_phase_governance.py
  - phase: 07-stream-evidence-readers plan 04
    provides: src/hayes_verify/stream_adapter_aa4.py (the adapter shape this plan copies)
provides:
  - src/hayes_verify/stream_adapter_ruby.py (the Ruby stream adapter -- pure decision module, citation and hash verification)
  - tests/test_stream_adapter_ruby.py (ADAPT-04's behaviour gates, the cited-hash-mismatch negative control, and the cross-stream-completeness negative control -- 21 tests)
affects: [phase 07 plans 06-10 (07-06 reproduces this exact shape for C++; 07-07 adds the continuous purity/non-import gates cited here by forward citation; 07-08/07-09/07-10 wire this adapter into the reader; Phase 8's IDENT-03 gate fires on cross_stream_assertions)]

tech-stack:
  added: []
  patterns:
    - "PORT_RB_-namespaced reason vocabulary with a frozen PRIMARY_REASON_PRECEDENCE tuple of ten codes, extending stream_adapter_aa4.py's six-code shape with four citation/hash codes appended in resolution-severity order"
    - "The snapshot citation's own 'stated_sha256' key carries the manifest-pinned FIELD PATH (or None), not the value -- the pure adapter walks that path through its own transcribed record to obtain the actual stated hash, since the impure provider cannot read the manifest either"
    - "hash_verified is True/False only when both stated and computed values are present and non-None; a mismatch (False) is the only outcome that contributes a reason code, so a citation that never resolved cannot spuriously trigger PORT_RB_CITED_HASH_MISMATCH"
    - "cross_stream_assertions is built from a pinned (field_path, about_stream) tuple, walked through the same transcribed record already carried verbatim in detail.transcribed_records -- flagging is additive, never a substitute for D7-11's byte-faithful transcription"
    - "CITATIONS declared as a literal Final constant duplicating schemas/stream_manifest.json's ruby entry, mirroring PINNED_COMMIT/ARTIFACT_PATHS's own deliberate-duplication precedent from plan 07-04, cross-checked by test_module_constants_match_the_manifest_pinned_values"

key-files:
  created:
    - src/hayes_verify/stream_adapter_ruby.py
    - tests/test_stream_adapter_ruby.py

key-decisions:
  - "CITATIONS is a new Final constant not present in the AA4 adapter's shape -- added because this adapter's positive-path test must construct a real StreamObjectSnapshotProvider with citations bound at construction time, and the pure adapter cannot read schemas/stream_manifest.json itself. Deliberately duplicates the manifest's ruby citation data rather than reading it, exactly as PINNED_COMMIT and ARTIFACT_PATHS already do; the added cross-check test closes the gap that duplication opens."
  - "RECORDED_STATE_SOURCES intentionally has 3 entries against AA4's 5 -- not normalized to a common shape. test_the_ruby_stream_records_three_entries_where_aa4_records_five asserts both lengths directly, a phase-early guard against IDENT-02's identity collapse."
  - "match_count, object_name and object_type in the output citation entries default to schema-valid values (0, empty string) when a hand-built test snapshot omits them, so a malformed/ambiguous synthetic citation still validates against the portfolio schema without requiring every test to spell out every field."

requirements-completed: [ADAPT-04]

duration: 70min
completed: 2026-09-01
---

# Phase 7 Plan 05: The Ruby Stream Adapter Summary

**The Ruby stream adapter resolves both of RB6G18's declared citations against the real object
store, verifies the cited blob's sha256 against the hash the record itself states
(`cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb76`, confirmed equal), fails closed
with `PORT_RB_CITED_HASH_MISMATCH` when the two diverge, and carries RB6G18's claim about AA4 both
verbatim and as a typed `cross_stream_assertions` entry -- with both negative controls (the hash
mismatch and the cross-stream completeness gate) observed genuinely RED before being believed.**

**Note on requirements:** per this plan's own frontmatter and the orchestrator's bookkeeping rule,
`ADAPT-04` and `REF-01` are requirements this plan *contributes to*, not ones it completes.
`ADAPT-04` is also carried by plan 07-07; `REF-01` by plans 01, 02, 03, 06, 08, 09 and 10.
`REQUIREMENTS.md` is left untouched (no `[x]` marks); completion is settled at phase verification
once every contributing plan has landed.

## Performance

- **Duration:** ~70 min
- **Tasks:** 2
- **Files created:** 2

## Accomplishments

- `src/hayes_verify/stream_adapter_ruby.py` created: a pure decision module whose transitive import
  closure is exactly `{__future__, typing}` (`assert_pure` verbatim), declaring ten `PORT_RB_`
  reason codes with a frozen precedence tuple, transcribing three named `(artifact_path,
  field_path)` pairs, resolving and hash-verifying two in-record citations, and emitting one pinned
  cross-stream assertion -- with no comparison, arithmetic, or internal-consistency assertion
  against `counts` or `negative_invariants` (D7-13).
- `tests/test_stream_adapter_ruby.py` created: 21 tests, 9 driven by the real
  `StreamObjectSnapshotProvider` against the live object store (no monkeypatch) and 10 driven by
  hand-built snapshot dicts (one per `PORT_RB_` code), plus a manifest cross-check and a
  precedence-set self-check.
- The cited-hash-mismatch negative control (D7-12) was observed genuinely RED against a
  deliberately weakened variant of the adapter -- one that computes `hash_verified` but drops the
  reason-code contribution -- before the module was restored exactly and the guard test believed.
- The cross-stream-completeness negative control (D7-15) was observed genuinely RED against an
  emptied `CROSS_STREAM_ASSERTION_SOURCES` tuple, naming `aa4_state_remains_frozen` in the failure,
  before the module was restored exactly.

## Task Commits

1. **Task 1: Author the Ruby stream adapter** - `f95f807f29` (feat)
2. **Task 2: Gate ADAPT-04, the hash mismatch, and cross-stream completeness** - `774f6a99fc` (test)

## Files Created

- `src/hayes_verify/stream_adapter_ruby.py` -- `build_ruby_stream_envelope`, ten `PORT_RB_` reason
  constants, `PRIMARY_REASON_PRECEDENCE`, `RECORDED_STATE_SOURCES`,
  `CROSS_STREAM_ASSERTION_SOURCES`, `PINNED_COMMIT`, `ARTIFACT_PATHS`, `CITATIONS`,
  `StreamSnapshotSeam` Protocol
- `tests/test_stream_adapter_ruby.py` -- positive-path tests against the real provider, ten
  one-per-code BLOCKED tests, a manifest cross-check test, and a precedence-set self-check

## Decisions Made

See frontmatter `key-decisions`. The two worth restating in prose:

- **The snapshot citation's `stated_sha256` key is a field path, not a value, until the adapter
  walks it.** The impure provider (07-02) stores the manifest's `stated_sha256_field` string
  verbatim under the output key `stated_sha256` -- so the pure adapter, which is the one module
  that already holds the transcribed record, is the one that resolves the field path into an
  actual value. This keeps the provider ignorant of any stream's record shape and keeps hash
  comparison entirely inside the pure decision layer.
- **`CITATIONS` duplicates the manifest's ruby entry as a literal `Final` constant**, exactly as
  `PINNED_COMMIT`/`ARTIFACT_PATHS` already do in the AA4 adapter -- the module cannot read
  `schemas/stream_manifest.json` (it is pure), so this is deliberate, checked duplication rather
  than drift. `test_module_constants_match_the_manifest_pinned_values` is the added cross-check.

## Deviations from Plan

None. Both tasks executed exactly as written; no bugs found, no missing critical functionality, no
blocking issues, no architectural changes, no package installs, no auth gates.

## Issues Encountered

None.

## RED Observations (this plan's two required non-vacuity demonstrations)

### 1. `test_a_cited_hash_mismatch_blocks_rather_than_reports`

A single line was removed via `Edit` from the citation-processing loop in
`src/hayes_verify/stream_adapter_ruby.py`, so a mismatch still computed `hash_verified = False` but
no longer called `_record(..., PORT_RB_CITED_HASH_MISMATCH, ...)`:

```python
hash_verified: bool | None = None
if stated_value is not None and computed_value is not None:
    hash_verified = stated_value == computed_value
    # TEMP-RED-OBSERVATION: deliberately drop the reason-code contribution ...
```

Run in isolation (`-v`), the test **failed**:

```
AssertionError: assert 'RESOLVED' == 'BLOCKED'
  - BLOCKED
  + RESOLVED
```

The line was restored immediately after via a second `Edit`; `git diff --quiet -- src/hayes_verify/stream_adapter_ruby.py`
confirmed exact restoration against the committed Task 1 state before Task 2's commit was made.

### 2. `test_no_unflagged_cross_stream_key_exists_in_the_ruby_record`

`CROSS_STREAM_ASSERTION_SOURCES` was emptied via `Edit`:

```python
CROSS_STREAM_ASSERTION_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    # TEMP-RED-OBSERVATION: emptied ...
)
```

Run in isolation (`-v`), the test **failed**, naming the unflagged key:

```
AssertionError: assert {'aa4_state_remains_frozen'} == set()
  Extra items in the left set:
  'aa4_state_remains_frozen'
```

The tuple was restored immediately after via a second `Edit`; `git diff --quiet -- src/hayes_verify/stream_adapter_ruby.py`
confirmed exact restoration before Task 2's commit was made.

## Verification Performed

**Full-suite baseline, re-measured before editing:** 865 passed, 0 failed, 0 skipped (matching
07-04's own post-plan count exactly). **After both tasks:** **886 passed, 0 failed, 0 skipped**
(865 + 21, exactly the new test file's own count).

**Task-scoped runs, all confirmed passing:**
- `tests/test_stream_adapter_ruby.py -x` -> **21 passed** (floor was 19).
- `tests/test_stream_adapter_ruby.py tests/test_stream_adapter_aa4.py tests/test_stream_phase_governance.py -x`
  -> **38 passed** (floor was 34).
- `tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py -x`
  -> **46 passed** (unaffected by the new files, per the D5-16 naming discipline both new filenames
  were chosen against).

**Acceptance-criteria commands, all confirmed:**
- `assert_pure(Path('src/hayes_verify/stream_adapter_ruby.py'), 'hayes_verify.stream_adapter_ruby')`
  prints `pure`.
- `PRIMARY_REASON_PRECEDENCE` has length `10`, all entries `PORT_RB_`-prefixed: `10 True`.
- `grep -v '^#' src/hayes_verify/stream_adapter_ruby.py | grep -c "PORT_AA4_\|PORT_CPP3_"` prints
  `0`.
- `grep -v '^#' src/hayes_verify/stream_adapter_ruby.py | grep -c "stream_git_object_provider"`
  prints `0`.
- All ten `PORT_RB_` codes confirmed by inspection (`test_all_ten_reason_codes_are_named_in_this_file`)
  to appear in a positive `==` equality assertion somewhere in `tests/test_stream_adapter_ruby.py`,
  never only inside a negated one.

**The two resolved citations, measured against the real object store:**

| `cited_by_field` | `object_name` | `object_type` | `resolution_state` |
|---|---|---|---|
| `published_closure.commit` | `60904eea4668a03259d6cbf2ce0e745f70bf6be8` | `commit` | `RESOLVED` |
| `published_closure.blob_oid` | `19dea0ade119f5ae04f29240300bd2177493f38b` | `blob` | `RESOLVED` |

The blob citation's stated hash (`published_closure.raw_git_blob_sha256` in the parsed record) and
its computed hash (raw bytes read at that object name) are both
`cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb76` -- confirmed equal by
`git cat-file blob 19dea0ade119f5ae04f29240300bd2177493f38b | sha256sum` independently of the
adapter, before the test asserting it was trusted.

**D-01 pin:** `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0 -- no
dependency added, no config changed.

**Ruff:** `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/stream_adapter_ruby.py` and the
same command against `tests/test_stream_adapter_ruby.py` both report `All checks passed!`. Neither
`ruff check --fix` nor a repo-wide `ruff check src tests` was run at any point (T-1-11).

**Interpreter binding:** every command in this plan invoked `./.venv/Scripts/python.exe` explicitly;
no bare `python` was run (T-1-28).

**Protected-worktree baseline:** `git status --porcelain | wc -l` measured **255** both before this
plan's first edit and after its final task commit (7 modified tracked, 248 untracked Wave 2D
paths) -- unchanged, matching every prior plan's own attestation in this phase.

## Known Stubs

None. Both hand-built synthetic snapshots in the test file drive the real adapter code path with
real (if minimal) field values matching what the committed RB6G18 record actually carries; no
placeholder assertions, no hardcoded empty expected values in the source module.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, file-access pattern, or schema
change at a trust boundary beyond what its own `<threat_model>` already registers (T-7-06, T-7-39,
T-7-40, T-7-41, T-7-01, T-7-14, T-7-21, T-7-38, T-7-13), all disposed above with named enforcing
checks that now genuinely exist in the tree, the two most load-bearing ones observed failing first
per this plan's own requirement.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- `src/hayes_verify/stream_adapter_ruby.py` and `tests/test_stream_adapter_ruby.py` reproduce
  plan 07-04's adapter shape for the Ruby stream and establish the citation/hash-verification and
  cross-stream-assertion pattern plan 07-06 (C++) will need to adapt (C++ has six citations, no
  hash-bearing field named on any of them, and no cross-stream assertion of its own).
- Two forward citations are live in this module's docstring, matching plan 07-04's precedent for
  citing a not-yet-existing gate in exact `path::name` notation:
  `tests/test_stream_adapters_purity.py::test_stream_adapter_ruby_import_closure_is_allowlisted` and
  `::test_the_adapters_do_not_import_the_provider`, both to be created by plan 07-07 Task 1. Task
  1's own acceptance criteria independently proved both underlying facts today (`assert_pure`
  verbatim; zero literal mentions of the provider module), so the forward citation describes a
  continuous form of an already-true claim, not an unverified promise.
- No blockers. Full suite green at 886, 0 failed, 0 skipped. Protected-worktree baseline unchanged
  at 255.

## Self-Check

- FOUND: `src/hayes_verify/stream_adapter_ruby.py`
- FOUND: `tests/test_stream_adapter_ruby.py`
- FOUND: commit `f95f807f29`
- FOUND: commit `774f6a99fc`

## Self-Check: PASSED

---
*Phase: 07-stream-evidence-readers*
*Completed: 2026-09-01*
