---
phase: 07-stream-evidence-readers
plan: 08
subsystem: evidence-readers
tags: [reader-integration-gates, D7-03, D7-04, D7-14, D7-19, D7-02, REF-01, ADAPT-01, ADAPT-02, T-7-07, T-7-10, T-7-22, T-7-33, T-7-24, T-7-38, T-7-17, T-7-48, T-7-49]

requires:
  - phase: 07-stream-evidence-readers plan 02
    provides: src/hayes_verify/stream_git_object_provider.py (StreamObjectSnapshotProvider, anchor_status, read_blob_at)
  - phase: 07-stream-evidence-readers plan 07
    provides: src/hayes_verify/stream_portfolio_reader.py (load_manifest, read_stream, read_all_streams, STREAM_IDS, PortfolioStreamSetError)
  - phase: 07-stream-evidence-readers plans 04/05/06
    provides: stream_adapter_aa4/ruby/cpp3.py (PRIMARY_REASON_PRECEDENCE, build_*_stream_envelope)
provides:
  - tests/test_stream_portfolio_reader.py (17 reader-level integration gates: cardinality, addressing, live-object-store resolution, schema validation, abbreviation expansion, reason-vocabulary disjointness, byte-faithful transcription, hash identity, citation resolution, anchor status)
  - src/hayes_verify/stream_git_object_provider.py: read_blob_bytes_at (raw-bytes seam; read_blob_at refactored to call it)
affects: [phase 07 plans 07-09/07-10 (consume the same reader contract), Phase 8's identity-preservation and non-substitution proofs (build on this plan's byte-faithfulness and citation gates), Phase 9's coverage matrix (consumes the reason vocabularies this plan proves disjoint)]

tech-stack:
  added: []
  patterns:
    - "Module-scoped `envelopes` pytest fixture: read_all_streams() is called exactly once per test session for this file, shared by every reader-level test that only needs to read the result -- one real-git-backed call, not one per test"
    - "read_blob_at keeps its own _require_object_name/repository_root_confirmed checks (duplicating what read_blob_bytes_at also checks) so it can still attribute the correct provider_error code (MALFORMED_OBJECT_NAME vs REPOSITORY_CONFINEMENT_FAILED); the raw cat-file blob read itself lives in exactly one place (read_blob_bytes_at)"
    - "RED observations performed against scratch copies under the session scratchpad, imported via importlib.util.spec_from_file_location, never against the committed modules -- except the one-character manifest mutation, which was performed in place against the tracked schemas/stream_manifest.json (backed up, mutated, observed, restored, confirmed via git diff --quiet), because a fresh non-git tmp_path breaks provider confinement for all three streams at once rather than isolating the mutated one"

key-files:
  created:
    - tests/test_stream_portfolio_reader.py
  modified:
    - src/hayes_verify/stream_git_object_provider.py

key-decisions:
  - "A module-scoped fixture (envelopes) wraps read_all_streams() rather than each test calling it fresh -- cuts real-git subprocess overhead across 12 of the file's 17 tests without weakening any assertion, since no test mutates the returned envelopes."
  - "The one-character-commit-mutation RED observation (test_all_three_streams_resolve_from_committed_objects) was performed against the real, tracked schemas/stream_manifest.json in place, not an untracked scratch copy under a fresh tmp_path -- a fresh tmp_path is not a git repository, so repository_root_confirmed fails for it regardless of the mutation, which would make all three streams read BLOCKED for the wrong reason (confinement failure) rather than isolating the one mutated stream. Backed up before mutating, restored immediately after, confirmed via git diff --quiet -- schemas/stream_manifest.json both before and after."
  - "read_blob_at is refactored to delegate its raw-bytes read to the new read_blob_bytes_at, but keeps its own pre-flight _require_object_name/repository_root_confirmed checks rather than inferring the failure class from read_blob_bytes_at's bare None return -- read_blob_bytes_at's contract (bytes | None) cannot distinguish 'malformed object name' from 'confinement failed' from 'blob absent', and read_blob_at's existing callers depend on the distinct provider_error codes it already reports."

