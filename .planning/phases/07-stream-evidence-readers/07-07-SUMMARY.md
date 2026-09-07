---
phase: 07-stream-evidence-readers
subsystem: evidence-readers
tags: [purity-gate, composition-root, ROADMAP-criterion-4, ADAPT-01, ADAPT-03, ADAPT-04, ADAPT-05, D7-04, D7-09, D7-19, T-7-14, T-7-15, T-7-45, T-7-46]

requires:
  - phase: 07-stream-evidence-readers plan 02
    provides: src/hayes_verify/stream_git_object_provider.py (StreamObjectSnapshotProvider)
  - phase: 07-stream-evidence-readers plan 04
    provides: src/hayes_verify/stream_adapter_aa4.py (build_aa4_stream_envelope)
  - phase: 07-stream-evidence-readers plan 05
    provides: src/hayes_verify/stream_adapter_ruby.py (build_ruby_stream_envelope)
  - phase: 07-stream-evidence-readers plan 06
    provides: src/hayes_verify/stream_adapter_cpp3.py (build_cpp3_stream_envelope)
  - external: tests/test_aa4_launcher_purity.py
    provides: assert_pure, import_closure, ALLOWED_IMPORTS (imported verbatim, not copied)
provides:
  - tests/test_stream_adapters_purity.py (ROADMAP criterion 4's enforcing gate for all three adapters, plus the mandatory reader non-vacuity control)
  - src/hayes_verify/stream_portfolio_reader.py (the composition root: load_manifest, read_stream, read_all_streams, STREAM_IDS, PortfolioStreamSetError)
affects: [phase 07 plans 07-08/07-09/07-10 (consume read_all_streams/read_stream), Phase 8's byte comparison (D7-04's one-mechanism guarantee for all three streams)]

tech-stack:
  added: []
  patterns:
    - "Three separately named per-adapter closure tests (never parametrized) so ROADMAP criterion 4's per-name citation resolves to a real, independently-collected function"
    - "AST-based provider-non-import check (test_the_adapters_do_not_import_the_provider), never a source substring scan, mirroring Phase 2's 02-05 precedent -- an adapter's own docstring legitimately discusses the provider's role in prose"
    - "Fragment-assembled self-reference guard (def_keyword + helper_name) in test_the_helpers_are_imported_not_copied, since the file's own source necessarily discusses both helper names as literal text elsewhere"
    - "The reader augments each stream's snapshot['anchor'] dict with the manifest's pinned anchoring_worktree/measured_utc via a closure wrapping the provider's own __call__, since the provider's anchor_status() cannot derive those two fields and its zero-argument Protocol contract is not widened to accept them"

key-files:
  created:
    - tests/test_stream_adapters_purity.py
    - src/hayes_verify/stream_portfolio_reader.py
  modified: []

key-decisions:
  - "load_manifest/read_stream/read_all_streams all accept repository_root as a keyword-only override (defaulting to the module's own REPOSITORY_ROOT), computing the manifest path from that parameter each call rather than only ever reading the fixed MANIFEST_PATH constant -- keeps the interface's stated repository_root parameter genuinely meaningful for a future fixture-repo test, not a name that decorates a call that always ignores it."
  - "_ADAPTERS is a literal three-entry dict (stream_id -> build_*_stream_envelope), declared directly in this module rather than derived from the manifest's own stream_order list -- so a manifest that gained or lost a key cannot silently widen or narrow which adapters this module is willing to invoke, independent of load_manifest's own symmetric-difference guard (D7-19 belt-and-braces)."
  - "_ADAPTERS is typed dict[str, object] rather than dict[str, Callable[..., dict]] -- typing.Callable trips ruff UP035 (which wants collections.abc.Callic), and collections.abc is outside this module's own stated permitted-import list; the looser value type costs nothing at runtime since the dict is only ever indexed and called, never type-checked."
  - "read_stream raises PortfolioStreamSetError for a stream_id outside _ADAPTERS before touching the manifest at all -- a defensive guard beyond what the interfaces block strictly requires, since STREAM_IDS is the only sanctioned input space and a bad id reaching a KeyError deep inside a dict lookup would be a less legible failure than a named exception at the function's own entry."

