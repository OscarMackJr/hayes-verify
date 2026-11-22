---
phase: 61-decision-reader-consumption-rules-decision-view
reviewed: 2026-11-22T20:47:07Z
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
  warning: 0
  info: 1
  total: 1
status: issues_found
---

# Phase 61: Code Review Report, round 5

**Reviewed:** 2026-11-22T20:47:07Z
**Depth:** deep (round 5, re-review after the R61E-04 gap closure, EV61-K `d391c484ed`)
**Files Reviewed:** 5. The scope was given explicitly. No git-diff fallback was used.
**Status:** issues_found
**HEAD:** `ca0d5bffa8d7580d4eb8095cf77df5bb3a036eeb`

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
- `61-REVIEW.md`, `61-REVIEW-R2.md`, `61-REVIEW-R3.md` and `61-REVIEW-R4.md`;
- `61-RULINGS-EXECUTE.md` (R61E-01..04 and their scope sections) and `61-RULINGS-GAP.md` (R61G-01, R61G-02);
- `61-CONTEXT.md` (D61-01..06 and the three E4 consumption rules) and 61-01-PLAN.md § The refusal rules;
- `61-14-SUMMARY.md` (Closes line `WR61R4-01 (R61E-04)`, § Why not the review's literal fix, agent recommendations
  1-5) and threat T-61-181 in `61-14-PLAN.md`;
- the EV61-K diff. Since PLAN_BASE `e3d0c07993`, only MOD (15 insertions, 1 deletion) and TR (96 insertions,
  0 deletions) changed. TP, TV and the view are byte-unchanged, and the five reviewed files equal HEAD in the working
  tree (`git diff --quiet HEAD` exit 0).

