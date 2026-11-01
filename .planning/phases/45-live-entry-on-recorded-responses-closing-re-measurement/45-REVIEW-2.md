---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
reviewed: 2026-11-01T00:00:00Z
depth: deep
diff_base: 8eb1c66549~1
commit_reviewed: 8eb1c66549
finding_prefix: CR45R2-
files_reviewed: 5
files_reviewed_list:
  - src/hayes_verify/run_service_retained.py
  - src/hayes_verify/run_service_entry.py
  - tests/test_run_service_retained_gaps.py
  - tests/test_run_service_retained_recovery.py
  - tests/test_run_service_retained_gates.py
findings:
  critical: 1
  warning: 3
  info: 3
  total: 7
status: issues_found
---

# Phase 45: Code Review Report, round 2 (gap-closure commit 8eb1c66549)

**Reviewed:** 2026-11-01
**Depth:** deep. The review covers `git diff 8eb1c66549~1 8eb1c66549`, plus the paths the diff
calls into: `replay`, `_run_opened`, `_verified_rebuild`, `_existing_run`, `_seal` and
`demo3_fixture_run.source_slot_problems`.
**Files Reviewed:** 5. The `tests/suite_shards.json` and `tests/suite_estimates.json` hunks were
spot-checked: one added path and three timing rows, nothing else.
**Status:** issues_found
**Finding prefix:** CR45R2- (C = Critical, W = Warning, I = Info). `45-REVIEW.md` and its CR45- IDs
are untouched.

## Summary

All reproductions used `./.venv/Scripts/python.exe`, ran under `-p tests.aa4_suite_netblock`, and
were run one process at a time. Scratch directory:
`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/3d396b87-18f0-4c95-a4b4-f7f5187e47ac/scratchpad/review45/`.

**Q1: the original reproductions re-run at HEAD.** File `test_review45_repro.py`, output
`run2_head.txt`, result `4 failed, 1 passed in 8.07s`. Every failure is the defect no longer
reproducing.

| Finding | Before (`run1.txt`) | At HEAD | Closed? |
|---|---|---|---|
| CR45-C1 | SEALED, package `89c5f652…49d6`, `retained_set_sha256` null | `SVC_FIXTURE_MANIFEST_UNREADABLE`, no run id, nothing written | **Yes**, for the literal alias. See CR45R2-W1 and CR45R2-W2. |
| CR45-C2 | substituted `()`, bound `REPLAY_STOP_DIFFERS` | substituted `('REPLAY_CORPUS_MISMATCH',)`, bound `()` | **Yes for `SVC_FIXTURE_ASSEMBLY_REFUSED` only.** See CR45R2-C1. |
| CR45-C2b | third set `()`, bound `REPLAY_STOP_DIFFERS` | third set `CORPUS_MISMATCH`, bound `()` | Yes |
| CR45-W1 | n/a (code finding) | One verified view at acceptance; the target is re-checked at `_run_opened` :1503 and `_verified_rebuild` :1124. Replay is covered by the digest equality in `_replay_retained_matches`, since the index holding the target is inside the digest. | Yes |
| CR45-W3 | forged `f*64` verified | `RETAINED_BASE_FIXTURE_DIFFERS` (probe `test_w3_only`) | Yes |
| CR45-W4 | `status 500` verified | `RETAINED_SET_UNREADABLE`. The same holds for 201, `200.0`, `error: ""` and `error: false`. `method: POST` still verifies, which T-45-62 accepts and carries. | Yes |
| CR45-W5 | stub-only disarm legs | Both disarm legs now run the real gate test body over a planted tree (refused, then passes, then refused) | Yes |

The decoder cross-check still passes.

**Q4: counts and pins.** Measured at HEAD:
- `RETAINED_CAUSE_CODES` is 14, all distinct.
- `REPLAY_FINDING_CODES` is 13.
- There are 14 `globals()["_seal"](` sites, the same as at `8eb1c66549~1`.
- There are no new `Final` constants in src.
- `git diff --stat` touches no schema, contract, crash-matrix or entry-gates file.

Nothing moved outside R45-05/R45-06.

**Q3: the load-bearing tests.** All seven `_is_load_bearing` tests in the gaps file, and both
rewritten gate tests, show refused, then disarmed, then restored, against the real predicate or
the real gate test body. The committed files are green: `33 passed in 17.50s`
(`run5_committed.txt`). The disarm legs check out as follows:

- **`test_the_acceptance_view_digest_compare_is_load_bearing`** disarms
  `retained._set_digest_matches`. Its disarmed leg reaches stage 2's direct `!=` compare, so the
  observable changes from exit 35 to FAILED `RETAINED_SET_BINDING_DIFFERS`. That is non-vacuous.