requirements-completed: [ADAPT-02]

duration: ~75min
completed: 2026-09-01
---

# Phase 7 Plan 08: Reader-Level Integration Gates Summary

**One-liner:** `read_all_streams()` driven against the live object store and held to the phase's
actual success criteria -- three RESOLVED envelopes addressed by pinned commit, nine citations all
resolving, the carried payload proven byte-faithful (not just schema-valid) to the pinned object, and
the AA4/Ruby/C++ anchor asymmetry asserted rather than flattened -- with five required RED
observations, all performed against scratch copies (or, for one, the tracked manifest itself,
mutated and restored) and none against a committed module left in a broken state.

**Note on requirements:** per this plan's own frontmatter and the orchestrator's bookkeeping rule,
`ADAPT-01`, `ADAPT-02`, and `REF-01` are requirements this plan *contributes to*, not ones it
completes -- all three are also carried by plans 07-09 and 07-10, and `REQUIREMENTS.md` is left
untouched (no `[x]` marks). Completion is settled at phase verification once every contributing plan
has landed.

## Performance

- **Duration:** ~75 min
- **Tasks:** 3
- **Files created:** 1 (`tests/test_stream_portfolio_reader.py`), files modified: 1
  (`src/hayes_verify/stream_git_object_provider.py`)

## Accomplishments

- **Task 1** (commit `21e5e2100b`): `tests/test_stream_portfolio_reader.py` created with 7 tests --
  exactly-three-named-envelopes, missing-stream-raises, all-three-resolve-from-committed-objects
  (with an explicit stream+primary_reason failure message), pinned-commit-not-HEAD addressing
  (`HEAD` itself confirmed `MALFORMED`), full portfolio-schema validation, CPP3 abbreviation
  expansion against the manifest's pinned full names, and cross-stream reason-vocabulary
  disjointness (`PORT_AA4_*` / `PORT_RB_*` / `PORT_CPP3_*`, pairwise disjoint).
