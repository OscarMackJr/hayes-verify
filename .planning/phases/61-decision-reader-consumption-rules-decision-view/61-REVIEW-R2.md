---
phase: 61-decision-reader-consumption-rules-decision-view
reviewed: 2026-11-22T04:32:30Z
depth: deep
files_reviewed: 5
files_reviewed_list:
  - src/hayes_verify/ems_v2_decision_reader.py
  - tests/test_ems_v2_decision_reader.py
  - tests/test_ems_v2_decision_reader_purity.py
  - tests/test_ems_v2_decision_view.py
  - docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md
findings:
  critical: 0
  warning: 3
  info: 4
  total: 7
status: issues_found
---

# Phase 61: Code Review Report, round 2

**Reviewed:** 2026-11-22T04:32:30Z
**Depth:** deep (round 2, re-review after the R61E-01 gap closure)
**Files Reviewed:** 5. The scope was given explicitly. No git-diff fallback was used.
**Status:** issues_found
**HEAD:** `fdd4afe83bd3c7b6b81f0b366f25178f321aafb3`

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
- `61-REVIEW.md`, `61-RULINGS-EXECUTE.md` (R61E-01), `61-RULINGS-GAP.md` (R61G-01, R61G-02);
- `61-CONTEXT.md` (D61-01..06) and `61-01-PLAN.md` § The refusal rules;
- `61-06/07/08-SUMMARY.md`, with their `Closes:` lines and agent recommendations.

`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` over the three test files gives
`59 passed in 4.50s`, exit 0. The venv python process count was 0 before the run.

How the probes ran:
- All probes ran in memory from the repository root as `./.venv/Scripts/python.exe -B <probe>`.
- Each ran through `61-09-rv-runner.py`. The runner replaces `urllib.request.urlopen` with a recorder that raises, and
  makes `socket.socket.connect` and `socket.create_connection` raise.
- `hayes_verify.ems_v2_decision_reader.__file__` resolved to this repository (T-1-28).
- The scratch directory is
  `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/6080bcc5-3c78-48a3-b483-57dd2a637776/scratchpad/p61/`.
- New probes: `61-09-rv-probe2b.py` (round-1 probe 2 with its P7 read guarded), `61-09-rv-probe-new.py`,
  `61-09-rv-probe-regex.py`, `61-09-rv-trace.py`, and the mutation harness `61-09-rv-mutants.py`.
- **The recorder logged zero calls in every run**, the round-1 probes included.

### The nine ruled IDs