How the tests ran: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`, one file at a time. The
venv python process count was 0 before each run. TR gave `47 passed`, TP `12 passed` and TV `8 passed`, all exit 0.

How the probes ran:
- All probes ran in memory from the repository root as `./.venv/Scripts/python.exe -B <probe>`, each through
  `61-11-rv-runner.py`. The runner replaces `urllib.request.urlopen` with a recorder that raises, and records and
  refuses `socket.socket.connect` and `socket.create_connection`.
- `hayes_verify.ems_v2_decision_reader.__file__` resolved to this repository in every run (T-1-28).
- Scratch directory:
  `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/6080bcc5-3c78-48a3-b483-57dd2a637776/scratchpad/p61/`.
- New probes: `61-15-rv-t181.py` (T1-T7), `61-15-rv-t181b.py` (T3b), `61-15-rv-typebranch.py` (U1-U4), and
  `61-15-rv-kills13.py` (the round-4 kill measure with only its N6 edit re-targeted at the HEAD line). Outputs are
  `61-15-rv-out-*.txt`.
- **The recorder logged zero calls in every run.**

### The round-4 ID (R61E-04)

| ID | Verdict | Closing commit | Probe result at HEAD |
|---|---|---|---|
| WR61R4-01 | closed | EV61-K `d391c484ed` | `61-13-rv-gap.py` G1, G2, G2b: both entry points REFUSED with one `DR00: inputs is not a ReaderInputs ("<class '__main__.G1'>")` problem (G2, G2b likewise), no LF. `61-13-orch-repro.py` G1/G2/G2b: REFUSED, `LF_in_text False`, urlopen calls 0. `61-13-rv-fixcheck.py`: the committed names `NoneType`, `tuple`, `SimpleNamespace`, `Plain` are unchanged |

IN61R4-01 was not made worse. The gap did not touch `_checked` or `read_decisions`. In `61-15-rv-kills13.py`
(67 tests per mutant, 0 network calls), N1 and N2 each still SURVIVE, and N1+N2 together are still KILLED by every
load-bearing rule test. It is unchanged.

### Earlier ruled IDs, re-probed for regression

None regressed.

| ID | Probe result at HEAD |
|---|---|
| CR61-01 | P1 and the orchestrator repro: REFUSED `DR02: condition_states is ['KNOWN_TRUE', 'KNOWN_FALSE', 'UNKNOWN'], not [...]` |
| CR61-02 | P2 x3: REFUSED DR13, n=1 each. Orchestrator repro: REFUSED DR13. Block G (relabel3 n=3, not_yet->APPLICABLE n=1, swap n=2) and H (rename all, n=8): REFUSED DR13 |
| CR61-03 | P5: REFUSED DR15 `$ref 'https://example.invalid/state.json'`, urlopen calls `[]`. Orchestrator repro: REFUSED, calls `[]` |
| WR61-01 | P3: REFUSED `DR07: condition_combination is 'ANY_CONDITION_MAY_MATCH'` |
| WR61-02 | P4a: REFUSED DR07 (rule keys). The five P4b flags: REFUSED DR14 each. P4c: REFUSED DR01 |
| WR61-03 | P6a: REFUSED DR15 n=2. P6b: REFUSED DR15 n=1. P6c: REFUSED DR15 + DR22 |
| WR61-04 | P8a-P8e: REFUSED DR20. P9a/P9b: REFUSED DR13 + DR20. P9c: REFUSED DR01. P9d: REFUSED DR13. Orchestrator repro: REFUSED DR15; repro2: REFUSED DR20 |
| WR61-05 | P7: REFUSED `DR00: authority: not JSON (duplicate key ...)`. P7b: REFUSED `DR00 ... the constant NaN is not JSON` (`61-09-rv-probe2b.py`; `61-04-rv-probe2.py` stops at its unguarded P7 line with the same DR00 refusal, as in round 4) |
| WR61-06 | Probe 4: `DR00: <input>: nested too deeply to parse` for the authority, the record and the schema |
| WR61R2-01 | `a{4294967296}`: REFUSED `DR15 ... (OverflowError)` from both entry points. 600 nested groups and B1/B2: REFUSED DR15 `(RecursionError)`. Control `(?P<x`: REFUSED DR15 `not a valid 2020-12 schema`. Orchestrator repro: REFUSED `['DR15']` |
| WR61R2-02 | `NOT_APPLICABLE:80`, `NOT_APPLICABLE ` and `EXEMPT`: REFUSED DR13, n=1 each. Orchestrator repro: REFUSED `['DR13']`. Partition walk: 0 one-character entries escape both rules; 0 of 24 crafted additions accepted; 517 ordered vocabularies, 6 accepted, each a permutation of the three results |
| WR61R2-03 | D1 PurePosixPath, D2 `None`, D3 `str`, D4 memoryview: REFUSED DR00, n=1 each. D1s: REFUSED DR20. Orchestrator repro: REFUSED `['DR00']`. G7 (a `bytes` subclass sidecar): REFUSED DR00 |
| CR61R3-01 | Orchestrator repro, limits 1-7: REFUSED `['DR00']` at every limit. `61-11-rv-container2.py` Nth: REFUSED DR00, `authority_bytes` reads inside one call: 0 (it then stops at its line 71 with the DR00 refusal of the plain subclass, as in round 4). `61-11-rv-container.py` C4 and C5: REFUSED DR00, 0 field reads |
| WR61R3-01 | C1 `None`, C2 plain 6-tuple, C3 `SimpleNamespace`: REFUSED with the committed `('NoneType')`, `('tuple')`, `('SimpleNamespace')` messages. Orchestrator repro: REFUSED for `None` and `tuple` |

The information items are unchanged:
- IN61-01..03: probe 3 (re-run with a fresh scratch root `61-15-rv-p3`) still gives
  `home/expanduser/cwd/jsonschema_remote allowlist: [] env: []` and a not-wired walk of `([], 1)`.
- IN61R2-01: `61-09-rv-mutants.py` (56 tests per mutant now) leaves the same 5 survivors.
- IN61R2-02: E1 (`1e400`) ACCEPTED, E2 REFUSED DR01. `EXPECTED_RESOLUTION` is still read only inside
  `_dr13_resolution_result` (now lines 707, 710, 712, shifted by the 14 inserted lines), and the result literals are
  only at lines 91-95.
- IN61R3-01..03: R1, R2 and R3 still SURVIVE. `61-11-rv-strsub.py` and `61-11-rv-net.py`/`-net2.py` give the
  round-4 verdicts, with 0 urlopen and 0 socket calls.

### The gap change itself

- **Can `type.__repr__` run metaclass code, raise, or yield a non-exact str or a second line?**
  - Metaclass code: no. T7 (a ctypes `Structure`, metaclass `PyCStructType`) and the TR cases, whose metaclass's
    `__name__` and `__repr__` both raise, are named without running either.
  - Raise: no. T1 (a key `__eq__` that raises KeyboardInterrupt) and T4 (an `__eq__` result whose `__bool__` raises
    SystemExit) are both REFUSED with one exact DR00 problem.
  - Non-exact str: no. T2, where the colliding key's value is a str subclass with LF and a raising `__repr__`/`__str__`,
    gives an exact str holding `m\nDR13: forged`, escaped by `!a`.
  - A second line: no. T6 covers ten line-break characters (LF, CR, VT, FF, FS, GS, RS, NEL, LS, PS), each in a
    module name. Each gives `splitlines` length 1 and ASCII text.
  - It does run caller code, though: a namespace key's `__eq__`. That is T-61-181, judged below.
- **T-61-181 (accepted).** The exception half of the rationale holds. CPython clears what the key raises, including
  KeyboardInterrupt and SystemExit (T1, T4), and the text stays one exact line (T2, T6). The count half does not
  hold. "`__eq__` called once" is not a bound. A key whose `__eq__` changes the dict makes CPython restart the lookup.
  T3 measured 5 calls with plain `type.__setattr__`/`__delattr__` resizes. T3b measured 1001 and 100001 calls, bounded
  only by the probe's own limit. See IN61R5-01.
- **The exact-type branch.**
  - `__name__` on a class whose metaclass is exactly `type` always resolves to `type`'s own data descriptor, so a
    class-dict `__name__` property or `__getattribute__` is never run (U1 gives `'U1'`).
  - It cannot be a non-str. T5: `type` refuses an int, bytes or `None` `__name__` with TypeError, a NUL name with
    ValueError, and an int class name at creation.
  - It can be a str subclass (U2, U3: `__name__ type: Sub`). `str.__str__` then gives an exact copy without running
    that subclass's `__repr__`, `__str__`, `__format__` or `__getattribute__` (U2 gives `'Renamed\nDR13: forged'`
    on one line).
- **Does a new test trip more than its own check?** I re-ran `61-14-kills.py` with a fresh SCRATCH root. Its output
  equals `61-14-kills.txt` byte for byte (CR stripped): control SURVIVED, K1-K5 and R0 KILLED by the same tests,
  67 tests per mutant, network calls `[]`.
  - Each K mutant is killed only by the three new tests.
  - In the re-targeted round-4 measure, the new tests also kill N3 (container check loosened to `isinstance`) and N6
    (message without the type name). That is expected: the class name is reached only through the container
    refusal, and the `ReaderInputs`-subclass cases need it.
  - No existing test changed its kill set except by gaining the new tests.
- **Additive-only.** TR: 96 insertions, 0 deletions (`git diff --numstat`; 0 `-` lines). MOD: the one deleted line is
  the container-problem line, which now calls `_class_name_text`. No import was added (MOD still imports `hashlib`,
  `json`, `collections.abc`, `pathlib`, `typing` and `jsonschema`). REFUSAL_RULES is unchanged.
- **Every committed DR00 message is unchanged.** `('NoneType')`, `('tuple')`, `('SimpleNamespace')`, `('Plain')`,
  `('Claim')`, `('Shifting')`, `('Nth')`, the slot-count text and `record_path is not str` are as in round 4. The
  committed assertions at TR 580, 602, 624 and 636 pass. Only a class with another metaclass gets new text (an ABC or
  Enum instance, `("<class 'probe.A'>")`), and no pre-existing test names one.
- **View forgery or drift.** The view's sha256 is `f0b1ec9c09f5...f118d`, unchanged, and last touched by `4b01d7bb52`.
  TV regenerates it and compares bytes (8 passed). The refusal text is never rendered, and every probe above that
  reached the render path was refused or gave the real 21/0/59.
- **Network, environment, process or git.** None is reachable from the module's own code. The imports are unchanged,
  TP passes, and the recorder logged 0 calls in every run. The one caveat is that caller code a hostile key carries
  runs inside the call (IN61R5-01). That is the caller's own code, not the reader's.

### The round-1 questions, asked again of the module as it stands

- **Does any accepted input break an E4 consumption rule?** I found none. Since round 4, no rule or resolution code
  changed (the EV61-K diff touches DR00's message only).
  - Rule 1 (NO_RULE_WILL_BE_PUBLISHED is APPLICABLE) and rule 2 (NOT_YET_DECIDED is APPLICABILITY_UNRESOLVED): these
    controls always resolve through `ALWAYS` rows (line 984), and DR13 pins those rows to the 2.0.3 results. DR02
    pins the three states, and DR03 keeps every control within them.
  - Rule 3 (UNKNOWN never resolves to NOT_APPLICABLE): DR02 pins `condition_states` to `KNOWN_TRUE`/`KNOWN_FALSE`,
    and DR09 refuses a rule state outside them. `condition_key` returns `ANY_UNKNOWN` for any named fact outside them,
    before any comparison (lines 957-959), and DR13 pins that row to APPLICABILITY_UNRESOLVED.
  - The regression probes above (CR61-01/02, WR61-01/02, WR61R2-02 and the partition walk) were all refused or gave
    the real figures.
- **D61-01..06.** No result is built from `EXPECTED_RESOLUTION`: the "results built from EXPECTED_RESOLUTION" mutant
  is still KILLED by 2 tests. DR18 ties the header blob to the snapshot's authority bytes, and the read uses the same
  snapshot (G6).
- **Non-refusal exceptions.** None. Every probe, including every hostile class shape in T1-T7 and U1-U4, returned a
  refusal or a read.

## Info

### IN61R5-01: T-61-181's "__eq__ called once" is not a bound; a colliding key can hold the DR00 refusal for as long as its own code chooses

**File:** `src/hayes_verify/ems_v2_decision_reader.py:222-223` (and the `_class_name_text` docstring, 218-221)
**Issue:** When a class's metaclass is not exactly `type`, `type.__repr__(kind)` looks up `__module__` in the
class's own dict. A key in that dict that is a str subclass with `hash("__module__")` has its `__eq__` called during
the lookup. That is the caller code T-61-181 accepts.

The register says the `__eq__` is called "once", but CPython restarts the lookup whenever the compare changes the
dict. So the number of calls is chosen by the caller's code, not by the reader:
```
T3  plain __setattr__/__delattr__ resizes   reader_problems returned n=1 exact noLF   key __eq__ calls: 5
T3b LIMIT 1000    reader_problems returned ['DR00: inputs is not a ReaderInputs ("<class \'C3b\'>")'] | key __eq__ calls: 1001
T3b LIMIT 100000  read_decisions  REFUSED  ['DR00: inputs is not a ReaderInputs ("<class \'C3b\'>")'] | key __eq__ calls: 100001
```
In T3b the key replaces itself in the class's real dict, which the probe reaches through `gc.get_referents`, and
`__module__` was removed from that dict. The probe's own limit is the only thing that stops it. A key with no limit
keeps the DR00 path inside `reader_problems` or `read_decisions` indefinitely.

Every measured outcome is still a refusal with one exact, one-line problem:
- the exceptions are cleared (T1 KeyboardInterrupt, T4 SystemExit);
- no input is accepted;
- the view is not reached.

So there is no wrong output, and this is not the rubric's non-refusal exception. The docstring's "reads the class's
own slots" also understates what happens: `__module__` is a dict lookup, and that lookup can run a key's `__eq__`. The
docstring does correctly say that no *metaclass* code runs.

**Fix:** optional, and a reading for the developer.
- The smallest change is to the record, not the code: restate T-61-181's rationale as "called once per lookup
  attempt; a key that changes the dict makes CPython retry, so the count is the caller's; every outcome is still an
  exact one-line DR00 refusal". Optionally say the same in the `_class_name_text` docstring.
- Removing the lookup altogether would mean not naming a non-`type`-metaclass class by its module. For example, name
  it only by `str.__str__` of `type`'s own `__name__` descriptor read without the metaclass. That is the
  forbidden-word problem 61-14 measured. Or use a fixed text such as `("a class whose metaclass is not type")`.
  Either change forces a change to the `test_a_class_name_its_metaclass_controls_is_never_read` assertions, which
  goes back to the developer.

---

_Reviewed: 2026-11-22T20:47:07Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
