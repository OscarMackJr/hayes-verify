---
phase: 07-stream-evidence-readers
plan: 02
subsystem: evidence-readers
tags: [git-object-provider, subprocess-confinement, oid-validation, D7-10, D7-02, D7-17]

requires:
  - phase: 07-stream-evidence-readers plan 01
    provides: schemas/stream_portfolio_envelope.schema.json, schemas/stream_manifest.json
provides:
  - src/hayes_verify/stream_git_object_provider.py (the single impure module for Phase 7-9: OID resolution, blob reads, hash computation, anchor status)
  - tests/test_stream_git_object_provider.py (capability-boundary gates: verb allowlist, OID guard, environment allowlist, config-override pin, no-memoization, manifest non-vacuity)
affects: [phase 07 plans 03-10 (every adapter and reader wires against this provider)]

tech-stack:
  added: []
  patterns:
    - "D2-07/D7-10 impure-provider-plus-pure-adapter split, copied verbatim from aa4_git_object_provider.py's three capability controls"
    - "OID guard (_require_object_name against ^[0-9a-f]{4,40}$) as a new capability-boundary control, raised before subprocess.run, caught at the D-05 classify seam"
    - "Zero-argument Protocol / construction-time-binding provider shape (StreamObjectSnapshotProvider)"

key-files:
  created:
    - src/hayes_verify/stream_git_object_provider.py
    - tests/test_stream_git_object_provider.py
  modified: []

key-decisions:
  - "ALLOWED_GIT_VERBS widened to four verbs (adds for-each-ref, merge-base; drops status) as a deliberate, individually-justified widening, not a silent copy of the Phase 2 three-verb tuple (D7-10, Pitfall 4)"
  - "worktree deliberately never admitted to the allowlist; anchoring_worktree identity stays pinned in schemas/stream_manifest.json rather than derived, per the manifest's own note"
  - "read_object_bytes falls back to cat-file -p only when object_type could not be resolved, since cat-file requires a <type> argument for a direct content read"

requirements-completed: [ADAPT-01, REF-01]

duration: 45min
completed: 2026-09-01
---

# Phase 7 Plan 02: Impure Stream Git Object Provider Summary

**A new sibling git-object provider carrying a deliberately widened four-verb read-only allowlist
(adds `for-each-ref`/`merge-base`, drops `status`) plus a new OID-validation capability boundary,
both observed failing against real, unmitigated code before being believed.**

## Performance

- **Duration:** ~45 min
- **Tasks:** 2
- **Files modified:** 2 (both created)

## Accomplishments

- `src/hayes_verify/stream_git_object_provider.py` created: `resolve_object`, `read_blob_at`,
  `read_object_bytes`, `anchor_status`, `repository_root_confirmed`, and
  `StreamObjectSnapshotProvider` — all classify-never-raise (D-05) except the two capability-
  boundary exceptions (`UnsupportedGitVerbError`, `MalformedObjectNameError`).
- `src/hayes_verify/aa4_git_object_provider.py` stays byte-unchanged (D7-10), confirmed by
  `git diff --quiet` both before this plan's edits and after its final commit.
- 29 capability-boundary tests, all passing, well above the plan's 24-test floor.
- Both refusal gates (the OID guard and the `status`-drop) were independently demonstrated RED
  against real unmitigated code, not merely written and trusted.

## Task Commits

1. **Task 1: Author the impure stream git object provider** - `c94d734eec` (feat)
2. **Task 2: Gate the capability boundary** - `8802c49368` (test)

_No plan-metadata commit yet — recorded at end of this session per the standard final-commit step._

## Files Created/Modified

- `src/hayes_verify/stream_git_object_provider.py` — the one new impure module: four-verb
  allowlist, OID guard, environment allowlist, config-override pin, `resolve_object`/
  `read_blob_at`/`read_object_bytes`/`anchor_status`, `StreamObjectSnapshotProvider`
- `tests/test_stream_git_object_provider.py` — capability-boundary gate suite (29 tests)

## Decisions Made

- **Verb allowlist widening documented as its own deliberate act, not a silent copy.** The module
  docstring and threat model both name `for-each-ref`/`merge-base` as additions and `status` as a
  drop, each with its own one-sentence read-only/attack-surface justification, matching
  RESEARCH.md Pitfall 4's instruction not to reuse the Phase 2 tuple silently.
- **`worktree` never admitted.** `anchoring_worktree` stays a pinned field in
  `schemas/stream_manifest.json`, not a derived one — the same "bound the verb, not the
  capability" argument the Phase 2 module's own docstring makes about `status`/`core.fsmonitor`.
- **`read_object_bytes`'s content read uses the resolved `object_type` as the `cat-file` type
  argument**, falling back to `cat-file -p` only if type resolution itself failed — `cat-file`
  requires an explicit type or `-p`/`-e`/`-t`/`-s`, unlike `read_blob_at`'s `<commit>:<path>`
  spec form which always addresses a blob.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Docstring's illustrative comparison for the dropped `status` verb tripped