| ID | Verdict | Closing commit | Probe result at HEAD |
|---|---|---|---|
| CR61-01 | closed | EV61-F `8e1211d468` | P1 (and the orchestrator's CR61-01 repro): REFUSED, `DR02: condition_states is [...'UNKNOWN'], not ['KNOWN_TRUE', 'KNOWN_FALSE']` |
| CR61-02 | closed | EV61-F `8e1211d468` (R61G-01) | P2 x3: REFUSED DR13, one problem each; orchestrator three-row repro: REFUSED DR13 n=3 |
| CR61-03 | closed | EV61-G `28ef73d410` | P5: REFUSED `DR15: the schema holds $ref 'https://example.invalid/state.json' ...`, `urlopen calls: []` |
| WR61-01 | closed | EV61-F `8e1211d468` | P3: REFUSED `DR07: condition_combination is 'ANY_CONDITION_MAY_MATCH' ...` |
| WR61-02 | closed | EV61-F `8e1211d468` | P4a: REFUSED DR07 (rule keys); the five P4b flags false: REFUSED DR14 each; P4c: REFUSED DR01 |
| WR61-03 | closed | EV61-G `28ef73d410` | P6a: REFUSED DR15 n=2; P6b: REFUSED DR15 n=1; P6c: REFUSED DR15 + DR22. No KeyError or TypeError |
| WR61-04 | closed for every reproduced input | EV61-H `9abc2bf555` | P8a-P8e: REFUSED DR20; P9a/P9b: REFUSED DR13 + DR20; P9c: REFUSED DR01; P9d: REFUSED DR13; orchestrator repro2: REFUSED DR20. Two new residuals: WR61R2-02 and WR61R2-03 |
| WR61-05 | closed | EV61-G `28ef73d410` | P7: REFUSED `DR00: authority: not JSON (duplicate key ...)`; P7b: REFUSED `DR00 ... the constant NaN is not JSON`. Residual: IN61R2-02 |
| WR61-06 | closed | EV61-G `28ef73d410` | probe 4: `DR00: <input>: nested too deeply to parse` for the authority, the record and the schema. The same exception class still escapes by another path: WR61R2-01 |

The round-1 probe 2 stops at P7 at HEAD. Its unguarded `read_decisions` raises `DecisionReaderRefusal` because the
duplicate key is now refused. `61-09-rv-probe2b.py` runs the same source with that one read guarded. All later
probes in it (P7b to P9d) are refused.

### The two residual inputs of R61G-01, graded

I ran both against the module as it is, with no planned half patched in (`61-09-rv-probe-new.py`, block G):
- **relabel3** (ALL_MET->APPLICABLE; NOT_ALL_MET and NO_RULE->NOT_APPLICABLE): `REFUSED n=3 tags=['DR13']`.
- **NOT_YET_DECIDED->APPLICABLE**: `REFUSED n=1 tags=['DR13']`.
- Two more coordinated relabels are refused too:
  - the ALL_MET/NOT_ALL_MET swap: DR13 n=2;
  - a consistent rename of every result in both the vocabulary and the rows: DR13 n=5.

`61-gp-orch-residual.py` monkeypatches its planned half on top of the HEAD DR13. It gives REFUSED for all three of
its inputs: DR13 n=6, n=3 and n=1.

Grade: no finding. Neither input is accepted, so neither meets the Critical condition, and no refusal fails open.

### The gap changes themselves

- **Additive-only rule.** It was kept. I diffed the four files from the round-1 HEAD `9606da7f87`. Exactly three test
  lines were removed:
  - the rotation test's `changed = ...` read, along with the follow-the-rotation asserts that git pairs with the new
    disarmed test (R61G-01);
  - the old TV signature;
  - the bare `leg_a = ...` line, now inside the DR13 disarm (R61G-02).

  The committed view is byte-unchanged, and `test_the_decision_view_is_the_generator_output` passes.
- **D61-01 is still proved.** I tried a mutant that builds every result from `EXPECTED_RESOLUTION`
  (`resolution_table` replaced in memory). It is killed by
  `test_the_result_follows_the_copy_rows_with_dr13_disarmed` and by TV `test_the_view_follows_the_copy_and_the_record`.
  The refused-rotation test alone does not kill it. It is the disarmed test that keeps D61-01 executable.
- **Readers of `EXPECTED_RESOLUTION`.** An AST walk of MOD finds it read only in `_dr13_resolution_result` (lines 636
  and 639). The string constants `APPLICABLE`, `NOT_APPLICABLE` and `APPLICABILITY_UNRESOLVED` appear only at lines
  91-95, inside the table. No committed test asserts either fact: `RESULT_LITERALS_ONLY_IN_DR13_PIN` was a plan verify
  one-liner. The behavioural guard is the disarmed test above.
- **Did any new check fail open?**
  - One new non-refusal path: WR61R2-01.
  - No substring test is used where whole-string equality is meant. The DR13 pin uses `!=`, `_same` is `==`, and DR02
    and DR07 compare whole lists and strings.
  - The `": " in value` and `", " in element` substring tests are deliberate bans, not equality tests.
- **Is any new half vacuous, or does any trip more than its own tag?** `_assert_load_bearing` checks the own-tag
  condition, and all 59 nodes pass. The mutation harness deleted each gap check in memory and ran all 48 TR, TV and
  TP-reference test functions against it. 12 of 19 mutants were killed and 7 survived (IN61R2-01).
- **Can the view be forged or drift without a red test?** Drift: no. A change to the copy, the record, the schema or
  the renderer turns the generator test red. Forgery: yes, through two inputs DR20 does not cover (WR61R2-02,
  WR61R2-03).
- **Network, environment, process, git.**
  - A foreign root or nested `$schema`, and a foreign `$vocabulary`: ACCEPTED, 0 recorder calls.
  - A draft-04 `id` subschema with a local `$ref`, a `$ref` into a `const` holding `$id` = `SCHEMA_ID` with no root
    `$id`, and a missing local anchor: all REFUSED `DR15: the record could not be validated
    (_WrappedReferencingError)`, 0 calls.
  - A remote `$recursiveRef`: REFUSED by the reference walk.

  So a foreign `$schema` does not trigger retrieval. MOD still names no environment, process, git or network API
  (`test_the_module_names_no_environment_process_or_network_access` passes).
- **E4 over accepted inputs.** I found no accepted input that breaks an E4 consumption rule or D61-01..06:
  - DR02 pins the condition states and DR13 pins the five rows;
  - DR03 and DR10 keep a rule on RULE_PUBLISHED controls only;
  - DR22 requires every named field to be present.

  So NOT_APPLICABLE is reachable only by RULE_PUBLISHED with every named fact KNOWN_TRUE or KNOWN_FALSE and every
  condition met.
- **IN61-01..03.** They stay information. Probe 3 at HEAD still gives `home/expanduser/cwd allowlist: [] env: []` and
  a not-wired walk of `([], 1)`. IN61-03 is read again for the gap recommendations in IN61R2-03.

## Warnings

### WR61R2-01: DR15's schema self-check lets RecursionError and OverflowError out of the reader

**File:** `src/hayes_verify/ems_v2_decision_reader.py:364-367`
**Issue:** `_schema_problems` wraps `Draft202012Validator.check_schema(schema)` in `except SchemaError` only. The
validation of the record below it is wrapped in `except Exception`. `check_schema` checks the meta-schema's
`format: regex` with `re.compile`, and jsonschema's `is_regex` declares only `re.error`. A regex string that makes
`re.compile` raise anything else therefore leaves `reader_problems` and `read_decisions` as a non-refusal exception.
`MAX_DEPTH` does not help, because the nesting is inside one JSON string.

**Reproduction** (`61-09-rv-probe-regex.py`, `61-09-rv-probe-new.py` B1/B2, `61-09-rv-trace.py`). The real record and
the committed schema, with one value changed:
```
pattern a{4294967296} reader_problems NON-REFUSAL OverflowError ValueError: False
pattern a{4294967296} read_decisions NON-REFUSAL OverflowError ValueError: False
pattern 600 nested groups reader_problems NON-REFUSAL RecursionError ValueError: False
B2 schema patternProperties key with 600 nested groups: reader_problems NON-REFUSAL RecursionError
pattern invalid '(?P<x' (control: a re.error) read_decisions REFUSED DR15: the schema is not a valid 2020-12 schema
```
The trace runs `read_decisions:877 -> reader_problems:850 -> _dr15_record_schema:660 -> _schema_problems:365 ->
validators.py check_schema`. The shallowest nesting that escapes, in steps of 10, is 490.

This is the WR61-06 failure class (RecursionError, not a refusal) by a path the WR61-06 fix did not cover. It is not
a reopening of WR61-06, whose JSON-nesting inputs are all refused.

**Fix:** treat a crash of the self-check as a DR15 problem, as the next block already does:
```python
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as error:
        return [f"DR15: the schema is not a valid 2020-12 schema ({error.message})"] + shape
    except Exception as error:  # noqa: BLE001 -- a rule is total: report, never raise
        return [f"DR15: the schema could not be checked ({type(error).__name__})"] + shape
```
Add two halves to `test_the_record_schema_rule_is_load_bearing`: `properties.facts.pattern` set to `"a{4294967296}"`,
and set to 600 nested groups. This is additive.

### WR61R2-02: `applicability_vocabulary` may carry extra entries, which render as forged-looking result lines

**File:** `src/hayes_verify/ems_v2_decision_reader.py:411-418` (DR01), `618-641` (DR13), `786-790` (DR20 key ban),
`910-913`, `965`
**Issue:** The rules allow these:
- DR01 checks that the vocabulary is a list of distinct strings;
- DR13 checks that each row's result is in the vocabulary and equals the pinned result;
- DR20 bans `|`, non-printables and `": "` in each entry.

Nothing refuses a vocabulary with more than the three results the DR13 pin allows. Every extra entry becomes a
`result_<entry>: 0` header line, so the header can carry a line that a reader or a loose parser takes for a real
count.

**Reproduction** (`61-09-rv-probe-new.py`, block C). Each copy has the sidecar recomputed, and each is ACCEPTED with
21/0/59. The view's `result_` lines:
```
C vocabulary gains 'NOT_APPLICABLE:80': ['result_APPLICABLE: 21', 'result_NOT_APPLICABLE: 0',
    'result_APPLICABILITY_UNRESOLVED: 59', 'result_NOT_APPLICABLE:80: 0']
C vocabulary gains 'NOT_APPLICABLE ': [..., 'result_NOT_APPLICABLE: 0', ..., 'result_NOT_APPLICABLE : 0']
C vocabulary gains 'EXEMPT':          [..., 'result_EXEMPT: 0']
```
- `result_NOT_APPLICABLE:80` reads as "80 not applicable" to anything matching `result_NOT_APPLICABLE:\s*(\d+)`.
- `result_NOT_APPLICABLE : 0` is a second NOT_APPLICABLE line that differs from the real one by one space.
- TV's strict `partition(": ")` parse is not fooled. A human reader, or the regex above, is.

Under D61-05, a vocabulary the pinned rows can never use is an unexpected shape, and it is accepted silently. No
decision is wrong: every result still comes from the pinned rows.

**Fix:** in DR13, the only place R61G-01 lets the expected results appear, refuse a vocabulary whose entries are not
exactly the table's results:
```python
    expected = sorted(set(EXPECTED_RESOLUTION.values()))
    if sorted(vocabulary) != expected:
        problems.append(f"DR13: applicability_vocabulary is {vocabulary!a}, not the 2.0.3 results")
```
This keeps the copy's order, so the header order is still read from the copy. Add a DR13 half that appends
`"NOT_APPLICABLE:80"`. Optionally, widen the DR20 key ban from `": "` to `":"`, which 61-08's own recommendation
offers.

### WR61R2-03: `ReaderInputs` fields are never type-checked; a non-`str` path forges the header, and non-`bytes` data raises AttributeError

**File:** `src/hayes_verify/ems_v2_decision_reader.py:193-221` (DR00), `753-755` and `781-785` (DR20),
`915-919`, `952-956`
**Issue:** DR20 checks the two loader paths only `if isinstance(value, str)`. Its docstring says a non-string value
"is left to DR01, DR04 or DR15", but none of those reads `authority_path` or `record_path`. `render_decision_view`
formats them with an f-string. `_parse_object` calls `data.decode`, and `_dr21_cr_byte` calls `.count(b"\r")` on the
byte fields, with no type check. `ReaderInputs` is public. 61-08 lists building one by hand as the reason the path
check exists.

**Reproduction** (`61-09-rv-probe-new.py`, block D):
```
D1  authority_path=PurePosixPath("docs/x.json\nresult_NOT_APPLICABLE: 80"): ACCEPTED, view lines
    ['authority_copy: docs/x.json', 'result_NOT_APPLICABLE: 80', 'result_NOT_APPLICABLE: 0']
D1s the same text as a str: REFUSED DR20 (control)
D2  record_path=None: ACCEPTED, view line 'target_record: None'
D3  authority_bytes as str: NON-REFUSAL AttributeError: 'str' object has no attribute 'decode'
D4  schema_bytes as memoryview: NON-REFUSAL AttributeError
```
D1 is the WR61-04 forgery (a forged `result_NOT_APPLICABLE: 80` above the real `0`), through a value of the wrong
type rather than a string. `load_inputs` always passes `bytes` and the `str` constants, so the committed view is not
affected.

**Fix:** refuse wrong types at DR00 in `parse_inputs`, before anything is read:
```python
    problems = [f"DR00: {name} is not bytes" for name in
                ("authority_bytes", "sidecar_bytes", "record_bytes", "schema_bytes")
                if type(getattr(inputs, name)) is not bytes]
    problems += [f"DR00: {name} is not a str" for name in ("authority_path", "record_path")
                 if type(getattr(inputs, name)) is not str]
    if problems:
        return None, problems
```
Add the D1, D2 and D3 cases to a DR00 test, and a DR20 half for a `str` path holding LF. 61-08 noted that no half
disarms the path check on its own (IN61R2-01).

## Info

### IN61R2-01: seven gap checks no test guards (measured by in-memory deletion)

**File:** `src/hayes_verify/ems_v2_decision_reader.py:631-635`, `344-350`, `754-755`, `759`, `775`, `105`
**Issue:** `61-09-rv-mutants.py` deletes one check at a time in memory, then calls all 39 TR and 8 TV test functions
and TP's `test_the_schema_reference_check_is_load_bearing`, 48 in total. The no-mutant control fails 0. Twelve
mutants are killed. Seven survive with 0 failures:
- the DR13 vocabulary half (`outside applicability_vocabulary`). Every DR13 half that trips it also trips the pin;
- the DR15 record-target shape (`target lacks a string repository and commit`). P6a also trips the facts half. With
  this check deleted, a schema-`{}` record with good facts and no `target` would bring back WR61-03's KeyError;
- the DR20 authority-path value, record-path value, target-commit value, and prerequisite-element text checks;
- `$recursiveRef` in `REFERENCE_KEYS`. This one is harmless: the 2020-12 validator does not act on it.

Each check works today. None is load-bearing in the D61-05 sense of `test_<rule>_is_load_bearing`.
**Fix:** add one half per check to the owning leg:
- DR13: a vocabulary without `NOT_APPLICABLE` (round-1 P9d);
- DR15: schema `{}` with a record of good facts and no `target`;
- DR20: a `str` path with LF, a commit with LF under schema `{}`, a prerequisite element with LF on every control.

### IN61R2-02: an overflowing JSON number is accepted as infinity

**File:** `src/hayes_verify/ems_v2_decision_reader.py:173-175, 199-201`
**Issue:** `parse_constant` refuses only the literals `NaN`, `Infinity` and `-Infinity`. `1e400` is valid JSON
grammar, and Python parses it to `float('inf')` silently. Block E of `61-09-rv-probe-new.py`:
- an added `"x_big": 1e400` is ACCEPTED (21/0/59);
- `min_conditions: 1e400` is REFUSED by DR01.

No field the reader reads can carry it today.
**Fix:** optional. Pass `parse_float=_finite_float`, which raises `ValueError` when the result is not finite, and
add the case to `test_duplicate_keys_and_non_json_constants_are_refused`.

### IN61R2-03: the gap plans' agent recommendations, read against D61-05

**File:** `src/hayes_verify/ems_v2_decision_reader.py:75-84, 98-105, 208-209, 312-332, 753-790`
**Issue:** Read the way IN61-03 read DR16, DR19 and DR20. These are agent recommendations, not rulings.
- **These hold a malformed or self-contradicting authority to "unexpected shape", and read as consistent with
  D61-05:**
  - the eight pinned semantics flags (61-06): a copy that falsifies its own flags is contradictory;
  - the `$id` pin (61-07): a schema claiming another identity is not the D61-05 schema.
- **These refuse well-formed input for the implementation's or the view's sake:**
  - the 32-level depth bound (61-07);
  - the `": "` header-key ban (61-08);
  - the loader-path checks (61-08).

  They are in the same class as DR16, DR19 and DR20. They fit D61-05 only if "unexpected" is read against the
  pinned 2.0.3 shape and the view format.
- **One goes the other way and is looser than D61-05 as worded.** That is accepting a permissive schema with a
  well-shaped record (61-07). D61-05 names `schemas/ems_v2_target_classification.schema.json`. The reader accepts
  any schema bytes that pass the reference walk:
  - schema `{}`, a record holding only `facts` and `target {"repository": "x", "commit": "y"}`, and two of the eight
    facts dropped: ACCEPTED, with `target_repository: x` and `target_commit: y` in the view (block F);
  - a foreign `$schema` (blocks A1 and A2): ACCEPTED and ignored, because the validator class is fixed to 2020-12.

  No decision is wrong, and `load_inputs` always reads the committed schema. Whether the pure core should pin the
  schema bytes (a blob or sha256 constant) is the developer's call, as 61-07 says.

**Fix:** none required. Put this reading to the developer in the R61E-02 question.

### IN61R2-04: the module's two "no literal" and "table read only by DR13" facts have no committed test

**File:** `src/hayes_verify/ems_v2_decision_reader.py:88-96, 636-639`; `tests/test_ems_v2_decision_reader.py`
**Issue:** R61G-01 says the result strings appear only in DR13's table and that the table is never used to build a
result. Both hold at HEAD:
- AST: `EXPECTED_RESOLUTION` is read only in `_dr13_resolution_result`, and the result constants appear only at
  lines 91-95.

They were checked only by the gap plans' verify one-liner (`RESULT_LITERALS_ONLY_IN_DR13_PIN`), which is not in any
test file. The behavioural half is guarded: the build-from-table mutant is killed by the DR13-disarmed test and TV
leg (a). The structural half is not: for example, a renderer that printed the table would turn nothing red. Under
CLAUDE.md § Threat models, cite the disarmed test as the mitigation, not the literal gate.
**Fix:** optional. Add a TR AST test asserting that the three result strings appear only inside the
`EXPECTED_RESOLUTION` assignment, and that only `_dr13_resolution_result` loads that name.

---

_Reviewed: 2026-11-22T04:32:30Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
