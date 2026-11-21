---
phase: 61-decision-reader-consumption-rules-decision-view
reviewed: 2026-11-21T22:53:05Z
depth: deep
files_reviewed: 5
files_reviewed_list:
  - src/hayes_verify/ems_v2_decision_reader.py
  - tests/test_ems_v2_decision_reader.py
  - tests/test_ems_v2_decision_reader_purity.py
  - tests/test_ems_v2_decision_view.py
  - docs/ems_v2/ems_v2_decision_view_riskmvp_42aa362c.md
findings:
  critical: 3
  warning: 6
  info: 3
  total: 12
status: issues_found
---

# Phase 61: Code Review Report

**Reviewed:** 2026-11-21T22:53:05Z
**Depth:** deep
**Files Reviewed:** 5. The scope was given explicitly. No git-diff fallback was used.
**Status:** issues_found
**HEAD:** `9606da7f871e4e80afe6a503fa370aa52859dcf3`

## Severity rubric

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

  It should be fixed. How to handle it is the developer's call (R61E-01).
- **Info.** A blind spot in a check, or a reading for the developer, with no wrong output today.

The committed view, the vendored copy and the Phase 60 record are correct as shipped. Every finding below needs an
authority, record or schema input other than the committed one. The reader is meant to take such inputs: D61-04
makes it a pure function over bytes and leaves the pin's blob check to the Phase 59 tests. So its own checks are
the only thing that enforces the consumption rules. That the shipped copy happens to satisfy them is not
enforcement (CLAUDE.md § Threat models).

## Summary

What I read:
- the module (MOD);
- the three test files (TR, TP, TV) and the committed view;
- `61-CONTEXT.md` (D61-01..06);
- `61-01-PLAN.md`: § The module API, § The refusal rules and § The view format;
- the 61-01/02/03 SUMMARY deviations;
- the copy, its sidecar, the record and the schema.

`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` over the three test files gives
`55 passed`, exit 0.

All probes ran in memory from the repository root as `./.venv/Scripts/python.exe -B <probe>`. They are
`61-04-rv-probe1.py` .. `61-04-rv-probe4.py` under
`C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/6080bcc5-3c78-48a3-b483-57dd2a637776/scratchpad/p61/`.
Each probe puts `src` first on `sys.path`. `hayes_verify.ems_v2_decision_reader.__file__` resolved to this
repository (T-1-28).

Answers to the questions put to the review:
- **UNKNOWN or a non-rule state resolving to NOT_APPLICABLE.** Yes, for a copy the reader accepts with zero
  problems:
  - CR61-01: a named field that is UNKNOWN resolves to NOT_APPLICABLE;
  - CR61-02: NO_RULE_WILL_BE_PUBLISHED and NOT_YET_DECIDED controls resolve to NOT_APPLICABLE.

  In both, the copy's flag `unknown_is_never_not_applicable: true` is still present and DR14 still passes.
- **Result literals (D61-01).** None. An AST walk of MOD found no string constant APPLICABLE, NOT_APPLICABLE or
  APPLICABILITY_UNRESOLVED outside the module docstring. Every result is `table[(state, condition)]`
  (`ems_v2_decision_reader.py:712`). `default_applicability_result` and `classification_unknown_treatment` are
  never read into a result (`test_prerequisites_unknown_treatment_and_default_are_shown_not_applied` passes).
- **Refusals that fail open:**
  - non-refusal exceptions: WR61-03 (KeyError, TypeError) and WR61-06 (RecursionError);
  - silent normalisation: WR61-05 (duplicate keys collapsed, NaN accepted);
  - semantics values read but never checked: WR61-01 (the combination) and WR61-02 (the flags and extra rule keys);
  - unchecked rendered text: WR61-04.

  No substring test is used where whole-string equality is meant. `_same` is `==`, and `condition_key` compares
  with `==`.
