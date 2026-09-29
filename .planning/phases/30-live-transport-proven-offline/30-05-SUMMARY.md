---
phase: 30-live-transport-proven-offline
plan: 05
subsystem: infra
tags: [github-api, evidence-provenance, offline-replay, tdd, sha256]

# Dependency graph
requires:
  - phase: 30-live-transport-proven-offline (30-04)
    provides: demo1b_live_repository_evidence_provider.py, demo1b_live_platform_evidence_provider.py,
      demo1b_github_transport.py (30-01), tests/demo1b_recorded_github.py's RecordedFetch/RecordedOpener
provides:
  - RetainingFetch (src/hayes_verify/demo1b_retained_response_writer.py) -- wraps any Fetch so every
    raw response served is retained once, in order, with response-side-only provenance under the
    caller's run directory (TRANSPORT-06, retention half of TRANSPORT-04)
  - write_live_package -- writes the live assessment package only once it validates against
    demo1b_contracts.live_assessment_package_problems (Q8 write-side safeguard)
  - RetainedResponseReplay (src/hayes_verify/demo1b_retained_response_replay_provider.py) -- serves
    retained artifacts back as a Fetch-shaped, network-free callable, digest- and sequence-checked
    (Q8 replay-side safeguard)
  - SEC-23-01 pin at 42, with both modules named in new_since_phase_23 and in
    PHASE_30_MODULES_LANDED / _PHASE_30_MODULE_IMPORTS
affects: [30-06, 30-07, 30-08]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Confined-write discipline copied by pattern (never imported) from
      demo1a_assessment_package_writer.py: segment validation before any filesystem call,
      .parents-membership confinement (never a string prefix), exclusive-create (xb) instead of
      overwrite"
    - "A private '_joined_target' seam lets a test monkeypatch the unresolved-target builder to
      exercise PATH_OUTSIDE_ROOT deterministically, without needing a real escaping filesystem
      layout"
    - "Replay's whole import closure is stdlib and network-free by construction (no hayes_verify
      import at all); ReplayedResponse's fields are declared directly, pinned equal to
      TransportResponse._fields by a dedicated test rather than by inheritance"
    - "Weaken/restore RED evidence: for each of the five writer refusal codes and both replay
      integrity checks, the enforcing branch was disarmed with `if False:` (or an equivalent
      one-line change), its named test run to observe a genuine failure, then restored by hand
      with the Edit tool before the next check -- satisfying the plan's HARD ACCEPTANCE CONDITION
      that a module-absent ImportError is not acceptable RED evidence"

key-files:
  created:
    - src/hayes_verify/demo1b_retained_response_writer.py
    - src/hayes_verify/demo1b_retained_response_replay_provider.py
    - tests/test_demo1b_retained_response_writer.py
    - tests/test_demo1b_retained_response_replay_provider.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/test_demo1b_phase30_governance.py
    - .planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md

key-decisions:
  - "CAPABILITY_CONTROL_GATES entries for both modules use dotted names
    (RetainedResponseReplay.__call__, RetainedResponseReplay.unconsumed_artifact_ids) so the gate
    test's hasattr(module, capability.split('.')[0]) check resolves against the class, matching
    the established demo1a_platform_evidence_provider.py convention"
  - "Every retained-artifact position is consumed exactly once by RetainedResponseReplay.__call__,
    whatever that call's outcome (match, url mismatch, or tamper) -- never only on success -- so
    'each call serves the next artifact' holds literally and unconsumed_artifact_ids() names
    exactly what remains"

requirements-completed: [TRANSPORT-06, TRANSPORT-04]

# Metrics
duration: not tracked (single continuous session)
completed: 2026-09-29
---

# Phase 30 Plan 05: Retained-Response Writer and Replay Provider Summary

**RetainingFetch retains every live GitHub response with response-side-only provenance under the
run directory (TRANSPORT-06, TRANSPORT-04 retention half); RetainedResponseReplay serves those
retained artifacts back offline, digest- and sequence-checked, with no network capability at all,
proving the live seams rebuild byte-identical envelopes (Q8); SEC-23-01 pin 40 -> 42.**

## Performance

- **Tasks:** 3/3 completed
- **Files created:** 4 (two source modules, two test files)
- **Files modified:** 3 (SEC-23-01 pin, governance rows, RED/GREEN ledger)
- **Tests added:** 22 (13 writer + 9 replay)

## Accomplishments

- `RetainingFetch` wraps any `Fetch`; every raw response it serves is retained exactly once, in
  call order, as `RESP-NNNN.json` provenance (the exact nine-plus-artifact_id `PROVENANCE_FIELDS`
  key set) plus `RESP-NNNN.body` raw bytes, under `root/retained_responses/`, and returned
  unchanged (TRANSPORT-06).
