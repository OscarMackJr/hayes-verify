---
phase: 09-coverage-matrix-portfolio-certification-gate
reviewed: 2026-09-03T11:51:00Z
depth: deep
head: 5841686f22
files_reviewed: 11
files_reviewed_list:
  - src/hayes_verify/portfolio_coverage_matrix.py
  - src/hayes_verify/portfolio_certification_gate.py
  - schemas/portfolio_coverage_matrix.schema.json
  - schemas/portfolio_certification_outcome.schema.json
  - tests/test_portfolio_coverage_matrix.py
  - tests/test_portfolio_coverage_matrix_schema.py
  - tests/test_portfolio_certification_gate.py
  - tests/test_portfolio_certification_outcome_schema.py
  - tests/test_portfolio_purity.py
  - tests/test_portfolio_phase_governance.py
  - tests/test_portfolio_certification_record.py
findings:
  critical: 3
  warning: 9
  info: 7
  total: 19
status: issues_found
remediation:
  critical_fixed: 3
  critical_open: 0
  warning_open: 9
  info_open: 7
  dispositioned: 2026-09-03
  commits: [5e60ddf61d, 9a07ef8ac2, e19566e534]
---

# Phase 9: Code Review Report

**Reviewed:** 2026-09-03T11:51:00Z
**Depth:** deep (cross-module: gate ↔ matrix ↔ envelope schema ↔ plan text)
**Files Reviewed:** 11
**Status:** issues_found

## Remediation Status

Added 2026-09-03, after the review body below. The review's findings are left **exactly as
written** — this section records what was done about them, and nothing in the body has been edited
to match.

**The three critical findings are closed.** The developer was presented with three options (fix all
three now as Phase 9 remediation; fix CR-02 only; defer all three to the maintenance/cleanup
milestone) and dispositioned them **fix all three now** on 2026-09-03.

| Finding | Disposition | Commit | Enforcing checks added |
|---|---|---|---|
| CR-02 — anchor durability read via `is False` | Fixed | `5e60ddf61d` | `::test_an_anchor_whose_durability_cannot_be_determined_is_malformed_never_durable` (6 shapes), `::test_the_anchor_durability_branch_still_decides_both_well_formed_cases` |
| CR-01 — `read_state` never checked against its enum | Fixed | `9a07ef8ac2` | `::test_a_read_state_outside_the_schema_enum_is_refused_rather_than_evaluated` (5 values), `::test_both_enum_members_of_read_state_still_reach_their_own_outcome`, `::test_the_gates_read_state_enum_matches_the_matrix_and_the_envelope_schema` |
| CR-03 — `MODULE_NAME_BY_STREAM` read by no code path | Fixed | `e19566e534` | `::test_an_envelope_declaring_one_streams_id_and_anothers_module_is_refused` (real data), `::test_a_module_that_is_not_the_expected_streams_own_is_refused` (5 values), `::test_an_envelope_missing_the_module_field_entirely_is_refused`, `::test_each_streams_own_module_name_still_passes_the_binding_check` |

Every driving test above was observed **RED against the unrepaired gate** before its fix landed.
Each fix carries a boundary control, so none could be satisfied by a guard that simply refuses
everything.

**The composite fail-open is closed.** The four-row mutation table this review's Summary records
was re-run against the repaired gate, degrading the same fields in the same order:

| Mutation | Gate, before | Gate, after |
|---|---|---|
| baseline | `BLOCKED`, 3 refusals | `BLOCKED`, 3 refusals |
| `anchor_status = {}` on ruby + cpp3 | `BLOCKED`, 1 refusal | `BLOCKED`, 3 refusals |
| \+ `read_state = "UNKNOWN"` on all three | `BLOCKED`, 1 refusal | `BLOCKED`, 3 refusals |
| \+ AA4 `status = "wobble"` | **`RECOMMENDATION_PREPARED`, 0 refusals** | `BLOCKED`, 3 refusals |
| ruby envelope relabelled `stream_id: "aa4"` | no refusal at all | `BLOCKED`, 3 refusals |

The reporter no longer validates more than the fail-closed decider, which was this review's central
finding. **The baseline is unchanged**: the `BLOCKED` outcome recorded at the CERT-03 checkpoint
rested on the real, undegraded envelopes and still reproduces identically, so nothing about the
recorded certification outcome is altered by this remediation.