- **`test_the_retained_path_gate_is_load_bearing`** runs the real gate with `entry.__file__`
  pointed at a planted copy. `SOURCE_DIRECTORY` is not affected, and `undo` restores everything.
- **The transport gate** disarms only the `ast.Import` branch. See CR45R2-I3.

**Q2: new fail-opens.**
- One Critical: the C2 fix covers one FAILED reason class only (CR45R2-C1).
- Two Warnings bypass the C1 label check:
  - a case or dot-segment variant of the alias (CR45R2-W1);
  - a retained set with zero RETAINED records, which reproduces C1's byte-identical-package
    symptom exactly (CR45R2-W2).
- One Warning is a traceback path in `replay`. It predates this commit, but the question asked
  for it (CR45R2-W3).

At acceptance and in `run`, no exception escapes. Deep JSON in the index, in a provenance file,
and in a fixture manifest all answer `SVC_FIXTURE_MANIFEST_UNREADABLE` (probe `test_tracebacks`).
W3 and W4 refuse nothing in the legitimate stage-1 set: `SET_SHA256` `97cf9d45…5180` is unchanged,
and every good-set test passes.

Probe file: `test_review45r2_probes.py`. Outputs: `run3_probes.txt` (`13 passed`),
`run4_publish.txt` and `run6_tb.txt`.

## Critical Issues

### CR45R2-C1: Replay of a retained run that FAILED for any reason other than `SVC_FIXTURE_ASSEMBLY_REFUSED` is `()` with any set, no set, or an empty directory (CR45-C2 only partly closed)

**File:** `src/hayes_verify/run_service_entry.py:1842-1867` (the new branch is at :1843-1852; the
unchanged `else` is at :1861-1867)

**Issue:**

The C2 fix guards one branch:

```python
elif reason_code == SVC_FIXTURE_ASSEMBLY_REFUSED and manifest.get("retained_set_sha256") is not None:
```

The `else` branch binds the stored cause and never consults `retained_set_directory`. That
`else` covers `SVC_PACKAGE_PUBLISH_REFUSED`, `SVC_RUN_RAISED_UNEXPECTEDLY`,
`SVC_BOUND_FILES_CHANGED_DURING_RUN` and `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`. For a manifest
that binds a retained set, those four FAILED classes therefore replay as "everything matches"
over a substituted set, over no set, or over an empty directory. So the outer record is never
required.

The fixture-only analogue is not open. A FAILED fixture-only run replayed with a different
fixture is `REPLAY_STOP_DIFFERS`, because `_INPUT_CHECKS` → `_corpus_matches` re-checks the
corpus digest. The outer record of a retained run is the only bound input that replay does not
check for these classes.

R45-05's selected option reads: "For a retained FAILED replay it requires a set-digest match,
otherwise REPLAY_CORPUS_MISMATCH, and binds the stored cause_code." 45-08-PLAN.md (:21, :155)
narrowed that to `SVC_FIXTURE_ASSEMBLY_REFUSED`, so the ruled behaviour is only partly
implemented. The new `replay` docstring (:1734-1735) states the narrowed scope, and no test
covers the other classes.

**Reproduction** (`test_review45r2_probes.py`). Each case ran with no network and no store
tampering.

1. `test_c2_publish_refused_failed_retained_replay`. A retained run bound to a stage-1 set has
   `store.publish_package` refused once, giving FAILED `SVC_PACKAGE_PUBLISH_REFUSED`. Replay
   then returns:
   - with the bound set: `()`;
   - with a different valid set (`BINDINGS[:1]`, a different digest): `()`;
   - with no set: `()`.
2. `test_c2_other_failed_classes_ignore_the_set`. The run is the same, except
   `_acquire_document` raises, giving FAILED `SVC_RUN_RAISED_UNEXPECTEDLY`. Replay returns `()`
   with the bound set, another set, no set, and an empty directory.
3. Contrast, `test_c2_fixture_only_analog`. A fixture-only FAILED `SVC_RUN_RAISED_UNEXPECTEDLY`
   run replayed with a modified fixture returns `('REPLAY_STOP_DIFFERS',)`.

Output (`run3_probes.txt`, `run4_publish.txt`):

```
publish-refused run: FAILED SVC_PACKAGE_PUBLISH_REFUSED
PR replay bound: ()
PR replay other: ()
PR replay none : ()
raised run: FAILED SVC_RUN_RAISED_UNEXPECTEDLY
replay bound: ()  replay other: ()  replay none : ()  replay empty dir: ()
fixture-only replay other fixture: ('REPLAY_STOP_DIFFERS',)
```

