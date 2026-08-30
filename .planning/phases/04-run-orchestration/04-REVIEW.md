---
phase: 04-run-orchestration
reviewed: 2026-08-30T00:12:48Z
depth: standard
files_reviewed: 12
files_reviewed_list:
  - schemas/aa4_governed_result.schema.json
  - schemas/aa4_sealed_run_record.schema.json
  - src/hayes_verify/aa4_run_record_sink.py
  - src/hayes_verify/aa4_run_orchestration.py
  - tests/test_aa4_governed_result_schema.py
  - tests/test_aa4_sealed_run_record_schema.py
  - tests/test_aa4_run_orchestration_fixtures.py
  - tests/test_aa4_one_run_authorization_artifact.py
  - tests/test_aa4_run_record_sink.py
  - tests/test_aa4_run_orchestration.py
  - tests/test_aa4_run_orchestration_purity.py
  - tests/test_aa4_run_orchestration_checkpoint_record.py
findings:
  critical: 6
  warning: 12
  info: 4
  total: 22
status: issues_found
---

# Phase 4: Code Review Report

**Reviewed:** 2026-08-30T00:12:48Z
**Depth:** standard
**Files Reviewed:** 12
**Status:** issues_found

## Summary

Two of the four properties this phase claims hold up under adversarial probing, and two do not.

**What is sound.** The PASS-suppression invariant is genuinely doubly enforced: `seal_blocked_run`
builds no record at all when `aggregate == "PASS"` (`aa4_run_orchestration.py:1025`), and
`aggregate_underlying_result`'s schema enum carries no `PASS` member. I could find no route that
seals a PASS or downgrades one instead of refusing it. The sink's path-containment guard is also
correct as written — I built a real symlink inside the root pointing outside it and the guard
returned `PATH_OUTSIDE_ROOT` and wrote nothing. Instant normalisation is sound: `normalize_utc_instant`
returns a fixed-width 25-character canonical form for both accepted shapes, so the lexicographic
window comparison is safe, and a clock that cannot be normalised is never treated as "unexpired".

**What is not.** The phase has a systematic defect: **nine of its twenty-nine `ORCH_` reason codes
can never appear in an envelope reason, and two of those nine name conditions that actually stop a
run.** Verified by execution, not inspection:

- A failing provenance seam **blocks sealing entirely** and reports nothing about provenance. The
  envelope's `reasons` read `[..., ORCH_GATE_NOT_REACHED]`, `provenance` is silently all-null, and
  `ORCH_PROVENANCE_PROVIDER_UNAVAILABLE` is nowhere. (CR-01)
- A *malformed* provenance seam is worse: the record **seals and is written to disk** with a wholly
  null provenance block, and `ORCH_PROVENANCE_MALFORMED` is computed and then discarded. (CR-02)
- The 04-06 bug the phase already found once has a live sibling. `evaluate_run_authorization` returns
  at three early exits *before* it evaluates the clock, so both clock codes are produced only on the
  authorization's success path. With authorization absent and the clock broken together, the record
  does not seal and the envelope blames the authorization — directly contradicting
  `test_absent_authorization_still_seals_a_complete_record`'s stated invariant. (CR-03)

The sink's two hard contracts also fail: `__call__` raises on two reachable inputs despite the
docstring's "never raises" (CR-05), and it silently truncates an already-sealed record when the same
`run_id` recurs (CR-04) — in a module whose docstring asserts "This module never deletes anything."

On test quality: the suite is unusually rigorous and most of its non-vacuity controls are real. But
three named controls are weaker than their own docstrings claim, the sink's containment guard has
zero test coverage that reaches it, and the checkpoint gate — the CLAUDE.md-mandated control against
fabricated human rulings — disables itself entirely if one sibling SUMMARY is absent (CR-06).

Green-suite caution was warranted: none of the six critical findings below is caught by the 547
passing tests.

---

## Critical Issues

### CR-01: A failing provenance seam stops the run and names no cause — BLOCKER

**File:** `src/hayes_verify/aa4_run_orchestration.py:1015-1034`, `:912-925`

**Issue:** `_normalize_provenance` returns `ORCH_PROVENANCE_PROVIDER_UNAVAILABLE` when the seam
raised, returned a non-dict, or omitted any of the five governed keys. That code is assigned to
`provenance_failure_code`, reduced to the boolean `provenance_seam_failed` (line 1017), and then
**never appended to any gate's code list.** It is therefore never in `present_codes` (line 1155),
never in `reasons`, and never `primary_reason`.

Measured (provenance provider raising, everything else at harness defaults):

```
codes:    ['ORCH_AUTHORIZATION_EXPIRED', 'ORCH_AUTHORIZATION_NOT_ACTIVE',
           'ORCH_UNDERLYING_RESULT_FAILED', 'ORCH_GATE_NOT_REACHED']
primary:  ORCH_AUTHORIZATION_EXPIRED
record is None: True
ORCH_PROVENANCE_PROVIDER_UNAVAILABLE present: False
envelope provenance: {all five keys null}
```