- **Vacuous legs.** None found among the 22 legs:
  - each mutant trips only its own tag (`_assert_load_bearing`, `tests/test_ems_v2_decision_reader.py:188-203`);
  - the disarm goes through `REFUSAL_RULES` at call time;
  - re-serialising the real copy with `indent=2, sort_keys=True` gives the copy byte-for-byte (measured `True`), so
    `_with_doc` masks nothing.

  But `test_the_result_follows_the_copy_resolution_rows` asserts the behaviour that CR61-02 reports.
- **View drift.** A change to the copy, the record or the renderer turns
  `test_the_decision_view_is_the_generator_output` red. A copy change without a new sidecar is refused (DR18). The
  per-state counts are checked against an independent `collections.Counter` over the copy
  (`test_the_view_counts_are_read_from_the_copy`), so they are read from the copy (SC2). Nothing in this phase
  makes the header unambiguous (WR61-04).
- **Environment, process, network, git.** MOD names none of them. But through jsonschema the reader makes an
  outbound HTTP request that the schema bytes ask for (CR61-03). Assumption A4 does not hold as worded: the risk is
  a live retrieval path, not a transitive import.
- **Wiring (Q8).** `git grep -l ems_v2_decision_reader -- src` lists only MOD. No test reads a `.planning` record
  (grep of TR, TP and TV: no hits).
- **Agent-recommended refusal rules against D61-05.** See IN61-03.

## Critical Issues

### CR61-01: a named field that is UNKNOWN resolves to NOT_APPLICABLE once the copy lists UNKNOWN as a condition state

**File:** `src/hayes_verify/ems_v2_decision_reader.py:65-71, 428-438, 673-685` (line 680 is the unknown test)
**Issue:** `condition_key` treats a field as unknown only when its fact is outside the copy's `condition_states`.
The reader checks that `condition_states` is a list (DR01) and that rule states are in it (DR09). Nothing checks
what the list holds, or that it excludes the record's `UNKNOWN`.

Failing input, accepted with zero problems:
- the copy's `not_applicable_semantics.condition_states` gains `"UNKNOWN"`;
- EMS-CTRL-052's condition becomes `{"field": "ai_enabled", "state": "UNKNOWN"}`;
- the record sets `ai_enabled: UNKNOWN`;
- the sidecar is recomputed.

**Reproduction** (`61-04-rv-probe1.py`, P1):
```
P1 condition_states+UNKNOWN, ai_enabled UNKNOWN: ACCEPTED ...
EMS-CTRL-052=('RULE_PUBLISHED', 'ALL_NAMED_FIELDS_KNOWN_AND_ALL_CONDITIONS_MET', 'NOT_APPLICABLE')
counts={'APPLICABLE': 20, 'NOT_APPLICABLE': 1, 'APPLICABILITY_UNRESOLVED': 59}
```
This breaks E4's third rule ("UNKNOWN never resolves to not-applicable") while `unknown_is_never_not_applicable` is
`true`.

A variant breaks it too: add `UNKNOWN` to `condition_states` and leave the rule alone. An UNKNOWN fact then counts as
known, so the control gives `ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET` instead of `ANY_NAMED_FIELD_UNKNOWN`.

`test_unknown_never_resolves_to_not_applicable` (TR:256-278) walks 81 fact assignments, but only over the vendored
copy's semantics, so it cannot see this.

**Fix:** pin `condition_states` the way DR02 pins `decision_states`. Use a fact-state constant, not a result
literal, so D61-01 is untouched:
```python
CONDITION_STATES: Final[tuple[str, ...]] = ("KNOWN_TRUE", "KNOWN_FALSE")

def _dr02_decision_states(parsed):   # or a new rule; the latter changes the 22-rule table test
    problems = []
    states = _sem_list(parsed, "decision_states")
    if states is not None and states != list(DECISION_STATES):
        problems.append(f"DR02: decision_states is {states!r}, not {list(DECISION_STATES)!r}")
    cond = _sem_list(parsed, "condition_states")
    if cond is not None and cond != list(CONDITION_STATES):
        problems.append(f"DR02: condition_states is {cond!r}, not {list(CONDITION_STATES)!r}")
    return problems
```
Add a second DR02 half to `test_the_decision_states_rule_is_load_bearing` (`condition_states` gains `UNKNOWN`).
A new DR23 would change `test_the_refusal_table_is_exactly_dr01_to_dr22`. That is an assertion change and goes to
the developer.

