---
phase: 61-decision-reader-consumption-rules-decision-view
reviewed: 2026-11-22T18:45:31Z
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
  warning: 1
  info: 1
  total: 2
status: issues_found
---

# Phase 61: Code Review Report, round 4

**Reviewed:** 2026-11-22T18:45:31Z
**Depth:** deep (round 4, re-review after the R61E-03 gap closure, EV61-J `134967be60`)
**Files Reviewed:** 5. The scope was given explicitly. No git-diff fallback was used.
**Status:** issues_found
**HEAD:** `9cb4ce4bb83c52cba32905f26cd1cb045dfc6070`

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
- the module (MOD), the three test files (TR, TP, TV) and the committed view;
- `61-REVIEW.md`, `61-REVIEW-R2.md` and `61-REVIEW-R3.md`;
- `61-RULINGS-EXECUTE.md` (R61E-01..03 and their scope sections) and `61-RULINGS-GAP.md`;
- `61-CONTEXT.md` (D61-01..06 and the three E4 consumption rules);
- `61-12-SUMMARY.md` (Closes line `CR61R3-01, WR61R3-01 (R61E-03)`, agent recommendations 1-5);
- the EV61-J diff. Since the round-3 HEAD `b978828540`, only MOD (55 insertions, 19 deletions) and TR (117
  insertions, 0 deletions) changed. TP, TV and the view are byte-unchanged.

