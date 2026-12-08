---
phase: 76-results-contract-schema-read-model-labels
plan: 09
subsystem: demo5-read-model
tags: [G76-03, WR-03, D5LABEL-03, D5READ-01, D5GOV-01, D76-03, gap-closure]
requires:
  - "76-07: per-record evidence origin (ae2e2e1f28)"
  - "76-08: null control result refused by code (d23020dc58)"
  - "76-CHECKPOINT-G03-PLACEHOLDERS.md: developer ruling option-b (27101aed53)"
provides:
  - "src/hayes_verify/demo5_labels.py: fixture_manifest_bound, placeholders_the_label_omits"
  - "src/hayes_verify/demo5_read_model.py: _check_fixture_binding, _check_placeholders (every terminal state)"
affects: [77, 78]
tech-stack:
  added: []
  patterns: ["fixture manifest bound by corpus digest in every terminal state", "placeholder cross-check per state: SEALED both directions, BLOCKED/FAILED undisclosed placeholder only"]
key-files:
  created: []
  modified:
    - src/hayes_verify/demo5_labels.py
    - src/hayes_verify/demo5_read_model.py
    - tests/test_demo5_read_model.py
    - tests/test_demo5_labels.py
    - tests/suite_shards.json
decisions:
  - "G76-03 WR-03 part applied as ruled (\"Fix both in the gap plan (Recommended)\")"
  - "Task 1 checkpoint ruling applied: \"option-b (Recommended)\", Option id option-b"
  - "agent picks (not rulings): READ_RECORDS_NOT_BOUND for the fixture binding via public demo5_labels.fixture_manifest_bound; a non-SEALED refusal's detail uses the 'label omits placeholder <id>' wording"
metrics:
  completed: 2026-12-08
  tasks: 2
  files: 5
---

# Phase 76 Plan 09: Fixture manifest bound and placeholders cross-checked in every terminal state Summary

The read model now checks every terminal state against the fixture manifest the run binds. A
fixture manifest whose corpus digest is not `manifest.fixture_corpus_sha256` is refused
READ_RECORDS_NOT_BOUND, and this closes WR-03. The placeholders are now cross-checked against the
terminal's `synthetic_controls_label` in every state, as the developer ruled (option-b). A SEALED
run is still refused on a difference in either direction. A BLOCKED or FAILED run is refused only
when it has a placeholder that the label does not name. When such a run's label names a control
that is not a placeholder, the label is carried, so the legal FAILED run stays readable. The
labels test now compares each run with its own fixture manifest, and it asserts the failed run's
disagreement. The ruling allowed no other change to an existing assertion, and none was made.

## Commits

| Step | Commit | Paths |
|------|--------|-------|
| Checkpoint record (orchestrator, Task 1) | `27101aed53` `docs(76): G76-03 placeholder checkpoint ruling recorded verbatim` | `A` the record only |
| Code (Tasks 2-3) | `e3df2e8f54` `fix(76-09): fixture manifest bound and placeholders cross-checked in every terminal state (G76-03 WR-03)` | `M` exactly: `src/hayes_verify/demo5_labels.py`, `src/hayes_verify/demo5_read_model.py`, `tests/suite_shards.json`, `tests/test_demo5_labels.py`, `tests/test_demo5_read_model.py` |
| SUMMARY | `docs(76-09): summary` (this file, alone) | this file |

Porcelain after the code commit: **266** (PORC0 266). The plan's sha256 matched the dispatch value
(`c5d4d6ff...d5e7`), and HEAD was BASE `27101aed53` at the start.

## Rulings applied (verbatim)

- **G76-03**, selected "Fix both in the gap plan (Recommended)". Option text: "Bind the fixture
  manifest and cross-check placeholders for every terminal state, and correct the test that
  compares against the clean corpus. Give a null control_result a coded refusal. Plants for each."
  76-08 did the WR-01 part. This plan does the WR-03 part.
- **Task 1 checkpoint**, in record `76-CHECKPOINT-G03-PLACEHOLDERS.md`. The orchestrator asked it with its own
  AskUserQuestion. Selection (verbatim): "option-b (Recommended)". The developer added no free-text
  note. Option text: "Refuse an undisclosed placeholder in every state; carry over-disclosure when
  nothing was evaluated (agent recommendation). Pros: refuses the misleading direction everywhere,
  a synthetic placeholder the label does not name. A run that evaluated nothing and whose label
  names an extra control misleads no one, so the legal FAILED run stays readable and all existing
  assertions stand. Cons: narrower than the literal wording for non-SEALED runs. The FAILED run's
  results carry placeholders [052, 062, 075] beside a label that also names 030, and Phase 77
  renders both."

Task 1 verify, run once at the start as a read-only check (output verbatim):

```
record=present
docs(76): G76-03 placeholder checkpoint ruling recorded verbatim
A	.planning/phases/76-results-contract-schema-read-model-labels/76-CHECKPOINT-G03-PLACEHOLDERS.md
1
```

## Pre-registered figures

