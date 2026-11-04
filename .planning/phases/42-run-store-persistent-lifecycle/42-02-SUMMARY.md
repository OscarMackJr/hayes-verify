---
phase: 42-run-store-persistent-lifecycle
plan: 02
subsystem: run-service run store (impure half)
tags: [run-store, LIFE-04, D42-01, D42-02, D42-03, D42-04, D42-05, D42-06, D42-08, D42-09, D42-17, D42-19, R42-01, R42-02, R42-03, R42-05, R42-06, shard-6]
requires: [42-01]
provides:
  - "src/hayes_verify/run_service_store.py: store_root_refusal (five-code first-match chain), exclusive atomic publish, write_manifest, append_event (fork guard), read_run, read_journal, submit_request"
  - "tests/test_run_service_store_gates.py: SC3 AST no-delete/no-overwrite gate in the R42-01 shape with fifteen plants and a clean control; exact closure, first-party allowlist, network, clock, token and environment gates"
  - "tests/test_run_service_store.py: refusal rows on every spelling (fake and real root), in-memory load-bearing legs, required keyword roots, link teardown proof, malformed run ids, SC3 no-new-file test with its negative control"
affects: [tests/test_demo1a_profile_boundaries.py, tests/suite_shards.json, tests/suite_estimates.json]
tech-stack:
  added: []
  patterns:
    - "first-match root refusal chain whose predicates are looked up in globals() at call time, so each leg can be disarmed in memory"
    - "publish by mkstemp, an os.write loop, fsync, close, then os.link; the only removal is of mkstemp's own name"
    - "append fork guard: verify_chain is clean, the step is legal, and no existing name holds the next sequence number"
key-files:
  created:
    - src/hayes_verify/run_service_store.py
    - tests/test_run_service_store_gates.py
    - tests/test_run_service_store.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "Every root predicate refuses a store_root or repository_root that is not a str or Path. So store_root 42 and repository_root None both give STORE_ROOT_UNDER_PROTECTED_TREE, as pre-registered"
  - "_root_is_not_the_repository_root compares identities only when the store root's identity exists, so two absent paths never compare equal as None == None"
  - "The journal sequence check treats an absent journal directory as free, because the first refused request creates it. The event sequence check treats an events directory it cannot list as taken (fail closed)"
  - "submit_request checks the ledger type itself, before evaluate_request does. So the R42-02 TypeError fires in the store's own caller-error block, before any write"
  - "APPEND_REFUSAL_CODES, JOURNAL_REFUSAL_CODES and WRITE_REFUSAL_CODES are exported beside ROOT_REFUSAL_CODES"
requirements: [LIFE-04]
metrics:
  completed: 2026-10-18
  duration: "about 2 h 00 min, including the 1 h 28 min DEMO-0 sweep"
  tasks: 3
  files: 6
requirements-completed: [LIFE-04]
---

# Phase 42 Plan 02: Run store impure half (root refusals, exclusive publish, gates) Summary

`run_service_store.py` refuses a store root at or under `evidence/`, `generated/` or `.planning/`,
equal to the repository root, absent, or itself a link. Each case has its own code, and the check
runs before anything is created. Records are published write-once with `os.link`, and the only
removal is of the `mkstemp` temporary. An accepted request opens a run (manifest, then RECEIVED,
VALIDATED, AUTHORIZED); a refused one gets one journal entry. An AST gate with fifteen planted
controls fails if the store ever offers a delete or an overwrite.

## Commits

| Task | Commit | Subject |
|------|--------|---------|
| 1 | `7ea422521b` | feat(42-02): impure run-service store with root refusals and exclusive publish; tripwire 55->56 (D42-08, D42-09) |
| 2 | `9cc7e21144` | test(42-02): store gates -- R42-01 no-delete/no-overwrite AST gate, closure, network, clock and environment on shard-6 (D42-08) |
| 3 | `9181252a52` | test(42-02): store-root refusals on every spelling, load-bearing legs and the SC3 no-new-file test on shard-6 |

Name-status audits (`git show --name-status --format= HEAD`):
- A: `A src/hayes_verify/run_service_store.py`, `M tests/test_demo1a_profile_boundaries.py`.
- B: `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_store_gates.py`.
- C: `M tests/suite_estimates.json`, `M tests/suite_shards.json`, `A tests/test_run_service_store.py`.

After B, `git log -2` showed B directly above A.

## Tripwires and counts

- N0, the porcelain count at the start, was **268**. It was 268 after commits A, B and C, and 268
  again after the post-commit runs.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave `EXIT=0` after A, B
  and C.