- The provenance record is built only from the response object's own fields; a dedicated test
  drives both synthetic token shapes through overridden 401/403(remaining=0)/404 paths and sweeps
  every byte written under the run root for the token, `"Bearer"` and `"Authorization"`, with a
  positive control proving the sweep is not vacuous (TRANSPORT-04, retention half).
- Every write is confined by `.parents` membership, never a string prefix; a sibling directory
  whose name starts with the root's is refused, and the confinement mechanism is proven with a
  monkeypatched segment builder (`_joined_target`) rather than a contrived real escape.
- `write_live_package` refuses an invalid package (wrong `package_kind`, wrong `per_state_counts`
  tally) before writing anything, and writes canonical `json.dumps(..., indent=2,
  sort_keys=True) + "\n"` bytes for a valid one, recomputing the returned sha256 from those exact
  bytes.
- `RetainedResponseReplay` serves retained responses back in recorded order: an out-of-sequence
  request is `ReplayMismatch`, a tampered body is `RetainedArtifactTampered` (recomputed sha256,
  never trusted), an exhausted or unreadable/malformed set is classified, and every artifact
  position is consumed exactly once regardless of outcome.
- End-to-end proof: a `RetainingFetch` over the recorded corpus drives the repository provider
  (`("README.md", "docs/SECURITY.md")`) and the platform provider; a `RetainedResponseReplay` over
  the same run root then drives fresh instances of both providers, and both envelopes compare
  equal -- the live seams rebuild byte-identical results offline.
- Replay's whole import closure is stdlib and network-free by construction: no `hayes_verify`
  import at all, proven by an AST sweep of the module's own source, plus a real, under-netblock
  run that reaches no socket.
- SEC-23-01: both modules land in the same commit as the pin bump to 42, with governance rows
  (`_PHASE_30_MODULE_IMPORTS`, `PHASE_30_MODULES_LANDED`) and `_SANCTIONED_TEST_HELPER_IMPORTS`
  entries for both new test files.

## Test Names and Counts

`tests/test_demo1b_retained_response_writer.py` -- 13 collected, 13 passed:
`test_every_response_is_retained_with_its_provenance`,
`test_the_retaining_fetch_retains_once_per_call_in_order`,
`test_the_provenance_record_never_carries_the_request_or_a_token`,
`test_a_path_outside_the_root_is_refused`,
`test_a_malformed_segment_is_refused_before_any_filesystem_call`,
`test_a_linked_component_is_refused`, `test_an_existing_artifact_is_never_overwritten`,
`test_a_retention_failure_is_raised_never_silent`,
`test_the_confinement_uses_parents_membership_never_a_string_prefix`,
`test_write_live_package_refuses_an_invalid_package`,
`test_write_live_package_writes_canonical_bytes`,
`test_the_write_refusal_codes_are_the_pinned_tuple`,
`test_every_declared_capability_control_names_a_gate_that_exists`.

`tests/test_demo1b_retained_response_replay_provider.py` -- 9 collected, 9 passed:
`test_replay_serves_the_seams_byte_identically`,
`test_the_replayed_response_fields_equal_the_transport_response_fields`,
`test_replay_imports_no_network_capable_module_and_no_first_party_module`,
`test_replay_opens_no_socket_under_the_netblock`,
`test_a_url_out_of_sequence_is_a_replay_mismatch_error_never_a_raise`,
`test_a_tampered_body_is_refused_by_its_recorded_digest`,
`test_an_exhausted_or_missing_retained_set_is_classified`,
`test_every_retained_artifact_is_consumed_exactly_once`,
`test_every_declared_capability_control_names_a_gate_that_exists`.

## RED and GREEN Lines

Full detail, including every weaken/restore cycle, is in
`.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md` under
`## 30-05 Task 1 -- RED`/`GREEN` and `## 30-05 Task 2 -- RED`/`GREEN`. Condensed:

- **Task 1 first-draft run:** `13 passed in 0.43s` -- fully green, no organic bug. Per the plan's
  HARD ACCEPTANCE CONDITION, each of the five `WRITE_REFUSAL_CODES` was then disarmed one at a
  time and its named test run to a genuine failure, then restored:
  1. `PATH_SEGMENT_MALFORMED` -- `1 failed, 12 deselected in 0.21s`
  2. `PATH_OUTSIDE_ROOT` -- `2 failed, 11 deselected in 0.24s`
  3. `PATH_IS_LINK` -- `1 failed, 12 deselected in 0.32s`
  4. `ARTIFACT_ALREADY_EXISTS` -- `2 failed, 11 deselected in 0.41s`
  5. `LIVE_PACKAGE_INVALID` -- `1 failed, 12 deselected in 0.26s`
  Restored GREEN: `13 passed in 0.46s`.