A reader of that envelope concludes the authorization stopped the seal. It did not; the provenance
seam did, and the envelope contains no evidence of it. This is precisely the class `_MESSAGES`'
own header refuses ("Each message names the distinct condition it reports"), and precisely the class
`ORCH_GATE_NOT_REACHED` was ranked last to avoid — here that derived-consequence code is the *only*
trace of a real cause.

**Fix:** route the provenance failure into a gate's code list before `present_codes` is computed,
and detail it. It belongs on gate 4 (`record_conformance`), which is the gate the failure actually
prevents:

```python
    provenance_raw = _call_provenance_provider(provenance_provider)
    provenance_detail, provenance_failure_code = _normalize_provenance(provenance_raw)
    provenance_seam_failed = provenance_failure_code == ORCH_PROVENANCE_PROVIDER_UNAVAILABLE
    clock_usable = isinstance(clock_instant, str)

    record: dict | None = None
    gate4_codes: list[str] = []
    if provenance_failure_code is not None:
        gate4_codes.append(provenance_failure_code)   # both codes, not just the seam failure
    if not clock_usable:
        gate4_codes.append(clock_code_from_the_clock_seam)   # see CR-03
```

and adjust the `NOT_REACHED` branch so gate 4's `unmet_prerequisite` resolves via
`_first_by_precedence(gate4_codes)` rather than being hard-set to `ORCH_GATE_NOT_REACHED`. Add a
test asserting `ORCH_PROVENANCE_PROVIDER_UNAVAILABLE in _codes(envelope)` for a raising provenance
seam.

---

### CR-02: Malformed provenance is silently accepted and a record is sealed with a null provenance block — BLOCKER

**File:** `src/hayes_verify/aa4_run_orchestration.py:1016-1017`, `:912-925`

**Issue:** `_normalize_provenance` distinguishes two failures, but line 1017 only tests for one:

```python
provenance_seam_failed = provenance_failure_code == ORCH_PROVENANCE_PROVIDER_UNAVAILABLE
```

`ORCH_PROVENANCE_MALFORMED` is computed and then dropped on the floor. Measured, with a seam
returning all five keys but non-string values:

```
codes:  ['ORCH_AUTHORIZATION_EXPIRED', 'ORCH_AUTHORIZATION_NOT_ACTIVE',
         'ORCH_UNDERLYING_RESULT_FAILED']
ORCH_PROVENANCE_MALFORMED present: False
record sealed: True                       <-- written to disk
envelope provenance: {all five keys null}
```

The run seals, the record persists, the governed envelope claims a `PASS` verdict on
`record_conformance`, and the provenance — the attribution this milestone's whole governance story
rests on — is silently blank. This is a permissive outcome from malformed input: the exact
fail-closed violation this phase is supposed to be about. The module's own docstring for
`_normalize_provenance` says the value is "coerced, never left as a survived arbitrary value" —
true of the *value*, but the *finding* is discarded, which is the part that matters.

**Fix:** as in CR-01, append `provenance_failure_code` unconditionally when it is not `None`.
`ORCH_PROVENANCE_MALFORMED` is a tier-1 code in `PRIMARY_REASON_PRECEDENCE` (index 13), so once it
enters a gate list the precedence machinery already handles it correctly. Add a test pinning
`ORCH_PROVENANCE_MALFORMED in _codes(envelope)` and its absence on the clean path.

---

### CR-03: Both clock codes are unreportable whenever the authorization is absent or malformed — BLOCKER

**File:** `src/hayes_verify/aa4_run_orchestration.py:793-848` (three early returns), `:1011-1034`

**Issue:** This is a live sibling of the bug the phase already fixed at 04-06, inverted. That fix
moved `clock_instant` off `auth_outcome.detail` because the clock's *value* was being read from a
dict populated only on the authorization's success path. The clock's *reason codes* were left there.

`evaluate_run_authorization` returns early at lines 793-798 (provider unavailable), 800-806
(absent), and 818-827 (malformed). The clock is not evaluated until line 842. So
`ORCH_CLOCK_PROVIDER_UNAVAILABLE` and `ORCH_CLOCK_MALFORMED` are produced only when the
authorization record parsed cleanly. But `seal_blocked_run` independently re-derives
`clock_instant` at lines 1011-1014 and refuses to build a record when it is unusable (line 1025) —
so the clock can block the seal in exactly the states where its failure cannot be reported.

Measured (authorization absent **and** clock raising):

