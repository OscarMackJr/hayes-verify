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

## R49-05, header "replace gate"

The resumed 49-05 executor (attempt 2) committed Task 1's src change as a1dd8bc25d. Its red-set run
then gave `1 failed, 1395 passed`, where the plan had predicted an empty red set. It stopped, and
its report is kept verbatim in `49-05-STOP-2.md`. The orchestrator reproduced the failure from the
run output: the only failing node was
`tests/test_run_service_retained_closure.py::test_the_retained_module_calls_no_writing_function`,
with first item `run_service_retained.py:347: call replace`, and `"replace"` is a member of
`BANNED_CALLS` in `tests/test_run_service_store_gates.py`. One question was asked in the main
session on 2026-11-05.

**Question as asked:** Plan 49-05 Task 1 (commit a1dd8bc25d) produced one red test the plan did not predict: test_run_service_retained_closure.py::test_the_retained_module_calls_no_writing_function. D49-10's alias rule is written as segment.lower().replace('.', '').replace('_', '').replace('-', '') at run_service_retained.py:347, and the gate bans any call named 'replace' because Path.replace is a write. This is the gate working correctly; the plan stated the rule but not how to spell it. How should this be handled?

**Options offered, in order:**

- `Respell with re.sub (Recommended)` -- "Change only line 347 to re.sub('[._-]', '', segment.lower()) == 'retained'. re is already imported, sub is not banned, and the executor's measurement gave the same verdicts on the 8 spellings and 24 sources. The gate and all tests stay unchanged. Lands as a fix(49-05) commit before Tasks 2-3, and the red-set run is repeated and must be empty."
- `Respell with str.translate` -- "The same approach, using segment.lower().translate(str.maketrans('', '', '._-')) instead. translate is not banned either."
- `Hold 49-05 for me` -- "HEAD stays at a1dd8bc25d with the one red test, and nothing else runs until you have looked at it."

**Option selected (verbatim):** "Respell with re.sub (Recommended)"

**Free-text notes (verbatim):** none

## R49-06, header "Gate timeouts"

The 49-06 executor ran the D49-12 gate once, in the background and uncut. The final line was
`4 failed, 2636 passed in 6863.76s (1:54:23)`. Its check printed `PROBLEM failure outside R49-03`
for two nodes, then `GATE FAIL`. It stopped before Task 2, and its report is kept verbatim in
`49-06-STOP-1.md`. The orchestrator reproduced the two outside failures at HEAD ec0c2c37d9 by
running `tests/test_demo0_terminal_determinism.py` alone. Both nodes raised
`subprocess.TimeoutExpired` at 180 s (180.03 s and 180.06 s), and the file's other 11 nodes passed.
One question was asked in the main session on 2026-11-05.

**Question as asked:** Plan 49-06's D49-12 gate ended with '4 failed, 2636 passed in 6863.76s', so it fails under R49-03 ('any other failure fails the gate'). Two failures are the R49-03 provenance pair. The other two are tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist and ::test_a_non_volatile_or_sibling_difference_between_builds_is_detected. Each is a subprocess.TimeoutExpired at the 180 s _SUMMARY_BUILD_TIMEOUT, not an assertion. I reproduced both running that file alone (180.03 s and 180.06 s; the other 11 nodes pass). Both nodes are already in known_failed_ids (SUITE-MEASURE-PHASE-39/40/45). The v6.0 Phase 46 gate failed the same '4 failed' way with exactly these nodes. Phase 26 deferred-items records the same timeout. Phases 47-49 changed only src/hayes_verify/run_service_*.py, and no demo0_* module or stream_git_object_provider references run_service. How should the gate be judged?

**Options offered, in order:**

- `Accept as known (Recommended)` -- "The gate passes with these four failures: the R49-03 pair plus the two determinism timeout nodes, all four already in known_failed_ids. No rerun and no code or test change. The 49-06 executor adds the two nodes to its check's ALLOWED_FAILURES under this ruling, re-judges the same g49.txt output, and finishes Task 2 (record and check). The timeouts are carried as debt to the Phase 51 gate."
- `Rerun after fixing timeout` -- "Raise _SUMMARY_BUILD_TIMEOUT in tests/test_demo0_terminal_determinism.py (a test-file edit outside the 49-06 permitted paths, authorized by this ruling) and rerun the whole D49-12 gate, another ~2 h. The original R49-03 criterion stands."
- `Hold Phase 49 for me` -- "Nothing further runs. The stopped 49-06 SUMMARY and the check file stay uncommitted in place until you look."

**Option selected (verbatim):** "Accept as known (Recommended)"

**Free-text notes (verbatim):** none

## What R49-06 does not cover

R49-06 admits exactly the two named determinism nodes, and only as `subprocess.TimeoutExpired`
failures of the existing g49.txt output. Any other failure or error, a rerun, or any change to a
test or src file is a new stop.

**Correction (orchestrator, after the ruling).** The preamble above and the question as asked both
say the file's "other 11 nodes" passed in the orchestrator's solo run. The run's output reads
`2 failed, 12 passed in 380.18s (0:06:20)`: 12 other nodes passed, not 11. The 49-06 executor found
the discrepancy. The question is kept verbatim as asked. The ruling admits only the two named nodes,
so the count does not change what it covers.