- No `conftest.py`, `tests/conftest.py` or `tests/__init__.py` exists (count `0`).
- `git ls-files --eol` gives `i/lf w/lf` for all three new files.
- Tripwire before: `== 55`. `new_since_phase_23` held 20 names, ending `"run_service_request.py",`
  then `"run_service_chain.py",`. `== 35`.
- Tripwire after A: `== 56`, 21 names (`"run_service_store.py",` added after
  `"run_service_chain.py",`), and `== 35` untouched. `git diff --numstat HEAD~1 HEAD` on the file
  gave `2	1`, and each of the three acceptance greps counts `1`.
- Task 1 greps:
  - `^import (json|os|re|tempfile)$` gives `4`;
  - `os.unlink(` gives `1`;
  - `_remove_temporary(` gives `2`;
  - the forbidden-token alternation gives `0`.

  The `ROOT_REFUSAL_CODES` one-liner printed the five codes in the ruled order and `True`.
- Gates: `grep -c "^def test_"` gives `11` and the parametrised plant test collects 15 cases.
- Behaviour file: `grep -c "^def test_"` gives `13`. `_remove_registered_links(_LINKS)` gives `1`.
  `with .* as monkeypatch` gives `0` in both new test files, and the forbidden-import grep gives `0`.

## Summary lines (verbatim)

`$SP` = `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\bcd33ae8-6438-4cee-bc04-25e03cae835c\scratchpad`.

| Run | File | Summary line |
|-----|------|--------------|
| Task 1 verify, before commit A | `$SP/store-a.txt` | `64 passed in 13.03s` |
| Task 1 verify, after commit A | `$SP/store-a-after.txt` | `64 passed in 10.09s` |
| Line-length gate + manifest untracked pin, after A | `$SP/store-a-post.txt` | `9 passed in 8.48s` |
| Gates file alone (estimate) | `$SP/store-gates-single.txt` | `25 passed in 5.23s` |
| Task 2 verify, before commit B | `$SP/store-b.txt` | `88 passed in 18.88s` |
| Task 2 verify, after commit B | `$SP/store-b-after.txt` | `88 passed in 21.45s` |
| Line-length gate + manifest untracked pin, after B | `$SP/store-b-post.txt` | `9 passed in 7.71s` |
| Behaviour file alone (estimate) | `$SP/store-single.txt` | `17 passed in 5.48s` |
| Task 3 verify (plus partition and six-tools files), before C | `$SP/store-c.txt` | `98 passed in 21.67s` |
| Post-commit run (a) | `$SP/store-post-a.txt` | `283 passed in 144.11s (0:02:24)` |
| Post-commit run (b), the DEMO-0 sweep, `-rA` | `$SP/store-post-b.txt` | `4 failed, 1170 passed in 5313.22s (1:28:33)` |

Estimate entries added: `tests/test_run_service_store_gates.py` 5.23 / `"25 passed in 5.23s"`, and
`tests/test_run_service_store.py` 5.48 / `"17 passed in 5.48s"`. Shard-6 `collected` and `seconds`
are unchanged.

### Run (b) scratch-script output (`$SP/check_post_b.py`, the plan 42-01 shape)

```
SUMMARY 4 failed, 1170 passed in 5313.22s (1:28:33)
FAILED ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
UNEXPECTED []
ERRORS []
```

All four failures are in `EXPECTED_FAILED_IDS`. They are the same four ids as 42-01's sweep:
- the two `test_demo0_summary` ids are the live-EMS-HEAD provenance drift;
- the two `test_demo0_terminal_determinism` ids are `S13_TIMEOUT_IDS`
  (`subprocess.TimeoutExpired ... timed out after 180 seconds`).

### Link counts (`$SP/link_count.py`)

- `$SP/link-count-before.txt`: `links_and_junctions_under_pytest_temp 15`.
- `$SP/link-count-after.txt`: `links_and_junctions_under_pytest_temp 68`.

**The two counts are not equal** (see Deviations, item 2). Every one of the 68 links is pytest's
own `<test-name-prefix>current` symlink, which pytest writes into the fixed basetemp. pytest wipes
that basetemp at the start of each session, so the count reflects only the last session, run (b),
whose tests do not include this plan's files. Links under `.pytest-temp` that are not `*current`
symlinks: `0`. The before count was taken while the post-commit-B session was running, before
Task 3's first run.

## Refusal matrix, row by row against the pre-registered table

Every row matched; there was no mismatch and so no developer stop. Each row is asserted in the
committed tests, and every row was first confirmed by a 69-row scratch run (`$SP/p02_matrix.py`,
`rows 69 mismatches 0`). That run used a fake repository in `$SP` and the real root read-only.

**Fake repository** (`test_store_root_refusals_on_every_spelling`, 43 rows with the symlink row):