**One deliberate deviation from a suggested fix.** CR-01 additionally proposed restating B.1's first
conjunct as `read_state != "RESOLVED" -> None` at check 5. With the enum guard in check 1 and check
3 returning on the only other enum member, that line is a branch no input can drive and no test
could cover — and this review's own IN-01 flags a dead clause elsewhere. The conjunct is instead
discharged by a comment at check 5 naming the two checks that jointly enforce it and their driving
tests, per CLAUDE.md's rule to name the executable check rather than assert a control in prose.

**Not addressed here.** The 9 warnings and 7 info findings are untouched, including WR-07 (`ruff
check` never enforced the declared `line-length = 100`, because E501 is not in ruff's default
select) and the verifier's W-2 and W-3. WR-05's lockstep requirement *was* honoured — the test-local
permissive variant was updated alongside each fix, so its "every other check is reproduced
unchanged" claim remains true — but the duplication WR-05 objects to remains.

## Summary

Static review only. The suite state at HEAD (1162 passed, 0 failed, 0 skipped) was taken as
given; `pytest` was not invoked. All dynamic probes below were run through
`./.venv/Scripts/python.exe` against `hayes_verify` resolved from
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` (verified before each probe), and
none of them touched `tmp_path`, the object store, or git state.

The two questions the phase asked me to check resolve in opposite directions.

**`portfolio_coverage_matrix.py` holds up.** Its import closure is exactly `{__future__, typing}`
and both halves of that claim (subset via `assert_pure`, exact-set via `import_closure`) are
shipped. Its never-raise contract survived every malformed shape I could construct: non-dict
arguments, an identity list of non-dicts, duplicate identity labels, citation lists containing
`None`, recorded-state lists containing non-dicts, and non-boolean anchor values all return `None`
or build cleanly, none raise. `_envelope_boundary_ok` implements the ordered boundary checks
09-02-PLAN.md:282-289 specifies, including the two the certification gate omits.

**`portfolio_certification_gate.py` does not.** It is the deciding, fail-closed artifact, and it
validates strictly *less* of the envelope than the reporting artifact does — in the fail-open
direction, on three separate paths. Measured composite:

```
evaluate_portfolio_certification(a, r, c)
  where each envelope has read_state="UNKNOWN" and anchor_status={}
-> {'outcome': 'RECOMMENDATION_PREPARED', 'refusals': []}