requirements-completed: [ADAPT-03, ADAPT-04, ADAPT-05]

duration: 70min
completed: 2026-09-01
---

# Phase 7 Plan 07: Adapters Purity Gate and the Stream Portfolio Reader Summary

**ROADMAP criterion 4 now has a real, non-vacuous enforcing gate: `assert_pure` and `import_closure`,
imported verbatim (never copied) from `tests/test_aa4_launcher_purity.py`, hold all three stream
adapters to a transitive import closure of exactly `{__future__, typing}`, and the same gate is
proved to reject something genuinely impure -- the new composition root
`src/hayes_verify/stream_portfolio_reader.py`, which resolves all three streams against the live
object store as `(aa4, RESOLVED), (ruby, RESOLVED), (cpp3, RESOLVED)`.**

**Note on requirements:** per this plan's own frontmatter and the orchestrator's bookkeeping rule,
`ADAPT-01`, `ADAPT-03`, `ADAPT-04`, and `ADAPT-05` are requirements this plan *contributes to*, not
ones it completes -- `ADAPT-01` is also carried by plans 07-08 and 07-10, and `REQUIREMENTS.md` is
left untouched (no `[x]` marks). Completion is settled at phase verification once every
contributing plan has landed.

## Performance

- **Duration:** ~70 min
- **Tasks:** 2
- **Files created:** 2, files modified: 0

## Accomplishments

- `tests/test_stream_adapters_purity.py` created: 7 tests --
  `test_stream_adapter_aa4_import_closure_is_allowlisted`,
  `test_stream_adapter_ruby_import_closure_is_allowlisted`,
  `test_stream_adapter_cpp3_import_closure_is_allowlisted` (each a single named `assert_pure`
  call, T-7-14), `test_each_adapter_closure_is_exactly_the_two_allowed_modules` (exact-set pin via
  `import_closure` directly), `test_the_adapters_do_not_import_the_provider` (AST-based, T-7-15),
  `test_the_purity_gate_rejects_the_reader` (mandatory non-vacuity control, T-7-45), and
  `test_the_helpers_are_imported_not_copied` (T-7-46).
- `src/hayes_verify/stream_portfolio_reader.py` created: `REPOSITORY_ROOT`, `STREAM_IDS`,
  `MANIFEST_PATH`, `PortfolioStreamSetError`, `load_manifest`, `read_stream`, `read_all_streams`,
  matching the plan's `<interfaces>` block exactly. Deliberately impure (imports the provider,
  reads the manifest from disk); genuinely rejected by `assert_pure`.
- Both tasks' non-vacuity/RED-observation requirements were independently confirmed, not merely
  asserted -- see below.

## Task Commits

1. **Task 1: The adapters purity gate** - `81e087b13c` (test)
2. **Task 2: The reader composition root** - `4069ad2a3b` (feat)

## Files Created

- `tests/test_stream_adapters_purity.py`
- `src/hayes_verify/stream_portfolio_reader.py`

## Decisions Made

See frontmatter `key-decisions`. Restated in prose:

- **The reader's `repository_root` keyword is real, not decorative.** `load_manifest`, `read_stream`
  and `read_all_streams` all recompute the manifest path from whatever `repository_root` is passed,
  rather than only ever reading the module-level `MANIFEST_PATH` constant. A future fixture-repo
  test (plans 07-08/07-09) can inject a different root and get a genuinely different manifest read.
- **`_ADAPTERS` is typed `dict[str, object]`, not `dict[str, Callable[..., dict]]`.** `typing.Callable`
  trips ruff's `UP035` (wants `collections.abc.Callable`), and `collections.abc` sits outside this
  module's own stated permitted-import list (`__future__`, `json`, `pathlib`, `typing`, and the four
  first-party modules). The looser value type costs nothing at runtime.
- **`read_stream` raises `PortfolioStreamSetError` for an out-of-`_ADAPTERS` `stream_id` before ever
  touching the manifest.** Not strictly required by the interfaces block, but keeps a
  programmer-error path legible rather than surfacing as a bare `KeyError` several lines deeper.

