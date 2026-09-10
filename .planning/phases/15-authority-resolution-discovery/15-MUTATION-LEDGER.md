# 15-MUTATION-LEDGER.md — the mutation-kill registry, one row per declared mutant

**Written:** 2026-09-10, plan `15-05` (wave 5), Task 2.

## Why this document exists

AUTH-03 and ROADMAP SC3 require every refusal arm of the 80-control population gate to be
**observed firing against absence and emptiness of the fields it reads, not only wrong values.**
D15-08 makes that structural: field absence and field emptiness become mutation *operators* — PM-05
(emptiness) and PM-06 (absence) are separate, independently-declared mutants rather than one
"malformed" catch-all — so a gate hole is found automatically by a surviving mutant rather than
manually by the next reviewer. A mutant that fails to kill is a gate hole found automatically; a
fixture nobody wrote is a gate hole found by the next reviewer. Plan `14-14`'s own record states the
resulting rule in this project's own words: the guarantee rests on **"mutation kill and on two
structural gates, never on a count of delimiter forms"** — reached only after a count-of-forms proof
overclaimed three consecutive times in this same repository, and one leg was found to pass
identically with the feature under test fully disabled.

`tests/test_demo0_population_gate_mutation_kills.py::_MUTANTS` is this table's executable twin.
`tests/test_demo0_population_gate_mutation_kills.py::test_the_mutation_kill_ledger_matches_the_registry`
parses this table's five columns and asserts, per mutant: the ID-to-name pairing, that the control
column names every declared `killer_test` for that mutant, and that the message column contains
every declared `message_substring` — so this document cannot silently drift from the code that
proves it.

**A disclosed widening: PM-09 carries two independently-killed conditions, not one.** Plan `15-04`'s
own disclosed deviation widened arm 8 (`POPULATION_CORROBORATOR_DISAGREEMENT`) beyond a pure ID-set
comparison to also fire on a declared-count mismatch between the corroborator's self-declared
`scope_count` and the catalog-derived unique count — two independent fired conditions reported under
one reason code. A single PM-09 mutant disabling only one condition would leave the other unproven —
exactly the "one leg passes with the feature disabled" shape this plan exists to prevent. This table
keeps the PM-01..PM-09 identity (nine rows, one per declared `Mutant`), but PM-09's own row names
**two** killer tests and carries **two** verbatim messages, one per leg, matching the registry's
`Mutant("PM-09", ...)` entry, which carries two `MutantTarget`s rather than one.

## The nine mutants, killed