| Spelling | Pre-registered | Observed |
|---|---|---|
| ten `PROTECTED_VARIANTS` × {absent, present} (20 rows) | PROTECTED | PROTECTED |
| `.planning`, `.planning/phases/x`, `.PLANNING/x`, relative `.planning/x` | PLANNING | PLANNING |
| root, `docs/..`, relative `.` | REPOSITORY_ROOT | REPOSITORY_ROOT |
| junction to `evidence` / `.planning` / root | PROTECTED / PLANNING / REPOSITORY_ROOT | same |
| `<junction>/evidence`, `<junction>/generated` / `<junction>/.planning` | PROTECTED / PLANNING | same |
| `<junction>/docs` (R42-06) | None | None |
| junction / directory symlink to an ordinary dir | IS_A_LINK | IS_A_LINK (the symlink could be created) |
| absent path; absent `evidence_notes` | ABSENT | ABSENT |
| `docs`; present `evidence_notes`; dir outside the fake repository | None | None |
| store_root `42`; repository_root `None` | PROTECTED | PROTECTED |

**Real root, `store_root_refusal` only** (`test_store_root_refusals_against_the_real_repository_root`):
- REAL `evidence`, `generated`, `evidence/demo1a_runs` and `EVIDENCE` give PROTECTED;
- REAL `.planning` gives PLANNING;
- REAL root gives REPOSITORY_ROOT;
- REAL `src`, `tests` and `.git` give None (R42-05).

The scratch run also confirmed REAL `docs` and `.pytest-temp` give None.

**Real root, junction / relative / share** (`test_junction_relative_and_share_spellings_are_refused_against_the_real_root`):
- Junctions under `tmp_path`:
  - to the real `evidence` and `generated`: PROTECTED;
  - to `.planning`: PLANNING;
  - to the root: REPOSITORY_ROOT;
  - `<junction>/evidence`: PROTECTED; `<junction>/.planning`: PLANNING;
  - `<junction>/docs`: None (R42-06);
  - to the real `docs`: IS_A_LINK.
- Relative, with the working directory at the real root:
  - `evidence`, `evidence/demo1a_runs/x`, `docs/../generated/x` and `EVIDENCE/x`: PROTECTED;
  - `.planning` and `.planning/x`: PLANNING;
  - `.` and `docs/..`: REPOSITORY_ROOT;
  - `docs` and `tests`: None.
- Shares: `SHARE_FORM observed` (reachable). The plain and extended share spellings of the real
  `evidence`, `generated`, `.planning`, `docs` and `tests`, the share root, and the real `evidence`
  with a share-spelled `repository_root` all give PROTECTED.
- The real `evidence/` and `generated/` stat state is unchanged across the rows, and the three real
  trees are still plain directories.

**Share spellings of the fake repository** (`test_a_share_spelling_of_a_protected_tree_is_refused`):
- all seven `SHARE_VARIANTS` × {present, absent}, the share spelling of an ordinary dir, and a
  share-spelled repository root give PROTECTED (share form observed).

## Planted-control and disarm-leg evidence

**Gates (committed tests, planted under `tmp_path`):**
- `record_mutation_problems`:
  - the real store and the clean synthetic store each give `[]`;
  - each of the fifteen `MUTATION_PLANTS` reports its expected string (`unlink argument is not the
    parameter`, `unlink sites: 2`, `banned call: remove`, `unlink is not os.unlink`, `banned call:
    rmtree`, `banned call: replace`, `banned call: rename`, `banned call: write_bytes`, `banned
    call: write_text`, `write-mode open: 'w'`, `write-mode open: 'a'`, `write-mode open: 'r+'`,
    `banned call: fdopen`, `_remove_temporary call sites: 2`, `_remove_temporary argument is not
    the mkstemp name`).
- Closure and imports:
  - `closure_problems` reports `extra imports: ['shutil']` and `dynamic/IO call sites: ['open']`
    (an `os.open` plant);
  - the first-party walk reports a fragment-built import of the demo3 fixture entry module.
- `network_reach_problems` reports a `socket` plant.
- `clock_reads` gives the two chain-gates plants.
- The discovery and outcome token helpers each report their plant.
- `environment_reads` reports the `Path.cwd()`, `os.environ["X"]` and `__file__` plants.

**Root legs, in memory** (`test_each_root_check_is_load_bearing`, five cases). Each leg reads
`before == code`. With its predicate rebound to `True` through the `monkeypatch` parameter, the
result differs. After `monkeypatch.undo()` it reads `code` again. `test_every_root_code_has_exactly_one_leg`
is clean with five legs, and reports the planted duplicate and the planted missing leg.