## Deviations from Plan

None requiring Rule 1-4 action. One clarification worth recording explicitly, since it affects how
the two tasks were sequenced during execution (not what was built):

- **[Clarification, not a deviation]** Task 1's own `<verify>` command
  (`pytest -q tests/test_stream_adapters_purity.py -x`) cannot report "0 failed" while
  `test_the_purity_gate_rejects_the_reader` exists and `src/hayes_verify/stream_portfolio_reader.py`
  does not -- `import_closure` calls `path.read_text()` on the reader's path unconditionally, which
  raises `FileNotFoundError` (a genuine pytest failure, not caught by
  `pytest.raises(AssertionError)`) rather than the expected `AssertionError`. Task 2's own acceptance
  criteria already flags this dependency explicitly ("which requires this module to exist"). Both
  files were therefore authored before either task's verification command was run, and each task's
  own commit still carries only the one file its `<files>` frontmatter names -- Task 1's commit is
  `tests/test_stream_adapters_purity.py` alone, Task 2's is
  `src/hayes_verify/stream_portfolio_reader.py` alone. No task's verification was skipped; both were
  run, and both passed, in the order the plan lists them.

## Non-Vacuity / RED Observations

### 1. `test_the_purity_gate_rejects_the_reader` -- the required `disallowed imports:` list

Run directly against the committed reader module:

```
hayes_verify.stream_portfolio_reader: disallowed imports: ['hashlib', 'hayes_verify', 'json', 'os',
'pathlib', 're', 'subprocess']; dynamic/IO call sites: [('hayes_verify.stream_git_object_provider',
'compile')]
```

`import_closure` recurses into the reader's one first-party import
(`hayes_verify.stream_git_object_provider`) because that import's own top-level package is
first-party, and the provider itself genuinely imports `hashlib`/`json`/`os`/`re`/`subprocess` and
calls `re.compile` (surfacing as the reported dynamic call site) -- so the disallowed-imports list
is the union of the reader's own `json`/`pathlib` imports, the `hayes_verify` top-level package
itself, and everything the provider transitively pulls in. This is exactly the discrimination the
gate exists to prove: the reader is genuinely, transitively impure, and `assert_pure` says so in
detail rather than merely rejecting it.

### 2. `test_the_adapters_do_not_import_the_provider` -- observed RED against a scratch copy

Per Task 1's acceptance criteria, a **scratch copy** of `src/hayes_verify/stream_adapter_ruby.py`
was written to the session scratchpad directory (never staged, never touching the real committed
file), with `from hayes_verify import stream_git_object_provider` inserted after its `typing`
import line. Driven directly (not through the committed test suite, since the scratch file lives
outside `ADAPTERS`):

- `assert_pure` against the scratch copy **raised**:
  `fixtures.scratch_stream_adapter_ruby_offender: disallowed imports: ['hashlib', 'hayes_verify',
  'json', 'os', 'pathlib', 're', 'subprocess']; dynamic/IO call sites:
  [('hayes_verify.stream_git_object_provider', 'compile')]` -- the same recursive-into-provider
  shape as observation 1 above, confirming the closure check fires identically for an adapter that
  acquires the forbidden import as it does for the reader that legitimately has it.
- The AST-based provider-import-target check (the same logic
  `test_the_adapters_do_not_import_the_provider` runs) found
  `offenders = {'hayes_verify.stream_git_object_provider'}` against the scratch copy -- non-empty,
  as required.

The scratch file was deleted immediately after
(`rm C:/Users/.../scratchpad/scratch_stream_adapter_ruby_offender.py`); `git status --porcelain --
src/hayes_verify/stream_adapter_ruby.py` produced empty output both before and after, confirming the
real committed adapter was never touched.

## Verification Performed

