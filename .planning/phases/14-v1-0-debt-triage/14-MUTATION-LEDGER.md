# 14-MUTATION-LEDGER.md — the mutation-kill registry, one row per declared mutant

**Written:** 2026-09-09, plan `14-13` (wave 13), Task 4.
**Extended:** 2026-09-09, plan `14-14` (wave 14), Task 4/Task 6 — four new mutants (M-09..M-12)
plus one new credit on M-01, closing GE-01/GE-02/GE-03/GE-04/GE-05/GE-06/GE-07 from
`14-REVIEW-WAVE13.md`.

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

**Wave 14's own addition to the pattern.** Wave 13 made mutation-kill survival its acceptance bar
and, in the exact two governance gates that bar was built to protect, shipped an unbounded fence
closer (GE-01) and a corpus-mask test bound to a hand-duplicated copy (GE-02) — the fourth
consecutive recurrence of this phase's own defect class. `M-09` and `M-01`'s new credit are those
two closures, mutation-proved; `M-10`, `M-11` and `M-12` are the two structural gates
(`<the_structural_check>` in `14-14-PLAN.md`) that wave 14 adds specifically so a fifth recurrence
of "a control that reads green while enforcing nothing" has a harder time shipping unnoticed.

`tests/test_governance_gate_mutation_kills.py::_MUTANTS` is this table's executable twin.
`tests/test_governance_gate_mutation_kills.py::test_the_mutation_kill_ledger_matches_the_registry`
parses this table's five columns and asserts, per mutant: the ID-to-name pairing, that the control
column names every declared `killer_test`, and that the message column contains every declared
`message_substring` — so this document cannot silently drift from the code that proves it.

## The twelve mutants, killed

