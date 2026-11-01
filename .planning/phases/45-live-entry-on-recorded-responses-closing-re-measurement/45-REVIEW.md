---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
reviewed: 2026-11-01T00:00:00Z
depth: deep
diff_base: e081424cf0
files_reviewed: 17
files_reviewed_list:
  - src/hayes_verify/run_service_retained.py
  - src/hayes_verify/run_service_entry.py
  - src/hayes_verify/run_service_chain.py
  - src/hayes_verify/run_service_store.py
  - src/hayes_verify/run_service_recovery.py
  - schemas/run_service_manifest.schema.json
  - tests/run_service_retained_stage1.py
  - tests/test_run_service_retained.py
  - tests/test_run_service_retained_closure.py
  - tests/test_run_service_retained_entry.py
  - tests/test_run_service_retained_gates.py
  - tests/test_run_service_retained_recovery.py
  - tests/test_run_service_retained_refusals.py
  - tests/test_run_service_retained_seal.py
  - tests/test_run_service_crash_matrix.py
  - tests/test_run_service_entry_gates.py
  - tests/test_demo1a_profile_boundaries.py
findings:
  critical: 2
  warning: 6
  info: 5
  total: 13
status: issues_found
---

# Phase 45: Code Review Report

**Reviewed:** 2026-11-01
**Depth:** deep (cross-module: retained -> entry -> store/chain/recovery, and the tests' load-bearing legs)
**Files Reviewed:** 17 (plus spot-checks of the mechanical digest-literal substitutions in the other `tests/test_run_service_*.py` edits)
**Status:** issues_found
**Finding prefix:** CR45- (C = Critical, W = Warning, I = Info)

## Summary

The retained-set verifier is mostly sound in isolation. The layout is exact, with no links and no
extra files. Responses must be contiguous. Equality 1 (body to `body_sha256`) and equality 2
(decoded content to the record's `content_sha256`) both hold. UTF-8 is refused, not coerced. The
materialised manifest is rebuilt and compared byte for byte. The set digest is deterministic and
covers every file, including the index and the materialised manifest.

The hand-written base64 decoder was cross-checked against `base64.b64decode(validate=True)`
over every string of length 0..6 from the alphabet `AB+/=\n z`. Where both accept, they never
disagree. The decoder accepts nothing the stdlib refuses, except text containing `\n` (by design).
It is stricter on non-zero padding bits, refusing 120 inputs the stdlib accepts, such as `AAB=`.

The defects are at the entry boundary, where the outer record is supposed to be enforced:

- **CR45-C1.** The SC3/LIVE-03 guarantee ("never the inner document without the outer record")
  is bypassed without any monkeypatch. A fixture-only run whose `--fixture-dir` is a retained
  set's `materialised/` directory seals SEALED. Its package is byte-identical to the retained
  run's package, and its manifest binds `retained_set_sha256: null`.
- **CR45-C2.** 45-04's documented deviation (the digest compare applies only to SEALED runs)
  makes replay of a FAILED retained run fail open and also inverts it. A substituted set returns
  `()`, while the exact set bound at acceptance returns `REPLAY_STOP_DIFFERS`.

Both Criticals were reproduced under `-p tests.aa4_suite_netblock`, with the venv interpreter
and no network. The run was `5 passed in 15.95s`. The scratch file is
`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/3d396b87-18f0-4c95-a4b4-f7f5187e47ac/scratchpad/review45/test_review45_repro.py`
and its output is `run1.txt` beside it.

The 45-05 deviation (one path spelled from two fragments) hides no write. `FIVE_IMPORTERS` is
only compared for equality (`tests/test_run_service_retained_gates.py:205-213, :453-454`). The
file's only writes are `_planted` and `_planted_importer`, both under `tmp_path`.

## Critical Issues

### CR45-C1: A fixture-only run over a retained set's `materialised/` seals the retained package with no outer record (SC3 / LIVE-03 / D45-03 fail-open)

**File:** `src/hayes_verify/run_service_retained.py:669-672`; `src/hayes_verify/run_service_entry.py:344-345, 1564-1566`

**Issue:**

- `package_binding_problem`, for a manifest whose `retained_set_sha256` is null, only checks
  that `package.bindings.fixture_corpus_sha256 == manifest.fixture_corpus_sha256`.
- In a fixture-only run, the manifest's `fixture_corpus_sha256` is the digest of whatever
  `--fixture-dir` holds (`run` :1564).
- A retained set's `materialised/manifest.json` is a valid demo3 fixture manifest: every source
  is `fixture:`, under the alias `fixture:retained/<slot>/RESP-nnnn`.
- Nothing in the fixture-only path refuses a `fixture:retained/` source.
- `_stage_two_arguments` passes the arguments through unchanged (:344-345).
- The acceptance check, the build and the seal check therefore all agree with each other, and
  the run seals SEALED.

The sealed package is byte-identical (`89c5f652…49d6`, `RETAINED_PACKAGE_SHA256`) to the package
of a properly bound retained run. However:

- the manifest binds no retained set;
- there is no origin index;
- no request-versus-retained target check runs (R43-10 skips it for fixture-only runs).

This is exactly the case `tests/test_run_service_retained_seal.py` says must be refused ("A
retained-derived package sealed under a manifest that binds no retained set is refused"). That
test only plants the package by rebinding `_acquire_document`. It never tries the natural input
path, so the gate looks closed when it is not.

**Reproduction**
(`test_c1_fixture_only_run_over_materialised_dir_seals_retained_package`):

```python
root = stage1.build_retained_set(tmp_path / "set")["root"]
store_root, repository_root = _case(tmp_path)
envelope = _run(store_root, repository_root, fixture_directory=root / "materialised")
# envelope: terminal_state 'SEALED', package_sha256 '89c5f65245c9...49d6' (== RETAINED_PACKAGE_SHA256)
# stored manifest: retained_set_sha256 is None
```

The same works through the `-m` command: pass `--fixture-dir <set>/materialised` and omit
`--retained-set`.

**Fix:** A fixture-only run must refuse any fixture that carries a retained alias, both at
acceptance and at stage 2. The seal then re-checks it, so the gate does not depend on one site.

```python
# run_service_retained.py
def carries_retained_alias(manifest: object) -> bool:
    records = manifest.get("records") if type(manifest) is dict else None
    return type(records) is list and any(
        type(r) is dict and type(r.get("source")) is str
        and r["source"].startswith(RETAINED_SOURCE_PREFIX)
        for r in records
    )

# run_service_entry.run, before submission, when retained_set_directory is None:
if retained_set_directory is None and retained.carries_retained_alias(
    globals()["_fixture_manifest"](fixture_directory)
):
    return _envelope(reason_code=terminal.SVC_FIXTURE_MANIFEST_UNREADABLE)

# _stage_two_arguments, fixture-only branch (also covers resume / rebuild / replay):
if "retained_set_directory" not in arguments:
    if retained.carries_retained_alias(globals()["_fixture_manifest"](arguments["fixture_directory"])):
        raise retained.RetainedSetRefusedError(retained.RETAINED_OUTER_RECORD_ABSENT, "a retained alias in a fixture-only run")
    return arguments
```

Add a failing test that runs `_run(..., fixture_directory=root / "materialised")` with no
monkeypatch. It must show refused, then disarmed (SEALED), then restored.

### CR45-C2: Replay of a FAILED retained run is clean over a substituted set and flags the bound set (45-04 deviation fails open)

**File:** `src/hayes_verify/run_service_entry.py:1772-1782` (with `_stage_two_arguments` :335-357)

**Issue:**

- For FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED`, replay rebuilds over whatever set it is given and
  compares only the refusal code with the stored `cause_code`.
- It never compares the supplied set's digest with `manifest["retained_set_sha256"]`. 45-04
  limited that compare to SEALED runs.
- So any set that fails with the same code replays as `()` ("everything matches").
- The exact set bound at acceptance verifies and builds, so replay returns
  `REPLAY_STOP_DIFFERS`.

The result is inverted: an honest replay yields a finding, and a substituted set yields none.
The worst case is a stored cause of `RETAINED_SET_BINDING_DIFFERS`. Every internally valid set
whose digest differs from the bound one then reproduces the cause. Replay becomes a certificate
that accepts any set except the right one. The plan's own test 7
(`tests/test_run_service_retained_recovery.py:268-285`) asserts this inversion: `()` with the
tampered set, `REPLAY_STOP_DIFFERS` with a fresh copy of the bound set.

**Reproduction** (both pass, so the defect is confirmed):

1. `test_c2_failed_replay_over_a_substituted_set_is_clean`:
   - A run bound to set A fails at acquisition with `RETAINED_MATERIALISED_MANIFEST_DIFFERS`.
     A byte was appended to `A/materialised/manifest.json`.
   - Replay with a different set B (S042 left FIXTURE_SUPPLIED, a different digest), with the
     same byte appended, returns `()`.
   - Replay with a byte-identical rebuild of A (`retained_set_sha256 == bound`) returns
     `('REPLAY_STOP_DIFFERS',)`.
2. `test_c2b_binding_differs_failed_run_replays_clean_over_any_other_valid_set`:
   - Set A is replaced by a valid set B at acquisition, and the stored cause is
     `RETAINED_SET_BINDING_DIFFERS`.
   - Replay with an unrelated third valid set C returns `()`.
   - Replay with the bound set A returns `('REPLAY_STOP_DIFFERS',)`.

**Fix:** A FAILED retained run's cause depends on mid-run set state that no supplied input can
reproduce. That is the same class as `SVC_BOUND_FILES_CHANGED_DURING_RUN` (T-43-50). So:

- Bind its cause from the stored record instead of re-deriving it.
- Require the supplied set to be the bound set.

```python
elif reason_code == terminal.SVC_FIXTURE_ASSEMBLY_REFUSED:
    if manifest.get("retained_set_sha256") is not None:
        # The cause came from a set that differed mid-run; no input reproduces it (T-43-50).
        if not globals()["_replay_retained_matches"](manifest, retained_set_directory):
            return (REPLAY_CORPUS_MISMATCH,)
        cause_code = stored_record["cause_code"]
    else:
        ...  # the existing fixture-only re-derivation, unchanged
```

Then change test 7 to expect `()` with the bound set and `REPLAY_CORPUS_MISMATCH` with any other
set. This is a forced assertion change, so per the governance-test rule it needs a developer
decision.

## Warnings

### CR45-W1: The request-target check runs on bytes other than those bound (acceptance TOCTOU), and stage 2 never re-checks the target

**File:** `src/hayes_verify/run_service_entry.py:1567-1579`; `src/hayes_verify/run_service_retained.py:556-628`

**Issue:**

- `run` calls `_retained_acceptance_problem`, which reads every file, verifies them and compares
  the target with the request.
- It then calls `retained.retained_set_sha256(...)` separately. That re-reads every file and
  binds that digest.
- `verify_retained_set` itself returns a digest from a second read (:623).
- A set swapped in that window is bound without its target ever having been compared with the
  request.
- Stage 2 (`_stage_two_arguments`) re-verifies internal consistency and the digest, but never
  compares the target with the manifest's `target_repository`/`commit_sha`.
- Resume compares only the digest.

So D45-06's "a retained-replay run's request target must equal the retained set's target" rests
on a single non-atomic check.

**Fix:**

- Compute the set digest from the bytes `verify_retained_set` actually read: hash each file's
  bytes as it is read and return that digest.
- Bind that digest.
- In `_stage_two_arguments`, also require `view["target"]` to match the target and commit the
  manifest binds. Pass the manifest in, or compare inside `_acquire_document` and
  `_rebuild_document`.

### CR45-W2: The package is published before the D45-03 check, so the inner document is left on disk without an outer record

**File:** `src/hayes_verify/run_service_entry.py:1485-1504, 661-667`

**Issue:**

- `_run_opened` calls `store.publish_package` and only then calls `_seal`. The retained-binding
  refusal fires inside `_seal`.
- On refusal, `runs/<id>/package.json` stays durable beside a FAILED record.
- The run is then permanently `STORE_LOG_NOT_INTACT`, and its authorization is spent.

T-45-31 accepts this residue. It is avoidable, though: `_sealed_record_for` already runs before
publish for the same reason (R43-16, CR43-03).

**Fix:** Call `globals()["_retained_package_problem"](manifest, document, retained_set_directory)`
just before `store.publish_package`. On a problem, seal FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED`
with that cause and `package=None`. Keep the `_seal` check as a backstop for the
VERIFY_PACKAGE_THEN_SEAL path.

### CR45-W3: The per-entry FIXTURE_SUPPLIED origin digest is never verified (the outer record can misstate the origin)

**File:** `src/hayes_verify/run_service_retained.py:327-336, 442-446`

**Issue:**

- D45-07 makes the index the outer record of each record's origin: "FIXTURE_SUPPLIED with the
  fixture corpus digest".
- `_index_shape_ok` only requires each FIXTURE entry's `fixture_corpus_sha256` to look like a
  digest.
- `_base_fixture_matches` checks the top-level `base_fixture_corpus_sha256`, never the
  per-entry values.

**Reproduction:** `test_w_fixture_entry_digest_and_provenance_status_are_unchecked`. Every FIXTURE
entry's digest was set to `"f"*64` and the index re-canonicalised. `verify_retained_set` passes,
and the set can then be bound.

**Fix:** In `_base_fixture_matches`, also require
`entry["fixture_corpus_sha256"] == index["base_fixture_corpus_sha256"]` for every
`ORIGIN_FIXTURE` entry. Add a refusal test with load-bearing legs.

### CR45-W4: The provenance `status` and `error` of a retained response are never checked

**File:** `src/hayes_verify/run_service_retained.py:465-478, 489-526`

**Issue:**

- `_read_responses` requires the provenance keys to be present, but never reads `status`,
  `error` or `method`.
- A blob response recorded as `status: 500, error: "..."`, or as a non-GET, is accepted as
  long as its body parses and hashes consistently.
- The repository response (`RESP-0001`) body is never parsed at all.

The same reproduction as CR45-W3 sets `status=500` and `error="planted transport error"` on
`RESP-0004.json`, and verification passes.

**Fix:** For every response, require `record["status"] == 200`, `record["error"] is None` and
`record["method"] == "GET"`. Add one refusal code, or reuse `RETAINED_SET_UNREADABLE`, and a test
for it.

### CR45-W5: Two `*_is_load_bearing` gate tests are vacuous; they disarm and assert the stub, not the gate

**File:** `tests/test_run_service_retained_gates.py:158-169, 459-470`

**Issue:**

- `test_the_retained_path_gate_is_load_bearing` replaces `retained_path_problems` with
  `lambda _tree: []` and then asserts that `_problems_of(planted) == []`.
- `test_the_transport_importer_gate_is_load_bearing` does the same with `lambda _paths: set()`.
- The disarmed leg asserts only the stub's own return value. It would pass whatever the real gate
  did, including if the gate were deleted or always returned `[]`.
- The real gate tests are `test_stage_two_is_the_only_src_caller…` and the five-importers test.
  Neither is ever run under the disarm.

The 18 refusal-side `*_is_load_bearing` tests in `tests/test_run_service_retained_refusals.py`,
and the seal and recovery ones, are genuine: refused, then disarmed with a different observable,
then restored.

**Fix:** In the disarm leg, run the real gate test body against a planted tree. For example,
call `test_stage_two_is_the_only_src_caller…`'s assertion helper on an entry tree with the
planted `_sneak` function appended. Assert that it raises `AssertionError` when armed and passes
when disarmed.

### CR45-W6: SC3's own test never exercises the natural input path

**File:** `tests/test_run_service_retained_seal.py:87-95`

**Issue:** Every SC3 case reaches the seal by rebinding `_acquire_document` to return a planted
document. No test passes a retained-derived fixture through the real inputs. That is why
CR45-C1 went unnoticed while the gate looked green and load-bearing.

**Fix:** Add the CR45-C1 reproduction as a test: a fixture-only `_run` with
`fixture_directory=<set>/materialised` and no monkeypatch must not seal SEALED.

## Info

### CR45-I1: The decoder accepts `\n` anywhere, including inside the padding

**File:** `src/hayes_verify/run_service_retained.py:181`

**Issue:** `"".join(text.split("\n"))` drops newlines before any checks, so `"QQ=\n="` and
`"\n\n\n"` (decoding to empty) are accepted. The stdlib with `validate=True` refuses both. This
is the intended difference for GitHub's 60-column wrapping, but the docstring should state that
newlines are accepted at any position. Optionally, accept only a `\n` after each run of 60
characters.

### CR45-I2: Bool and float values pass `schema_version`

**File:** `src/hayes_verify/run_service_retained.py:410`

**Issue:** `index["schema_version"] != 1` admits `true` and `1.0`, and the canonical-bytes compare
re-serialises them faithfully. Use `type(index["schema_version"]) is int and ... == 1`.

### CR45-I3: Stage 2 receives `Path(None)` when a retained manifest has no set

**File:** `src/hayes_verify/run_service_entry.py:429-436, 349`

**Issue:** `_stage_two_keywords` returns `{"retained_set_directory": None, ...}` for a retained
manifest without a set. `_stage_two_arguments` then raises `TypeError` from `Path(None)`. Every
caller guards against this today, or catches it as an uncoded error in `_verified_rebuild`, so
nothing currently fails open. A later caller would get a TypeError instead of a coded refusal.
Raise `RetainedSetRefusedError(RETAINED_SET_BINDING_DIFFERS, ...)` explicitly for a `None`
directory.

### CR45-I4: An exception outside the ruled classes escapes acceptance as a traceback

**File:** `src/hayes_verify/run_service_retained.py:149-156, 358-362`

**Issue:** `acceptance_problem` and `_json_of` catch only `_READ_ERRORS`. Deeply nested JSON in
the index or a provenance file raises `RecursionError`, which escapes `run` and `main` as a
traceback instead of exit 35. Nothing is written, since this happens before submission. Catch
`RecursionError` in `_json_of`.

### CR45-I5: Schema `required` ordering

**File:** `schemas/run_service_manifest.schema.json:167-168`

**Issue:** `retained_set_sha256` is appended after `target_repository`, which breaks the
alphabetical order of the `required` list. This is cosmetic only.

## Spot-checks (no finding)

- The R45-04 crash-matrix hunk adds exactly the four authorised pins (`TRACKED_RUN_SERVICE_FILES`,
  `RUN_SERVICE_MODULE_NAMES`/`RUN_SERVICE_MODULES`, `RUN_SERVICE_REACH_NAMES`,
  `RUN_SERVICE_IMPORT_CLOSURE`). Everything else in it is a digest-literal substitution.
- The entry-gates counts went 7 -> 8 and 17 -> 18. The boundaries count went 59 -> 60, and the
  count outside `new_since_phase_23` stayed 35. All match D45-09.
- Chain, store and recovery: `retained_set_sha256` is validated as null or 64-hex in
  `manifest_for`, `submit_request` and `manifest_is_well_formed`. It is in `DRIFT_BINDINGS`. A
  resume with a changed set, or with no set, yields `RETAINED_SET_SHA256`.
- Replay of a SEALED retained run with no set, another set or a tampered set returns
  `REPLAY_CORPUS_MISMATCH`.

---

_Reviewed: 2026-11-01_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