- **Task 2 first-draft run:** `1 failed, 8 passed in 0.49s` -- a genuine organic bug (Rule 1):
  `CAPABILITY_CONTROL_GATES` named the bare method `unconsumed_artifact_ids`, which is not a
  module attribute; fixed to `"RetainedResponseReplay.unconsumed_artifact_ids"`. Re-run:
  `9 passed in 0.30s`. That bug covered only the gate plumbing, not either integrity check, so
  both were also disarmed and restored:
  1. Sequence check -- `1 failed, 8 deselected in 0.24s`
  2. Digest check -- `1 failed, 8 deselected in 0.27s`
  Restored GREEN (replay + writer): `22 passed in 0.44s`.
- **Full Task 2 verification set** (`replay + writer + governance`): `30 passed in 1.27s`
  (9 + 13 + 8). **`test_demo1a_profile_boundaries.py`:** `23 passed in 2.50s`.
- **Lint:** first pass found two style findings (`I001` import-sort in the writer module, `SIM102`
  nested-if in the replay test file), both fixed by hand with the Edit tool (never `--fix`); the
  re-run gave `All checks passed!`. Full six-file test set after the fix: `53 passed in 3.34s`.
  Line-length regression: `8 passed in 2.88s`.
- **Task 3 wave-5 sampling** (all `tests/test_demo1b_*.py` in one invocation): `93 passed in
  2.03s` (21 + 8 + 13 + 15 + 14 + 13 + 9). Every P30-H9 frozen-bytes command printed its
  pre-registered output (`EXIT=0`, `tests/test_demo1a_profile_boundaries.py`, `EXIT=0`, `EXIT=0`).

## SEC-23-01 Figures

- `len(outside)` was 40 before this plan, is **42** after (`demo1b_retained_response_writer.py`
  and `demo1b_retained_response_replay_provider.py` added to `new_since_phase_23`).
- `len(outside - new_since_phase_23)` stays `35` (the legacy floor, unchanged).
- `PHASE_30_MODULES_LANDED` (governance) now reads: `demo1b_github_transport.py`,
  `demo1b_live_target_resolution.py`, `demo1b_live_repository_evidence_provider.py`,
  `demo1b_live_platform_evidence_provider.py`, `demo1b_retained_response_writer.py`,
  `demo1b_retained_response_replay_provider.py`.

## Measured Rows (governance)

`_PHASE_30_MODULE_IMPORTS` additions:

```
"demo1b_retained_response_writer.py": {
    "plain": frozenset({"hashlib", "json", "re"}),
    "from": frozenset({"__future__", "pathlib", "typing", "hayes_verify"}),
    "hayes": {
        "demo1b_contracts": frozenset({"live_assessment_package_problems"}),
        "demo1b_github_transport": frozenset({"Fetch", "TransportResponse"}),
    },
},
"demo1b_retained_response_replay_provider.py": {
    "plain": frozenset({"hashlib", "json", "re"}),
    "from": frozenset({"__future__", "pathlib", "typing"}),
    "hayes": {},
},
```

`_SANCTIONED_TEST_HELPER_IMPORTS` additions: both new test files map to
`frozenset({"demo1b_recorded_github"})`.

## Task Commits

Each task was committed atomically:

1. **Task 1: The writer and its 13 tests** -- no commit (per the plan, Task 2 commits both
   modules together with the pin, since the SEC-23-01 count must be exact at the commit).
2. **Task 2: The replay provider and its 9 tests, the SEC-23-01 pin at 42, two governance rows,
   one commit** -- `f24b6bcb9d` (test)
3. **Task 3: Wave-5 frozen-bytes sampling** -- `426c41c2fa` (docs)

## Files Created/Modified

- `src/hayes_verify/demo1b_retained_response_writer.py` -- `RetainingFetch`, `retain_response`,
  `write_live_package`, confined writes (`_confined_target`, `_write_new_file`,
  `_segment_is_malformed`, `_joined_target`)
- `src/hayes_verify/demo1b_retained_response_replay_provider.py` -- `RetainedResponseReplay`,
  `ReplayedResponse`, `unconsumed_artifact_ids`
- `tests/test_demo1b_retained_response_writer.py` -- 13 tests
- `tests/test_demo1b_retained_response_replay_provider.py` -- 9 tests
- `tests/test_demo1a_profile_boundaries.py` -- D30-06 pin 40 -> 42
- `tests/test_demo1b_phase30_governance.py` -- `PHASE_30_MODULES_LANDED`,
  `_PHASE_30_MODULE_IMPORTS`, `_SANCTIONED_TEST_HELPER_IMPORTS` rows for both modules