| ID | Mutant | Surface attacked | Control that kills it | Observed failure message (verbatim) |
|---|---|---|---|---|
| PM-01 | id_dropped | `load_population_sources` swapped to return the real catalog with `EMS-CTRL-042` removed from `controls` | `test_a_dropped_id_is_refused_as_a_short_population` | `PM-01 killer: EMS-CTRL-042 is missing from the population` |
| PM-02 | id_duplicated | `load_population_sources` swapped to return the real catalog with a second copy of the `EMS-CTRL-017` entry appended | `test_a_duplicated_id_is_refused_as_a_duplicate` | `PM-02 killer: EMS-CTRL-017 is duplicated in the population` |
| PM-03 | endpoint_001_missing | `load_population_sources` swapped to return the real catalog with `EMS-CTRL-001` removed | `test_a_missing_endpoint_is_refused_by_name` | `PM-03 killer: EMS-CTRL-001 endpoint is missing` |
| PM-04 | endpoint_080_missing | `load_population_sources` swapped to return the real catalog with `EMS-CTRL-080` removed | `test_a_missing_endpoint_is_refused_by_name` | `PM-04 killer: EMS-CTRL-080 endpoint is missing` |
| PM-05 | controls_list_emptied | `load_population_sources` swapped to return the real catalog with `controls` replaced by `[]` — field **emptiness** | `test_an_emptied_controls_list_and_an_absent_controls_key_are_two_different_refusals` | `PM-05 killer: the 'controls' list is present but has length 0` |
| PM-06 | controls_key_absent | `load_population_sources` swapped to return the real catalog with the `controls` key deleted entirely — field **absence** | `test_an_emptied_controls_list_and_an_absent_controls_key_are_two_different_refusals` | `PM-06 killer: the 'controls' key is missing entirely from the parsed catalog` |
| PM-07 | population_too_long | `load_population_sources` swapped to return the real catalog with a synthetic `EMS-CTRL-081` appended | `test_an_eighty_first_control_is_refused_as_a_long_population` | `PM-07 killer: observed unique count 81 exceeds 80` |
| PM-08 | malformed_shape | `load_population_sources` swapped to return the whole catalog replaced by a bare list (`["not", "a", "dict"]`) | `test_a_non_dict_catalog_is_refused_as_malformed` | `PM-08 killer: catalog is not a dict, observed type: list` |
| PM-09 | corroborator_disagrees | **Leg (a) — ID-set disagreement:** `load_population_sources` swapped to return the real corroborator with `EMS-CTRL-055` shifted to a synthetic `EMS-CTRL-999`. **Leg (b) — declared-count disagreement:** `load_population_sources` swapped to return the real corroborator with `scope_count` changed from `80` to `79`, ID sets otherwise untouched | `test_a_corroborator_that_disagrees_by_one_id_is_refused_by_its_own_arm` (leg a) and `test_a_corroborator_declared_count_disagreement_is_refused_by_its_own_arm` (leg b) | Leg (a): `PM-09a killer: catalog/corroborator ID sets differ, symmetric difference ['EMS-CTRL-055', 'EMS-CTRL-999']`. Leg (b): `PM-09b killer: declared scope_count 79 disagrees with derived unique count 80` |

All ten rows above (nine mutants, PM-09 carrying two) are recorded by
`test_every_declared_mutant_is_killed_by_its_named_control` applying each mutant to each of its
declared targets, in-process, and asserting the named killer test's own message contains the
substring recorded above — the same run that produced the messages transcribed into this table.
Each message column entry quotes the verbatim lead sentence of the killer test's own
`AssertionError`; the full captured message additionally carries the complete `evaluate_population`
result dict (status, blocking reason, all eleven fields), omitted here only for table readability —
never truncated below the substring each row's control asserts on.

**Full verbatim captures, for the record (not condensed).** Two representative full captures, one
per family:

```
PM-01 killer: EMS-CTRL-042 is missing from the population -- {'DEMO_0_STATUS': 'BLOCKED',
'BLOCKING_REASON': 'POPULATION_SHORT: observed unique count 79 is short of 80',
'EXPECTED_CONTROL_COUNT': 80, 'DISCOVERED_CONTROL_COUNT': 79, 'UNIQUE_CONTROL_IDS': 79,
'EMS_CTRL_001_PRESENT': True, 'EMS_CTRL_080_PRESENT': True, 'MISSING_CONTROL_IDS':
['EMS-CTRL-042'], 'DUPLICATE_CONTROL_IDS': [], 'CORROBORATOR_DECLARED_COUNT': 80,
'VALIDATED_CONTROL_IDS': ()}
```

```
PM-09b killer: declared scope_count 79 disagrees with derived unique count 80 --
{'DEMO_0_STATUS': 'BLOCKED', 'BLOCKING_REASON': 'POPULATION_CORROBORATOR_DISAGREEMENT:
catalog/corroborator disagreement -- declared scope_count 79 disagrees with derived unique
count 80', 'EXPECTED_CONTROL_COUNT': 80, 'DISCOVERED_CONTROL_COUNT': 80, 'UNIQUE_CONTROL_IDS':
80, 'EMS_CTRL_001_PRESENT': True, 'EMS_CTRL_080_PRESENT': True, 'MISSING_CONTROL_IDS': [],
'DUPLICATE_CONTROL_IDS': [], 'CORROBORATOR_DECLARED_COUNT': 79, 'VALIDATED_CONTROL_IDS': ()}
```