**Behaviour-test disarm legs** (`$SP/p02_disarm_check.py`, one process per run, rebinding in memory
through a pytest plugin; no tracked file was edited). Each read armed exit 0, then disarmed exit 1
with the named tests FAILED, then restored exit 0:
- `store._first_refusal` rebound to always return None: RED for
  `test_store_root_refusals_on_every_spelling`,
  `test_store_root_refusals_against_the_real_repository_root`,
  `test_junction_relative_and_share_spellings_are_refused_against_the_real_root`,
  `test_a_share_spelling_of_a_protected_tree_is_refused` and
  `test_every_root_refusal_fires_before_anything_is_created` (`5 failed`). The writes this let
  through went only into the fake repository under `tmp_path`.
- The test module's `_remove_registered_links` rebound to a no-op: RED for
  `test_the_link_teardown_removes_every_registered_link_and_only_the_link`.
- The test module's `_repository_listing` rebound to return `[]`: RED for
  `test_the_repository_listing_reports_a_planted_file`.

**Scratch scenario** (`$SP/p02_scenario.py`, outside the repository):
- an accepted submit wrote the manifest and `0001-RECEIVED`, `0002-VALIDATED` and
  `0003-AUTHORIZED`, and no `journal/`;
- a second manifest write gave `STORE_RECORD_EXISTS manifest.json`;
- two refused submits gave `000001-` and `000002-SVC_REQUEST_UNKNOWN_FIELD.json`, with
  `verify_journal` reading `()`;
- `append_event` CONSUMED gave `0004-CONSUMED.json`, with `verify_chain` reading `()` and
  `current_state` reading `CONSUMED`;
- a RECEIVED append after that gave `STORE_TRANSITION_ILLEGAL`;
- the three R42-02 caller errors raised `ValueError SVC_CLOCK_INSTANT_INVALID...`, `TypeError` and
  `ValueError`;
- no `.record-*.tmp` was left behind.

## Deviations from Plan

### Auto-fixed Issues

None. Every committed test passed on its first run, and no refusal row differed from the
pre-registered table.

### Reported, not tuned

**1. A docstring spelled the counted teardown call.** The first draft of the behaviour file's
module docstring spelled `_remove_registered_links(_LINKS)`, so the acceptance grep counted `2`.
The prose was reworded before commit C ("hands `_LINKS` to `_remove_registered_links`"), and the
grep now counts `1`. The code is unchanged.

**2. The link counts before and after differ (15 vs 68).** The plan expected them to be equal. The
difference comes from pytest's per-session `*current` symlinks in the fixed basetemp, not from a
leaked junction: 0 links other than `*current` remain under `.pytest-temp`. The enforcing check
for T-42-20 is `test_the_link_teardown_removes_every_registered_link_and_only_the_link`, which
passes and whose disarm leg reads RED. The plan names the count files as recorded evidence only.

**3. A lookup that tolerates a non-path argument.** `_journal_sequence_free` first called
`Path(...).is_dir()` outside its `try`, which a non-path argument would make raise. It was moved
inside the `try` before commit A, so the predicate is total, as the standing rules require.

### Additions under Claude's discretion (no plan conflict)

- `RUNS_DIRECTORY_NAME`, `EVENTS_DIRECTORY_NAME`, `JOURNAL_DIRECTORY_NAME`, `MANIFEST_FILE_NAME`,
  and the `APPEND_` / `JOURNAL_` / `WRITE_REFUSAL_CODES` tuples are in the module.
- `record_mutation_problems` also inspects the first positional of an attribute `open` call (the
  `Path.open(mode)` form), and `test_the_repository_listing_reports_a_planted_file` also plants a
  nested `src/nested/.git/` file. That file is visible in the listing, which proves the `.git`
  prune applies at the top level only.
- `test_the_roots_are_required_keyword_arguments` also checks `read_journal` without
  `repository_root`.

## Threat Flags

None beyond the plan's register. The module's filesystem surface is exactly what the register
covers: `mkdir` below an existing root, exclusive `os.link` publishes, `read_bytes`, and the
removal of `mkstemp`'s own name. Every `mitigate` row's named test exists with that exact name.

## Known Stubs

None. LIFE-02 (SC1), LIFE-03 (append behaviour) and LIFE-05 (SC4) are proven by plan 42-03, as the
plan states.

## TDD Gate Compliance

Tasks 2 and 3 carry `tdd="true"`, but the plan puts the module in commit A, ahead of its tests,
by design (D42-08 and D42-09). So no `test(...)` commit precedes the `feat(...)` commit. The RED
evidence is instead the planted negative controls in each test and the in-memory disarm legs
above, each shown red and then restored green.

## Self-Check: PASSED

- All three created files exist, and each is `i/lf w/lf`.
- `7ea422521b`, `9cc7e21144` and `9181252a52` are present in `git log`.
- No pytest process was running when this file was written (`ps -W ... | grep -ic` gave `0`).
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched.