- `.planning/phases/30-live-transport-proven-offline/30-RED-OBSERVATIONS.md` -- RED/GREEN ledger
  for all three tasks

## Decisions Made

- Dotted `CAPABILITY_CONTROL_GATES` capability names (`RetainedResponseReplay.__call__`,
  `RetainedResponseReplay.unconsumed_artifact_ids`) so the existing gate-test convention
  (`hasattr(module, capability.split(".")[0])`) resolves correctly against class attributes, not
  just module-level functions -- matching `demo1a_platform_evidence_provider.py`'s own precedent.
- `RetainedResponseReplay.__call__` advances its internal position on every call, including a url
  mismatch or a digest mismatch, so "each call serves the next artifact" and
  `unconsumed_artifact_ids()` are both literal, not approximate.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Fixed a stale `CAPABILITY_CONTROL_GATES` entry in the replay provider**
- **Found during:** Task 2, first real test run
- **Issue:** `CAPABILITY_CONTROL_GATES` declared the bare name `"unconsumed_artifact_ids"`, but it
  is a method of `RetainedResponseReplay`, not a module-level attribute; `hasattr(module,
  capability.split(".")[0])` returned `False`.
- **Fix:** Renamed the entry to `"RetainedResponseReplay.unconsumed_artifact_ids"`.
- **Files modified:** `src/hayes_verify/demo1b_retained_response_replay_provider.py`
- **Verification:** `9 passed in 0.30s` (re-run after the fix); recorded in the ledger.
- **Committed in:** `f24b6bcb9d` (Task 2 commit)

**2. [Rule 1 - Style] Two ruff findings fixed by hand (never `--fix`, P30-H4)**
- **Found during:** Task 2, pre-commit lint pass
- **Issue:** `I001` (the writer's two `from hayes_verify import ...` lines un-sorted as two
  separate statements) and `SIM102` (a nested `if` in the replay test file's AST-root walk).
- **Fix:** Combined the writer's import into one `from hayes_verify import demo1b_contracts,
  demo1b_github_transport` line; collapsed the test file's nested `if` into `elif isinstance(node,
  ast.ImportFrom) and node.module:`.
- **Files modified:** `src/hayes_verify/demo1b_retained_response_writer.py`,
  `tests/test_demo1b_retained_response_replay_provider.py`
- **Verification:** `./.venv/Scripts/python.exe -m ruff check <six files>` -> `All checks
  passed!`; full test set re-run to `53 passed in 3.34s`.
- **Committed in:** `f24b6bcb9d` (Task 2 commit)

---

**Total deviations:** 2 auto-fixed (both Rule 1 -- one genuine bug, one lint-style fix).
**Impact on plan:** Neither changed the pre-registered public shape or test names; no scope creep.

## Issues Encountered

None beyond the two auto-fixed items above. One transient shell error (`fatal error - add_item
... errno 1`, exit 5) occurred on a single `pytest` invocation during Task 2's verification and
was re-run per the project's documented transient-error handling; the re-run succeeded cleanly.

## Known Stubs

None. Both modules are fully wired: `RetainingFetch`/`write_live_package` write real bytes under
a caller-supplied root, and `RetainedResponseReplay` reads them back for real; no hardcoded empty
value, placeholder text, or unwired data source was introduced.

## User Setup Required

None -- no external service configuration required. (This plan builds only offline, fixture-driven
code; no live GitHub credential or network access is used or required by anything committed here.)

## Threat Flags

None. Both new modules' network surface, filesystem-write surface, and import closure are exactly
what this plan's `<threat_model>` (T-30-46 through T-30-54) already names and mitigates; no new
endpoint, auth path, file-access pattern, or schema-adjacent trust boundary was introduced beyond
what those rows cover.

## Next Phase Readiness

- `RetainingFetch` and `RetainedResponseReplay` are both available for 30-06's
  `demo1b_evidence_acquisition.py` (the sixth pre-registered module, pin 43) to compose the full
  live-acquisition orchestration and its offline replay proof.
- SEC-23-01 sits at 42 with the legacy floor unchanged at 35; the next module lands with the pin
  at 43 per 30-01's P30-H15 table.
- No blockers. Nothing under `evidence/` was touched; no live run, live evidence acquisition, or
  network access occurred at any point in this plan, consistent with CLAUDE.md's Scope section.

---
*Phase: 30-live-transport-proven-offline*
*Completed: 2026-09-29*
