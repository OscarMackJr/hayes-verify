---
phase: 07-stream-evidence-readers
plan: 06
subsystem: evidence-readers
tags: [pure-adapter, PORT_CPP3, ADAPT-05, REF-01, D7-01, D7-11, D7-13, D7-16, D7-17, read-dont-recompute]

requires:
  - phase: 07-stream-evidence-readers plan 01
    provides: schemas/stream_portfolio_envelope.schema.json, schemas/stream_manifest.json
  - phase: 07-stream-evidence-readers plan 02
    provides: src/hayes_verify/stream_git_object_provider.py (StreamObjectSnapshotProvider)
  - phase: 07-stream-evidence-readers plan 03
    provides: tests/test_stream_phase_governance.py (the phase's own governance surface, extended by this plan)
  - phase: 07-stream-evidence-readers plan 05
    provides: src/hayes_verify/stream_adapter_ruby.py (the citation-resolving adapter shape this plan adapts)
provides:
  - src/hayes_verify/stream_adapter_cpp3.py (the C++ stream adapter -- pure decision module, seven citations, six abbreviation expansions, citation-set divergence gate, aggregate-only transcription)
  - tests/test_stream_adapter_cpp3.py (ADAPT-05's behaviour gates, the citation-set-diverged negative control, and the internal-consistency negative control -- 22 tests)
  - tests/test_stream_phase_governance.py extended (the CPP3 approver-identifier absence gate, T-7-18)
affects: [phase 07 plans 07-07 (adds the continuous purity/non-import gates forward-cited here), 07-08/07-09/07-10 (wire this adapter into the reader), Phase 8's IDENT-02/IDENT-03 gates]

tech-stack:
  added: []
  patterns:
    - "PORT_CPP3_-namespaced ten-code reason vocabulary with no hash-mismatch code at all -- CPP3's record states no sha256 for anything it cites, so declaring one would describe a capability this stream does not have"
    - "PORT_CPP3_CITATION_SET_DIVERGED makes ADAPT-05's negative clause ('does not imply persistent control evidence the demonstration deliberately did not retain') positive and bounded: declared_fields is derived from the parsed record's own review_git_blob_oid plus required_evidence_commits keys, pinned_fields is read from the snapshot's own citations, and any symmetric difference fails closed with the differing field named in the reason's detail"
    - "Every citation's stated_sha256/computed_sha256/hash_verified is forced to None in the envelope regardless of what the provider computed -- honest absence of a claim never made, unlike the Ruby adapter's real hash verification"
    - "CITATIONS declared as a literal Final constant duplicating schemas/stream_manifest.json's cpp3 entry, mirroring plan 07-04/07-05's PINNED_COMMIT/ARTIFACT_PATHS precedent, cross-checked by test_module_constants_match_the_manifest_pinned_values"
    - "The citation-set divergence check is guarded on the record having parsed at all (isinstance(primary_record, dict)) so it never fires ahead of the more specific RECORD_ABSENT_AT_PINNED_COMMIT/RECORD_MALFORMED causes"
    - "T-7-18's approver-identifier absence gate assembles its scanned domain token from module-level string fragments at call time (mirroring test_aa4_suite_lint.py's _assemble_directive and test_aa4_suite_credential_sweep.py's _control_as_embedded_in_source), so the gate's own file -- which legitimately participates in the surface it sweeps -- never contains a contiguous match for what it scans for"

key-files:
  created:
    - src/hayes_verify/stream_adapter_cpp3.py
    - tests/test_stream_adapter_cpp3.py
  modified:
    - tests/test_stream_phase_governance.py

key-decisions:
  - "declared_fields is computed as the literal set {\"review_git_blob_oid\"} unioned with one 'required_evidence_commits.<key>' entry per key actually present in the parsed record's required_evidence_commits object -- per this plan's own interfaces block, review_git_blob_oid contributes unconditionally rather than being guarded by its own presence check, since the citation-set derivation rule and the recorded-state-field-absence rule are deliberately separate concerns."
  - "pinned_fields is read from the injected snapshot's own citations array (what the seam actually handed the adapter), never from the module's own CITATIONS constant -- so the divergence check compares two independently-sourced views of the same claim (the record's declaration vs. what was actually resolved), which is what makes a drift in either direction detectable rather than definitionally impossible."
  - "The divergence reason's detail carries declared_only/manifest_only as sorted lists via the shared _record() accumulator, which appends per-call values onto a list -- so the detail actually holds a one-element list of a list (e.g. declared_only: [[\"required_evidence_commits.<key>\"]]). Both new tests assert containment (`any(... in entry for entry in declared_only)`) rather than a flat-list equality, matching this accumulator's existing multi-contributor shape rather than special-casing this one code."
  - "T-7-18's sweep surface is _derive_phase_seven_surface() (imported, not re-derived) plus a glob over .planning/phases/07-stream-evidence-readers/*.md plus the two schemas/stream_*.json files named explicitly (not globbed), since schemas/ carries no aa4_*/stream_* sweep precedent anywhere else in this repository and an unreviewed glob there could silently absorb a future unrelated schemas/stream_* file."

requirements-completed: [ADAPT-05]

duration: 65min
completed: 2026-09-01
---

# Phase 7 Plan 06: The C++ (CPP3) Stream Adapter Summary

**The CPP3 stream adapter reports the CPP3 closeout state from `b51c050f63` -- 22 active controls, 0
failures, 0 persistent control results, transcribed intact from seven named fields -- resolves all
seven of the record's declared citations (including all six abbreviated `required_evidence_commits`
values expanding to exactly one object each), declares no hash-integrity reason code at all (CPP3
states no hash for anything it cites), and fails closed with a new `PORT_CPP3_CITATION_SET_DIVERGED`
code the instant the record's declared citation set and the pinned manifest's citation set disagree
in either direction -- with both that divergence guard and the internal-consistency guard observed
genuinely RED before being believed, and a third RED observation proving the new approver-identifier
absence gate's detector actually fires.**

**Note on requirements:** per this plan's own frontmatter and the orchestrator's bookkeeping rule,
`ADAPT-05` and `REF-01` are requirements this plan *contributes to*, not ones it completes. `REF-01`
is also carried by plans 01, 02, 03, 05, 08, 09 and 10. `REQUIREMENTS.md` is left untouched (no `[x]`
marks); completion is settled at phase verification once every contributing plan has landed.

## Performance

- **Duration:** ~65 min
- **Tasks:** 3
- **Files created:** 2, files modified: 1

## Accomplishments

- `src/hayes_verify/stream_adapter_cpp3.py` created: a pure decision module whose transitive import
  closure is exactly `{__future__, typing}` (`assert_pure` verbatim), declaring ten `PORT_CPP3_`
  reason codes with a frozen precedence tuple (no hash-mismatch code), transcribing seven named
  fields, resolving seven in-record citations (six abbreviated, one full), and deriving a
  record-declared-vs-manifest-pinned citation-set divergence check -- with no comparison,
  arithmetic, or internal-consistency assertion against `active_controls`/`expected_records`/
  `observed_records`/`failure_count`/`all_pass` (D7-13).
- `tests/test_stream_adapter_cpp3.py` created: 22 tests, 9 driven by the real
  `StreamObjectSnapshotProvider` against the live object store (no monkeypatch) and 13 driven by
  hand-built snapshot dicts (one per `PORT_CPP3_` code, with two dedicated tests for the divergence
  code's two directions), plus a manifest cross-check and a precedence-set self-check.
- `tests/test_stream_phase_governance.py` extended with
  `test_no_phase_seven_file_carries_the_cpp3_approver_identifier` (T-7-18), its sweep-surface
  derivation, and a mandatory non-vacuity control proving the assembled domain-token detector fires.
- The citation-set-divergence negative control (D7-01/T-7-42) was observed genuinely RED against a
  deliberately weakened variant of the adapter that drops the `review_git_blob_oid` citation from
  the output array, before the module was restored exactly and the guard test believed.
- The internal-consistency negative control (D7-13) was observed genuinely RED against a
  deliberately added `expected_records != observed_records` check, before the module was restored
  exactly.
- The approver-identifier absence gate's detector was observed genuinely RED against a real
  scratch offender file (`src/hayes_verify/stream_scratch_control.py`), which the gate correctly
  named, before the scratch file was deleted and its absence confirmed with `git status --porcelain`.

## Task Commits

1. **Task 1: Author the C++ stream adapter** - `2b974c8090` (feat)
2. **Task 2: Gate ADAPT-05 and the persistent-evidence boundary** - `d0676a9696` (test)
3. **Task 3: Add the approver-identifier absence gate to the phase governance file** - `ffdad85365` (test)

## Files Created

- `src/hayes_verify/stream_adapter_cpp3.py` -- `build_cpp3_stream_envelope`, ten `PORT_CPP3_` reason
  constants, `PRIMARY_REASON_PRECEDENCE`, `RECORDED_STATE_SOURCES`, `PINNED_COMMIT`,
  `ARTIFACT_PATHS`, `CITATIONS`, `StreamSnapshotSeam` Protocol
- `tests/test_stream_adapter_cpp3.py` -- positive-path tests against the real provider, ten
  one-per-code BLOCKED tests (two of them for the divergence code's two directions), a manifest
  cross-check test, and a precedence-set self-check

## Files Modified

- `tests/test_stream_phase_governance.py` -- added the T-7-18 approver-identifier absence gate:
  `_assemble_approver_domain_token`, `_derive_approver_sweep_surface`,
  `test_the_approver_sweep_surface_is_not_vacuous`,
  `test_the_assembled_domain_token_detector_can_actually_fire`, and
  `test_no_phase_seven_file_carries_the_cpp3_approver_identifier`

## Decisions Made

See frontmatter `key-decisions`. The two worth restating in prose:

- **The citation-set divergence check compares two independently-sourced views of the same claim.**
  `declared_fields` comes from the parsed record itself (what CPP3 says it requires); `pinned_fields`
  comes from the snapshot's own `citations` array (what the manifest actually pinned and the
  provider actually resolved). Deriving both from the *same* source would make a real drift
  structurally undetectable; keeping them independently sourced is what makes
  `PORT_CPP3_CITATION_SET_DIVERGED` a real gate rather than a tautology.
- **The domain-token detector is assembled from fragments, never written whole**, for the same
  reason `tests/test_aa4_suite_lint.py`'s `_assemble_directive` and
  `tests/test_aa4_suite_credential_sweep.py`'s `_control_as_embedded_in_source` do it: this file's
  stem (`test_stream_phase_governance`) starts with `test_stream_`, so it is itself a member of the
  surface `_derive_phase_seven_surface()` returns, and a contiguous literal of what it scans for
  would make it its own first offender.

## Deviations from Plan

None. All three tasks executed exactly as written; no bugs found, no missing critical
functionality, no blocking issues, no architectural changes, no package installs, no auth gates.

## Issues Encountered

None.

## RED Observations (this plan's three required non-vacuity demonstrations)

### 1. `test_the_citation_set_is_exactly_what_the_record_declares`

A single guard was added via `Edit` to the citation-processing loop in
`src/hayes_verify/stream_adapter_cpp3.py`, dropping the `review_git_blob_oid` citation from the
output array entirely:

```python
for citation in citations_snapshot:
    if not isinstance(citation, dict):
        continue
    # TEMP-RED-OBSERVATION: deliberately drop the review_git_blob_oid citation entirely.
    if citation.get("cited_by_field") == "review_git_blob_oid":
        continue
    ...
```

Run in isolation (`-v`), the test **failed**, naming the dropped field:

```
AssertionError: assert {'required_ev...f_acceptance'} == {'required_ev...eptance', ...}

Extra items in the right set:
'review_git_blob_oid'
```

The guard was removed immediately after via a second `Edit`; `git diff --quiet -- src/hayes_verify/stream_adapter_cpp3.py`
confirmed exact restoration against the committed Task 1 state before Task 2's commit was made.

### 2. `test_the_adapter_does_not_assert_internal_consistency`

A deliberate internal-consistency check was added via `Edit` right after the recorded-state
transcription section:

```python
# TEMP-RED-OBSERVATION: deliberately assert internal consistency of the record's own numbers.
if isinstance(primary_record, dict):
    _agg = primary_record.get("accepted_aggregate_result")
    if isinstance(_agg, dict) and _agg.get("expected_records") != _agg.get("observed_records"):
        _record(codes, detail_by_code, PORT_CPP3_RECORDED_STATE_FIELD_ABSENT, temp_check=True)
```

Run in isolation (`-v`), the test **failed** on `read_state`:

```
AssertionError: assert 'BLOCKED' == 'RESOLVED'

- RESOLVED
+ BLOCKED
```

The check was removed immediately after via a second `Edit`; `git diff --quiet -- src/hayes_verify/stream_adapter_cpp3.py`
confirmed exact restoration before Task 2's commit was made.

### 3. `test_no_phase_seven_file_carries_the_cpp3_approver_identifier`

A scratch file `src/hayes_verify/stream_scratch_control.py` was written (never staged, never
committed) containing the assembled domain token as a contiguous literal in its own docstring. Run
in isolation (`-v`), the gate **failed**, naming the scratch file:

```
AssertionError: phase-seven files carrying the CPP3 approver's personal-identifier domain:
{'src/hayes_verify/stream_scratch_control.py': 1}
```

The scratch file was deleted immediately after; `git status --porcelain -- src/hayes_verify/stream_scratch_control.py`
produced empty output, confirming it left no trace before Task 3's commit was made.

## Verification Performed

**Full-suite baseline, re-measured before editing:** 886 passed, 0 failed, 0 skipped (matching
07-05's own post-plan count exactly). **After all three tasks:** **911 passed, 0 failed, 0 skipped**
(886 + 22 from the new adapter test file + 3 from the governance file's own net addition).

**Task-scoped runs, all confirmed passing:**
- `tests/test_stream_adapter_cpp3.py -x` -> **22 passed** (floor was 20).
- `tests/test_stream_adapter_cpp3.py tests/test_stream_phase_governance.py -x` -> **27 passed**
  (floor was 23).
- `tests/test_aa4_suite_structural_map.py tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py tests/test_aa4_suite_credential_sweep.py -x`
  -> **75 passed** (unaffected by the new files, per the D5-16 naming discipline this plan's
  filenames were chosen against).

**Acceptance-criteria commands, all confirmed:**
- `assert_pure(Path('src/hayes_verify/stream_adapter_cpp3.py'), 'hayes_verify.stream_adapter_cpp3')`
  prints `pure`.
- `PRIMARY_REASON_PRECEDENCE` has length `10`, all entries `PORT_CPP3_`-prefixed, and
  `PORT_CPP3_CITED_HASH_MISMATCH` is absent: `10 True False`.
- `grep -v '^#' src/hayes_verify/stream_adapter_cpp3.py | grep -c "PORT_AA4_\|PORT_RB_"` prints `0`.
- `grep -v '^#' src/hayes_verify/stream_adapter_cpp3.py | grep -c "stream_git_object_provider"`
  prints `0`.
- `grep -ic "twgglobal" src/hayes_verify/stream_adapter_cpp3.py` and the same command against
  `tests/test_stream_adapter_cpp3.py` both print `0`.
- All ten `PORT_CPP3_` codes confirmed by inspection
  (`test_all_ten_reason_codes_are_named_in_this_file`) to appear in a positive `==` equality
  assertion somewhere in `tests/test_stream_adapter_cpp3.py`, never only inside a negated one.

**The seven citations and six abbreviation expansions, measured against the real object store:**

| `cited_by_field` | `object_name` | `object_type` | `resolution_state` |
|---|---|---|---|
| `review_git_blob_oid` | `1dec42d374b48f81c0922cf2eb05290f43fe4291` | `blob` | `RESOLVED` |
| `required_evidence_commits.controlled_evaluator_host_certification` | `19bf5b699a2c85ed001672829dfdf56dc02f6c04` | `commit` | `RESOLVED` |
| `required_evidence_commits.controlled_evaluator_execution_certification` | `7f857e512df684ac7966c9feab9655e10efa1580` | `commit` | `RESOLVED` |
| `required_evidence_commits.demonstration_execution_authorization` | `4de18ccf11bcb04ffdec815cc78f8c8b213c6584` | `commit` | `RESOLVED` |
| `required_evidence_commits.demonstration_attestation` | `b26268e7729a0afac5fbe602f58a93d276e0cf62` | `commit` | `RESOLVED` |
| `required_evidence_commits.demonstration_certification` | `0a08693442c2891275b1e85d7ba2e134f47780ca` | `commit` | `RESOLVED` |
| `required_evidence_commits.demonstration_handoff_acceptance` | `a6e9f0fb2bfc5941697892e7d5407bc34da2e73e` | `commit` | `RESOLVED` |

All six abbreviated forms disambiguate to exactly one object each (`match_count == 1`), matching
07-01's D7-17 measurement exactly.

**D-01 pin:** `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0 -- no
dependency added, no config changed.

**Ruff:** `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/stream_adapter_cpp3.py`,
`tests/test_stream_adapter_cpp3.py`, and `tests/test_stream_phase_governance.py` all report `All
checks passed!`. Neither `ruff check --fix` nor a repo-wide `ruff check src tests` was run at any
point (T-1-11).

**Interpreter binding:** every command in this plan invoked `./.venv/Scripts/python.exe` explicitly;
no bare `python` was run (T-1-28).

**Protected-worktree baseline:** `git status --porcelain | wc -l` measured **255** both before this
plan's first edit and after its final task commit (7 modified tracked, 248 untracked Wave 2D
paths) -- unchanged, matching every prior plan's own attestation in this phase.

## Known Stubs

None. The hand-built synthetic snapshot in the test file drives the real adapter code path with
real (if minimal, and with a placeholder `review_authorization.approver`) field values matching
what the committed CPP3 record actually carries; no placeholder assertions, no hardcoded empty
expected values in the source module.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, or file-access pattern beyond what
its own `<threat_model>` already registers (T-7-42, T-7-43, T-7-21, T-7-18, T-7-44, T-7-24, T-7-14,
T-7-38, T-7-13), all disposed above with named enforcing checks that now genuinely exist in the
tree, the two adapter-level ones and the governance-level one observed failing first per this
plan's own requirement.

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- `src/hayes_verify/stream_adapter_cpp3.py` and `tests/test_stream_adapter_cpp3.py` complete the
  three-adapter set (AA4, Ruby, C++) plan 07-08's reader will wire together, and establish the
  citation-set-divergence pattern as this stream's own answer to the "does not imply persistent
  control evidence" clause, distinct from Ruby's cited-hash-verification answer to the same class
  of concern.
- Two forward citations are live in this module's docstring, matching plans 07-04/07-05's
  precedent for citing a not-yet-existing gate in exact `path::name` notation:
  `tests/test_stream_adapters_purity.py::test_stream_adapter_cpp3_import_closure_is_allowlisted` and
  `::test_the_adapters_do_not_import_the_provider`, both to be created by plan 07-07 Task 1. Task
  1's own acceptance criteria independently proved both underlying facts today (`assert_pure`
  verbatim; zero literal mentions of the provider module), so the forward citation describes a
  continuous form of an already-true claim, not an unverified promise.
- No blockers. Full suite green at 911, 0 failed, 0 skipped. Protected-worktree baseline unchanged
  at 255.

## Self-Check

- FOUND: `src/hayes_verify/stream_adapter_cpp3.py`
- FOUND: `tests/test_stream_adapter_cpp3.py`
- FOUND: commit `2b974c8090`
- FOUND: commit `d0676a9696`
- FOUND: commit `ffdad85365`

## Self-Check: PASSED

---
*Phase: 07-stream-evidence-readers*
*Completed: 2026-09-01*
