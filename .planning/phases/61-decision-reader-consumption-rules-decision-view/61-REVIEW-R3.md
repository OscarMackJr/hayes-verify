---
phase: 61-decision-reader-consumption-rules-decision-view
reviewed: 2026-11-22T16:27:11Z
depth: deep
files_reviewed: 5
files_reviewed_list:
  - src/hayes_verify/ems_v2_decision_reader.py
  - tests/test_ems_v2_decision_reader.py
  - tests/test_ems_v2_decision_reader_purity.py
  - tests/test_ems_v2_decision_view.py
  - docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md
findings:
  critical: 1
  warning: 1
  info: 3
  total: 5
status: issues_found
---

# Phase 61: Code Review Report, round 3

**Reviewed:** 2026-11-22T16:27:11Z
**Depth:** deep (round 3, re-review after the R61E-02 gap closure, EV61-I `91fb0e36ca`)
**Files Reviewed:** 5. The scope was given explicitly. No git-diff fallback was used.
**Status:** issues_found
**HEAD:** `b9788285400b6030ae686226c26be629c0c0ae42`

## Severity rubric

This is the rubric of `61-REVIEW.md`, unchanged.

- **Critical.** For some input that `read_decisions` or `reader_problems` accepts without a refusal, one of these
  fails:
  - an E4 consumption rule;
  - a D61-01..06 decision;
  - a property the module states for itself (purity, no network).

  The reachable path must be shown by a probe that I ran. It must be gap-closed before plan 61-05.
- **Warning.** A refusal path fails open without, by itself, producing a wrong decision. That covers:
  - a non-refusal exception;
  - input silently normalised;
  - unchecked text that can forge or corrupt the view;
  - a semantics value that is read but never checked.

  It should be fixed. How to handle it is the developer's call.
- **Info.** A blind spot in a check, or a reading for the developer, with no wrong output today.

## Summary

What I read:
- the module (MOD) and the three test files (TR, TP, TV), and the committed view;
- `61-REVIEW.md` and `61-REVIEW-R2.md`;
- `61-RULINGS-EXECUTE.md` (R61E-01, R61E-02 and both scope sections) and `61-RULINGS-GAP.md`;
- `61-CONTEXT.md` (D61-01..06 and the three E4 consumption rules);
- `61-10-SUMMARY.md` (Closes line, agent recommendations 1-6, the forced-change measurement);
- the EV61-I diff `4632321155..91fb0e36ca`.

