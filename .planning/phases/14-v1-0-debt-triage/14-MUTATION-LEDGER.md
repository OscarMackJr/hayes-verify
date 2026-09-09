# 14-MUTATION-LEDGER.md — the mutation-kill registry, one row per declared mutant

**Written:** 2026-09-09, plan `14-13` (wave 13), Task 4.

## Why this document exists

Three consecutive gap-closure waves in this phase (9/10, 12, and the review that found 12's own
gaps) each shipped a control that read green while enforcing nothing: a fence mask with zero
negative spec cases, an "indented fence" leg indenting the wrong line so it could never fail
(GD-02), and a docstring claiming a regression pin that did not exist (GD-05). Every one of those
was caught only by asking, directly, which test notices when the code is deliberately broken —
mutation testing, not a passing suite. This document is the standing record of that question,
asked and answered for every control this plan added or repaired: the mutant, the surface it
attacks, the control that kills it, and the failure message the kill actually produced, verbatim
from the run — not paraphrased, not predicted in advance and left unchecked.

`tests/test_governance_gate_mutation_kills.py::_MUTANTS` is this table's executable twin.
`tests/test_governance_gate_mutation_kills.py::test_the_mutation_kill_ledger_matches_the_registry`
parses this table and asserts its `ID`/`Mutant` set equals `_MUTANTS`', so this document cannot
silently drift from the code that proves it.

## The eight mutants, killed

| ID | Mutant | Surface attacked | Control that kills it | Observed failure message (verbatim) |
|---|---|---|---|---|
| M-01 | fence_blind | `_fenced_line_mask` in both gates (the mask returns all-`False`) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure, each its own copy) | `fence mask spec case 'bare_backtick' did not conform to its declared specification` |
| M-02 | lenient_closer | `_fenced_line_mask` in both gates (a closer may carry an info string) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure) | `fence mask spec case 'info_string_line_does_not_close_a_fence' did not conform to its declared specification` |
| M-03 | cross_character_closer | `_fenced_line_mask` in both gates (a run of the *other* fence character closes) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure) | `fence mask spec case 'closer_of_the_other_character_does_not_close' did not conform to its declared specification` |
| M-04 | two_character_run | `_fenced_line_mask` in both gates (a two-character run opens/closes a fence) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure) | `fence mask spec case 'two_backticks_are_not_a_fence' did not conform to its declared specification` |
| M-05 | backtick_in_info_string | `_fenced_line_mask` in both gates (a backtick opener's info string may itself contain a backtick) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure) | `fence mask spec case 'backtick_in_a_backtick_info_string_is_not_an_opener' did not conform to its declared specification` |
| M-06 | unbounded_opener_indent | `_fenced_line_mask` in both gates (the opener accepts any indentation, not just 0-3 spaces) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure) | `fence mask spec case 'four_space_indent_is_code_not_a_fence' did not conform to its declared specification` |
| M-07 | unbounded_marker_scan | `_marker_line_re` in the checkpoint gate (the marker regex drops its 0-3-space bound) | `test_the_marker_scan_declines_an_indented_code_block` | `leg 1: an indent-4 marker line (CommonMark code, not a record line) was accepted -- the unbounded_marker_scan mutant (M-07) would survive this` |
| M-08 | drop_node_level | `_import_targets` in `tests/test_aa4_evidence_contract.py` and `tests/test_aa4_live_runtime_purity.py` (ignores `ast.ImportFrom.level`) | `test_the_import_target_extractor_resolves_relative_imports` (both files, each its own copy) | `'from . import contracts\n': expected {'hayes_verify.contracts', 'hayes_verify'} to be a subset of set() -- a relative import form escaped resolution` |

All eight rows are recorded by `test_every_declared_mutant_is_killed_by_its_named_control`
applying each mutant to each of its declared targets, in-process, and asserting the named killer
test's own message contains the substring recorded above — the same run that produced the
messages transcribed into this table.

**M-01's additional live-corpus fact, not this table's primary killer but worth recording.**
Under `fence_blind` specifically, `test_the_closure_record_covers_all_nineteen_items` (the
debt-closure gate's live-corpus 19-row test) also fails, now that `14-DEBT-CLOSURE.md` carries its
own fenced `V1-91` regression pin (`14-13` Task 2, GD-05): the pin's row-shaped line, unmasked
under a fence-blind mutant, is read as a genuine 20th row and fails the terminator check before
the count is even reached. This is the specific property `14-REVIEW-WAVE12.md` GD-05 measured did
NOT hold before this plan (`fence_blind` survived that test entirely). This table's primary killer
for M-01 stays `test_the_fence_mask_conforms_to_the_declared_specification` in both modules,
because that test's own message names the exact spec case broken (`bare_backtick`), which is more
discriminating than the terminator message the live-corpus test produces under the same mutant —
but the additional fact is real, measured, and part of what this plan set out to prove.

## Self-count

```
./.venv/Scripts/python.exe -c "
import re, pathlib
t = pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-MUTATION-LEDGER.md').read_text(encoding='utf-8')
rows = re.findall(r'^\| (M-\d\d) \| ([^|]+) \|', t, re.M)
print(len(rows), len(set(row_id for row_id, _ in rows)))
"
8 8
```

## How to add a mutant

1. Write the replacement callable (or reuse a shared one if the mutation is module-independent,
   as M-04/M-05/M-06 are).
2. Add a `MutantTarget` for each module the mutant should attack, naming the killer test and a
   message substring specific enough to discriminate it from every other declared mutant's
   substring in the same module.
3. Wrap the target(s) in a new `Mutant(...)` entry in `tests/test_governance_gate_mutation_kills.py::_MUTANTS`,
   with the next unused `M-NN` ID.
4. Add the matching row to this table's own, by hand, transcribing the **real** observed failure
   message from a run — never predicted or paraphrased.
5. Run `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_gate_mutation_kills.py --basetemp=.pytest-temp`
   and confirm `test_the_mutation_kill_ledger_matches_the_registry` still passes (the two lists
   agree) and `test_every_declared_mutant_is_killed_by_its_named_control` passes (the new mutant is
   genuinely killed).

If a mutant is declared but its killer test never fails, that is a finding about the *control*
this plan's own `<the_lesson>` names: strengthen the control, never delete the mutant to make the
ledger pass.

---

*Phase: 14-v1-0-debt-triage*
*Plan: 14-13, Task 4*
*Written: 2026-09-09*