**Fix:** Require the bound set for every FAILED terminal of a retained manifest, before the
reason-class dispatch. Do not extend this to BLOCKED: a BLOCKED `SVC_RESUME_INPUT_CHANGED` with
cause `RETAINED_SET_SHA256` is replayed with the changed set, not the bound one.

```python
        elif derived is not None:
            return (REPLAY_STOP_DIFFERS,)
        elif manifest.get("retained_set_sha256") is not None and not globals()[
            "_replay_retained_matches"
        ](manifest, retained_set_directory):
            # R45-05: a FAILED retained run replays only over its bound set, whatever its reason.
            return (REPLAY_CORPUS_MISMATCH,)
        elif reason_code == terminal.SVC_FIXTURE_ASSEMBLY_REFUSED and manifest.get(
            "retained_set_sha256"
        ) is not None:
            cause_code = stored_record["cause_code"]
        elif reason_code == terminal.SVC_FIXTURE_ASSEMBLY_REFUSED:
            ...  # unchanged fixture-only re-derivation
        else:
            cause_code = stored_record["cause_code"]
```

Then:

- Add a test that drives the publish-refused and raised cases. It should expect `()` with the
  bound set and `REPLAY_CORPUS_MISMATCH` with another set or no set. It also needs a load-bearing
  leg that disarms `_replay_retained_matches`.
- Before applying the fix, grep `tests/test_run_service_retained_*.py` and the crash matrix for
  a FAILED retained replay asserted `()` without its set. If one exists, the fix flips an
  assertion, which needs a developer ruling under R45-05's "any other assertion change is a
  stop". Even if none exists, whether R45-05's wording covers these four classes is a question
  for the developer, because the plan read it more narrowly.

## Warnings

### CR45R2-W1: The C1 alias check is an exact, case-sensitive prefix test on `records` only; a case or dot-segment variant of the alias seals retained-derived content with no outer record

**File:** `src/hayes_verify/run_service_retained.py:327-337`. Callers:
`src/hayes_verify/run_service_entry.py:335-345` and `:358-367`.

**Issue:**

- `carries_retained_alias` matches `source.startswith("fixture:retained/")`.
- The fixture build's own slot check, `demo3_fixture_run.source_slot_problems` (:286-303), splits
  the source on `/` and lowercases each segment. So `fixture:Retained/…`, `fixture:RETAINED/…`,
  `fixture:./retained/…` and `fixture:/retained/…` are all valid fixture sources that the alias
  check does not see.
- The check also ignores `supplied[*].source`.

A copy of `<set>/materialised/manifest.json` with one character of the alias changed therefore
seals SEALED as a fixture-only run. The package carries the three retained blob texts under a
source that still reads as retained, `retained_set_sha256` is null, and no target check runs.

The package is not byte-identical to `RETAINED_PACKAGE_SHA256`, because the source string and so
the corpus digest differ. That is why this is a Warning and not a reopened C1. Still, the C1
guarantee now depends on the exact spelling of a label.

A backslash variant (`fixture:retained\…`) is refused, because the slot check then finds no slot.

**Reproduction:** `test_c1_alias_variants[...]` (`run3_probes.txt`). All four variants print
`SEALED None`. `test_c1_alias_only_in_supplied` shows a `supplied` alias is not detected.

**Fix:** Normalise the source the way the slot check does, and read both lists:

```python
def carries_retained_alias(manifest: object) -> bool:
    if type(manifest) is not dict:
        return False
    for key in ("records", "supplied"):
        entries = manifest.get(key)
        if type(entries) is not list:
            continue
        for entry in entries:
            source = entry.get("source") if type(entry) is dict else None
            if type(source) is str and source.lower().startswith("fixture:") and "retained" in {
                segment.lower() for segment in source[len("fixture:"):].split("/")
            }:
                return True
    return False
```

Extend `test_carries_retained_alias_reads_the_records` with the four variants and a `supplied`
plant.

### CR45R2-W2: A retained set with zero RETAINED records verifies, and C1's exact symptom recurs: a fixture-only run over its `materialised/` seals a package byte-identical to the bound retained run's

**File:** `src/hayes_verify/run_service_retained.py:293-295, 525-562, 606-614` (with
`_index_shape_ok` :436-478)

**Issue:**

- `_index_shape_ok` requires a non-empty `records`, but it does not require any entry to be
  `RETAINED_GITHUB_RESPONSE`.
- `_named_responses` accepts exactly three responses (repository, commit, tree) with no blobs.
- `_response_is_bound` is `all(...)` over an empty dict, so it is True.

A set built by stage 1 with `BINDINGS = ()` therefore verifies. Its materialised manifest
carries no `fixture:retained/` alias, so the CR45-C1 refusal never fires. A bound retained run
and a fixture-only run over its `materialised/` then seal byte-identical packages, and the second
binds `retained_set_sha256: null`.