- **Task 2** (commit `f6e4d0e21c`): `read_blob_bytes_at` added to
  `src/hayes_verify/stream_git_object_provider.py` -- the raw-bytes seam, unhashed and unparsed;
  `read_blob_at` refactored to call it, so exactly one place in the module reads blob bytes. Five
  more tests added: independent-parse deep-equality plus recursive key-set match across all four
  JSON artifacts (proving transcription, not derivation), hash-identity-not-reserialization (with the
  explicit second assertion that a canonical re-serialization's digest does **not** match), the two
  AA4 `.md` artifacts carry a hash and no parsed payload, all nine citations resolve at reader level
  with the `(stream_id, cited_by_field)` set equal to the manifest's, and the Ruby cited blob's hash
  verified end-to-end against the literal pinned digest.
- **Task 3** (commit `7ebe2a5abc`): 5 anchor-status tests added -- AA4 tag-anchored
  (`reachable_from_ref` True, a ref ending `v1.0.1`), Ruby/C++ reachable from no ref with
  `anchoring_worktree` equal to the manifest-pinned `C:/temp/hayes-rb0-benchmark`, the asymmetry
  asserted (exactly one stream `reachable_from_ref` True, exactly two carrying a non-null
  `anchoring_worktree`, never all three identical), the worktree identity pinned-not-derived
  (`for-each-ref`/`merge-base` on `ALLOWED_GIT_VERBS`, `worktree` absent), and no ref created naming
  either non-AA4 pinned commit.
- All five RED observations the plan's own acceptance criteria required were performed and are
  recorded below, each against a scratch copy under the session scratchpad (or, for one, the tracked
  manifest itself, mutated and exactly restored) -- never leaving a committed file in a broken state.

## Task Commits

1. **Task 1: Cardinality, addressing and the live-object-store gate** - `21e5e2100b` (test)
2. **Task 2: The transcribed-not-derived gate** - `f6e4d0e21c` (feat)
3. **Task 3: Anchor status reporting** - `7ebe2a5abc` (test)

## Files Created

- `tests/test_stream_portfolio_reader.py`

## Files Modified

- `src/hayes_verify/stream_git_object_provider.py` (`read_blob_bytes_at` added; `read_blob_at`
  refactored to call it)

## Decisions Made

See frontmatter `key-decisions`. Restated in prose:

- **Module-scoped `envelopes` fixture.** `read_all_streams()` executes real `git` subprocess calls
  for all three streams; a module-scoped pytest fixture computes it once and every test that only
  reads the result (12 of the file's 17 tests) shares that one call, rather than re-driving the
  object store per test. No test mutates the shared envelopes.
- **The commit-mutation RED observation used the real, tracked manifest, not a fresh scratch
  directory.** The first attempt built a completely separate `tmp_path` (no `.git` at all) carrying
  the mutated manifest and called `read_all_streams(repository_root=tmp_path)`; all three streams
  came back `BLOCKED` with `*_PINNED_COMMIT_UNRESOLVED`, because `repository_root_confirmed` fails
  for any path that is not the real repository, independent of the mutation. The corrected approach
  mutated `schemas/stream_manifest.json` in place (backed up first), ran `read_all_streams()` with no
  override, observed exactly the mutated stream (`ruby`) reading `BLOCKED`, restored the file, and
  confirmed `git diff --quiet -- schemas/stream_manifest.json` both before and after.
- **`read_blob_at` keeps its own pre-flight checks.** `read_blob_bytes_at`'s contract is `bytes |
  None`; it cannot report *why* the read failed. `read_blob_at`'s existing callers depend on
  `provider_error` distinguishing `MALFORMED_OBJECT_NAME` from `REPOSITORY_CONFINEMENT_FAILED`, so
  `read_blob_at` re-checks both before delegating the actual byte read to `read_blob_bytes_at` --
  the plan's "exactly one place blob bytes are read" requirement is satisfied at the `cat-file blob`
  call site itself, not at the validation layer.

## Deviations from Plan

None requiring Rule 1-4 action.

**[Observation, not a deviation]** The plan's own `<success_criteria>` states "Four gates observed
red before being believed," while each task's individual `<acceptance_criteria>` names five distinct
RED-observation requirements (two in Task 1, two in Task 2, one in Task 3). All five were performed,
per the letter of each task's own acceptance criteria, which are the authoritative per-task
instructions. Flagged here rather than silently reconciled, per this repository's flag-not-repair
convention for a plan-text inconsistency.

## Non-Vacuity / RED Observations

### 1. `test_a_manifest_missing_a_stream_raises_rather_than_returning_two`

A scratch copy of `stream_portfolio_reader.py` had the `set(STREAM_IDS)` equality check removed
from `load_manifest` (the raise statement deleted, no other change). Driven directly against a
scratch manifest missing the `cpp3` stream:

```
RED CONFIRMED: no PortfolioStreamSetError raised; load_manifest returned streams=['aa4', 'ruby']
(expected the test's pytest.raises to see 'DID NOT RAISE')
```

Scratch file deleted immediately after; `git status --porcelain --
src/hayes_verify/stream_portfolio_reader.py` was empty throughout.

### 2. `test_all_three_streams_resolve_from_committed_objects`

`schemas/stream_manifest.json`'s `ruby` commit was mutated by one hex character in place
(`01954bdfa33b9413c1c279dd82eee15bc243d0ef` -> `11954bdfa33b9413c1c279dd82eee15bc243d0ef`), backed
up first. `read_all_streams()` (real, no override) then reported:

```
aa4 RESOLVED None
ruby BLOCKED PORT_RB_PINNED_COMMIT_UNRESOLVED
cpp3 RESOLVED None
```

**Exactly the mutated stream (`ruby`) blocked**, with `primary_reason`
`PORT_RB_PINNED_COMMIT_UNRESOLVED`. The real test file, run directly against the mutated manifest,
failed with:

```
AssertionError: stream 'ruby' did not resolve: primary_reason='PORT_RB_PINNED_COMMIT_UNRESOLVED',
reasons=[{'code': 'PORT_RB_PINNED_COMMIT_UNRESOLVED', ...}, {'code':
'PORT_RB_RECORD_ABSENT_AT_PINNED_COMMIT', ...}, {'code': 'PORT_RB_RECORDED_STATE_FIELD_ABSENT', ...}]
assert 'BLOCKED' == 'RESOLVED'
```

The manifest was restored from the backup immediately after; `git diff --quiet --
schemas/stream_manifest.json` exited 0 both before the mutation and after the restore.

### 3. `test_the_carried_payload_reproduces_the_pinned_object_bytes`

A scratch copy of `stream_adapter_aa4.py` was modified so that, for
`schemas/aa4_d8_closure_record.json` only, the `record_kind` key is popped from the parsed dict
before it is stored into `transcribed_records`. Driven with the real provider against the real
object store:

```
RED CONFIRMED: carried != independently_parsed; missing key(s) in carried: ['record_kind']
```

Scratch file deleted immediately after; the real, committed `stream_adapter_aa4.py` was never
touched (`git status --porcelain -- src/hayes_verify/stream_adapter_aa4.py` empty throughout).

### 4. `test_the_carried_hash_is_the_hash_of_the_raw_object_not_of_a_reserialization`

A scratch copy of `stream_git_object_provider.py` had `read_blob_at`'s `blob_sha256` computation
changed to `hashlib.sha256(json.dumps(parsed, sort_keys=True).encode("utf-8")).hexdigest()` instead
of hashing the raw bytes. Driven through the real `stream_adapter_aa4.build_aa4_stream_envelope`
against the real object store, for `schemas/aa4_d8_closure_record.json`:

```
raw_sha256:     e4118d87406d64ea56a6e5e2083eae98a39c10a160c85fe764552fb137057656
carried_hash:   cc72153bd699b48c1f26bd38761f593376f472470d1030006b85e9285b4de051
RED CONFIRMED on the first assertion: carried_hash != raw_sha256 (carried_hash is the sha256 of a
canonical re-serialization instead)
```

Exactly the wrong-precedent shape RESEARCH.md names (`aa4_run_record_sink.py`'s `record_sha256`).
Scratch file deleted immediately after; the real, committed `stream_git_object_provider.py` was
untouched at that point (edited afterward, deliberately, for the real Task 2 addition).

### 5. `test_the_anchor_asymmetry_is_reported_not_flattened`

A scratch copy of `stream_adapter_ruby.py` had `anchor_status_out` replaced with a hardcoded
constant (`reachable_from_ref: True`, `containing_refs: ["refs/tags/scratch-constant-anchor"]`,
`anchoring_worktree: None`), ignoring the injected snapshot entirely. Driven with the real provider
for all three streams (aa4 and cpp3 via the real adapters, ruby via the scratch one):

```
aa4:   {'reachable_from_ref': True, 'containing_refs': [... 'refs/tags/v1.0.1'], ...}
ruby:  {'reachable_from_ref': True, 'containing_refs': ['refs/tags/scratch-constant-anchor'], ...}
cpp3:  {'reachable_from_ref': False, 'containing_refs': [], ...}
RED CONFIRMED: reachable_flags.count(True) == 2 (expected 1) -- the constant-anchor ruby adapter
collapsed the asymmetry the test requires
```

Scratch file deleted immediately after; `git for-each-ref | wc -l` was `77` both before this
exercise and after (unchanged -- confirming the exercise itself created no ref, separate from the
gate `test_the_layer_created_no_ref_naming_any_pinned_stream_commit` proves for the real layer).

## Verification Performed

**Full-suite baseline, measured before any edit in this plan:** **918 passed, 0 failed, 0 skipped**
(matching 07-07-SUMMARY.md's own post-plan count exactly).

**Per stall-avoidance guidance (at most one full-suite run for the plan), the above baseline run
serves as this plan's one full run.** Post-edit confirmation was performed via targeted node ids
plus a collection-only pass across the whole tree:

- `tests/test_stream_portfolio_reader.py -x` -> **7 / 12 / 17 passed** at the end of Tasks 1, 2, 3
  respectively (all floors exceeded: 7/12/17 vs the plan's stated 7/12/17).
- `tests/test_stream_git_object_provider.py -x` -> **61 passed**, 0 failed -- unaffected by the
  `read_blob_bytes_at` refactor (07-03's own floor was lower; 61 is not a regression).
- `tests/test_stream_portfolio_reader.py tests/test_stream_git_object_provider.py -x` -> **73
  passed** after Task 2.
- `tests/test_stream_portfolio_reader.py tests/test_stream_git_object_provider.py
  tests/test_stream_phase_governance.py -x` -> **83 passed** (floor was 71).
- `tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py
  tests/test_aa4_suite_offline.py -x` -> **46 passed** -- green, confirming this plan's edits did not
  disturb the Phase 5 golden-artifact surface.
- `tests/test_stream_portfolio_reader.py::test_every_cited_object_resolves_at_reader_level -x` ->
  **1 passed**; collected citation count confirmed **exactly 9**.
- `--collect-only` across the whole tree -> **935 tests collected**, exactly `918 + 17` (the 17 new
  tests in `tests/test_stream_portfolio_reader.py`, zero drift anywhere else in the suite) with no
  collection error anywhere in the tree.

**D-01 pin:** `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py
src/hayes_verify/aa4_git_object_provider.py` exits 0 -- no dependency added, no config changed, the
Phase 2 provider module untouched.

**`git for-each-ref | wc -l`:** **77** measured before Task 3's edits and **77** again after --
unchanged across the whole plan. No ref was created, moved, or deleted at any point.

**Ruff:** `./.venv/Scripts/python.exe -m ruff check tests/test_stream_portfolio_reader.py` and
`./.venv/Scripts/python.exe -m ruff check src/hayes_verify/stream_git_object_provider.py` both report
`All checks passed!` at every task boundary. Neither `ruff check --fix` nor a repo-wide `ruff check
src tests` was run at any point (T-1-11).

**Interpreter binding:** every command in this plan invoked `./.venv/Scripts/python.exe` explicitly;
no bare `python` was run (T-1-28).

**Protected-worktree baseline:** `git status --porcelain | wc -l` measured **255** before this
plan's first edit and **255** again after all three task commits (7 modified tracked, 248 untracked
Wave 2D paths) -- unchanged, matching every prior plan's own attestation in this phase.

## Known Stubs

None. Every test in `tests/test_stream_portfolio_reader.py` drives the real reader against the real
object store; no placeholder assertion, no hardcoded empty expected value.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, or file-access pattern beyond what
its own `<threat_model>` already registers (T-7-07, T-7-10, T-7-22, T-7-33, T-7-24, T-7-38, T-7-17,
T-7-48, T-7-49, T-7-27, T-7-13), all disposed above with named enforcing checks that now genuinely
exist in the tree, and all five required RED observations confirmed firing for the right reason
before being believed.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- ROADMAP criteria 1-3 (cardinality/addressing, live-object-store resolution, byte-faithful
  transcription, citation resolution) now each have a real, reader-level enforcing check, not merely
  an adapter-level or provider-level one.
- `read_blob_bytes_at` is available to any later plan needing a raw-bytes seam over a pinned commit
  and path, without going through `read_blob_at`'s hash/parse computation.
- No blockers. All targeted post-edit runs green (83 + 46 across the affected/adjacent surfaces),
  collection-only pass confirms 935 = 918 + 17 with zero drift elsewhere, protected-worktree baseline
  unchanged at 255, `git for-each-ref` count unchanged at 77.

## Self-Check

- FOUND: `tests/test_stream_portfolio_reader.py`
- FOUND: commit `21e5e2100b`
- FOUND: commit `f6e4d0e21c`
- FOUND: commit `7ebe2a5abc`

## Self-Check: PASSED

---
*Phase: 07-stream-evidence-readers*
*Completed: 2026-09-01*