**Full-suite baseline, re-measured before editing:** 911 passed, 0 failed, 0 skipped (matching
07-06's own post-plan count exactly). **After both tasks:** **918 passed, 0 failed, 0 skipped**
(911 + 7 new tests in `tests/test_stream_adapters_purity.py`), well above the plan's stated 778
floor.

**Task-scoped runs, all confirmed passing:**
- `tests/test_stream_adapters_purity.py -x` -> **7 passed** (floor was 6).
- The three per-adapter closure names run in isolation
  (`test_stream_adapter_aa4/ruby/cpp3_import_closure_is_allowlisted`) -> **3 passed** exactly.
- `tests/test_stream_adapters_purity.py tests/test_stream_phase_governance.py -x` -> **12 passed**
  (floor was 9).
- `tests/test_aa4_launcher_purity.py tests/test_aa4_live_runtime_purity.py
  tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py
  tests/test_aa4_suite_offline.py -x` -> **72 passed** -- the imported helpers were not disturbed.

**The reader's own live verify, re-run after both tasks committed:**

```python
>>> from hayes_verify.stream_portfolio_reader import read_all_streams, STREAM_IDS
>>> [(x['stream_id'], x['read_state']) for x in read_all_streams()]
[('aa4', 'RESOLVED'), ('ruby', 'RESOLVED'), ('cpp3', 'RESOLVED')]
>>> STREAM_IDS
('aa4', 'ruby', 'cpp3')
```

All three streams resolve RESOLVED against today's live object store -- no BLOCKED verdict to
investigate.

**Acceptance-criteria commands, all confirmed:**
- `grep -c "def assert_pure\|def import_closure" tests/test_stream_adapters_purity.py` prints `0`.
- `grep -v '^#' src/hayes_verify/stream_portfolio_reader.py | grep -c "^import subprocess\|import
  subprocess"` prints `0`.
- `./.venv/Scripts/python.exe -m ruff check tests/test_stream_adapters_purity.py` and
  `src/hayes_verify/stream_portfolio_reader.py` both report `All checks passed!`.

**D-01 pin:** `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py
tests/test_aa4_launcher_purity.py` exits 0 -- no dependency added, no config changed, the imported
purity analyser untouched.

**Ruff:** Neither `ruff check --fix` nor a repo-wide `ruff check src tests` was run at any point
(T-1-11). Only the two files this plan created were linted, individually.

**Interpreter binding:** every command in this plan invoked `./.venv/Scripts/python.exe` explicitly;
no bare `python` was run (T-1-28).

**Protected-worktree baseline:** `git status --porcelain | wc -l` measured **255** before this
plan's first edit and **255** again after both task commits (7 modified tracked, 248 untracked
Wave 2D paths) -- unchanged, matching every prior plan's own attestation in this phase. (It read
**257** transiently between the two edits and their commits, while both new files were still
untracked -- expected, and resolved the moment each was committed.)

## Known Stubs

None. `read_all_streams()` drives the real object store end-to-end through all three real adapters;
no placeholder assertion, no hardcoded empty expected value, in either created file.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, or file-access pattern beyond what
its own `<threat_model>` already registers (T-7-14, T-7-15, T-7-45, T-7-46, T-7-07, T-7-47, T-7-20,
T-7-13), all disposed above with named enforcing checks that now genuinely exist in the tree, both
new non-vacuity requirements (the reader-rejection control and the provider-import scratch-copy
control) observed firing for the right reason before being believed.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- `src/hayes_verify/stream_portfolio_reader.py`'s `read_stream`/`read_all_streams`/`STREAM_IDS` are
  the public contract plans 07-08 and 07-09 drive directly, per this plan's own `<interfaces>`
  block, unchanged from what was specified.
- ROADMAP criterion 4 (`import_closure`/`assert_pure` cited by name) is now closed by a real,
  demonstrated-non-vacuous gate for all three adapters, not merely by an asserted claim.
- No blockers. Full suite green at 918, 0 failed, 0 skipped. Protected-worktree baseline unchanged
  at 255.

## Self-Check

- FOUND: `tests/test_stream_adapters_purity.py`
- FOUND: `src/hayes_verify/stream_portfolio_reader.py`
- FOUND: commit `81e087b13c`
- FOUND: commit `4069ad2a3b`

## Self-Check: PASSED

---
*Phase: 07-stream-evidence-readers*
*Completed: 2026-09-01*