| ID | Mutant | Surface attacked | Control that kills it | Observed failure message (verbatim) |
|---|---|---|---|---|
| M-01 | fence_blind | `_fenced_line_mask` in both gates (the mask returns all-`False`) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure, each its own copy) and `test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` (checkpoint, GE-02's credit -- wave 14) | `fence mask spec case 'bare_backtick' did not conform to its declared specification` (checkpoint and debt-closure); and, GE-02's credit: `14-01-SUMMARY.md: an index the opener scan called an opener is not masked by _fenced_line_mask -- the opener helper has drifted from the mask it claims to re-run` |
| M-02 | lenient_closer | `_fenced_line_mask` in both gates (a closer may carry an info string) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure) | `fence mask spec case 'info_string_line_does_not_close_a_fence' did not conform to its declared specification` |
| M-03 | cross_character_closer | `_fenced_line_mask` in both gates (a run of the *other* fence character closes) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure) | `fence mask spec case 'closer_of_the_other_character_does_not_close' did not conform to its declared specification` |
| M-04 | two_character_run | `_fenced_line_mask` in both gates (a two-character run opens/closes a fence) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure) | `fence mask spec case 'two_backticks_are_not_a_fence' did not conform to its declared specification` |
| M-05 | backtick_in_info_string | `_fenced_line_mask` in both gates (a backtick opener's info string may itself contain a backtick) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure) | `fence mask spec case 'backtick_in_a_backtick_info_string_is_not_an_opener' did not conform to its declared specification` |
| M-06 | unbounded_opener_indent | `_fenced_line_mask` in both gates (the opener accepts any indentation, not just 0-3 spaces) | `test_the_fence_mask_conforms_to_the_declared_specification` (checkpoint and debt-closure) | `fence mask spec case 'four_space_indent_is_code_not_a_fence' did not conform to its declared specification` |
| M-07 | unbounded_marker_scan | `_marker_line_re` in the checkpoint gate (the marker regex drops its 0-3-space bound) | `test_the_marker_scan_declines_an_indented_code_block` | `leg 1: an indent-4 marker line (CommonMark code, not a record line) was accepted -- the unbounded_marker_scan mutant (M-07) would survive this` |
| M-08 | drop_node_level | `_import_targets` in `tests/test_aa4_evidence_contract.py` and `tests/test_aa4_live_runtime_purity.py` (ignores `ast.ImportFrom.level`) | `test_the_import_target_extractor_resolves_relative_imports` (both files, each its own copy) | `'from . import contracts\n': expected {'hayes_verify.contracts', 'hayes_verify'} to be a subset of set() -- a relative import form escaped resolution` |
| M-09 | unbounded_closer_indent | `_fenced_line_mask` in both gates (today's shipped, pre-GE-01 closer -- the closer's own indentation bound is removed) | `test_the_fence_mask_conforms_to_the_declared_specification` and `test_the_opener_and_closer_indentation_bounds_are_symmetric` (checkpoint and debt-closure, each its own copy) | `fence mask spec case 'four_space_indented_closer_does_not_close' did not conform to its declared specification` (breaks **two** spec cases, not one -- measured, see `<measured_facts>` item 5 of `14-14-PLAN.md`); and: `indent 4: opener bounded=False, closer bounded=True -- when one side of a paired construct is bounded, the other must be bounded the same way` |
| M-10 | drifted_mirror | `_fence_opener_indices` in the checkpoint gate (the opener helper's own bound is removed, drifting from the mask it claims to re-run) | `test_every_registered_mirror_agrees_with_the_function_it_mirrors` | `_fence_opener_indices tracks the same fence state machine as _fenced_line_mask and must agree on which indices are inside/at a fence opener: spec case 'four_space_indent_is_code_not_a_fence' -- an opener index is not masked by the original function` |
| M-11 | spec_case_deleted | `_FENCE_SPEC_CASES` in both gates (the exclusive-edge closer case is removed) | `test_every_declared_bound_is_exercised_on_both_sides` (checkpoint and debt-closure, each its own copy) | `closer: exclusive case 'four_space_indented_closer_does_not_close' is not registered in _FENCE_SPEC_CASES -- a phantom citation` |
| M-12 | uncited_bound_claim | `_fenced_line_mask` in both gates (a thin delegating wrapper whose `__doc__` carries an uncited Family-A bound sentence) | `test_no_unregistered_bound_claim_appears_in_the_fence_docstrings` (checkpoint and debt-closure, each its own copy) | `a bound-quantifier or indentation-invariance sentence cites no registered spec case -- a bound claimed in prose must name the case that fails if the bound is removed: _fenced_line_mask docstring: 'A delimiter indented 0-3 spaces is a fence delimiter for this closer, with no case cited.'` |

All twelve rows are recorded by `test_every_declared_mutant_is_killed_by_its_named_control`
applying each mutant to each of its declared targets, in-process, and asserting the named killer
test's own message contains the substring recorded above — the same run that produced the
messages transcribed into this table. M-09's exclusivity (breaking exactly **two** spec cases in
the spec-conformance credit, not one, and M-01..M-08's each breaking exactly one, M-01 breaking
most of the table) is pinned executably by
`tests/test_governance_gate_mutation_kills.py::_EXPECTED_BROKEN_SPEC_CASE_COUNT`, measured
**directly** against each module's own spec table under the mutant rather than by counting a
substring inside the raised exception's `str()` — pytest's own assertion-rewrite import hook
applies to the imported gate modules too, and was measured to inflate a naive substring count by a
pytest-version-dependent amount.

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

**GE-03's repair, applied to this document's own self-count command.** The prior command applied
no fence mask to this document's own text, reproducing WR-01's shape inside the very file it
describes (`14-14-PLAN.md`'s Task 4 measured: the live parse at 8 rows; the same text with a
fenced synthetic `| M-09 | phantom | x | y | z |` appended parsing to 9; the same text parsed
fence-aware parsing to 8). The command below now masks this document's own lines with the
checkpoint gate's real `_fenced_line_mask` before counting.

```
./.venv/Scripts/python.exe -c "
import re, pathlib, sys
sys.path.insert(0, 'tests')
import test_governance_coverage_phase_fourteen_checkpoint as ck
t = pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-MUTATION-LEDGER.md').read_text(encoding='utf-8')
lines = t.splitlines()
fenced = ck._fenced_line_mask(lines)
row_re = re.compile(r'^\| (M-\d\d) \|')
rows = [(m.group(1)) for line, is_fenced in zip(lines, fenced) if not is_fenced and (m := row_re.match(line))]
print(len(rows), len(set(rows)))
"
12 12
```

## How to add a mutant

1. Write the replacement callable (or reuse a shared one if the mutation is module-independent,
   as M-04/M-05/M-06 are). If the mutant does not intend to mutate the closer's own indentation
   bound, use the real, bounded closer for it (`tests/test_governance_gate_mutation_kills.py`'s
   `_bounded_closer_run` or an equivalent 0-3-space-bounded regex) -- wave 14 measured that
   M-02..M-06 originally reused the pre-GE-01 unbounded `line.strip()` closer, so each of them
   ALSO broke the two new closer spec cases as an unintended side effect, defeating their own
   "sole named killer" claim.
2. Add a `MutantTarget` for each module the mutant should attack, naming the killer test and a
   message substring specific enough to discriminate it from every other declared mutant's
   substring in the same module.
3. Wrap the target(s) in a new `Mutant(...)` entry in `tests/test_governance_gate_mutation_kills.py::_MUTANTS`,
   with the next unused `M-NN` ID.
4. Add the matching row to this table's own, by hand, transcribing the **real** observed failure
   message from a run — never predicted or paraphrased. The Control column must name **every**
   `killer_test` among the mutant's targets, and the Message column must contain **every**
   declared `message_substring` -- `test_the_mutation_kill_ledger_matches_the_registry`'s
   five-column comparison (GE-06) checks both, not merely the ID and name sets.
5. If the mutant credits `_SPEC_CASE_TEST`
   (`test_the_fence_mask_conforms_to_the_declared_specification`), add its expected broken-case
   count to `_EXPECTED_BROKEN_SPEC_CASE_COUNT`, measured directly (never assumed to be `1`).
6. Run `./.venv/Scripts/python.exe -m pytest -q tests/test_governance_gate_mutation_kills.py --basetemp=.pytest-temp`
   and confirm `test_the_mutation_kill_ledger_matches_the_registry` still passes (the ID-to-name
   pairing and both evidentiary columns agree) and `test_every_declared_mutant_is_killed_by_its_named_control`
   passes (the new mutant is genuinely killed, and its exclusivity count, if any, is exact).

If a mutant is declared but its killer test never fails, that is a finding about the *control*
this plan's own `<the_lesson>` names: strengthen the control, never delete the mutant to make the
ledger pass.

---

*Phase: 14-v1-0-debt-triage*
*Plan: 14-13 Task 4 (original); 14-14 Task 4/Task 6 (extended)*
*Written: 2026-09-09*