How the tests ran: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`, one file at a time. The
venv python process count was 0 before each run. TR gave `41 passed`, TP `12 passed` and TV `8 passed`, all exit 0.

How the probes ran:
- All probes ran in memory from the repository root as `./.venv/Scripts/python.exe -B <probe>`.
- Each ran through `61-11-rv-runner.py`. The runner replaces `urllib.request.urlopen` with a recorder that raises, and
  records and refuses `socket.socket.connect` and `socket.create_connection`.
- `hayes_verify.ems_v2_decision_reader.__file__` resolved to this repository (T-1-28).
- The scratch directory is
  `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/6080bcc5-3c78-48a3-b483-57dd2a637776/scratchpad/p61/`.
- New probes: `61-11-rv-container.py`, `61-11-rv-container2.py`, `61-11-rv-strsub.py`, `61-11-rv-partition.py`,
  `61-11-rv-net.py`, `61-11-rv-net2.py`, and the kill measure `61-11-rv-kills.py`.
- **The recorder logged zero calls in every run**, the round-1 and round-2 probes included.

### WR61R2-01..03 (R61E-02)

| ID | Verdict | Closing commit | Probe result at HEAD |
|---|---|---|---|
| WR61R2-01 | closed | EV61-I `91fb0e36ca` | `a{4294967296}`: REFUSED `DR15: the schema could not be checked (OverflowError)` from both `reader_problems` and `read_decisions`. 600 nested groups (B1) and the `patternProperties` key (B2): REFUSED DR15 `(RecursionError)`. Control `(?P<x`: REFUSED DR15 `not a valid 2020-12 schema`. Orchestrator repro: REFUSED `['DR15']` |
| WR61R2-02 | closed | EV61-I `91fb0e36ca` | `NOT_APPLICABLE:80`, `NOT_APPLICABLE ` and `EXEMPT`: REFUSED DR13, n=1 each. Orchestrator repro: REFUSED `['DR13']`. A reordered vocabulary is still ACCEPTED, and the header order follows the copy |
| WR61R2-03 | closed for every field value of an exact `ReaderInputs` | EV61-I `91fb0e36ca` | D1 PurePosixPath path, D2 `None`, D3 `str` bytes, D4 memoryview: REFUSED DR00, n=1 each. D1s, a `str` path with LF: REFUSED DR20. Orchestrator repro: REFUSED `['DR00']`. The same forgery comes back through the container type: CR61R3-01 and WR61R3-01 |

**The partition question.** Does the DR13/DR20 split leave a vocabulary entry that neither rule refuses but that is
not a 2.0.3 result? It does not, by these full walks (`61-11-rv-partition.py`):
- Every code point from U+0000 to U+10FFFF as a one-character entry: 0 escape both predicates.
- 24 crafted strings (the three results with trailing space, `:` or `_`, a zero-width space, a tab, a lower-case
  form, and others): the only entries neither rule refuses are the three results themselves.
- The same 24 strings, each added to the real vocabulary and run through the reader: 0 accepted.
- Every ordered vocabulary of length 0 to 4 drawn from the three results plus three decoys (517 in total), run
  through the reader: 6 accepted, and each is a permutation of the three results.

The vocabulary is therefore exactly the three results once DR01 (no repeats) and DR13's row-in-vocabulary check are
counted in, as 61-10 recommendation 1 says.

### The nine round-1 IDs, re-probed for regression

None regressed. Every probe was refused as in round 2.

| ID | Probe result at HEAD |
|---|---|
| CR61-01 | P1 and the orchestrator repro: REFUSED `DR02: condition_states is [... 'UNKNOWN'], not [...]` |
| CR61-02 | P2 x3: REFUSED DR13, n=1 each. Orchestrator repro: REFUSED DR13. R2 block G (relabel3, swap, rename-all): REFUSED DR13 |
| CR61-03 | P5: REFUSED DR15 `$ref 'https://example.invalid/state.json'`, with `urlopen calls: []`. Orchestrator repro: REFUSED, calls `[]` |
| WR61-01 | P3: REFUSED `DR07: condition_combination is 'ANY_CONDITION_MAY_MATCH'` |
| WR61-02 | P4a: REFUSED DR07 (rule keys). The five P4b flags: REFUSED DR14 each. P4c: REFUSED DR01 |
| WR61-03 | P6a: REFUSED DR15 n=2. P6b: REFUSED DR15 n=1. P6c: REFUSED DR15 + DR22. No KeyError or TypeError |
| WR61-04 | P8a-P8e: REFUSED DR20. P9a/P9b: REFUSED DR13 + DR20. P9c: REFUSED DR01. P9d: REFUSED DR13. Orchestrator repro2: REFUSED DR20 |
| WR61-05 | P7: REFUSED `DR00: authority: not JSON (duplicate key ...)`. P7b: REFUSED `DR00 ... the constant NaN is not JSON` |
| WR61-06 | Probe 4: `DR00: <input>: nested too deeply to parse` for the authority, the record and the schema |

IN61-01..03 are unchanged. Probe 3 still gives `home/expanduser/cwd allowlist: [] env: []` and a not-wired walk of
`([], 1)`.

### Did the gap make IN61R2-01..04 worse?

No.
- **IN61R2-01 is better.** At HEAD, `61-09-rv-mutants.py` (50 tests per mutant) leaves 5 survivors where round 2 left
  7. K5 and K6 now kill the two DR20 path mutants. Still surviving:
  - the DR13 `outside applicability_vocabulary` half;
  - the DR15 record-target shape;
  - the DR20 target-commit value check;
  - the DR20 prerequisite-element text check;
  - `$recursiveRef` in `REFERENCE_KEYS`.
- **IN61R2-02 is unchanged.** E1 (`1e400` in the authority) is still ACCEPTED, and E2 is still refused by DR01.
- **IN61R2-03 is extended, not worsened.** 61-10 adds three more recommendations: the `_header_key_ok` partition, the
  unwidened `": "` ban, and exact type tests. Each refuses more input, and none accepts any that was refused before.
- **IN61R2-04 is unchanged in kind.** `EXPECTED_RESOLUTION` is now read at lines 665, 668 and 670, all inside
  `_dr13_resolution_result`. The result literals are still only at lines 91-95. The new read (`expected = set(...)`)
  compares; it builds no result. Still no committed test pins either fact.

### The gap change itself

- **Additive-only rule.** It was kept. TR changed by 71 insertions and 0 deletions. MOD has 5 removed lines:
  - three replaced docstrings;
  - the old `parse_inputs` docstring;
  - DR20's header-key condition, now `not _header_key_ok(value)`, which has the same truth table.

  TP, TV and the view are byte-unchanged since the round-2 HEAD, and the generator test passes.
- **Kills K1-K6, as a measure.** `61-11-rv-kills.py` uses a fresh tmp root, 61 tests per mutant, and 0 network calls.
  - It reproduces 61-10's lines exactly: the control survives, and K1-K6 are each killed by the same tests 61-10
    names.
  - Two extras are killed: R4 (`_header_key_ok` without the `": "` ban) and R5 (the type check skipping the two
    paths).
  - Three extras survive: R1, R2 and R3 (IN61R3-01, IN61R3-02).
- **New checks failing open.** All three new checks fire before anything they guard is used. There is one exception:
  the DR00 check covers the six fields but not the object that carries them. `read_decisions` then reads every field
  a second time after the check. Results: CR61R3-01 and WR61R3-01.
- **DR15's `except Exception`.** It wraps only `check_schema`. The metaschema is bundled, and the reference walk runs
  first, so no retrieval can sit behind it. Every exception still becomes a refusal, never an acceptance.
  `BaseException`s that are not `Exception`s (KeyboardInterrupt, SystemExit) still propagate, which is correct.
  Nothing a refusal should report is hidden.
- **Any new half vacuous, or tripping more than its own tag?** None. `_assert_load_bearing` checks the own-tag
  condition, and the two new DR00 tests assert the exact problem list `[f"DR00: {field} is not {kind}"]`.
- **Can the view still be forged or drift?**
  - Drift: no. TV regenerates and compares bytes.
  - Forgery through data: no, by every probe above.
  - Forgery through a `ReaderInputs` subclass: yes (CR61R3-01, probe C4).
- **Network, environment, process, git.**
  - Round 2's A3 ("draft-04 `id` subschema with a local `$ref`") was refused for a reason the probe made itself. It
    replaced the real `$defs`, so the error is `PointerToNowhere: '/$defs/state'`, and its `$ref` sat under a facts
    key (`q`) that the record never holds.
  - I re-ran the question with the reference actually reached: `61-11-rv-net.py` N0-N5 and `61-11-rv-net2.py` M1-M6.
    They cover an inline draft-04 `id`, a draft-04 `id` one level inside a draft-04 subschema (where Draft4's
    `descend` moves the base), and `https:`, `file:` and relative ids. All give 0 urlopen calls and 0 socket calls,
    and none raises a non-refusal exception.
  - MOD names no environment, process, git or network API, and the TP tests pass.

## Critical Issues

### CR61R3-01: `read_decisions` checks one read of its input and resolves from another

**File:** `src/hayes_verify/ems_v2_decision_reader.py:916-921` (the second `parse_inputs`), `956-960` (fields read a
third time), `213-229` (the type check covers the fields, not the container)
**Issue:** `read_decisions` makes three separate reads of the input:
1. It calls `reader_problems(inputs)`, which parses the fields and runs DR00-DR22.
2. It throws that `Parsed` away and calls `parse_inputs(inputs)` again. It keeps only the second result
   (`parsed, _ = ...`), and its problems are never run through any rule.
3. It then reads `inputs.authority_path`, `inputs.sidecar_bytes` and `inputs.record_path` a third time.

For an exact `ReaderInputs`, the three reads cannot differ, because the fields are tuple slots. But
`_input_type_problems` pins the exact type of each field, not of `inputs`. A `ReaderInputs` subclass passes
(`isinstance` true) and may define the fields as properties. Every value it returns is exact `bytes` or exact `str`,
yet a later read can differ from the checked one.

**Reproduction** (`61-11-rv-container2.py`, `61-11-rv-container.py` C4). The subclass `Nth` returns the real copy for
the 4 `authority_bytes` reads made inside one `reader_problems` call. After that it returns a copy whose
`(NO_RULE_WILL_BE_PUBLISHED, ALWAYS)` row says `NOT_APPLICABLE`. Passed directly, that copy is refused by DR13.
```
control: the forged copy passed directly: ["DR13: the ('NO_RULE_WILL_BE_PUBLISHED', 'ALWAYS') row has result 'NOT_APPLICABLE', ..."]
Nth: read_decisions ACCEPTED counts {'APPLICABLE': 3, 'NOT_APPLICABLE': 18, 'APPLICABILITY_UNRESOLVED': 59}
   NO_RULE_WILL_BE_PUBLISHED controls: 18 results: ['NOT_APPLICABLE']
   authority_blob shown: e8637ed0aa94f616be1edcb96edb65a4d5a6843e blob of the bytes resolved: a1cbe0df5fb0d6f57f9d8d712482f45c9424fc34
   view: ['result_APPLICABLE: 3', 'result_NOT_APPLICABLE: 18', 'result_APPLICABILITY_UNRESOLVED: 59']
C4 (record_path re-read differs): ACCEPTED; view result_NOT_APPLICABLE lines: [(9, 'result_NOT_APPLICABLE: 80'), (27, 'result_NOT_APPLICABLE: 0')]
Plain subclass (no properties): {'APPLICABLE': 21, 'NOT_APPLICABLE': 0, 'APPLICABILITY_UNRESOLVED': 59}
```
This accepted input breaks four things:
- **E4 rule 1:** 18 `NO_RULE_WILL_BE_PUBLISHED` controls read NOT_APPLICABLE.
- **D61-06:** the header names the blob of a copy that is not the one resolved.
- **The module's stated purity (D61-04):** the result depends on how many times the reader touches an attribute.
- **WR61R2-03's purpose:** probe C4 renders the same forged `result_NOT_APPLICABLE: 80` line above the real `0` that
  round 2 showed. This time it arrives through the container rather than a field.

`load_inputs` always returns an exact `ReaderInputs`, so the committed view is not affected.

**Grading note.** This meets the rubric's Critical text literally: `read_decisions` accepts an input without refusal,
and an E4 rule fails, shown by a probe I ran. The input is caller-supplied code (a property), not data. D61-04 frames
the reader as a pure function over bytes, and a caller able to write such a subclass could also build a
`DecisionRead` by hand. The developer may regrade it on that reading. I have not downgraded it myself. 61-10's exact
type check was added precisely so that a subclass could not change behaviour through a field (recommendation 4), and
the same reasoning reaches the container.

**Fix:** make one checked read the only read. Refuse any container that is not exactly a `ReaderInputs`, and resolve
from the `Parsed` the rules checked:
```python
def _checked(inputs: object) -> tuple[Parsed | None, list[str]]:
    if type(inputs) is not ReaderInputs:
        return None, [f"DR00: inputs is not a ReaderInputs ({type(inputs).__name__})"]
    parsed, problems = parse_inputs(inputs)
    if parsed is None:
        return None, problems
    for tag in sorted(REFUSAL_RULES):
        problems.extend(REFUSAL_RULES[tag](parsed))
    return (None if problems else parsed), problems


def reader_problems(inputs: ReaderInputs) -> list[str]:
    return _checked(inputs)[1]


def read_decisions(inputs: ReaderInputs) -> DecisionRead:
    parsed, problems = _checked(inputs)
    if problems or parsed is None:
        raise DecisionReaderRefusal(problems)
    inputs = parsed.inputs  # an exact ReaderInputs: tuple slots, read once each
    ...  # build from parsed.doc / parsed.record, never parse_inputs again
```
Add a DR00 case with the `Nth` subclass, the C4 subclass, a plain subclass and a `SimpleNamespace`, each refused with
the one DR00 problem.

On the forced-change question: DR00 is not in `REFUSAL_RULES`, so the 22-rule table test is untouched. Every
existing test builds its inputs with `load_inputs` or `_replace`, and both return an exact `ReaderInputs`. This
should be additive, but the executor must measure that before it is claimed.

## Warnings

### WR61R3-01: an argument that is not a `ReaderInputs` raises AttributeError, not a refusal

**File:** `src/hayes_verify/ems_v2_decision_reader.py:213-224`, `885-888`, `916-918`
**Issue:** `_input_type_problems` reads `inputs.authority_bytes` and the other fields before anything checks what
`inputs` is. `None` or a plain 6-tuple makes both public entry points raise AttributeError (`61-11-rv-container.py`
C1, C2):
```
C1 inputs=None: reader_problems NON-REFUSAL AttributeError: 'NoneType' object has no attribute 'authority_bytes'
C1 inputs=None: read_decisions NON-REFUSAL AttributeError: 'NoneType' object has no attribute 'authority_bytes'
C2 inputs=plain 6-tuple: reader_problems NON-REFUSAL AttributeError: 'tuple' object has no attribute 'authority_bytes'
```
This is the WR61R2-03 D3/D4 class (a non-refusal exception, against the "a rule is total" note in the module),
reached one level up. A duck type with the real values (C3, `SimpleNamespace`) is ACCEPTED with 21/0/59. That is
harmless while its values are consistent, but it is the opening CR61R3-01 uses.
**Fix:** the same `type(inputs) is not ReaderInputs` check as in CR61R3-01, run before any attribute is read. Add
`None` and `tuple(real_inputs())` to `test_reader_inputs_of_the_wrong_type_are_refused`, or to a sibling test so that
no existing assertion changes.

## Info

### IN61R3-01: the exact-type half of the DR00 check is guarded by no test

**File:** `src/hayes_verify/ems_v2_decision_reader.py:228`; `tests/test_ems_v2_decision_reader.py:483-521`
**Issue:** Kill R1 replaces `type(value) is not kind` with `not isinstance(value, kind)`. It survives all 61 TR, TV and
TP tests (`61-11-rv-kills.py`). The seven DR00 cases (Path, None, str, memoryview, bytearray, str) are all of
unrelated types, so `isinstance` refuses them too. Yet the exact test is load-bearing (`61-11-rv-strsub.py`).

Under R1:
- a `str` subclass whose `__format__` appends `"\nresult_NOT_APPLICABLE: 80"` is ACCEPTED. Its characters are clean,
  so DR20 passes, and the f-string renders the forged line 9 above the real line 27;
- a `bytes` subclass whose `count` returns 0 hides CRLF record bytes from DR21: ACCEPTED, where plain CRLF bytes are
  refused.

At HEAD, both are REFUSED `DR00: ... is not str/bytes`. 61-10 recommendation 4 is correct today, but nothing would
turn red if it were loosened.
**Fix:** optional. Add a `str` subclass with `__format__` and a `bytes` subclass with `count` to the DR00 type test.

### IN61R3-02: two more choices in the gap code are guarded by no test (in-memory deletion)

**File:** `src/hayes_verify/ems_v2_decision_reader.py:392`, `674`
**Issue:** Both survive all 61 tests:
- **R2**, which narrows DR15's `except Exception` to `except (OverflowError, RecursionError)`. The tests cover
  exactly those two classes, so the docstring's claim of "any exception" is pinned only for them. I found no third
  class that `check_schema` raises from JSON input, so there is no wrong output today.
- **R3**, a DR13 partition by `_cell_text_ok` instead of `_header_key_ok`. It is harmless: an entry holding `": "`
  would then carry DR13 as well as DR20, still refused. No test adds a vocabulary entry with `": "` to the DR20 leg,
  so the single-tag claim of the partition (recommendation 1) is pinned only for `|` and non-ASCII entries.

**Fix:** optional. Add a DR20 half that appends `"X: Y"` to the vocabulary, so that R3 turns the DR20 leg red. R2
needs a third exception class, or an in-memory `check_schema` stub that raises, for example, `ValueError`.

### IN61R3-03: no committed test pins no-retrieval for a foreign-dialect nested `$schema` with `id`

**File:** `src/hayes_verify/ems_v2_decision_reader.py:335-355`; `tests/test_ems_v2_decision_reader_purity.py`
**Issue:** `_reference_problems` pins `$id` and the three reference keywords. It does not look at `id` (the draft-04
identifier) or at a nested `$schema`. jsonschema's `evolve` picks the validator class from a subschema's `$schema`,
so a draft-04 subschema is validated by Draft4, and Draft4's `descend` honours `id` (M2 is ACCEPTED, resolving
`#/definitions/a` inside the moved base).

No retrieval happens today: 0 calls across N0-N5 and M1-M6, including `https:` and `file:` ids. That is because
`referencing` finds the moved base as a subresource, not because of anything the reader checks. Round 2's A3, which
was meant to cover this, was refused by its own `$defs` replacement (see Summary). CR61-03's guarantee for this shape
therefore rests on library behaviour, with no test that would fail if it changed.
**Fix:** optional. Either add the M1/M3 shapes to `test_the_schema_reference_check_is_load_bearing` as a
recorder-backed no-call assertion, or refuse a nested `$schema` other than 2020-12 in the reference walk. The second
is a behaviour change. Round 2 recorded a foreign `$schema` as accepted (IN61R2-03), so it would be the developer's
call.

---

_Reviewed: 2026-11-22T16:27:11Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