How the tests ran: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`, one file at a time. The
venv python process count was 0 before each run. TR gave `44 passed`, TP `12 passed` and TV `8 passed`, all exit 0.

How the probes ran:
- All probes ran in memory from the repository root as `./.venv/Scripts/python.exe -B <probe>`, each through
  `61-11-rv-runner.py`. The runner replaces `urllib.request.urlopen` with a recorder that raises, and records and
  refuses `socket.socket.connect` and `socket.create_connection`.
- `hayes_verify.ems_v2_decision_reader.__file__` resolved to this repository in every run (T-1-28).
- Scratch directory:
  `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/6080bcc5-3c78-48a3-b483-57dd2a637776/scratchpad/p61/`.
- New probes: `61-13-rv-gap.py` (G0-G7), `61-13-rv-fixcheck.py`, and the kill measure `61-13-rv-kills.py`.
- **The recorder logged zero calls in every run.**

### The round-3 IDs (R61E-03)

| ID | Verdict | Closing commit | Probe result at HEAD |
|---|---|---|---|
| CR61R3-01 | closed | EV61-J `134967be60` | Orchestrator repro, limits 1-7: REFUSED `['DR00']` at every limit. `61-11-rv-container2.py` Nth: REFUSED `DR00: inputs is not a ReaderInputs ('Nth')`, and `authority_bytes` reads inside one call: 0. `61-11-rv-container.py` C4 (`Shifting`) and C5 (`Nth`): REFUSED DR00 with 0 field reads. The plain subclass: REFUSED DR00 (the probe expected acceptance and stops with the refusal at its line 71) |
| WR61R3-01 | closed | EV61-J `134967be60` | C1 `None`, C2 plain 6-tuple, C3 `SimpleNamespace`: REFUSED `DR00: inputs is not a ReaderInputs ('NoneType' / 'tuple' / 'SimpleNamespace')`. Orchestrator repro: REFUSED for `None` and `tuple`. The gap reaches the same non-refusal class one level further in: WR61R4-01 |

### The nine round-1 IDs, re-probed for regression

None regressed. Every probe was refused as in round 3.

| ID | Probe result at HEAD |
|---|---|
| CR61-01 | P1 and the orchestrator repro: REFUSED `DR02: condition_states is [... 'UNKNOWN'], not [...]` |
| CR61-02 | P2 x3: REFUSED DR13, n=1 each. Orchestrator repro: REFUSED DR13. Round-2 block G (relabel3, not_yet->APPLICABLE, swap) and H (rename all): REFUSED DR13 |
| CR61-03 | P5: REFUSED DR15 `$ref 'https://example.invalid/state.json'`, urlopen calls `[]`. Orchestrator repro: REFUSED, calls `[]` |
| WR61-01 | P3: REFUSED `DR07: condition_combination is 'ANY_CONDITION_MAY_MATCH'` |
| WR61-02 | P4a: REFUSED DR07 (rule keys). The five P4b flags: REFUSED DR14 each. P4c: REFUSED DR01 |
| WR61-03 | P6a: REFUSED DR15 n=2. P6b: REFUSED DR15 n=1. P6c: REFUSED DR15 + DR22. No KeyError or TypeError |
| WR61-04 | P8a-P8e: REFUSED DR20. P9a/P9b: REFUSED DR13 + DR20. P9c: REFUSED DR01. P9d: REFUSED DR13. Orchestrator repro: REFUSED DR15; repro2: REFUSED DR20 |
| WR61-05 | P7: REFUSED `DR00: authority: not JSON (duplicate key ...)`. P7b: REFUSED `DR00 ... the constant NaN is not JSON` (both through `61-09-rv-probe2b.py`; `61-04-rv-probe2.py` stops at its unguarded P7 line with the same DR00 refusal) |
| WR61-06 | Probe 4: `DR00: <input>: nested too deeply to parse` for the authority, the record and the schema |

IN61-01..03 are unchanged. Probe 3 still gives `home/expanduser/cwd allowlist: [] env: []` and a not-wired walk of
`([], 1)`.

### The three round-2 IDs, re-probed for regression

None regressed.

| ID | Probe result at HEAD |
|---|---|
| WR61R2-01 | `a{4294967296}`: REFUSED `DR15: the schema could not be checked (OverflowError)` from both entry points. 600 nested groups and B1/B2: REFUSED DR15 `(RecursionError)`. Control `(?P<x`: REFUSED DR15 `not a valid 2020-12 schema`. Orchestrator repro: REFUSED `['DR15']` |
| WR61R2-02 | `NOT_APPLICABLE:80`, `NOT_APPLICABLE ` and `EXEMPT`: REFUSED DR13, n=1 each. Orchestrator repro: REFUSED `['DR13']`. Partition walk (`61-11-rv-partition.py`): 0 of the one-character entries escape both rules; 0 of 24 crafted additions accepted; 517 ordered vocabularies, 6 accepted, each a permutation of the three results |
| WR61R2-03 | D1 PurePosixPath, D2 `None`, D3 `str`, D4 memoryview: REFUSED DR00, n=1 each. D1s (`str` with LF): REFUSED DR20. Orchestrator repro: REFUSED `['DR00']`. G7 (a `bytes` subclass sidecar): REFUSED DR00 |

IN61R2-01 is unchanged: `61-09-rv-mutants.py` (53 tests per mutant now) leaves the same 5 survivors as in round 3.
IN61R2-02 is unchanged: E1 (`1e400`) ACCEPTED, E2 REFUSED DR01. `EXPECTED_RESOLUTION` is still read only inside
`_dr13_resolution_result` (lines 693, 696, 698), and the result literals are only at lines 91-95.

### Did the gap make IN61R3-01..03 worse?

No. `61-13-rv-kills.py` (64 tests per mutant, 0 network calls) gives:
- **IN61R3-01**: R1 (`isinstance` for the field type) still SURVIVES, and `61-11-rv-strsub.py` still shows the two
  shapes R1 would admit. At HEAD both are REFUSED `DR00: ... is not str/bytes`. Unchanged.
- **IN61R3-02**: R2 (DR15 catch narrowed) and R3 (DR13 partition by `_cell_text_ok`) still SURVIVE. Unchanged.
- **IN61R3-03**: the reference walk did not change. `61-11-rv-net.py` N0-N5 and `61-11-rv-net2.py` M1-M6 give the same
  verdicts as round 3, with 0 urlopen and 0 socket calls. Unchanged.

### The gap change itself

- **The container check runs before every field read, in both entry points.** `reader_problems` and `read_decisions`
  both go through `_checked` (lines 927, 956), and `_checked` calls only `parse_inputs` (917). `parse_inputs` runs
  `_input_container_problems` (252) before the snapshot (255-262). The check reads `type(inputs)` and `len(inputs)`
  only. The only other reads of the argument are the six in the snapshot.
- **No field is read outside the snapshot.** A full grep of `inputs.` in MOD: lines 231-236 read the parameter of
  `_input_type_problems`, which is called only with `snapshot` (263). Every rule and the header read
  `parsed.inputs` (750, 757, 761, 823-824, 866, 868, 992-996), and `Parsed.inputs` is the snapshot (272). G6: the
  parse holds a new exact `ReaderInputs`, equal to the argument but not the argument.
- **`_checked` returns a parse only when no rule found a problem, and masks no rule.** Every rule of
  `REFUSAL_RULES` runs in sorted order over the one parse, and the parse is returned as `None` whenever a problem
  exists (922; G5: a DR18 input gives `None, ['DR18']`). The same condition is also checked again in
  `read_decisions` (957). Neither guard has a test of its own (IN61R4-01).
- **Every `DecisionRead` value comes from the checked snapshot.** The body reads only `parsed.doc`, `parsed.record`
  and `parsed.inputs` (959-1004).
- **No NamedTuple-level route remains.** An exact `ReaderInputs` has no instance `__dict__` (G4g), refuses field
  assignment and `object.__setattr__` (G4h, G4i), and holds only exact `bytes`/`str` after DR00, so a read cannot
  differ from the checked one. `tuple.__new__` with six wrongly typed slots is REFUSED by the field-type check (G4a).
  `copy.copy`, `copy.deepcopy`, pickle, `_make` and `__reduce__` all give an exact instance with the real values,
  ACCEPTED with the real 21/0/59 (G4b-G4f). A subclass whose `__class__` claims `ReaderInputs` passes `isinstance`
  but is REFUSED, since `type()` ignores `__class__` (G3).
- **No new test is vacuous, and none trips more than its own check.** 61-12's kills, re-run with a fresh tmp root,
  reproduce `61-12-kills-expected.txt` byte for byte. That covers the control, K1-K7 and 64 tests per mutant. K1 is
  killed by the three container tests and K7 by the slot-count test. K2-K6 are each killed only by
  `test_each_input_field_is_read_once`. My extras: N3 (container check loosened to `isinstance`) is killed by the
  three container tests. N4 (type check over the argument) and N5 (`Parsed` carrying the argument) are killed by the
  read-once test. N6 (the message without the type name) is killed by the three tests that pin the message. N1 and N2
  survive (IN61R4-01).
- **The additive-only rule was kept.** TR has 117 insertions and 0 deletions. MOD's 19 removed lines are:
  - the replaced docstrings;
  - the three `_parse_object` calls and the `Parsed` construction, now over `snapshot`;
  - `reader_problems`, now over `_checked`;
  - the second `parse_inputs` and its `assert` in `read_decisions`;
  - the three header reads of `inputs`, now of `parsed.inputs`.

  No existing assertion changed, as the 61-12 forced-change measurement says.
- **The view cannot be forged and does not drift.**
  - Drift: TV regenerates the view and compares bytes (8 passed), and the view is byte-unchanged.
  - Forgery through a subclass or duck type: no. C4 and the `_forged_inputs` shapes are REFUSED DR00.
  - Forgery through data: no, by every probe above.
- **The reader reaches no network, environment, process or git.** The gap added no import: MOD still imports only
  `hashlib`, `json`, `collections.abc`, `pathlib`, `typing` and `jsonschema`. TP passes, and the recorder logged 0
  calls in every run.

### The round-1 questions, asked again of the module as it stands

- **Does any accepted input break an E4 consumption rule?** I found none.
  - Rule 1 (NO_RULE_WILL_BE_PUBLISHED is APPLICABLE) and rule 2 (NOT_YET_DECIDED is APPLICABILITY_UNRESOLVED): these
    controls always resolve through `ALWAYS` rows, which DR13 pins to the 2.0.3 results. DR02 pins the three states
    and DR03 keeps every control within them.
  - Rule 3 (UNKNOWN never resolves to NOT_APPLICABLE): DR02 pins `condition_states` to `KNOWN_TRUE`/`KNOWN_FALSE`, and
    DR09 refuses a rule state outside them. Any fact value outside them makes `condition_key` return `ANY_UNKNOWN`
    before any comparison, and DR13 pins that row to APPLICABILITY_UNRESOLVED.
  - The only way to reach `NOT_APPLICABLE` is a RULE_PUBLISHED rule whose fields are all known and all met.
- **D61-01..06.** No result is built from `EXPECTED_RESOLUTION`. The killed "results built from EXPECTED_RESOLUTION"
  mutant proves the view follows the copy's rows. DR18 ties the header blob (D61-06) to the bytes resolved, and those
  are now the same snapshot.
- **Non-refusal exceptions.** Every accepted or refused probe above returned a refusal or a read. The one exception
  that escapes is in the gap's own new message (WR61R4-01).

## Warnings

### WR61R4-01: the DR00 container problem reads the argument's class name through its metaclass, which can raise

**File:** `src/hayes_verify/ems_v2_decision_reader.py:220`
**Issue:** `_input_container_problems` builds its problem as `f"... ({type(inputs).__name__!a})"`. It runs on an
argument already known not to be a `ReaderInputs`, and the problem text then reads that argument's class. Attribute
lookup on a class goes first to its metaclass. A metaclass that defines `__name__` as a property therefore controls
this read, and so does a `__name__` whose `repr` raises. Both entry points then raise a non-refusal exception, which
is exactly the case the container check was added to remove (WR61R3-01, the "a rule is total" note). Probe
`61-13-rv-gap.py`:
```
G1 metaclass __name__ raises reader_problems NON-REFUSAL RuntimeError metaclass __name__ raised
G1 metaclass __name__ raises read_decisions NON-REFUSAL RuntimeError metaclass __name__ raised
G2 metaclass __name__ repr raises reader_problems NON-REFUSAL RuntimeError repr raised
G2 metaclass __name__ repr raises read_decisions NON-REFUSAL RuntimeError repr raised
G2b metaclass __name__ repr with LF read_decisions REFUSED ["DR00: inputs is not a ReaderInputs ('X'\nDR13: forged problem line)"]
```
G2b shows a second effect. `!a` escapes only non-ASCII, so a `str` subclass whose `__repr__` returns an LF puts a
forged second line into the refusal text. The read is still refused, and refusal text is never rendered into the
view, so no decision or view is wrong. No refusal path accepts. The `type(inputs) is not ReaderInputs` test itself
cannot be fooled (G3).

61-12 agent recommendation 2 ("names the type in its problem (`!a`)") is the choice that opens this. It is
unratified.

**Grading note.** This is the rubric's Warning text literally: a non-refusal exception from a refusal path, shown
by a probe I ran. As with CR61R3-01, the input is caller-supplied code (a metaclass), not data. The developer may
regrade it on that reading. I have not downgraded it myself.

**Fix:** read the real type name without metaclass dispatch. This keeps every committed message unchanged:
`61-13-rv-fixcheck.py` shows the name is equal for `NoneType`, `tuple`, `SimpleNamespace` and a `Plain` subclass,
and is `'G1'` for G1, with no raise.
```python
_TYPE_NAME = type.__dict__["__name__"].__get__  # tp_name, never the metaclass's __name__


def _input_container_problems(inputs: object) -> list[str]:
    kind = type(inputs)
    if kind is not ReaderInputs:
        return [f"DR00: inputs is not a ReaderInputs ({_TYPE_NAME(kind)!a})"]
    ...
```
`_TYPE_NAME` returns an exact `str`, so `!a` then escapes LF as well. Add G1 and G2 as a sibling DR00 case in TR,
each refused with exactly one problem, so that no existing assertion changes. Dropping the name instead (mutant N6)
would turn three committed tests red. That is a forced change, and it would go back to the developer.

## Info

### IN61R4-01: neither of the two "refuse when a problem exists" guards on the read is tested on its own

**File:** `src/hayes_verify/ems_v2_decision_reader.py:922`, `957`
**Issue:** The gap guards the read twice:
- `_checked` returns `None` for the parse whenever a problem exists (922);
- `read_decisions` refuses when `problems or parsed is None` (957).

In `61-13-rv-kills.py`, with 64 tests per mutant:
- N1 (`_checked` returns the parse whatever the problems): SURVIVES;
- N2 (`read_decisions` drops `problems` from its guard): SURVIVES;
- N1 and N2 together: KILLED, by every load-bearing rule test.

So each guard is redundant with the other, and no test pins either one alone. There is no wrong output today, since
either one alone refuses. But `_checked`'s docstring claims that "the parse is returned only when no problem was
found", and nothing would turn red if that stopped being true while `read_decisions` kept its own check. A future
caller of `_checked` would then receive a parse that the rules refused.
**Fix:** optional. Add a TR case asserting `reader._checked(bad) == (None, problems)` for one refused input, for example
the DR18 sidecar from G5. That kills N1. A case that disarms `_checked`'s `None` in memory and expects
`read_decisions` still to refuse kills N2.

---

_Reviewed: 2026-11-22T18:45:31Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
