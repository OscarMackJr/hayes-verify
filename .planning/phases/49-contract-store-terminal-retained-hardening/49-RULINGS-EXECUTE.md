# Phase 49 -- developer rulings during execution

The 49-05 executor stopped in Task 1 before any edit (template rule 14), and its report is kept
verbatim in `49-05-STOP-1.md`. The orchestrator reproduced the stop independently at HEAD
3db5ab5a71:

- the `run` docstring (`src/hayes_verify/run_service_entry.py:1717-1721`) says a refused store root
  answers 33 before a 34 or 35 refusal (R44-14, change 1);
- `store.read_consumed_ids` at `:1740` runs before `_pre_run_applicability_refusal`;
- `tests/test_run_service_duplicate.py:414` pins that order and passes.

The orchestrator then asked one question with a single `AskUserQuestion` call in the main session
on 2026-11-05, and no subagent sat between the question and its answer. The option marked
"(Recommended)" was the orchestrator's recommendation, and selecting it is the developer's ruling.

The developer's standing instruction for this session was "keep going through 49-06 unattended".
That instruction rules nothing here.

## R49-04, header "GC43-IN-05"

**Question as asked:** Plan 49-05 stopped before making any edit. D49-07 says to 'document GC43-IN-05' with this entry-docstring sentence: 'with an absent store root, unbound records answer 34 while bound records answer 33, because the applicability copy runs before the store root check'. That sentence is false at HEAD. Phase 44's R44-14 change 1 moved the store-root read (store.read_consumed_ids, run_service_entry.py:1740) ahead of the applicability copy. The run docstring already says 'a refused store root answers 33 before an applicability (34) or fixture (35) refusal', and test_run_service_duplicate.py::test_a_refused_store_root_answers_33_before_a_34_or_35_refusal pins that order and passes. How should GC43-IN-05 be handled? Every other 49-05 item is unaffected.

**Options offered, in order:**

- `Closed by R44-14 (Recommended)` -- "No new GC43-IN-05 sentence is written, because the run docstring already states the current order. 49-05 makes every other item as planned, including GC43-IN-07. The 49-06 hardening record lists GC43-IN-05 as closed by R44-14 change 1 and cites the duplicate test."
- `Reword to current order` -- "Write a GC43-IN-05 sentence in the entry docstring where the plan puts it, stating the current order instead: an absent store root answers 33 before any 34 or 35 refusal, per R44-14 change 1 and the duplicate test. The rest of 49-05 is made as planned."
- `Hold 49-05 for me` -- "49-05 and 49-06 do not run until you have looked at it. The stopped attempt's SUMMARY is kept as the record."

**Option selected (verbatim):** "Closed by R44-14 (Recommended)"

**Free-text notes (verbatim):** none

## What R49-04 does not cover

Every other item of 49-05 stands exactly as planned: D49-09, D49-10, D49-11 I1-I4 and R3-I2, and
GC43-IN-07. Any further divergence is a new stop.