The package holds no retained content, so nothing retained leaks. However, the "retained replay"
is vacuous: a set that serves nothing is accepted as the outer record.

**Reproduction:** `test_c1_zero_retained_set`. Output:

```
zero-retained verifies: 08276b06…481f
zero-retained alias: False
zero-retained via set: SEALED fea7a900ec95…8643
zero-retained fixture-only: SEALED fea7a900ec95…8643
```

**Fix:** In `verify_retained_set`, refuse an index with no RETAINED entry, using an existing code
such as `RETAINED_RESPONSE_UNBOUND` or `RETAINED_SET_UNREADABLE`, so the count stays 14. For
example, after :606:

```python
if not retained:
    raise _refuse(RETAINED_RESPONSE_UNBOUND, "the set serves no record")
```

If that is judged a behaviour change outside R45-06, carry it to the Phase 46 packet with this
reproduction.

### CR45R2-W3: `replay` raises a raw `TypeError` or `KeyError` when given a malformed retained set for a fixture-only run (traceback, outside the totality list)

**File:** `src/hayes_verify/run_service_entry.py:1808-1814` (SEALED rebuild),
`:1853-1856` (fixture-only FAILED assembly branch), and `:367-371` (`_stage_two_arguments`
retained branch)

**Issue:**

- For a manifest with `retained_set_sha256: null`, `_replay_retained_matches` returns True.
- `_stage_two_keywords` still forwards a supplied `retained_set_directory`.
- `_stage_two_arguments` then calls `verify_retained_set`, which raises bare `TypeError` or
  `KeyError` for a materialised manifest whose `records` holds a non-dict or a record without
  `source` (`_record_ids` :565-566 and :649-651).
- Replay catches only `FixtureRunRefusedError` around that call.

The docstring's totality list (:1745-1748) names only exceptions raised inside `build_document`.
This one is raised in stage 2, before `build_document` runs.

This predates 8eb1c66549 (45-04), but it is the only traceback path found under Q2. Acceptance
(`acceptance_problem`, `_retained_acceptance_problem`) and the run paths (`_run_opened`'s and
`_verified_rebuild`'s `except Exception`) are not affected.

**Reproduction:** `test_replay_traceback_with_malformed_set_on_fixture_only_run`. A fixture-only
run seals SEALED. Next, a valid stage-1 set has `"x"` appended to `materialised/manifest.json`'s
`records`. Replay of the run with `retained_set_directory=<that set>` then gives:

```
TB replay ESCAPED TypeError string indices must be integers, not 'str'
```

(`run6_tb.txt`)

**Fix:** Do two things:

- Have `verify_retained_set` convert uncoded read errors, for example by wrapping the body:

  ```python
  try:
      ...
  except _READ_ERRORS as exc:
      raise _refuse(RETAINED_SET_UNREADABLE, "the retained set shape") from exc
  ```

- In `replay`, answer `REPLAY_CORPUS_MISMATCH` when a set is supplied for a manifest that binds
  none: `_replay_retained_matches` should be False when `recorded is None` and the directory is
  not None.

## Info

### CR45R2-I1: Test 7's name now contradicts what it asserts

**File:** `tests/test_run_service_retained_recovery.py:268`

**Issue:** `test_replay_of_a_failed_retained_run_rederives_its_cause` now asserts that the stored
cause is bound (`()` over the bound set) and that no cause is re-derived. Renaming it is outside
the R45-05 edit set, so carry it.

### CR45R2-I2: The build still reads `materialised/manifest.json` again after the verified view

**File:** `src/hayes_verify/run_service_entry.py:376-379, 383-396`

**Issue:** `_stage_two_arguments` hands `build_document` a directory, not the verified bytes, so
the build re-reads the file. A swap between the two reads is caught later:

- at the seal, by `package_binding_problem`;
- on rebuild or replay, by `_expected_package_corpus`.

So nothing fails open. In `_run_opened`, though, the catch leaves the CR45-W2 residue (a package
beside a FAILED record). Each acquisition now also reads the set three times (target re-check,
stage-2 view, build).

### CR45R2-I3: The rewritten transport-gate disarm proves only the `ast.Import` branch load-bearing

**File:** `tests/test_run_service_retained_gates.py:482-525`

**Issue:** `from_import_only` keeps both `ImportFrom` branches. The test therefore shows that the
plain-`import` branch matters, but not that the `from … import` branches do. Those are covered
only by the gate's own positive plant at :476-477. This is acceptable for CR45-W5, but the
docstring should say which branch is disarmed.

---

_Reviewed: 2026-11-01_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