### CR61-02: resolution rows can map NO_RULE_WILL_BE_PUBLISHED, NOT_YET_DECIDED or ANY_NAMED_FIELD_UNKNOWN to NOT_APPLICABLE, and a test requires the reader to follow them

**File:** `src/hayes_verify/ems_v2_decision_reader.py:485-502` (DR13), `667-670`, `712`;
`tests/test_ems_v2_decision_reader.py:309-337`
**Issue:** DR13 checks only that each row's `result` is in `applicability_vocabulary`. It never checks that the
rows agree with E4 or with the copy's own flags and statements.

**Reproduction** (`61-04-rv-probe1.py`, P2). Each mutant sets one row's result to `NOT_APPLICABLE`, recomputes the
sidecar, and is accepted with zero problems:
```
P2 (NO_RULE_WILL_BE_PUBLISHED,ALWAYS)->NOT_APPLICABLE: ACCEPTED EMS-CTRL-009=(..., 'ALWAYS', 'NOT_APPLICABLE') counts={'APPLICABLE': 2, 'NOT_APPLICABLE': 18, ...}
P2 (NOT_YET_DECIDED,ALWAYS)->NOT_APPLICABLE: ACCEPTED EMS-CTRL-001=(..., 'ALWAYS', 'NOT_APPLICABLE') counts={..., 'NOT_APPLICABLE': 59, 'APPLICABILITY_UNRESOLVED': 1}
P2 (RULE_PUBLISHED,ANY_NAMED_FIELD_UNKNOWN)->NOT_APPLICABLE: ACCEPTED EMS-CTRL-052=(..., 'ANY_NAMED_FIELD_UNKNOWN', 'NOT_APPLICABLE')
```
All three E4 consumption rules fail, while DR14 reports both flags `true`.

`test_the_result_follows_the_copy_resolution_rows` makes this behaviour required. It rotates each row's result to
the next vocabulary entry, and I measured where that lands:
- the NO_RULE_WILL_BE_PUBLISHED row goes APPLICABLE -> NOT_APPLICABLE;
- the NOT_ALL_MET row goes APPLICABLE -> NOT_APPLICABLE.

It then asserts at TR:335 that the reader shows exactly that.

D61-01 says the result comes from the rows. D61-05 says an unexpected shape is refused. A copy whose rows contradict
its own `unknown_is_never_not_applicable` flag and statements 4-6 is such a shape. Reading E4 as binding over the
copy is a reviewer's reading, and the developer may rule otherwise.