```
codes:   ['ORCH_AUTHORIZATION_ABSENT', 'ORCH_UNDERLYING_RESULT_FAILED', 'ORCH_GATE_NOT_REACHED']
primary: ORCH_AUTHORIZATION_ABSENT
record is None: True
any CLOCK code present: False
gate_trail: [..., ('record_conformance','NOT_REACHED','ORCH_GATE_NOT_REACHED'),
                  ('record_persistence','NOT_REACHED','ORCH_GATE_NOT_REACHED')]
```

`test_absent_authorization_still_seals_a_complete_record` asserts the invariant "ORCH-01's 'rather
than failing to persist' holds even here." That invariant silently fails in this state, and the
envelope attributes the non-seal to the authorization — which is exactly backwards. The existing
clock tests (`test_broken_clock_never_reports_an_authorization_pass`) all use the well-formed
committed authorization, so this state is untested.

**Fix:** hoist the clock evaluation out of `evaluate_run_authorization` into its own function that
`seal_blocked_run` calls unconditionally, and pass the resulting `(instant, clock_code)` into the
authorization evaluation. The authorization's early returns then no longer suppress the clock code:

```python
def evaluate_clock(instant_result: object) -> tuple[str | None, str | None]:
    """Returns (normalized_instant, clock_code). Independent of the authorization seam."""
    raw = instant_result.get("instant_utc") if isinstance(instant_result, dict) else None
    if not isinstance(raw, str):
        return None, ORCH_CLOCK_PROVIDER_UNAVAILABLE
    instant = normalize_utc_instant(raw)
    return instant, (None if instant is not None else ORCH_CLOCK_MALFORMED)

# in seal_blocked_run, before gate 2:
clock_instant, clock_code = evaluate_clock(clock_raw)
auth_outcome = evaluate_run_authorization(authorization_raw, clock_instant, clock_code)
gate2_codes = list(auth_outcome.codes)
if clock_code is not None and clock_code not in gate2_codes:
    gate2_codes.append(clock_code)
```

Add the missing test: authorization absent **and** clock broken, asserting the clock code is present
and named.

---

### CR-04: The sink silently truncates an already-sealed run record — BLOCKER

**File:** `src/hayes_verify/aa4_run_record_sink.py:183`

**Issue:** `open(resolved, "w", ...)` truncates. A second `__call__` with the same `run_id`
overwrites the prior sealed record and reports `written: True` with no indication anything was
replaced. Measured:

```
first:  written=True  sha=4422fc7f6395
second: written=True  sha=4b7df8489004
on disk: {"payload": "second", "run_id": "AA4-RUN-X"}     <-- first record gone
```