I did not re-measure these figures before the change. The orchestrator's re-measured values
(probe7609) were taken as given. The new tests and the corrected labels test assert them: plain,
retained and blocked have placeholders 030/052/062/075 and no problems; failed has 052/062/075 and
`['label names non-placeholder EMS-CTRL-030']`. The failed run is not bound to the clean manifest.
Shard-1 held 208 and `unsharded_collected` 9864 before the recount. All of these matched.

## Task 2

**RED** (`76-09-red.txt`, src unchanged, 4 failed, 1 passed):
- `test_the_fixture_manifest_is_bound_in_every_terminal_state` failed at test line 1242 with
  `Failed: DID NOT RAISE <class 'hayes_verify.demo5_read_model.ReadModelRefused'>`. The failed run
  built from the clean manifest, which reproduces WR-03.
- `test_the_placeholders_are_cross_checked_in_every_terminal_state` failed at line 1281 with
  `DID NOT RAISE`. This is the blocked run whose label omits `EMS-CTRL-030, `.
- The two load-bearing tests failed with AttributeError because the helpers did not exist yet.
  They are **not** counted as RED.
- The corrected labels test passed before the change, as the pre-registered figures predict. Its
  change is a correction to the test, not a RED.

**GREEN.**
- `demo5_labels.fixture_manifest_bound(manifest, fixture_manifest)` is new and public.
  `evidence_origins` now uses it for its unchanged ORIGIN_FIXTURE_NOT_BOUND refusal, and
  `test_each_origin_refusal_fires` passes unedited.
- `demo5_labels.placeholders_the_label_omits(...)` is new (option-b). It returns the sorted
  placeholder ids the label does not name, using the same id pattern.
- `demo5_read_model._check_fixture_binding` raises
  `ReadModelRefused(READ_RECORDS_NOT_BOUND, "the fixture manifest is not the one the run binds")`.
  `build_results` calls it right after `_check_binding`, for every state.
- `_check_placeholders(placeholders, label, terminal_state)` replaces the SEALED-only block and runs
  for every state:
  - SEALED: any `placeholder_label_problems` raises READ_PLACEHOLDERS_DISAGREE.
  - Any other state: any id from `placeholders_the_label_omits` raises READ_PLACEHOLDERS_DISAGREE.
- Both helpers are called by their module-global names.
- The docstring has a new bullet. It quotes G76-03 and the Task 1 ruling by record name and option
  id, states the agent pick, and lists the out-of-scope items. It never spells `.planning`, a label
  text or the word live: `test_the_read_model_never_spells_a_label_text` and
  `test_the_read_model_reads_no_planning_record_and_no_store` pass.

**Plants and their codes** (each test asserts first that the plant differs from its original):

| Plant | Code |
|---|---|
| failed run + clean fixture manifest | READ_RECORDS_NOT_BOUND |
| blocked run + the failed run's fixture manifest | READ_RECORDS_NOT_BOUND |
| plain run + the failed run's fixture manifest | READ_RECORDS_NOT_BOUND |
| blocked run, label without `EMS-CTRL-030, ` (rebound) | READ_PLACEHOLDERS_DISAGREE |
| failed run, label without `EMS-CTRL-052, ` (rebound) | READ_PLACEHOLDERS_DISAGREE |
| plain (SEALED) run, label without `EMS-CTRL-030, ` | READ_PLACEHOLDERS_DISAGREE |
| plain (SEALED) run, label also naming `EMS-CTRL-079` (both directions still refused) | READ_PLACEHOLDERS_DISAGREE |

Positive results: the failed run builds with `placeholder_controls` 052, 062, 075, so the
over-disclosure is carried. The blocked run builds with 030, 052, 062, 075. Plain, blocked and
failed each build with their own fixture manifest.

**Disarm legs.** Each test takes `monkeypatch` as a parameter, calls `setattr`, then
`monkeypatch.undo()`. All of it happens in memory.
- `_check_fixture_binding` replaced by a no-op: the failed run built from the clean manifest, with
  `terminal_state` FAILED and `placeholder_controls` **030, 052, 062, 075**. This is the WR-03
  reproduction. After `undo()`, the same input was refused **READ_RECORDS_NOT_BOUND**.
- `_check_placeholders` replaced by a no-op: the blocked plant (label without 030) **built**, with
  `terminal_state` BLOCKED, `placeholder_controls` 030/052/062/075 and a label that does not name
  030. After `undo()`, it was refused **READ_PLACEHOLDERS_DISAGREE**.

Both legs flipped in both directions.

**Existing assertions: none changed under option-b.**
- `git diff -U0 -- tests/test_demo5_read_model.py` has a single hunk, `@@ -1216,0 +1217,92 @@`.
  This hunk only appends `_with_label` and the four new tests.