**Fix:** no result literal is needed. Take the ALL_MET row as the meaning of "not applicable", and refuse when any
other required row carries the same result:
```python
def _dr13_resolution_result(parsed):
    ...  # existing vocabulary check
    table = {pair: row.get("result") for row in rows if (pair := _row_pair(row)) is not None}
    na = table.get((RULE_PUBLISHED, ALL_MET))
    for pair in REQUIRED_PAIRS:
        if pair != (RULE_PUBLISHED, ALL_MET) and pair in table and table[pair] == na:
            problems.append(f"DR13: the {pair!r} row resolves like the all-conditions-met row")
```
Then change TR:324 so the rotation skips the forbidden value, and add a DR13 half (NO_RULE row result set to the
ALL_MET row's result). The TR change is an assertion change and goes to the developer.

### CR61-03: the "pure" reader makes outbound HTTP requests named by the schema bytes (D61-04, assumption A4)

**File:** `src/hayes_verify/ems_v2_decision_reader.py:247-263` (line 255 `Draft202012Validator(schema).iter_errors`);
`tests/test_ems_v2_decision_reader_purity.py:16-20, 46-48`
**Issue:** jsonschema 4.26.0 builds a validator with no `registry`, so it falls back to `_REMOTE_WARNING_REGISTRY`.
That registry fetches any non-local `$ref` with `urllib.request.urlopen` (`.venv/Lib/site-packages/jsonschema/validators.py:108-131`).
The schema is one of the reader's byte inputs. So `reader_problems` and `read_decisions` reach the network for a
URL the input chooses, and they do it before any refusal is raised.

Failing input: the real record, with the schema's `properties.facts` set to
`{"$ref": "https://example.invalid/state.json"}`.

**Reproduction** (`61-04-rv-probe2.py`, P5). `urllib.request.urlopen` is replaced in memory by a recorder that
raises, so no socket is opened:
```
P5 remote $ref schema: REFUSED ['DR15: the record could not be validated (_WrappedReferencingError)']
P5 urlopen calls: ['https://example.invalid/state.json']
```
Without the recorder, and outside pytest's `-p tests.aa4_suite_netblock`, that is a real HTTP GET. The netblock
plugin is what hides it in every test run.

The purity checks cannot see it (`61-04-rv-probe3.py`). A planted module holding
`Draft202012Validator({'$ref': 'https://example.invalid/x'})` gives `allowlist: [] env: []`.

D61-04 says "no network". The A4 reading, that only the import closure matters, misses this live retrieval path.

**Fix:** pick one.
- (a) Before validating, refuse in `_schema_problems` (DR15) any schema that holds a `$ref`, `$dynamicRef` or
  `$recursiveRef` not starting with `#`, or a `$id` other than the committed one. A recursive walk over dicts and
  lists is enough. Add a DR15 half.
- (b) Pass an explicit empty registry: `Draft202012Validator(schema, registry=referencing.Registry())`. This adds
  `referencing` to the TP allowlist.
- (c) Pin the schema bytes by blob id, as the authority is pinned.

In every case, add a TP leg that runs the reader on a remote-`$ref` schema with `urlopen` patched to record, and
asserts zero calls.

## Warnings

### WR61-01: the copy's `condition_combination` is never checked; the reader always applies "all conditions must match"

**File:** `src/hayes_verify/ems_v2_decision_reader.py:389-405, 683`
**Issue:** DR07 checks that each rule's `combination` equals `condition_combination`. Nothing checks what that value
means. `condition_key` hard-codes `all(...)`.

Failing input: change `condition_combination` and every rule's `combination` to `ANY_CONDITION_MAY_MATCH`, add
`ai_enabled KNOWN_FALSE` to EMS-CTRL-030, and set `production: KNOWN_FALSE`.

**Reproduction** (`61-04-rv-probe1.py`, P3): `ACCEPTED ... EMS-CTRL-030=('RULE_PUBLISHED',
'ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET', 'APPLICABLE')`. The reader guesses ALL semantics for a
combination it does not know, where D61-05 calls for a refusal.

**Fix:** set `CONDITION_COMBINATION: Final = "ALL_CONDITIONS_MUST_MATCH"` and have DR01 or DR07 refuse any other
value. Add a leg that renames it everywhere, so the rule-level half cannot mask it.

### WR61-02: semantics flags the reader depends on, and extra rule keys, are accepted silently

**File:** `src/hayes_verify/ems_v2_decision_reader.py:72-75, 205-220, 505-514`
**Issue:** DR14 checks only `decision_state_governs_resolved_result` and `unknown_is_never_not_applicable`. Yet
`condition_key`'s docstring relies on `no_short_circuit`, DR08 relies on `field_may_appear_once`, and the copy
carries `unknown_is_not_not_applicable` too. `_conditions` checks the keys of each condition object but not the
rule's own keys.

**Reproduction** (`61-04-rv-probe1.py`, P4). Each of these is `ACCEPTED`, with the same 21/0/59 counts:
- `no_short_circuit=false`, or `no_short_circuit` removed;
- `unknown_is_not_not_applicable=false`;
- `field_may_appear_once=false`;
- `absence_of_evidence_is_not_not_applicable=false`;
- `requires_explicit_controlled_rule=false`;
- the EMS-CTRL-030 rule gains `"unless": [{"field":"tier","state":"KNOWN_TRUE"}]`.

**Fix:** add `no_short_circuit`, `field_may_appear_once` and `unknown_is_not_not_applicable` to `SEMANTICS_FLAGS`
(DR01/DR14 then cover them). Make DR07 refuse a rule whose key set is not exactly `{"combination", "conditions"}`.
Add one leg half for each.

### WR61-03: the record's shape is only as strict as the supplied schema bytes; a permissive schema gives KeyError/TypeError, not a refusal

**File:** `src/hayes_verify/ems_v2_decision_reader.py:517-519, 620-622, 698, 733-735`
**Issue:** DR15 validates the record against whatever `schema_bytes` hold. D61-05 names
`schemas/ems_v2_target_classification.schema.json` specifically. After DR15, `read_decisions` indexes
`record["facts"]` and `record["target"]["repository"]` with no check of its own, and DR22 skips when `facts` is not
a dict.

**Reproduction** (`61-04-rv-probe2.py`, P6):
```
P6a schema {} record {}: NON-REFUSAL KeyError: 'facts'
P6b schema {} facts list: NON-REFUSAL TypeError: list indices must be integers or slices, not str
```
Neither is a `DecisionReaderRefusal`, and neither is a `ValueError`.

**Fix:** pin the schema bytes (a blob or sha256 constant in MOD), or add a record-shape rule. That rule would check
that `facts` is a dict of strings and that `target.repository` and `target.commit` are strings, whatever the schema
says.

### WR61-04: header values and the result cell are rendered with no cell-text check; the view can be forged, gain a column, or fail with UnicodeEncodeError

**File:** `src/hayes_verify/ems_v2_decision_reader.py:580-604` (DR20 covers five cell values), `755-789`
**Issue:** These rendered strings are never checked:
- `authority_id`, `version`, `classification_unknown_treatment`, the `classification_prerequisites` elements, the
  record's fact names and states;
- the `applicability_vocabulary` entries, used both as `result_*` header keys and as the `result` cell.

**Reproduction** (`61-04-rv-probe2.py`, P8/P9). Every input below gets past `read_decisions`:
- P8a: the treatment `"APPLICABILITY_UNRESOLVED\nresult_NOT_APPLICABLE: 80"`, set on every control. The view is
  written and holds `['result_NOT_APPLICABLE: 80', 'result_NOT_APPLICABLE: 0']`, the forged line first.
- P8d: the version `"2.0.3\nauthority_blob: 0"`. The view holds three `authority_blob` lines.
- P8b/P8c: a non-ASCII treatment or version. `render_decision_view` raises `UnicodeEncodeError`.
- P8e: the prerequisite `"production, tier"`. It is accepted, and the header cannot be told apart from two
  prerequisites.
- P9a: the vocabulary entry and NO_RULE result `"APPLICABLE | X"`. The EMS-CTRL-009 row splits into 8 cells.
- P9b: a non-ASCII result. `UnicodeEncodeError`.
- P9c: a duplicate vocabulary entry. It gives two `result_APPLICABLE: 21` lines, so the reader double-reports.

**Fix:** extend DR20 to every string the renderer emits (header values, fact names and states, vocabulary entries),
with the same printable-ASCII, no-`|` test, and refuse a prerequisite holding `", "`. Refuse a vocabulary with
duplicates. Add halves for a header value with LF and a vocabulary entry with `|`.

### WR61-05: duplicate JSON keys collapse silently (last wins), and NaN is accepted

**File:** `src/hayes_verify/ems_v2_decision_reader.py:134-145`
**Issue:** `json.loads` keeps the last of two duplicate keys, which silently normalises a malformed authority. A
reader of the bytes that keeps the first key, human or parser, sees a different decision state.

**Reproduction** (`61-04-rv-probe2.py`, P7): put a second key
`"not_applicable_decision_state": "NOT_YET_DECIDED"` before EMS-CTRL-009's `NO_RULE_WILL_BE_PUBLISHED`, with the
sidecar recomputed. The result is `problems []`, and EMS-CTRL-009 is read as NO_RULE_WILL_BE_PUBLISHED. P7b: an
added `"x_nan": NaN` also gives `problems []`.

**Fix:** `json.loads(text, object_pairs_hook=_no_duplicates, parse_constant=_reject)`, where both raise `ValueError`.
They then land in the existing DR00 `except ValueError` branch. Add the two cases to
`test_unparsable_inputs_are_refused`.

### WR61-06: DR00 fails open on deeply nested JSON with RecursionError

**File:** `src/hayes_verify/ems_v2_decision_reader.py:139-142`
**Issue:** `_parse_object` catches only `ValueError`, and `json.loads` raises `RecursionError` on deep nesting.

**Reproduction** (`61-04-rv-probe4.py`): `b'{"a":' * 200000 + b"1" + b"}" * 200000` as the authority, record or
schema bytes gives `NON-REFUSAL RecursionError is ValueError: False` for all three. D61-05 asks for a refusal with
its reason.

**Fix:** `except (ValueError, RecursionError) as error:` in `_parse_object`, and add the case to
`test_unparsable_inputs_are_refused`.

## Info

### IN61-01: the environment-name check misses pathlib's environment readers

**File:** `tests/test_ems_v2_decision_reader_purity.py:49-64`
**Issue:** `Path.home()` and `Path('~').expanduser()` read `USERPROFILE`/`HOME`, and `Path.cwd()` reads process
state. All three pass both checks: probe 3 gives `home/expanduser/cwd allowlist: [] env: []`. MOD uses none of
them today.
**Fix:** add `home`, `expanduser` and `cwd` to `ENV_NAMES`, with a planted leg.

### IN61-02: the not-wired walk is a literal-token match

**File:** `tests/test_ems_v2_decision_reader_purity.py:110-122`
**Issue:** A `src` module holding `importlib.import_module('hayes_verify.ems_v2_' + 'decision_reader')` is not
found: probe 3 gives `([], 1)`. The walk matches the ROADMAP's own `git grep -l` wording, so this is a limit of
the SC4 definition, not a regression.
**Fix:** optional. Add an AST check over `src` for `import_module`/`__import__` calls whose arguments are not
constants.

### IN61-03: the agent-recommended rules, read against D61-05

**File:** `src/hayes_verify/ems_v2_decision_reader.py:274-628`
**Issue:** These rules hold a malformed or contradictory authority to "unexpected shape", and read as consistent
with D61-05:
- DR00, DR01, DR02, DR07 (with the disclosed string field/state), DR08, DR09, DR10;
- DR12 (with the disclosed malformed-row-as-out-of-set);
- DR13, DR14, DR17, DR18, DR21, DR22;
- the disclosed DR04 widening (empty controls, ill-typed read fields).

DR16 (ascending ids), DR19 (uniform prerequisites) and DR20 (cell text) are different. They refuse a well-formed
authority for the view's sake, not because the authority is malformed. A control named `caf\u00e9` is refused, as
`test_the_cell_text_rule_is_load_bearing` shows, and it passed in the run above. So is a copy whose controls carry
different prerequisites.

That fits D61-05 only if "unexpected" is read against the pinned 2.0.3 shape. The developer may strike or keep
them. They are agent recommendations, not rulings.
**Fix:** none required. State this reading in the R61E-01 question.

---

_Reviewed: 2026-11-21T22:53:05Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