the plan's own literal-absence acceptance criterion**
- **Found during:** Task 1's own verification step (`grep -v '^#' ... | grep -c '"status"'`
  expected to print `0`).
- **Issue:** The first draft's docstring quoted the Phase 2 module's own verb tuple literally as
  `` `{"cat-file", "rev-parse", "status"}` ``, which matched the acceptance criterion's
  double-quoted `"status"` substring check — even though this was prose describing the *prior*
  module's tuple, not this module's own allowlist silently carrying the dropped verb.
- **Fix:** Rewrote the comparison to describe the Phase 2 tuple by structure ("a three-element
  tuple... and the dirty-check verb this module drops") rather than by literal quoted-set
  notation, preserving the full rationale without the offending literal.
- **Files modified:** `src/hayes_verify/stream_git_object_provider.py` (prior to its Task 1
  commit — no separate commit needed).
- **Commit:** `c94d734eec`.

**2. [Rule 1 - Bug] Nested `if` in `StreamObjectSnapshotProvider.__call__` failed ruff SIM102**
- **Found during:** Task 1's own ruff verification step.
- **Issue:** `if resolution_state == "RESOLVED": if object_type == "blob": ...` is flagged by
  ruff's SIM102 as combinable.
- **Fix:** Combined into a single `if ... and ...` condition, matching the project's existing
  lint-clean convention; behavior unchanged.
- **Files modified:** `src/hayes_verify/stream_git_object_provider.py` (prior to its Task 1
  commit — no separate commit needed).
- **Commit:** `c94d734eec`.

---

**Total deviations:** 2 auto-fixed (both Rule 1, both self-caught during the task's own
verification step, both landed before that task's own commit).
**Impact on plan:** Neither changes behavior or scope. No architectural changes, no package
installs, no auth gates encountered.

## Issues Encountered

None beyond the two auto-fixed items above.

## RED Observations (ROADMAP criterion 3 / CLAUDE.md's "observed red before believed")

**1. The OID guard, demonstrated RED against `resolve_object` with the guard call temporarily
removed** (not merely against `_require_object_name` in isolation — the plan requires the removal
site to be *inside* `resolve_object`):

- The `_require_object_name(requested)` call and its `except MalformedObjectNameError` branch
  were commented out inside `resolve_object`.
- `tests/test_stream_git_object_provider.py::test_resolve_object_classifies_a_malformed_name_never_raises[--upload-pack=x]`
  was run in isolation and observed to **fail**: `AssertionError: assert 'NOT_FOUND' ==
  'MALFORMED'`. Without the guard, the leading-dash citation was silently reclassified as
  "not found" rather than flagged malformed.
- **The actual git exit code measured for the leading-dash input in this unguarded state:**
  `git rev-parse "--disambiguate=--upload-pack=x"` exits **0** with **no stdout lines** (`match_count
  == 0`), which is *why* the unguarded path yields `NOT_FOUND` rather than crashing outright.
  This is a materially more precise finding than RESEARCH.md's cited illustrative measurement
  (`git cat-file -t "--upload-pack=x"` exits 129, `error: unknown option`) — that exit-129 shape is
  real and was independently re-measured this session (recorded below), but it applies to a
  positional argument passed to `cat-file`, not to a value embedded in `rev-parse
  --disambiguate=<value>`'s single-flag form, which git's parser accepts as a (non-matching)
  disambiguation string rather than a separate option. Both are genuine defects the guard closes:
  one path would crash with the wrong reason-code shape, the other would silently misclassify
  malformed input as an ordinary not-found citation. Restored the guard immediately after
  observing the failure; `git diff --quiet -- src/hayes_verify/stream_git_object_provider.py`
  against the Task 1 commit confirmed exact restoration.
- Independently re-confirmed the exit-129 shape this session: `git cat-file -t "--upload-pack=x"`
  → exit **129**, `error: unknown option \`upload-pack=x'`.

**2. The `status`-verb drop, demonstrated RED against a scratch-widened allowlist:**

- `ALLOWED_GIT_VERBS` was temporarily widened in place to include `"status"` alongside the four
  real verbs.
- `tests/test_stream_git_object_provider.py::test_verb_allowlist_refuses_mutating_verbs[status]`
  was run in isolation and observed to **fail**: the monkeypatched `subprocess.run` sentinel
  fired (`Failed: subprocess.run must not be invoked for a refused verb: status`), proving the
  test would not pass vacuously if `status` were ever silently re-admitted.
- Restored the allowlist immediately after; `git diff --quiet -- src/hayes_verify/stream_git_object_provider.py`
  against the Task 1 commit confirmed exact restoration.

## Verification Performed

**Full-suite baseline, re-measured before editing:** 787 passed, 0 failed (matching 07-01's
own post-plan count exactly — no drift). **After both tasks:** 816 passed, 0 failed
(787 + 29 new).

**Task-scoped runs:**
- `tests/test_stream_git_object_provider.py -x` → 29 passed (floor was 24; the two malformed-name
  parametrized tests — one asserting the raise, one asserting the classify-not-raise seam — plus
  the ten-verb refusal parametrize contribute the bulk of the excess over the floor).
- `tests/test_aa4_git_object_provider.py tests/test_aa4_suite_structural_map.py
  tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py -x` → 69 passed, confirming the two
  new `stream_*`-stemmed files were not silently absorbed into Phase 5's closed golden artifacts
  (T-7-13) and that the Phase 2 fixture suite itself is unaffected.

**Acceptance-criteria commands, all re-run and confirmed passing:**
- `resolve_object('c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b', ...)` → `RESOLVED`, `object_type ==
  'commit'`.
- `resolve_object('--upload-pack=x', ...)` → `MALFORMED`.
- `resolve_object('0000', ...)` → `AMBIGUOUS`, **`match_count == 17`** (17 objects in this
  repository's store currently share the `0000` prefix).
- `read_object_bytes('19dea0ade119f5ae04f29240300bd2177493f38b', ...)['sha256']` →
  `cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb76` — matches RB6G18's own
  `published_closure.raw_git_blob_sha256` field exactly (D7-14's hash-identity claim, proven
  again against this module's own implementation, not merely the research proof-of-concept).
- `anchor_status('b51c050f639b1c8dfe9440296021b928f6f8aec6', ...)` → `reachable_from_ref == False`,
  `is_ancestor_of_head == False` — confirms D7-02's measured claim holds through this module's own
  `for-each-ref`/`merge-base` implementation.

**Byte-unchanged attestation (D7-10):** `git diff --quiet -- src/hayes_verify/aa4_git_object_provider.py`
exits 0. `git diff --quiet -- src/hayes_verify/aa4_git_object_provider.py
tests/test_aa4_git_object_provider.py` exits 0 (both, together). Confirmed both before this
plan's first edit and after its final commit — the Phase 2 module and its four dependent gates
are untouched.

**D-01 pin:** `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0 — no
dependency added, no config changed.

**Protected-worktree baseline:** `git status --porcelain | wc -l` measured **255** both before
this plan's first edit and after its final commit (7 modified tracked, 248 untracked Wave 2D
paths) — unchanged by this plan's two new, now-committed files, which contribute nothing to
either count once committed. Matches the count STATE.md's most recent entries record as the
protected baseline.

**No `"status"` literal present:** `grep -v '^#' src/hayes_verify/stream_git_object_provider.py |
grep -c '"status"'` → `0`.

**Ruff:** `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/stream_git_object_provider.py`
and the same command against `tests/test_stream_git_object_provider.py` both report `All checks
passed!`. Neither `ruff check --fix` nor a repo-wide `ruff check src tests` was run at any point
(T-1-11).

## Known Stubs

None. Both new files are complete, working implementations; no placeholder values, no stub data
paths. The real-git decoy-repository confinement gates
(`test_ambient_git_dir_cannot_redirect_the_stream_read`,
`test_injected_fsmonitor_config_cannot_execute_a_program`,
`test_confinement_failure_yields_a_governed_read_never_a_payload`) are explicitly deferred to
plan 07-03 by this plan's own design (D7-18/Pitfall 3) — not a stub, a scoped hand-off already
named in this module's own docstring and in the plan's task text.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, or file-access pattern beyond what
its own `<threat_model>` already registers (T-7-01, T-7-02, T-7-17, T-7-11, T-7-28, T-7-29,
T-7-30, T-7-10, T-7-31, T-7-13, T-7-12), all of which are disposed above with named enforcing
checks that now genuinely exist in the tree.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- `src/hayes_verify/stream_git_object_provider.py`'s public contract (`resolve_object`,
  `read_blob_at`, `read_object_bytes`, `anchor_status`, `StreamObjectSnapshotProvider`) is ready
  for plans 07-04 through 07-08's three pure adapters to wire against via an injected Protocol.
- Plan 07-03's real-git decoy-repository confinement gates
  (`test_ambient_git_dir_cannot_redirect_the_stream_read`,
  `test_injected_fsmonitor_config_cannot_execute_a_program`,
  `test_confinement_failure_yields_a_governed_read_never_a_payload`) are the one piece of this
  module's own fixture suite still outstanding, already named and scoped in this module's
  docstring.
- No blockers. Full suite green at 816, 0 failed, 0 skipped.

## Self-Check

- FOUND: `src/hayes_verify/stream_git_object_provider.py`
- FOUND: `tests/test_stream_git_object_provider.py`
- FOUND: commit `c94d734eec`
- FOUND: commit `8802c49368`

## Self-Check: PASSED

---
*Phase: 07-stream-evidence-readers*
*Completed: 2026-09-01*