- In `tests/test_demo5_labels.py`, the two hunks are both inside
  `test_the_placeholders_agree_with_the_terminal_synthetic_controls_label`. This is the change
  G76-03 names: "correct the test that compares against the clean corpus".
  - Before:
    `for records in (plain, retained_replay, blocked, failed):` …
    `assert labels.placeholder_label_problems(placeholders, label) == []`, where `placeholders`
    comes from the clean corpus.
  - After: each run is checked against
    `labels.placeholder_controls(json.loads(records.fixture_manifest))`. The expected problems are
    `[]` for plain, retained and blocked, and `["label names non-placeholder EMS-CTRL-030"]` for
    failed.
  - Unchanged: the clean-corpus `PLACEHOLDERS` check, the label-equals-constant check, the
    without-030 plant and the reissued-052 plant.

**Task 2 verify:** `record=present`; grep `1`; `exit=0`, `54 passed in 5.34s`. The helper greps
printed `1` and `2`, the rebinding grep printed `0`, and ruff printed `All checks passed!`. The four
files contain no 0x08 bytes.

## Task 3

**Closures** were measured after the edits. For `demo5_labels` and for `demo5_read_model`,
`measured_closure` equals `CLOSURE_PINS`: `closure_equal True` for both. No import was added.

**Recount.** `tests/suite_shards.json` was saved first as `suite_shards.json.before.bytes`. A
collect-only run over shard-1's ten files gave `212 tests collected` (`collect-shard-1.txt`).
`tests/test_v67_outcome_record.py` was collected but not run, as in 76-06/07/08. Shard-1 `collected`
went from 208 to **212** (+4, the four new tests), and `unsharded_collected` from 9864 to **9868**.
The file was written by code with `indent=2` plus `"\n"`, `newline="\n"`. The sum check prints
`True`.

**Commit before verify.** The code was committed first, as in 76-07/76-08, because the crash
matrix's HEAD-blob test fails on uncommitted src. The commit was gated by ruff on the four files
and by `tests/test_lint_line_length_regression.py` (`8 passed in 12.65s`), joined by `&&`. The
message was passed with `-F`.

**Governance verify set.** This was 76-07's step-2 command, file for file, without
`tests/test_run_service_retained_gaps.py`. It ran as one background process after the venv-python
count printed 0, at `e3df2e8f54`.
- Exit file: `0`.
- Summary line: `936 passed in 361.17s (0:06:01)` (932 for 76-08 plus the 4 new tests).
- Files: `76-09-verify.txt`, `76-09-verify.exit`.

**demo0 after-run.** This ran in the background as one process, after the verify set, at
`e3df2e8f54`.
- Both baseline files were present with the expected sha256 values:
  - `C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/7603/76-03-demo0-before-ids.txt`:
    `9cfd758edf03e489362fe160c92841c975062361e129f07afb649e3552b88eb4`
  - `C:/Users/OMack/AppData/Local/Temp/claude/s/237160917017/scratchpad/7603/76-03-demo0-files.txt`:
    `994776303119fad2ec49cdc04250dff847f05477f31cd5ea4ac296ea37529556`
- Result: pytest exit `1`, `3 failed, 1148 passed in 2702.79s (0:45:02)`. The failing ids are
  exactly the three baseline ids:
  - `tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible`
  - `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`
  - `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`
- Neither env-bound determinism id failed, and the output has no `TimeoutExpired`.
- Subset check: `new []`, `subset_exit=0`.

Scratch directory: `C:/Users/OMack/AppData/Local/Temp/claude/s/883216480345/scratchpad/7609`.

## Out of scope (disclosed, not ruled)

- A BLOCKED run with `SVC_FIXTURE_MANIFEST_UNREADABLE` (sentinel digest) still fails at parsing
  without a code (76-REVIEW IN-02, WR-03's second paragraph).
- A retained set given for a non-SEALED run is still ignored (IN-04).
- Option-b's stated cost holds: the FAILED run's results carry placeholders [052, 062, 075] beside a
  label that also names 030, and Phase 77 renders both.

## Agent picks (not rulings)

- The fixture-binding refusal code is **READ_RECORDS_NOT_BOUND**, raised before the run section. It
  goes through the public `demo5_labels.fixture_manifest_bound`, which `evidence_origins` also
  uses. A SEALED run given a wrong corpus is therefore now refused by the read model before
  ORIGIN_FIXTURE_NOT_BOUND can fire, and no read-model test asserted that code. (agent pick (not a
  ruling))
- The detail text of a non-SEALED refusal reuses the wording `label omits placeholder <id>` from
  `placeholder_label_problems`. (agent pick (not a ruling))
- The SEALED over-disclosure plant (a label that also names 079) is an added leg. It shows that
  option-b left SEALED refusing in both directions. (agent pick (not a ruling))

## Deviations from Plan

None.

## Known Stubs

None.

## Threat Flags

None. The change adds no file, network or clock surface, and both demo5 closures are unchanged.

## Requirements

No requirement is ticked here. The orchestrator writes tracking by hand.

## Self-Check: PASSED

- The five modified code paths exist, and commit `e3df2e8f54` is in the history.
- This file is committed alone as `docs(76-09): summary`.