`run_id` is `AA4-RUN-{authorization_id}-{YYYYMMDDTHHMMSS}` (`aa4_run_orchestration.py:1051-1052`),
so collision needs only two seals within the same wall-clock second under the same authorization —
or any re-seal at all with a `FixedInstantClock`, which is the shipped deterministic source. For
"the one permitted persistence in this milestone" (the sealed-record schema's own description), a
prior audit artifact being destroyed without a trace is data loss.

This also contradicts the module docstring at line 28: "This module never deletes anything. It has
no recursive-removal call and no directory-teardown construct anywhere in it." Both sentences are
literally true and the guarantee a reader takes from them is false.

**Fix:** exclusive create, with a distinct refusal so the orchestrator can classify it:

```python
        try:
            self._root.mkdir(parents=True, exist_ok=True)
            with open(resolved, "x", encoding="utf-8", newline="\n") as handle:
                handle.write(serialized)
        except FileExistsError:
            return {
                "written": False, "relative_path": None, "record_sha256": None,
                "refusal": "RECORD_ALREADY_SEALED", "refusal_detail": {},
            }
        except OSError as exc:
            ...
```

Map `RECORD_ALREADY_SEALED` onto a new `ORCH_RECORD_ALREADY_SEALED` in the gate-5 branch at
`aa4_run_orchestration.py:1112-1117` (it currently falls through to `ORCH_SINK_UNAVAILABLE`, which
misnames it). Correct the module docstring to say what it guarantees.

---

### CR-05: `RunRecordSink.__call__` raises on two reachable inputs, contradicting its never-raises contract — BLOCKER

**File:** `src/hayes_verify/aa4_run_record_sink.py:176-177`, `:166`

**Issue:** The class docstring (lines 141-143) states: "`__call__` never raises. A malformed or
traversal-shaped `run_id`, a candidate path that escapes the injected root, and a real OS-level
write failure are each returned as a classified dict rather than propagated as an exception, so
ORCH-01's verb has no ungoverned hole (D4-04)." Two reachable inputs break it. Measured:

```
non-serializable value in record: RAISED TypeError: Object of type object is not JSON serializable
null byte in run_id:              RAISED ValueError: stat: embedded null character in path
very long run_id:                 returned False refusal=WRITE_FAILED   (correct)
```

- Lines 176-177 call `serialize_record` and `record_sha256` **outside** the `try`. `json.dumps`
  raises `TypeError` on any non-JSON value (a `set`, a `datetime`, a `Path`) — not an `OSError`, so
  the `except OSError` at line 185 does not contain it.
- Line 166 reaches `_require_in_root`, whose `candidate.resolve()` raises `ValueError` for an
  embedded NUL. Only `RunPathOutsideEvidenceRootError` is caught at line 167.

`seal_blocked_run` happens to be safe because `_call_record_sink` wraps the whole call in
`except Exception`. That containment is the orchestrator's, not the sink's, and the sink is a public
injectable class whose stated contract other callers are entitled to rely on. Per CLAUDE.md, a
docstring asserting a control reads exactly like a control.

**Fix:** widen the containment to cover serialization and path resolution:

```python
        try:
            resolved = _require_in_root(candidate, self._root, RunPathOutsideEvidenceRootError)
        except RunPathOutsideEvidenceRootError:
            return {..., "refusal": "PATH_OUTSIDE_ROOT", "refusal_detail": {}}
        except (ValueError, OSError) as exc:
            return {..., "refusal": "RUN_ID_MALFORMED",
                    "refusal_detail": {"error_type": type(exc).__name__}}

        try:
            serialized = serialize_record(record)
            digest = record_sha256(record)
        except (TypeError, ValueError, RecursionError) as exc:
            return {..., "refusal": "RECORD_NOT_SERIALIZABLE",
                    "refusal_detail": {"error_type": type(exc).__name__}}
```

Add the two negative tests; the current file has none for either.

---

### CR-06: The checkpoint gate disables itself entirely when one sibling SUMMARY is absent — BLOCKER

**File:** `tests/test_aa4_run_orchestration_checkpoint_record.py:183-198`

**Issue:** `pytest.skip` inside a `for` loop aborts the *whole test*, not the iteration:

```python
    for plan_path in _checkpoint_plans():
        summary_path = ...
        if not summary_path.is_file():
            pytest.skip(f"{summary_path.name} does not exist yet -- plan has not executed")
```

If the first derived checkpoint plan has no SUMMARY, every later plan goes unchecked, and so do all
seven mandatory non-vacuity controls at lines 200-238. A SUMMARY sitting in the `DEFECT` state — a
fabricated ruling, or an absent one read as present — is then reported as a green skip.

The test's own docstring says the missing-file case is "never silently passed, which would be
indistinguishable from 'checked and fine'." For the *remaining* plans, that is exactly what happens.
This is the D3-29 "continuous gate" reduced to a conditional one, in the file that exists because
Phase 1 shipped a fabricated `checkpoint:human-verify` ruling. It is latent today only because
`04-09-SUMMARY.md` exists; the next phase that adds a checkpoint plan before its SUMMARY lands turns
the whole gate off.

**Fix:** collect and continue; assert once at the end, and let the controls always run.

```python
    skipped: list[str] = []
    defects: list[str] = []
    for plan_path in _checkpoint_plans():
        summary_path = plan_path.with_name(plan_path.name.replace("-PLAN.md", "-SUMMARY.md"))
        if not summary_path.is_file():
            skipped.append(summary_path.name)
            continue
        text = summary_path.read_text(encoding="utf-8")
        if _summary_state(text) == "DEFECT":
            defects.append(summary_path.name)
    assert defects == [], f"SUMMARY(s) in state DEFECT: {defects}"
    # ... the seven classifier controls run unconditionally here ...
    if skipped:
        pytest.skip(f"unexecuted checkpoint plan(s): {skipped}")   # last, never first
```

---

## Warnings

### WR-01: Nine of the twenty-nine `ORCH_` codes can never appear in an envelope reason

**File:** `src/hayes_verify/aa4_run_orchestration.py:963-970`, `:1155-1163`

**Issue:** Gate 1 maps three *classifications* onto three codes and discards the per-seam codes
`classify_upstream_envelope` produced. Enumerated by execution, these nine never enter any gate list
and so can never be a `reason` or a `primary_reason`:

```
ORCH_LAUNCHER_ENVELOPE_PROVIDER_UNAVAILABLE   ORCH_EVIDENCE_ENVELOPE_MALFORMED
ORCH_LAUNCHER_ENVELOPE_MALFORMED              ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED
ORCH_RUNTIME_ENVELOPE_PROVIDER_UNAVAILABLE    ORCH_PROVENANCE_PROVIDER_UNAVAILABLE   (CR-01)
ORCH_RUNTIME_ENVELOPE_MALFORMED               ORCH_PROVENANCE_MALFORMED              (CR-02)
ORCH_EVIDENCE_ENVELOPE_PROVIDER_UNAVAILABLE
```

The seven upstream-envelope codes occupy positions 1-7 of `PRIMARY_REASON_PRECEDENCE` — the entire
tier-1 head of the precedence tuple is inert. The most consequential loss is
`ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED`: `classify_upstream_envelope` deliberately treats an
unrecognised upstream code as could-not-verify (lines 708-719), but it reaches the envelope as
`ORCH_UNDERLYING_RESULT_EXECUTION_BLOCKED`, indistinguishable from a legitimately blocked upstream.
`test_malformed_upstream_envelope_is_a_tier_one_stop` asserts this code only against
`classify_upstream_envelope`'s return value, never through `seal_blocked_run`, so the loss is
invisible to the suite.

**Fix:** add each outcome's own `ORCH_` codes to `gate1_codes` alongside the classification code:

```python
    for outcome in outcomes:
        if outcome.classification == "UNRESOLVED":
            gate1_codes.append(ORCH_UNDERLYING_RESULT_UNRESOLVED)
        ...
        for code in outcome.codes:
            if code in PRIMARY_REASON_PRECEDENCE and code not in gate1_codes:
                gate1_codes.append(code)   # upstream codes are filtered out by the membership test
```

Then add a gate: every member of `PRIMARY_REASON_PRECEDENCE` must be reachable through
`seal_blocked_run` by some scenario, or be explicitly listed as intentionally
classification-internal. Without such a check this defect class recurs silently.

### WR-02: Every gate-1 reason carries an empty `detail`

**File:** `src/hayes_verify/aa4_run_orchestration.py:1138-1145`, `:1159`

**Issue:** `_merge_detail` files gate-1 detail under `outcome.codes` — upstream codes such as
`LAUNCH_INSTALLATION_STATE_UNAVAILABLE`, or the `ORCH_..._ENVELOPE_*` codes from WR-01 — but
`reasons` looks detail up by the *gate* codes. The keys never intersect. Measured, with a raising
launcher provider:

```
ORCH_UNDERLYING_RESULT_UNRESOLVED  detail= {}
ORCH_AUTHORIZATION_EXPIRED         detail= {"run_authorization": {...}}
ORCH_UNDERLYING_RESULT_FAILED      detail= {}
by_code keys: ['EVIDENCE_PROMOTION_MARKER_PRESENT', 'ORCH_AUTHORIZATION_EXPIRED',
               'ORCH_AUTHORIZATION_NOT_ACTIVE', 'ORCH_LAUNCHER_ENVELOPE_PROVIDER_UNAVAILABLE']
```

So a reviewer asking "which upstream module failed, and why" gets `{}` from the reason and must
know to cross-reference `detail.by_code` under a key that appears in no reason. No test asserts
gate-1 reason detail.

**Fix:** merge under the gate code too, keyed per source module so three contributors do not
collide:

```python
    for outcome in outcomes:
        gate_code = _GATE1_CODE_BY_CLASSIFICATION.get(outcome.classification)
        if gate_code is not None:
            detail_by_code.setdefault(gate_code, {}).setdefault("underlying_results", {})[
                outcome.source_module
            ] = {"classification": outcome.classification, "primary_reason": outcome.primary_reason}
```

### WR-03: `ORCH_AUTHORIZATION_EXPIRED` also names "not yet valid"

**File:** `src/hayes_verify/aa4_run_orchestration.py:864-867`; `tests/test_aa4_run_orchestration.py:981-986`

**Issue:** `instant > normalized_end or instant < normalized_start` both yield
`ORCH_AUTHORIZATION_EXPIRED`. An authorization whose window has not opened yet is reported as
expired — two different governance conditions under one name, which is the D-11 discipline the
module enforces everywhere else (`_MESSAGES`' own header: "Each message names the distinct condition
it reports, never a family"). The `not_active_out_of_window` parametrized case at lines 981-986
deliberately uses a clock *before* the window start and expects `ORCH_AUTHORIZATION_EXPIRED`, so the
conflation is currently pinned by a test rather than caught by one.

**Fix:** split the code, or rename it to something the message can honestly cover:

```python
    elif instant is not None and instant > normalized_end:
        codes.append(ORCH_AUTHORIZATION_EXPIRED)
    elif instant is not None and instant < normalized_start:
        codes.append(ORCH_AUTHORIZATION_NOT_YET_VALID)
```

If a split is out of scope, at minimum rename to `ORCH_AUTHORIZATION_OUT_OF_WINDOW` so the code and
its message agree, and update the parametrized case's `id` to stop calling it expiry.

### WR-04: The state-substitution guards inside `seal_blocked_run` are dead code

**File:** `src/hayes_verify/aa4_run_orchestration.py:1038-1045`

**Issue:** The guards are called on literals the same two lines construct:

```python
execution_state_guard = describe_execution_state(ExecutionState("EXECUTION_BLOCKED"))
result_state_guard    = describe_result_state(ResultState("UNRESOLVED"))
```

`type(value) is ExecutionState` is unconditionally `True`, so lines 1040-1045 are unreachable
branches and `ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED` / `ORCH_RESULT_STATE_SUBSTITUTION_REFUSED`
can never fire through the entry point. The comment claims this is "D4-10's second layer doing work
at runtime rather than existing only as a definition" — it is doing no work; it is a tautology.
`test_sealed_record_states_come_through_the_guards` recognises this (its own comment: "The codes'
absence here means nothing unless they are reachable") and compensates by calling the guard directly
— which proves the guard function, not the pipeline.

**Fix:** either make the guards load-bearing by routing the two values through named module
constants that a future edit could plausibly cross (`_EXECUTION_STATE = ExecutionState(...)` /
`_RESULT_STATE = ResultState(...)` declared at module scope and passed through), or delete the
runtime call and the two unreachable branches and keep the types as a definition-level guarantee.
Do not leave a tautology commented as an enforcing check — that is precisely the CLAUDE.md class.

### WR-05: `test_sink_path_refusal_is_named_distinctly_from_a_write_failure` cannot fail the way it claims

**File:** `tests/test_aa4_run_orchestration.py:239`

**Issue:**

```python
    assert ("ORCH_SINK_PATH_REFUSED" in codes) or ("ORCH_AUTHORIZATION_MALFORMED" in codes)
```

The docstring says the test proves "the two stops are named distinctly rather than one masquerading
as the other." A disjunction proves neither: a regression that classified `AA4-BLUTO-..` as a
malformed authorization (never reaching the sink) still passes. Today the first disjunct is the one
that holds, so the second branch is pure slack.

**Fix:** assert the actual behaviour, and pin the negative:

```python
    assert "ORCH_SINK_PATH_REFUSED" in codes
    assert "ORCH_AUTHORIZATION_MALFORMED" not in codes
    assert "ORCH_SINK_WRITE_FAILED" not in codes
```

### WR-06: The sink's containment guard has no test that reaches it

**File:** `tests/test_aa4_run_record_sink.py:84-101`

**Issue:** Every parametrized `run_id` short-circuits at `_run_id_is_malformed`, so
`_require_in_root` — the security control — is never exercised by this file. Measured:

```
'AA4-RUN-../escape'            -> RUN_ID_MALFORMED
'AA4-RUN-../../pyproject'      -> RUN_ID_MALFORMED
'AA4-RUN-a/b'                  -> RUN_ID_MALFORMED
'AA4-RUN-a\b'                  -> RUN_ID_MALFORMED
'C:\Users\escape\AA4-RUN-x'    -> RUN_ID_MALFORMED
''                             -> RUN_ID_MALFORMED
42                             -> RUN_ID_MALFORMED
```

The disjunctive assertion at line 101 (`in ("RUN_ID_MALFORMED", "PATH_OUTSIDE_ROOT")`) hides that
`PATH_OUTSIDE_ROOT` never occurs. The guard does work — I verified a symlink inside the root pointing
outside it is correctly refused with `PATH_OUTSIDE_ROOT` and nothing written — but that is an
unasserted property.

**Fix:** assert the expected refusal per case rather than a set, and add a case that reaches the
resolver:

```python
@pytest.mark.parametrize(("run_id", "expected"), [
    ("AA4-RUN-../escape", "RUN_ID_MALFORMED"), ..., (42, "RUN_ID_MALFORMED"),
])
def test_sink_refuses_paths_outside_its_root(tmp_path, run_id, expected):
    assert sink({"run_id": run_id})["refusal"] == expected

def test_sink_refuses_a_symlink_that_escapes_its_root(tmp_path):
    root, outside = tmp_path / "root", tmp_path / "outside"
    root.mkdir(); outside.mkdir()
    try:
        (root / "AA4-RUN-LINK.json").symlink_to(outside / "captured.json")
    except OSError:
        pytest.skip("symlink creation requires privilege on this platform")
    result = aa4_run_record_sink.RunRecordSink(root)({"run_id": "AA4-RUN-LINK"})
    assert result["refusal"] == "PATH_OUTSIDE_ROOT"
    assert not (outside / "captured.json").exists()
```

### WR-07: The "identical predicate" control re-implements the predicate instead of calling it

**File:** `tests/test_aa4_run_orchestration.py:562-577`

**Issue:** The docstring promises "a successful-shaped record must be reported as an offender by the
identical predicate the real assertion depends on." The control instead retypes the boolean
expression inline. `_offending_run_records` is never called on the synthetic record, so inverting a
condition inside `_offending_run_records` leaves both the real assertion and its control green.

**Fix:** make `_offending_run_records` take the records it filters, and call it in both places:

```python
def _offending_run_records(records: list[dict]) -> list[dict]:
    return [r for r in records
            if r.get("record_kind") == "SEALED_RUN_RECORD"
            and (r.get("execution_state") != "EXECUTION_BLOCKED"
                 or r.get("result_state") != "UNRESOLVED"
                 or r.get("aggregate_underlying_result") == "PASS")]

assert _offending_run_records(_committed_records()) == []
assert _offending_run_records([synthetic_record]) == [synthetic_record]
```

Also drop `assert synthetic_offender_dir.exists()` (line 578) — it asserts a directory this test
already globbed, and carries no information.

### WR-08: Two assertions depend on the process working directory

**File:** `tests/test_aa4_run_record_sink.py:116-117`

**Issue:**

```python
    assert Path("pyproject.toml").is_file() is True
    assert Path("evidence").exists() is False
```

Both are CWD-relative. Run pytest from anywhere but the repository root and the first fails for an
unrelated reason; `--basetemp` does not change CWD but nothing pins it. Worse, the second asserts a
repository-wide invariant (`evidence/` must not exist) inside an unrelated parametrized test, so any
future work that creates the gitignored `evidence/` directory fails this test seven times with a
message about path escape. It is also a weak check for the property it claims: a run_id escape would
land in `tmp_path`'s *parent*, not in `evidence/`.

**Fix:** use `REPO_ROOT`-anchored paths, move the real-root invariant into
`test_full_suite_never_writes_the_real_evidence_root` where it belongs, and assert the property that
actually matters here:

```python
    assert sorted(p.name for p in tmp_path.parent.glob("*.json")) == []
```

### WR-09: The sealed-record schema does not enforce the gate-trail shape it is cited for

**File:** `schemas/aa4_sealed_run_record.schema.json:70-74`, `:30`

**Issue:** `gate_trail` has `minItems: 5` and no `maxItems`, no `uniqueItems`, and no requirement
that the five gate names each appear. Measured — this record validates:

```
gate_trail: nine identical {"gate":"underlying_results","outcome":"PASSED",...} entries
sealed_at_utc: "AAAAAAAAAAAAAAAAAAAA"     (20 A's; only minLength: 20 applies)
underlying_results: all three PASS, aggregate_underlying_result: "FAIL"
-> VALID
```

D4-11's requirement is "one entry per gate, always." The schema enforces "at least five entries of
some gate." `test_gate_trail_rejects_four_entries` pins only the lower bound; nothing pins the upper
bound or the per-gate coverage. `sealed_at_utc` is the one timestamp on the persisted artifact and
carries no pattern at all, while `run_id` beside it carries a full one — an inconsistency in rigour
at the same boundary.

**Fix:**

```json
    "sealed_at_utc": {
      "type": "string",
      "pattern": "^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}\\+00:00$"
    },
    "gate_trail": {
      "type": "array", "minItems": 5, "maxItems": 5,
      "items": { "$ref": "#/$defs/gate_trail_entry" }
    }
```

and add a test asserting the five `gate` values in a trail are pairwise distinct (JSON Schema cannot
express that on a sub-property; a behavioural assertion is the right place).

### WR-10: Raw sink output is copied verbatim into the governed envelope

**File:** `src/hayes_verify/aa4_run_orchestration.py:1153`

**Issue:** `_merge_detail(detail_by_code, code, "record_persistence", dict(sink_result))` copies an
injected seam's return value straight into `envelope.detail.by_code`. Every other seam in this module
is deliberately handled the opposite way — `_call_upstream_envelope_provider`'s docstring states
"The returned detail dict is this module's own synthetic dict -- never raw provider output (the
CR-02(a) precedent)." The sink is the one seam that gets the pass, and it is the seam most likely to
carry filesystem strings.

**Fix:** project the three fields the module actually needs:

```python
    for code in gate5_codes:
        _merge_detail(detail_by_code, code, "record_persistence", {
            "refusal": sink_result.get("refusal") if isinstance(sink_result.get("refusal"), str) else None,
            "written": sink_result.get("written") is True,
            "refusal_detail_keys": sorted(sink_result.get("refusal_detail", {}))
                                   if isinstance(sink_result.get("refusal_detail"), dict) else [],
        })
```

Note the same laxity exists in `_call_upstream_envelope_provider` itself (line 536 returns the raw
provider dict when it is a dict); the docstring's claim only describes its two failure branches.

### WR-11: The Z-versus-offset test would pass with a normalizer broken identically for both forms

**File:** `tests/test_aa4_run_orchestration.py:1038-1039`

**Issue:** The test asserts only that the two outcomes agree:

```python
    assert _codes(zulu_outcome.envelope) == _codes(offset_outcome.envelope)
    assert zulu_outcome.envelope["primary_reason"] == offset_outcome.envelope["primary_reason"]
```

A `normalize_utc_instant` that returned `None` for both shapes, or that marked both as expired, keeps
both sides equal and passes. The docstring's stated hazard is a *spurious* `ORCH_AUTHORIZATION_EXPIRED`
on the offset form; the assertion that would catch it is absent. The clock is pinned exactly on
`window_start_utc`, so the correct expectation is knowable.

**Fix:**

```python
    for outcome in (zulu_outcome, offset_outcome):
        assert module.ORCH_AUTHORIZATION_EXPIRED not in _codes(outcome.envelope)
    assert _codes(zulu_outcome.envelope) == _codes(offset_outcome.envelope)
```

### WR-12: `_merge_detail` is first-write-wins within one check name

**File:** `src/hayes_verify/aa4_run_orchestration.py:885-889`

**Issue:** `detail_by_code.setdefault(code, {}).setdefault(check_name, detail)` keeps only the first
detail for a given `(code, check_name)` pair. All three gate-1 outcomes share the check name
`"underlying_results"`, so if two upstream modules ever report the same code, the second module's
evidence is silently dropped — the same class of loss the docstring says the function was written to
prevent ("never last-write-wins"), just inverted. Currently masked because upstream codes are
module-prefixed and (per WR-02) gate-1 detail never surfaces at all; fixing WR-02 makes it live.

**Fix:** key the inner dict by contributor as shown in WR-02's fix, or accumulate a list rather than
`setdefault`-ing a single dict.

### WR-13: `aggregate_underlying_results` raises on a non-iterable

**File:** `src/hayes_verify/aa4_run_orchestration.py:748`

**Issue:** `set(classifications)` raises `TypeError` for `None` (measured). The parameter is typed
`object` and the module docstring states "No governance condition raises. Every outcome -- including
every provider exception -- is a returned dict a downstream caller can capture (D-05)." The function
is public and reachable from tests. `seal_blocked_run` always passes a tuple, so this is a contract
gap rather than a live path.

**Fix:**

```python
    if not isinstance(classifications, (list, tuple, set, frozenset)):
        return "UNRESOLVED"
    present = set(classifications)
```

### WR-14: The real-evidence-root emptiness check is order-dependent

**File:** `tests/test_aa4_run_record_sink.py:239-250`

**Issue:** Arm one asserts `EVIDENCE_RUNS_DIR` holds no `*.json` at the moment this test runs.
Pytest's default collection order is file-alphabetical, so any test in a later-sorting file that
wrote to the real root would not be detected. Arm two (the AST sweep) is the durable half; arm one
reads as a stronger guarantee than it gives.

**Fix:** move arm one into a session-scoped `autouse` fixture in `conftest.py` that asserts the root
is untouched at both session start and session finish, and leave the AST sweep here.

---

## Info

### IN-01: Gate 1's `unmet_prerequisite` uses a different vocabulary from every other gate

**File:** `src/hayes_verify/aa4_run_orchestration.py:973-977`

Gate 1 emits `"aa4_real_evidence:FAIL"` while gates 2-5 emit an `ORCH_` code. It is intentional and
tested (`tests/test_aa4_run_orchestration.py:1156-1160`), but the sealed record's
`unmet_prerequisite` field is typed `["string","null"]` with no discriminator, so a downstream
consumer has to parse two shapes out of one field. Consider an adjacent
`unmet_prerequisite_kind: "code" | "module_classification"` if the record is ever consumed
programmatically.

### IN-02: The authorization window is inclusive at both ends and the end boundary is untested

**File:** `src/hayes_verify/aa4_run_orchestration.py:864`

`instant > normalized_end` means `instant == window_end_utc` is in-window. Defensible, but
undocumented and unpinned: `test_timestamp_offset_form_does_not_change_the_refusal` exercises the
*start* boundary exactly, and nothing exercises the end. Add the mirror case at
`window_end_utc` and at `window_end_utc + 1s`.

### IN-03: `record_sha256` serializes the record a second time

**File:** `src/hayes_verify/aa4_run_record_sink.py:110-114`, `:176-177`

`RunRecordSink.__call__` calls `serialize_record` then `record_sha256`, which calls
`serialize_record` again. Correct (and deliberately so, since the digest must be of the serialized
form), but a `record_sha256_of(serialized: str)` overload would make the "one serializer" invariant
of D4-03 visible at the call site rather than implied.

### IN-04: Twenty-five lines in the orchestration module exceed the configured line length

**File:** `src/hayes_verify/aa4_run_orchestration.py:667, 700, 734, 785, 793, 831, 832, 835, 885, 920, 971, 1061` (and 13 more)

`pyproject.toml:30` sets `line-length = 100`. Ruff's default rule selection does not include `E501`,
so this does not fail lint, but the rest of the file and both sibling modules keep to 100. Per
CLAUDE.md's protected-worktree rule, reformat only these files, never repo-wide.

---

_Reviewed: 2026-08-30T00:12:48Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