## What SC3's five named arms map to

- **short** → PM-01 (drop `EMS-CTRL-042`, `POPULATION_SHORT`)
- **long** → PM-07 (append a synthetic `EMS-CTRL-081`, `POPULATION_LONG`)
- **duplicated ID** → PM-02 (duplicate `EMS-CTRL-017`, `POPULATION_DUPLICATE_IDS`)
- **missing endpoint** → PM-03 / PM-04 (drop `EMS-CTRL-001` / `EMS-CTRL-080`,
  `POPULATION_ENDPOINT_MISSING`, sharing an arm but never a message)
- **malformed catalog** → PM-08 (replace the catalog with a bare list, `POPULATION_CATALOG_MALFORMED`)

**The additional legs required beyond SC3's five, and why each exists:**

- **PM-05** (`controls` emptied — field emptiness) and **PM-06** (`controls` key absent — field
  absence) are D15-08's own structural requirement: SC3's "absence and emptiness of the fields it
  reads, not only wrong values" made into two distinct mutants with two distinct
  `POPULATION_CONTROLS_LIST_EMPTY` / `POPULATION_CONTROLS_KEY_ABSENT` codes, never collapsed into
  the malformed-catalog arm.
- **PM-09** is D15-17's ruling made executable: corroborator disagreement on the exact 80-ID set is
  its own named refusal arm (`POPULATION_CORROBORATOR_DISAGREEMENT`), not shared text on the
  malformed-catalog reason — and, per plan `15-04`'s own disclosed widening of that same arm to also
  catch a declared-count mismatch, PM-09 covers **both** of arm 8's independently-fired conditions
  (leg a: ID-set disagreement; leg b: declared-count disagreement), each killed by its own named
  test, so neither condition can regress unnoticed while the other still fires.

## Self-count

```
./.venv/Scripts/python.exe -c "
import re, pathlib
t = pathlib.Path('.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md').read_text(encoding='utf-8')
row_re = re.compile(r'^\| (PM-\d\d) \|')
rows = [m.group(1) for line in t.splitlines() if (m := row_re.match(line))]
print(len(rows), len(set(rows)))
"
9 9
```

## How to add a mutant

1. Write the replacement `load_population_sources` factory in
   `tests/test_demo0_population_gate_mutation_kills.py`, deepcopying `_REAL_SOURCES` and applying
   exactly one corruption — never a fixture written to disk, never a second live file read.
2. Add a `MutantTarget` naming the killer test and a message substring specific enough to
   discriminate it from every other declared mutant's substring — never a shared generic string.
   If the mutant fires on more than one independent condition under a single reason code (as PM-09
   does), add one `MutantTarget` per condition, each with its own killer test, rather than one
   target whose assertion only proves one condition and assumes the other.
3. Wrap the target(s) in a new `Mutant(...)` entry in
   `tests/test_demo0_population_gate_mutation_kills.py::_MUTANTS`, with the next unused `PM-NN` ID.
4. Add the matching row to this table's own, by hand, transcribing the **real** observed failure
   message from a run — never predicted or paraphrased. The Control column must name **every**
   `killer_test` among the mutant's targets, and the Message column must contain **every** declared
   `message_substring`.
5. Run
   `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_population_gate_mutation_kills.py --basetemp=.pytest-temp`
   and confirm `test_the_mutation_kill_ledger_matches_the_registry` still passes (the ID-to-name
   pairing and both evidentiary columns agree) and `test_every_declared_mutant_is_killed_by_its_named_control`
   passes (the new mutant is genuinely killed).

If a mutant is declared but its killer test never fails, that is a finding about the *control*
this plan's own verification section names: strengthen the control, never delete the mutant to make
the ledger pass.

---

*Phase: 15-authority-resolution-discovery*
*Plan: 15-05 Task 2*
*Written: 2026-09-10*