build_coverage_matrix(a, r, c)   # same three inputs
-> None
```

`RECOMMENDATION_PREPARED` with zero refusals is the gate's strongest reachable output, and it is
produced here from three dicts that are not valid `stream_portfolio_envelope` instances (the
envelope schema requires 12 keys and closes `read_state` to a two-member enum; the gate names 3
keys and validates the enum of none of them). The report layer refuses the identical input. For a
gate whose entire premise is "the matrix reports; the gate decides", the decider being the more
permissive of the two is the finding this review exists to surface.

Nothing in this review proposes an affirmative outcome member, a PASS state, or a portfolio-level
verdict. Every fix below adds refusals or tightens existing ones; the refusal-only vocabulary is
correct and is left alone.

On the two specific hazards the brief named:

- **Silent-skip.** `tests/test_portfolio_certification_record.py` contains exactly one
  `pytest.skip(` call, at line 969. It is the last statement of
  `test_every_phase_nine_checkpoint_summary_is_in_a_permissible_state`, after the DEFECT assertion
  and after all seven non-vacuity controls, and it is not lexically inside any `for` block. The
  CR-06 regression at lines 834-892 correctly catches `BaseException` so it observes pytest's own
  `Skipped` type. This leg is clean.
- **Self-inclusion.** No remaining detector matches its own file's source. The four verdict-token
  fragment tuples, the five ruling-marker fragment tuples, the approver-domain fragments, and the
  `def `-keyword split in `test_the_purity_helpers_are_imported_not_copied` all hold. The one
  detector that sweeps a surface containing its own source
  (`test_no_phase_nine_file_carries_the_cpp3_approver_identifier`, whose glob reaches
  `tests/test_portfolio_phase_governance.py`) is protected by the fragment split. Writing this
  review file into the phase directory was checked against
  `test_no_phase_nine_file_name_collides_with_a_prior_phase_marker`: `09-REVIEW.md` collides with
  none of the eleven markers.

No `checkpoint:human-verify` record was read for its ruling content, re-ruled, or re-verified.
Where `09-07-SUMMARY.md` is referenced below it is only as an input to the classifier code.

---

## Narrative Findings (AI reviewer)

## Critical Issues

### CR-01: The certification gate never validates `read_state` against its enum, and check 5 omits the `RESOLVED` conjunct its own plan defines

**File:** `src/hayes_verify/portfolio_certification_gate.py:147`, `:182`, `:206-213`

**Issue.** `_REQUIRED_ENVELOPE_KEYS` requires that `read_state` be *present*, and check 3 tests it
for equality with the single literal `"BLOCKED"`. No check anywhere in the module constrains it to
`READ_STATES`. Every value other than the exact string `"BLOCKED"` — including case drift, an
empty string, `None`, and non-strings — falls through checks 3, 4 and 5 and is evaluated exactly
as if the stream had been read successfully. Measured:

```
read_state='BLOCKED'  -> 'CERTIFICATION_STREAM_UNREADABLE'
read_state='blocked'  -> None      # no refusal
read_state='UNKNOWN'  -> None      # no refusal
read_state=''         -> None      # no refusal
read_state=None       -> None      # no refusal
read_state=42         -> None      # no refusal
```

This is not a reviewer's preference about strictness. 09-04-PLAN.md:107-110 defines the B.1
*incomplete* condition as a three-way conjunction whose first conjunct is
`read_state == "RESOLVED"`:

> a stream is *incomplete* when the layer read it successfully but the commit its evidence is
> pinned to is not durably anchored — that is, `read_state == "RESOLVED"` and
> `anchor_status["reachable_from_ref"] is False` and `anchor_status["is_ancestor_of_head"] is
> False`.

The shipped check 5 tests only the second and third conjuncts. It therefore evaluates anchor
durability — and, one check earlier, the stream's own recorded status — for envelopes whose
read state is neither `RESOLVED` nor `BLOCKED`, which the plan's own definition excludes. The
sibling module gets this right: `portfolio_coverage_matrix.py:146-147` refuses any envelope whose
`read_state` is not in `READ_STATES`.

The module docstring at `:26-33` justifies this permissiveness nowhere; it asserts the opposite,
that the three envelopes are "untrusted data arriving from outside this module's own capability
boundary". Under that stated threat model an unrecognised `read_state` is exactly the input the
gate must refuse, and it is the input that (together with CR-02) produces the composite fail-open
shown in the Summary.

**Fix.** Constrain the token in check 1, where the shape checks live, and restore B.1's first
conjunct in check 5:

```python
READ_STATES: Final[tuple[str, str]] = ("RESOLVED", "BLOCKED")

    # Check 1: envelope malformed.
    ...
    if envelope.get("read_state") not in READ_STATES:
        return CERTIFICATION_ENVELOPE_MALFORMED

    # Check 5: anchor durability (B.1: read_state RESOLVED, status not blocking, anchor not durable)
    if envelope.get("read_state") != "RESOLVED":
        return None
```

Add a driving test per new branch, and cross-check the new `READ_STATES` constant against
`portfolio_coverage_matrix.READ_STATES` and the envelope schema's own `read_state` enum inside
`test_the_certification_gate_tables_match_the_adapters`.

---

### CR-02: Anchor durability is tested with `is False`, so an absent or non-boolean anchor field silences the refusal instead of raising it

**File:** `src/hayes_verify/portfolio_certification_gate.py:206-213`

**Issue.**

```python
    anchor_status = envelope.get("anchor_status")
    if not isinstance(anchor_status, dict):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if (
        anchor_status.get("reachable_from_ref") is False
        and anchor_status.get("is_ancestor_of_head") is False
    ):
        return CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE
```

`dict.get` returns `None` for an absent key, and `None is False` is `False`. The identity operator
also rejects every non-`bool` falsy value. So the refusal fires only when both keys are present
*and* are the `False` singleton; everything else is read as durable. Measured:

```
anchor={'reachable_from_ref': False, 'is_ancestor_of_head': False} -> 'CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE'
anchor={}                                                          -> None
anchor={'reachable_from_ref': None,  'is_ancestor_of_head': None}  -> None
anchor={'reachable_from_ref': 0,     'is_ancestor_of_head': 0}     -> None
anchor={'reachable_from_ref': 'false','is_ancestor_of_head': 'false'} -> None
```

The direction matters: `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE` is the only reason code that
fires on two of the three real streams today (the D7-02 exposure), and it can be silenced by
*deleting* the two fields rather than by changing them — a strictly easier mutation than falsifying
them. The `isinstance(anchor_status, dict)` guard immediately above gives the reader the
impression that malformed anchor data is caught; it catches only a non-dict container, never a
missing or wrong-typed member.

Note how the drift happened. 09-04-PLAN.md:109-110 writes the condition with subscript access
(`anchor_status["reachable_from_ref"] is False`), which would have raised `KeyError` on absence.
The implementation correctly refused to raise — but swapped in `.get()` while keeping `is False`,
converting "raises loudly" into "reports durable silently". Given the never-raise contract, the
right resolution is a third state, not either of the two.

Contrast `portfolio_coverage_matrix.py:191-194`, which defaults an absent key to `False` via
`bool(anchor_status.get("reachable_from_ref", False))` and so never reads absence as durability.

**Fix.** Require both keys, require both to be booleans, and refuse `CERTIFICATION_ENVELOPE_MALFORMED`
otherwise — an anchor whose durability cannot be determined is a malformed envelope, not a durable
anchor:

```python
    anchor_status = envelope.get("anchor_status")
    if not isinstance(anchor_status, dict):
        return CERTIFICATION_ENVELOPE_MALFORMED
    reachable = anchor_status.get("reachable_from_ref")
    is_ancestor = anchor_status.get("is_ancestor_of_head")
    if not isinstance(reachable, bool) or not isinstance(is_ancestor, bool):
        return CERTIFICATION_ENVELOPE_MALFORMED
    if not reachable and not is_ancestor:
        return CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE
```

Add parametrised cases to `test_a_malformed_envelope_is_refused_rather_than_raising` for
`anchor_status={}`, a `None`-valued member, and a string-valued member. The identical `is False`
pair in the test-local control at `tests/test_portfolio_certification_gate.py:466-469` must be
updated in lockstep (see WR-05).

---

### CR-03: `MODULE_NAME_BY_STREAM` is declared and cross-checked but never read, so the gate never binds an envelope's `module` to the stream it is evaluated as

**File:** `src/hayes_verify/portfolio_certification_gate.py:86-90`

**Issue.** The table is declared `Final`, carries a nine-line comment at `:73-81` explaining the
duplicate-then-cross-check discipline, is imported by
`tests/test_portfolio_certification_gate.py:35`, and is asserted against every adapter's own
`MODULE_NAME` by `test_the_certification_gate_tables_match_the_adapters`. It is referenced by no
code path in the module. `grep -n MODULE_NAME_BY_STREAM src/hayes_verify/portfolio_certification_gate.py`
returns exactly two lines: the comment at 80 and the definition at 86.

The consequence is not merely dead weight. The gate's only identity binding is
`envelope.get("stream_id") != expected_stream_id` at `:174`. An envelope that declares
`stream_id: "aa4"` while carrying `module: "stream_adapter_ruby"` is accepted and evaluated as
AA4, and the refusal (or non-refusal) it produces is attributed to `aa4` in the outcome object.
Measured:

```
envelope with stream_id='aa4', module='stream_adapter_ruby', durable anchor -> None (no refusal)
```

`portfolio_coverage_matrix.py:144-145` refuses exactly this shape, using the identical table. The
phase ships `test_no_certification_refusal_rests_on_another_streams_authority`
(`tests/test_portfolio_certification_gate.py:615-667`), but that test establishes the property by
running `stream_identity_authority.evaluate_claim` over the *real* envelopes at the test tier; it
proves nothing about the gate's own binding, and would pass unchanged if the `stream_id` check
were also deleted.

A `Final`-annotated, test-cross-checked table that enforces nothing is the shape CLAUDE.md's
threat-model rule exists to catch: it reads exactly like a control until someone greps for its use.

**Fix.** Use the table in check 1, in the same position the matrix uses it:

```python
    if envelope.get("stream_id") != expected_stream_id:
        return CERTIFICATION_ENVELOPE_MALFORMED
    if envelope.get("module") != MODULE_NAME_BY_STREAM.get(expected_stream_id):
        return CERTIFICATION_ENVELOPE_MALFORMED
```

and add `"module"` to `_REQUIRED_ENVELOPE_KEYS`. Add a parametrised case to
`test_a_malformed_envelope_is_refused_rather_than_raising` that deep-copies Ruby's envelope,
rewrites only its `stream_id` to `"aa4"`, and asserts `CERTIFICATION_ENVELOPE_MALFORMED` — the case
`tests/test_portfolio_coverage_matrix.py` intended to write and did not (WR-02).

---

## Warnings

### WR-01: The only non-refusing arm is proved reachable using dicts that are not valid envelopes

**File:** `tests/test_portfolio_certification_gate.py:518-542`, `:234-241`

**Issue.** `test_the_non_refusing_arm_is_reachable_at_all` is load-bearing: its own docstring says
that without it "the two-member outcome enum would have one member no test ever reaches, and the
gate's own vocabulary would be half-vacuous". The three fixtures it builds carry five keys each
(`schema_version`, `stream_id`, `read_state`, `stream_recorded_state`, `anchor_status`). The
envelope schema requires twelve; the seven missing are `module`, `identity`, `citations`,
`cross_stream_assertions`, `reasons`, `primary_reason`, and `detail`. The same is true of
`test_the_gate_accepts_a_synthetic_fully_clean_stream`'s `clean_envelope`.

These fixtures validate only because of the under-validation CR-01 and CR-03 describe. Feed them to
`build_coverage_matrix` and it returns `None`. So the phase's proof that `RECOMMENDATION_PREPARED`
is reachable at all rests on inputs no adapter can emit and the reporting layer rejects. The same
file demonstrates it knows better: `test_the_gate_refuses_an_unreadable_stream:327-346` deep-copies
a real envelope and carefully satisfies "the envelope schema's own state-to-reason coupling" for
its fixture. The clean-arm fixtures were built by hand instead.

**Fix.** Build the clean fixtures by deep-copying the three real envelopes and mutating only the
fields under test (`stream_recorded_state`'s status value, `anchor_status`), as the unreadable-arm
fixture already does. Then validate each fixture against
`schemas/stream_portfolio_envelope.schema.json` with `Draft202012Validator` before driving it, so a
fixture that stops being a real envelope shape fails loudly rather than quietly proving less.

### WR-02: `test_a_malformed_envelope_is_refused_rather_than_raising`'s `wrong_stream_id` case does not exercise a wrong `stream_id`

**File:** `tests/test_portfolio_coverage_matrix.py:132-135`

**Issue.**

```python
    else:
        assert case == "wrong_stream_id"
        malformed = copy.deepcopy(envelopes["ruby"])
        malformed["stream_id"] = "aa4"
```

The envelope is placed in the `aa4` argument position and its `stream_id` is rewritten *to* `"aa4"`
— the value expected for that position. `_envelope_boundary_ok`'s `stream_id` check at `:142-143`
passes. What actually refuses this input is the `module` check at `:144-145`, because the copied
envelope still declares `stream_adapter_ruby`. The case named after one branch drives a different,
undocumented one.

Three consequences:

1. 09-02-PLAN.md:312-314 specifies "a dict whose `stream_id` is the wrong stream for its argument
   position". The shipped case is its inverse.
2. `portfolio_coverage_matrix.py:37-40` cites this test by name as the enforcing check for
   "an envelope whose `stream_id` does not match its argument position". That branch is covered
   only incidentally, by the `missing_stream_id` case supplying `None`; no case supplies a
   *different* stream's id.
3. The sibling `tests/test_portfolio_certification_gate.py:144-147` writes the case correctly —
   Ruby's envelope unmodified, with an explicit comment — so the two files disagree on what the
   same case name means.

**Fix.** Drop the mutation and add a separate case for the module branch:

```python
    elif case == "wrong_stream_id":
        # Ruby's own envelope, unmodified, in the aa4 argument position.
        malformed = copy.deepcopy(envelopes["ruby"])
    else:
        assert case == "wrong_module"
        malformed = copy.deepcopy(envelopes["aa4"])
        malformed["module"] = "stream_adapter_ruby"
```

### WR-03: Five of `_envelope_boundary_ok`'s eight refusal branches have no driving test

**File:** `src/hayes_verify/portfolio_coverage_matrix.py:134-154`, `:113-131`

**Issue.** The parametrisation in `tests/test_portfolio_coverage_matrix.py:118-137` plus the
schema-drift test cover: non-dict, `schema_version`, `stream_id` (via `None`), and `module` (via
WR-02's accident). Nothing drives the remaining five:

| Line | Branch | Driving test |
|---|---|---|
| 146-147 | `read_state` not in `READ_STATES` | none |
| 148-149 | `_identity_is_the_five_kind_covering` fails | none |
| 150-151 | `citations` not a `list` | none |
| 152-153 | `stream_recorded_state` not a `list` | none |
| 154 | `anchor_status` not a `dict` | none |

`_identity_is_the_five_kind_covering` (19 lines, five distinct refusal paths, including the
`labels_seen == set(IDENTITY_LABELS)` duplicate-label check) has no direct test at all. This
matters because these five guards are the entire basis of the module's never-raise contract: each
one protects an unguarded subscript or iteration in `_build_column`. Delete the `citations` guard
and `build_coverage_matrix(envelope_with_citations_None, ...)` raises `TypeError` at `:174-178`;
delete the identity guard and it raises `KeyError` at `:170`. No test in the phase would notice
either. I verified the guards work as written (all five malformed shapes I constructed return
`None` and none raises); the gap is that nothing keeps them working.

**Fix.** Extend the existing `parametrize` list with one case per branch, asserting `is None` —
the same five shapes the module docstring at `:216-219` already enumerates in prose.

### WR-04: D9-15's writer detector is a name allowlist that `exec` walks straight through, and the purity gate does not close the gap

**File:** `tests/test_portfolio_purity.py:137-151`, `:154-179`

**Issue.** `_WRITE_CAPABLE_CALLEE_NAMES` pins eleven callee names plus `subprocess.*` and
`os.system`. It does not include `exec`, `eval`, `compile`, `__import__`, `os.popen`, `os.remove`,
`os.rmdir`, `shutil.*`, or `Path.touch`. Four of those are builtins requiring no import statement,
so they also evade `test_portfolio_certification_gate_import_closure_is_allowlisted` and
`..._closure_is_exactly_the_two_allowed_modules`, which analyse imports only. A single
`exec(payload)` added to any `src/hayes_verify/portfolio_*.py` module passes both gates that D9-15
relies on, and `test_no_writer_exists_anywhere_in_the_phase_nine_source_surface` stays green.

The test's own docstring frames the risk correctly — "an empty-set assertion over a broken scanner
passes exactly as loudly as over a genuinely writer-free module" — and then proves the scanner
fires only on `open`, `write`, and `subprocess.run`, the three cases it already covers.

**Fix.** Add `exec`, `eval`, `compile`, `__import__` and `popen` to `_WRITE_CAPABLE_CALLEE_NAMES`,
add `os.remove`/`os.rmdir` to the `os` branch (or generalise it the way the `subprocess` branch is
generalised), and extend `test_the_writer_detector_fires_on_a_synthetic_writer` with a synthetic
source containing a bare `exec(...)` call.

### WR-05: The permissive control duplicates 40 lines of production logic and nothing enforces its "reproduced unchanged" claim

**File:** `tests/test_portfolio_certification_gate.py:431-472`

**Issue.** `_permissive_refusal_skipping_the_read_state_check` is a hand-copied reimplementation of
`_certification_refusal_for_stream` with check 3 removed. Its docstring asserts:

> Every other check is reproduced unchanged, in the same order, so the only behavioural difference
> from the real function is the one check this test deliberately removes.

Nothing enforces that. The copy already carries its own inlined literal
`("schema_version", "stream_id", "read_state")` at `:439` instead of importing
`_REQUIRED_ENVELOPE_KEYS`, so the two have already begun to diverge textually. When either CR-01,
CR-02 or CR-03 is fixed in the production function, this copy will silently become a comparison
against a *different* algorithm, and `test_the_unreadable_arm_is_proven_capable_of_firing` will go
on passing while measuring nothing about check 3. This is the shape CLAUDE.md's rule targets: an
asserted control with no executable backing.

**Fix.** Replace the copy with a monkeypatched or parameterised skip of check 3 in the real
function, or — minimally — add an assertion that pins the equivalence, e.g. drive both functions
over a fixture matrix of envelopes in which `read_state` is `"RESOLVED"` and assert their outputs
are identical for every case, so a divergence anywhere outside check 3 turns red.

### WR-06: A module docstring cites a test that does not exist

**File:** `tests/test_portfolio_certification_outcome_schema.py:45`

**Issue.** `_blocked_outcome`'s docstring cites
`tests/test_portfolio_certification_gate.py::test_the_gate_refuses_the_real_portfolio_today`. No
such test exists. The real name is `test_the_gate_refuses_the_real_portfolio_as_measured`
(`tests/test_portfolio_certification_gate.py:110`), which the same phase cites correctly at
`tests/test_portfolio_certification_gate.py:514`.

A citation to a nonexistent test is precisely the class CLAUDE.md § "What does not satisfy it"
enumerates. It is low-impact here because the cited test does exist under a different name, but the
whole point of the repository's citation discipline is that a reader can follow the pointer.

**Fix.** Rename to `test_the_gate_refuses_the_real_portfolio_as_measured`.

### WR-07: 18 lines exceed the project's configured `line-length = 100`, and `ruff check` is green because E501 is not selected

**File:** 9 of the 11 reviewed files. Worst offenders:

| File | Line | Length |
|---|---|---|
| `tests/test_portfolio_certification_record.py` | 413 | 109 |
| `tests/test_portfolio_certification_gate.py` | 582 | 108 |
| `src/hayes_verify/portfolio_certification_gate.py` | 147 | 105 |
| `tests/test_portfolio_purity.py` | 207 | 104 |
| `src/hayes_verify/portfolio_certification_gate.py` | 34 | 103 |
| `tests/test_portfolio_phase_governance.py` | 287 | 103 |
| `tests/test_portfolio_certification_record.py` | 64, 754 | 103 |

**Issue.** `pyproject.toml` declares `[tool.ruff] line-length = 100` with no `[tool.ruff.lint]
select`, so ruff falls back to its default rule set (`E4`, `E7`, `E9`, `F`), which excludes `E501`.
`ruff check` over all nine Python files in the phase surface reports "All checks passed!" — the
acceptance criterion every plan in this phase used — while 18 lines violate the declared width. The
convention is declared and unenforced; a reviewer running the plans' own verify command cannot
detect the drift.

**Fix.** Either wrap the 18 lines, or make the declared width executable by adding
`[tool.ruff.lint] extend-select = ["E501"]`. The latter touches `pyproject.toml`, which several
plans in this milestone pin with `git diff --quiet -- pyproject.toml`, so wrapping is the
lower-friction option for this phase; the config change belongs to whichever plan owns lint policy.

### WR-08: Governance needles are unanchored substrings that fire on ordinary prose

**File:** `tests/test_portfolio_certification_record.py:82-86`, `:389-395`, `:660-672`

**Issue.** Three needle sets are matched as bare substrings with no word boundary:

- `_RULING_MARKER_THREE_FRAGMENTS` assembles `ruled`, matched case-insensitively over the whole
  recommendation document outside one bounded section. The ordinary phrase "ruled out" — which
  09-04-PLAN.md:112 itself uses ("was ruled out by 09-CONTEXT.md") — fires it.
- `RE_PRESENTATION_NEEDLES` includes `asked`, which matches inside `tasked` and `masked`. This
  module's own docstring at line 967 uses "masked".
- `_APPROVAL_ASSERTION_WORDS` includes `concur`, matching `concurrent`/`concurrently`, and
  `accepted`, matching `unaccepted`. A ruling section that mentions concurrent test runs is
  reported as a fabricated approval.

Both gates are green today, so this is a false-positive (gate-turns-red-on-honest-prose) risk, not
a bypass. The cost is that a future author of a genuine governance record has to guess which
ordinary English words are forbidden, and the failure message will not say why. Note that the
existing `_APPROVAL_ASSERTION_WORDS` comment at `:654-659` already documents having hit exactly
this problem once, with the bare `rul` stem.

**Fix.** Anchor the word-shaped needles with `re.search(rf"\b{re.escape(needle)}\b", ...)` and add
the corresponding negative controls (a sentence containing "ruled out", one containing "tasked",
one containing "concurrently") to the existing `test_the_re_presentation_needles_each_fire` and
`test_the_approval_needles_each_fire` mirrors, which already have the right shape for it.

### WR-09: The certification recommendation document is outside the bare-`python` sweep, and the bound-command check is prefix-only

**File:** `tests/test_portfolio_phase_governance.py:89-117`, `tests/test_portfolio_certification_record.py:301-307`

**Issue.** `_phase_nine_plan_files` globs `09-*-PLAN.md`, so `test_no_phase_nine_plan_invokes_a_bare_python`
never reads `09-CERTIFICATION-RECOMMENDATION.md`. That document is the one artifact in the phase a
human is meant to act on, and it carries a thirteen-row table of commands.

Its only protection is `_row_names_a_bound_command`, which strips whitespace and outer backticks
and then tests `startswith`. A middle cell reading ``` `git log --oneline`, then
`python -m pytest -q` ``` is accepted, because only the prefix is inspected. The T-1-28 direction
the docstring names ("a cell naming the bare interpreter") is caught only when the bare interpreter
is the *first* thing in the cell.

Latent today: I measured no bare `python` occurrence anywhere in
`09-CERTIFICATION-RECOMMENDATION.md`.

**Fix.** Add `09-CERTIFICATION-RECOMMENDATION.md` to the interpreter-binding scan surface (a second
derived glob alongside `_phase_nine_plan_files`, reusing the imported `_bare_python_invocations`),
and change `_row_names_a_bound_command` to reject a cell containing an unbound `python` token
anywhere, not merely at position zero.

---

## Info

### IN-01: Dead clause in the affirmative-outcome guard

**File:** `tests/test_portfolio_certification_gate.py:100-104` — the comprehension filters on
`isinstance(value, str)` at `:98`, so `CERTIFICATION_OUTCOMES` (a `frozenset`) can never appear in
`module_string_constants`. The `name != "CERTIFICATION_OUTCOMES"` guard at `:103` is unreachable.
Harmless, but it suggests the author believed the frozenset was in scope.

### IN-02: `CERTIFICATION_OUTCOMES` is never consulted by the code that produces the outcome

**File:** `src/hayes_verify/portfolio_certification_gate.py:119`, `:236` — `evaluate_portfolio_certification`
emits the two bare literals `"BLOCKED"` and `"RECOMMENDATION_PREPARED"`; the frozenset constrains
nothing at runtime. The docstring's framing of refusal-only as "a property of the type" is
therefore carried by the schema enum and by two tests, not by the module. The coupling *is*
test-enforced (`test_the_non_refusing_arm_is_reachable_at_all` and
`test_the_gate_refuses_the_real_portfolio_as_measured` both pin the literals by `==`), and
`test_the_certification_outcome_enum_admits_no_affirmative_value` deliberately forbids naming the
members as module constants, so no code change is proposed — recorded only so the enforcement path
is not misremembered as structural.

### IN-03: `CELL_KEYS` is not used by the code that builds the cells

**File:** `src/hayes_verify/portfolio_coverage_matrix.py:104-110`, `:198-204` — `_build_column`
hard-codes the five key strings. Drift would be caught by
`test_every_matrix_cell_value_vocabulary_is_pinned_by_measured_equality` plus the schema round-trip,
so this is documentation-only, not a hole.

### IN-04: `lower()` / `find()` index misalignment in the proximity detector

**File:** `tests/test_portfolio_certification_record.py:407-417` — `idx` is found in `text` and then
used to slice `lowered`. `str.lower()` is not length-preserving for all Unicode (e.g. `"İ".lower()`
has length 2), so a document containing such a character before an identifier would shift the
150-character window. Not reachable with the current documents; a one-line fix is to compute both
`idx` and the window on `lowered`.

### IN-05: Unreachable default in the blocking-status lookup

**File:** `src/hayes_verify/portfolio_certification_gate.py:200` —
`BLOCKING_RECORDED_STATUS.get(expected_stream_id, ())`'s default can never be taken:
`expected_stream_id` is always supplied from `STREAM_IDS` by
`evaluate_portfolio_certification:231`, and the table has an entry for all three. Defensive but
dead; a direct subscript would make a future table/`STREAM_IDS` desync fail loudly instead of
silently classifying every status as non-blocking.

### IN-06: Redundant row-count assertion

**File:** `tests/test_portfolio_certification_record.py:318` — `_section_one_rows` already raises
`AssertionError` for fewer than six data rows at `:274-277`, so `assert len(rows) >= 6` immediately
after the call can never fire.

### IN-07: The closed-judgement proximity sweep passes today on a narrow margin

**File:** `tests/test_portfolio_certification_record.py:541-558` — measured: after the bounded
exclusions, the swept `*-SUMMARY.md` surface still carries 16 closed-judgement identifier
occurrences (7×`D4-15`, 5×`D5-13`, 4×`D7-02`), and `09-06-SUMMARY.md` alone carries 11
re-presentation-needle occurrences outside its exclusion (`re-present`×9, `asked`, `presenting`).
The gate is genuinely non-vacuous — good — but it currently passes only because none of those
occurrences falls within 150 characters of an identifier. Ordinary prose editing or reflowing of
`09-06-SUMMARY.md` can turn it red with no governance change whatsoever. Worth knowing before
someone reads a future failure as a real re-presentation. No change proposed; recorded as a
measured fact.

---

_Reviewed: 2026-09-03T11:51:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
_HEAD: 5841686f22_
_Suite state taken as given (not re-run): 1162 passed, 0 failed, 0 skipped_
