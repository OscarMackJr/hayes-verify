# Phase 19 -- Reconciliation Decisions

**Status:** Sections are appended in execution order. Once written, an earlier section is not
edited -- a later correction is appended as its own dated note rather than rewritten into an
earlier section's text.

---

## Section 1 -- Counter evidence audit (D19-10)

Measured 2026-09-13 by plan `19-02` Task 2, against `src/hayes_verify/demo0_summary.py` and
`src/hayes_verify/stream_git_object_provider.py` as committed by plan `19-01`
(commit `38fbf2d3f9`).

### 1.1 The criterion

Applied once, to all five counters:

- **Rung 1** admits an existing, collected test only if it reads a repository fact that a nonzero
  value of the counter during `v2.1..HEAD` would necessarily change, and would fail on that
  change. The asserting line is quoted with its file and line number.
- A check proving that the reconciliation tooling cannot cause the counter, without observing
  whether it happened, is supporting context and not rung 1.
- **Rung 2** admits a read-only command whose output would show a nonzero value for the
  modification classes it names; every class it cannot see is written as `limitation`.
- Anything else is **rung 3**, `UNRESOLVED`, per D15-11.

### 1.2 Per-counter subsections, in section 17 order

#### SOURCE_CONTROL_SEMANTICS_CHANGED -- locked rung 1 (D19-11), confirmed and re-run, not re-decided

Searches (hit counts over `tests/` and `src/hayes_verify/`, case-insensitive):

```
git grep -n -i executions -- tests/    -> 41 hits
git grep -n -i executions -- src/hayes_verify/  -> 9 hits
git grep -n -i live -- tests/          -> 432 hits
git grep -n -i live -- src/hayes_verify/  -> 156 hits
git grep -n -i assessment -- tests/    -> 9 hits
git grep -n -i assessment -- src/hayes_verify/  -> 14 hits
git grep -n -i one_run -- tests/       -> 104 hits
git grep -n -i one_run -- src/hayes_verify/  -> 22 hits
git grep -n -i push -- tests/          -> 24 hits
git grep -n -i push -- src/hayes_verify/  -> 9 hits
git grep -n -i merge -- tests/         -> 27 hits
git grep -n -i merge -- src/hayes_verify/  -> 43 hits
git grep -n -i remote -- tests/        -> 5 hits
git grep -n -i remote -- src/hayes_verify/  -> 2 hits
git grep -n -i netblock -- tests/      -> 82 hits
git grep -n -i netblock -- src/hayes_verify/  -> 4 hits
```

D19-11 already locks this counter's route: re-run Phase 17's two existing checks rather than
re-decide the mechanism. This subsection confirms both are collected and re-runs them; it does not
re-adjudicate whether they qualify.

- **Candidate 1:** `tests/test_demo0_execution_path_reconciliation.py::test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1`.
  Fact it reads: every path in `EVALUATE_CLOSURE_PATHS`, read at HEAD, is byte-identical to the
  same path's blob at the `v2.1` baseline commit. Quoted asserting lines:
  `tests/test_demo0_execution_path_reconciliation.py:277`
  `assert baseline == working, path` and
  `tests/test_demo0_execution_path_reconciliation.py:282`
  `assert {row["state"] for row in rows} == {m.BYTE_IDENTICAL}`.
  Verdict: **rung 1** -- any edit to the tracked evaluate closure since `v2.1` would flip at least
  one row away from `BYTE_IDENTICAL` and fail this test.
  Collection confirmed:
  ```
  $ ./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock \
      "tests/test_demo0_execution_path_reconciliation.py::test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1" \
      --basetemp=.pytest-temp-19
  tests/test_demo0_execution_path_reconciliation.py::test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1

  1 test collected in 1.54s
  ```

- **Candidate 2 (command, not a test node):** `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check`,
  D17-03's scheduled Phase 19-close re-run of `check_evaluator_code_manifest`. Fact it reads:
  whether the untracked evaluator-code manifest's file set and per-file identity match the
  snapshot recorded at `735d7fc77717357ac3d7ff8101e6606cbe42d7c2`. Re-run verbatim:
  ```
  $ ./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check
  {"added": [], "changed": [], "checked_at_head_commit": "f92659eaafcf082de8670365d59f00f7317559bc", "claim_scope": "unchanged since the Phase 17 snapshot at 735d7fc77717357ac3d7ff8101e6606cbe42d7c2; identity to pre-milestone state remains UNRESOLVED (D17-01)", "file_count_now": 11, "file_count_recorded": 11, "manifest_recorded_at_head_commit": "735d7fc77717357ac3d7ff8101e6606cbe42d7c2", "removed": [], "status": "MATCH"}
  ```
  Verdict: **rung 1** by D19-11's lock -- `status` would read `DIFFERENT` (with non-empty
  `added`/`changed`/`removed`) had the manifest surface changed; it reads `MATCH` with all three
  empty.

- **Proposed:** rung 1, **value 0** (`measure_source_control_semantics_changed`'s own
  `non_identical + len(added) + len(changed) + len(removed)` = `0 + 0 + 0 + 0`), enforcing checks
  the two named above, limitation none. Matches `generated/demo/demo_0_summary.json`'s already
  committed `SOURCE_CONTROL_SEMANTICS_CHANGED: 0` from plan `19-01`. **Not re-decided here** --
  this subsection is confirmation, per D19-11 and the plan's own instruction.

#### LIVE_ASSESSMENTS_EXECUTED -- rung 1 or UNRESOLVED only (developer ruling 2026-09-13)

Searches: as listed above (`executions`, `live`, `assessment`, `one_run`, `push`, `merge`,
`remote`, `netblock`). Additional targeted greps to find every `assessment`/`executions` hit
outside the closed test files, run to find any rung-1 candidate the four named ones do not cover:

```
$ git grep -n -i assessment -- tests/ src/hayes_verify/
```
14 `src/hayes_verify/` hits (all either comments, the module docstring for
`aa4_real_evidence.py`, or EMS-side archive field names such as
`archive_assessment_applicability_authority.json` and `assessment_semantics` -- an EMS registry
concept unrelated to whether a live Hayes-Verify assessment executed), 9 `tests/` hits (mirror
image plus `demo0_summary.py:427`'s own `COUNTER_NAMES` entry). No additional candidate surfaced.

```
$ git grep -n -i executions -- src/hayes_verify/ tests/ | grep -v test_d8_closure_structural_map
```
surfaces `stream_adapter_aa4.py:157`'s read of
`authorization_ledger.pinned_counters.executions` from the same frozen, pinned authorization
record `test_d8_closure_structural_map.py` already reads -- not a new candidate, same record.

Four candidates evaluated, all from `<interfaces>`:

- **Candidate 1:** `tests/test_aa4_run_orchestration.py::test_no_committed_sealed_record_depicts_a_successful_run`.
  Fact it reads: every JSON file under `tests/fixtures/aa4_runs/*.json` (`GOLDEN_DIR`) does not
  carry `record_kind: SEALED_RUN_RECORD` with a result reading a successful outcome. Quoted
  asserting lines: `tests/test_aa4_run_orchestration.py:588`
  `assert record["aggregate_underlying_result"] != "PASS"` and `:590`
  `assert _offending_run_records() == []`.
  Verdict: **not rung 1**. `GOLDEN_DIR` (`tests/fixtures/aa4_runs/`) is a fixture directory this
  project's own test suite writes to for development purposes; a real Hayes-Verify assessment
  execution against a live target does not write there, so a live assessment executing during
  `v2.1..HEAD` would not necessarily change any fact this test reads. This is a check that
  committed fixtures do not *depict* success, not a check that an assessment did or did not
  happen -- supporting context under section 1.1's second bullet.

- **Candidate 2:** `tests/test_d8_closure_structural_map.py::test_pinned_counters_match_the_frozen_authorization_note`.
  Fact it reads: the frozen `note` field of the expired `AA4-BLUTO-ONE-RUN-002` authorization
  record (`schemas/aa4_one_run_authorization.json`) parses to the same four counters
  (`issued_tokens`, `evidence`, `results`, `executions`) as the pinned constant
  `PINNED_LEDGER_COUNTERS`. Quoted asserting line: `tests/test_d8_closure_structural_map.py:510`
  `assert parsed == PINNED_LEDGER_COUNTERS, ...`.
  Verdict: **not rung 1**. The record is a frozen, historical, expired-authorization artifact by
  design (D6-09) -- its `note` field is pinned free text describing a past, closed request. A live
  assessment executing during `v2.1..HEAD` would not write to this file or change its note; the
  test asserts internal non-drift of a frozen record, not whether an assessment occurred.

- **Candidate 3:** `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`.
  Fact it reads: no path outside the pinned exclusion set matches any of three credential/key
  patterns, repository-wide. Quoted asserting line:
  `tests/test_aa4_suite_credential_sweep.py:366`
  `assert offenders == {}, ...`.
  Verdict: **not rung 1**. Whether a live assessment executed has no necessary relationship to
  whether credential material appears in the repository; this test is orthogonal to the counter.

- **Candidate 4:** `tests/test_demo0_external_target_criteria.py::test_no_network_import_in_the_external_target_criteria_module`.
  Fact it reads: `demo0_external_target_criteria.py`'s transitive first-party import closure
  contains no network-capable module. Quoted asserting line:
  `tests/test_demo0_external_target_criteria.py:266`
  `recon_test.assert_no_network_reach(module_path, module_name, monkeypatch)`.
  Verdict: **not rung 1** -- explicitly the section 1.1 exclusion: this proves the reconciliation
  tooling *cannot cause* a live assessment (it cannot even import a network-capable module), it
  does not observe whether one happened.

- **Proposed:** no candidate satisfies rung 1. Per the developer's ruling of 2026-09-13, no rung-2
  check is built for this counter. **Rung 3, `UNRESOLVED`**, reason
  `COUNTER_EVIDENCE_NOT_YET_AUDITED` retired for this counter specifically -- it is now audited and
  found to have no rung-1 evidence, which is a different, honest state from "not yet audited."

#### EXTERNAL_REPOSITORIES_MODIFIED

Searches: as listed above (no additional term surfaced a new candidate for this counter beyond
`remote`, already run: 5 `tests/` hits, 2 `src/hayes_verify/` hits, both about local git remotes
in the `stream_git_object_provider`/`demo0_git_reader` allowlists and their tests, not about
external-repository modification detection).

The only external repository this project reads at all is `../ems`, through
`demo0_git_reader`'s allowlist (six read-only verbs: `status`, `describe`, `rev-parse`,
`cat-file`, `ls-files`, `check-ignore` -- confirmed below). No other external repository (Bluto or
any roadmap-named candidate) is contacted anywhere in this codebase; `external_target_class` is
`BLOCKED` and `candidates: []` in `generated/demo/demo_0_external_target_criteria.json` (Phase
17). "External repositories modified" therefore reduces, in this repository's current scope, to
"was `../ems` modified beyond its already-recorded dirty state."

- **Candidate 1 (no_contact citation):** `demo_0_external_target_criteria.json`'s `no_contact`
  block:
  ```json
  {
    "import_closure_check": "tests/test_demo0_external_target_criteria.py::test_no_network_import_in_the_external_target_criteria_module",
    "netblock_command": "./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_external_target_criteria.py --basetemp=.pytest-temp-17",
    "git_verb_allowlist_check": "tests/test_demo0_git_reader.py::test_the_allowlist_is_exactly_the_six_declared_verbs"
  }
  ```
  and `candidates: []`. Fact each reads: the criteria module cannot import a network-capable
  module; the module's tests run clean under a socket-blocking plugin; `demo0_git_reader`'s verb
  allowlist is exactly six read-only verbs with no write verb admitted. Quoted asserting line for
  the allowlist check: `tests/test_demo0_git_reader.py:179`
  `assert ALLOWED_GIT_VERBS == frozenset({"status", "describe", "rev-parse", "cat-file", "ls-files", "check-ignore"})`
  and `:182` `assert ALLOWED_GIT_VERBS.isdisjoint(_WRITE_VERBS)`.
  Verdict: **not rung 1** for any of the three -- each proves the tooling *cannot write* to `../ems`
  (or reach any other external repository at all); none observes whether `../ems`'s own working
  tree changed for a reason outside this repository's control (a concurrent human editing session
  in that sibling repository, for instance). Supporting context under section 1.1's second bullet.

- **Candidate 2 (comparison data, not a test):** the committed summary's
  `reconciliation_evidence.ems_identity.comparison` block, produced by `ems_identity_comparison`
  and re-measured live at every `demo0_summary` build via `demo0_git_reader.resolve_repository_identity`
  against `RECORDED_EMS_PIN` (D19-20). Measured this session:
  ```json
  {
    "commit": {"build_time": "62a8955dc28d9458cd1167fad314926e057c31fc", "phase_fifteen": "62a8955dc28d9458cd1167fad314926e057c31fc", "diverged": false},
    "branch": {"build_time": "feature/ems-aa3-archive-applicability-authority", "phase_fifteen": "feature/ems-aa3-archive-applicability-authority", "diverged": false},
    "latest_tag": {"build_time": "ems-v0.6.0-wave2c", "phase_fifteen": "ems-v0.6.0-wave2c", "diverged": false},
    "dirty_path_count_raw": {"build_time": 116, "phase_fifteen": 116, "diverged": false},
    "dirty_path_count_filtered": {"build_time": 108, "phase_fifteen": 108, "diverged": false}
  }
  ```
  Classes this comparison **can** see: a new commit made in `../ems` (the `commit` field would
  change and `diverged` would flip true); a branch switch; a new tag; a previously-clean tracked
  path becoming dirty, or a previously-dirty path becoming clean (either changes
  `dirty_path_count_raw`/`_filtered`). Classes it **cannot** see (limitation): an edit to the
  *content* of an already-dirty path -- both dirty-path counts are unchanged because the path was
  already counted as dirty before the edit, so this specific modification class produces no
  observable delta at all; and any modification made and then reverted between two `demo0_summary`
  builds (a transient state neither snapshot observes).
  Verdict: **rung 2**. It is a read-only, re-runnable measurement (the `demo0_summary` CLI itself,
  or `resolve_repository_identity` called directly) whose output would show a nonzero
  finding for the classes named above, with the stated limitation written down rather than
  silently absorbed into a bare 0.

- **Proposed:** rung 2, **value 0** (no divergence detected in commit, branch, tag, or either
  dirty-path count between the Phase 15 measurement and this session's re-measurement), limitation
  as stated above (cannot see an edit to an already-dirty path's content; cannot see a
  make-then-revert cycle between builds).

#### PUSHES and MERGES

Quoted return dictionaries from source, as committed:

`src/hayes_verify/stream_git_object_provider.py:394-407` (`read_object_bytes`):
```python
result = {
    "object_name": object_name,
    "present": False,
    "object_type": "",
    "sha256": "",
    "bytes_length": 0,
    "provider_error": None,
}
```

`src/hayes_verify/stream_git_object_provider.py:461-467` (`anchor_status`):
```python
result = {
    "commit": commit,
    "reachable_from_ref": False,
    "containing_refs": [],
    "is_ancestor_of_head": False,
    "provider_error": None,
}
```

No public function in `stream_git_object_provider.py` returns a commit object's parsed content
(parent lines). The module's six public functions are `repository_root_confirmed` (bool),
`resolve_object` (object name/type/match-count only), `read_blob_bytes_at`/`read_blob_at` (blob
bytes at `<commit>:<path>` -- a tree entry, never the commit object itself), `read_object_bytes`
(digest and length of an object's `cat-file -p` output, never the bytes themselves in the return
value) and `anchor_status` (ref containment and ancestor-of-HEAD boolean, never parent lines). The
only route to a commit's parent lines inside this module is the module-private `_run_git`, which
is not part of its public surface.

Read-only shell commands, run and recorded verbatim:

```
$ git rev-list --count v2.1..HEAD
357

$ git rev-list --count --merges v2.1..HEAD
0

$ git rev-list --reverse v2.1..HEAD | head -1
bf8ce1a4373848caad32d8add9e20e0dff1de5bf

$ git for-each-ref --contains HEAD refs/remotes
(no output)

$ git for-each-ref --contains bf8ce1a4373848caad32d8add9e20e0dff1de5bf refs/remotes
(no output)

$ git rev-parse --abbrev-ref --symbolic-full-name @{u}; echo "EXIT=$?"
fatal: no upstream configured for branch 'planning/aa4-d8-milestone'
EXIT=128
```

Per-build cost measurement (the executor's own shell measurement, not code): timed 50 iterations
of `git cat-file commit <sha>` plus `git merge-base --is-ancestor <sha> v2.1` over the first 50
commits (of 357 total) in `git rev-list v2.1..HEAD`:

```
count_shas_total 357
first50_count 50
elapsed_seconds_50 8.2113
per_commit_seconds 0.164227
extrapolated_seconds_357 58.6289
```

A full walk of all 357 commits, at the measured per-commit cost, extrapolates to approximately
**59 seconds** per `demo0_summary` build under the `walk-with-phase-seven-private-helper` option.

**Proposed:** both counters **rung 3, `UNRESOLVED`**, unless and until Task 3's checkpoint selects
the private-helper route. No rung-2 check is proposed here for either counter under the
public-functions-only route, because no public function sees parent lines or push-tracking state
beyond a single ref's `anchor_status(HEAD)` -- which cannot alone see a push of an earlier
milestone commit (a `0` from `HEAD` alone would be a belief, per the plan objective). This is the
one question the developer's 2026-09-13 ruling did not reach; it is Task 3's decision, not this
audit's.

### 1.3 Consequence table -- context for the decision, not a decision

Computed in-process, `derive_control_population` applied to the committed
`generated/demo/demo_0_control_support_matrix.json`, then `derive_terminal_status` applied to
each scenario's counters:

```
$ ./.venv/Scripts/python.exe -c "
import json
from hayes_verify.demo0_summary import derive_control_population, derive_terminal_status
matrix = json.load(open('generated/demo/demo_0_control_support_matrix.json', encoding='utf-8'))
population = derive_control_population(matrix)
print('CONTROL_POPULATION', population)
"
CONTROL_POPULATION 80_OF_80
```

| Scenario | Counters passed to `derive_terminal_status` | Printed result |
|---|---|---|
| Currently committed (plan `19-01`, before this audit) | `{'SOURCE_CONTROL_SEMANTICS_CHANGED': 0, 'LIVE_ASSESSMENTS_EXECUTED': 'UNRESOLVED', 'EXTERNAL_REPOSITORIES_MODIFIED': 'UNRESOLVED', 'PUSHES': 'UNRESOLVED', 'MERGES': 'UNRESOLVED'}` | `{'DEMO_0_STATUS': 'BLOCKED', 'BLOCKING_REASON': 'LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED'}` |
| This audit's proposed values, PUSHES/MERGES not yet decided | `{'SOURCE_CONTROL_SEMANTICS_CHANGED': 0, 'LIVE_ASSESSMENTS_EXECUTED': 'UNRESOLVED', 'EXTERNAL_REPOSITORIES_MODIFIED': 0, 'PUSHES': 'UNRESOLVED', 'MERGES': 'UNRESOLVED'}` | `{'DEMO_0_STATUS': 'BLOCKED', 'BLOCKING_REASON': 'LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED'}` |
| Option `walk-with-phase-seven-private-helper` (PUSHES=0, MERGES=0, both rung 2) | `{'SOURCE_CONTROL_SEMANTICS_CHANGED': 0, 'LIVE_ASSESSMENTS_EXECUTED': 'UNRESOLVED', 'EXTERNAL_REPOSITORIES_MODIFIED': 0, 'PUSHES': 0, 'MERGES': 0}` | `{'DEMO_0_STATUS': 'BLOCKED', 'BLOCKING_REASON': 'LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED'}` |
| Option `public-functions-only` (PUSHES=UNRESOLVED, MERGES=UNRESOLVED) | `{'SOURCE_CONTROL_SEMANTICS_CHANGED': 0, 'LIVE_ASSESSMENTS_EXECUTED': 'UNRESOLVED', 'EXTERNAL_REPOSITORIES_MODIFIED': 0, 'PUSHES': 'UNRESOLVED', 'MERGES': 'UNRESOLVED'}` | `{'DEMO_0_STATUS': 'BLOCKED', 'BLOCKING_REASON': 'LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED'}` |

**Observation, stated as context and not as a reason to skip the decision:** because
`TERMINAL_BLOCKING_REASONS` orders `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED` ahead of
`PUSHES_UNRESOLVED` and `MERGES_UNRESOLVED`, and `LIVE_ASSESSMENTS_EXECUTED` is `UNRESOLVED` under
every scenario above (no rung-1 route exists per this audit and no rung-2 route is permitted by
the developer's ruling), `DEMO_0_STATUS`/`BLOCKING_REASON` are computed identically regardless of
which option Task 3 selects for PUSHES and MERGES. This does not make the decision unnecessary --
the summary's individual counter fields, their rung, their enforcing checks or commands, and their
limitation text all differ materially between the two options, and OUT-04 requires each counter
measured rather than asserted independent of whether it happens to change the top-level status.
`DEMO_0_STATUS` is computed under D19-06 whatever is chosen; no decision is requested on it here.

---

## Section 2 -- PUSHES and MERGES mechanism: developer decision

Developer response (verbatim): `walk-with-phase-seven-private-helper`

Date: 2026-09-13.

Relay path: relayed by the orchestrator from its own AskUserQuestion result, per the developer's
response to the question put at plan `19-02` Task 3 ("19-02 Task 3: how should PUSHES and MERGES
be measured, given read_object_bytes returns only a digest and length?"). The response names,
with no additional free text, the listed option id `walk-with-phase-seven-private-helper` from
Task 3's `<options>` block ("Walk the milestone's commits through the Phase 7 module's private
`_run_git`").

Agent note, not a ruling: this record transcribes the response exactly as relayed; the executor
adds no interpretation of what carrying out this option should look like beyond what a later plan
performs.

---

## Section 3 -- Counter implementation (plan 19-04)

Built 2026-09-14 by plan `19-04` Task 1, against the route the developer selected in section 2
(`walk-with-phase-seven-private-helper`). Every counter below implements exactly its section 1.2
proposal as settled by section 2 -- no rung was raised above what section 1.2 proposed, and no
counter's route was chosen or reinterpreted by this plan.

| Counter | Value | Rung | Commands / enforcing checks as built |
|---|---|---|---|
| `SOURCE_CONTROL_SEMANTICS_CHANGED` | `0` | 1 | `tests/test_demo0_execution_path_reconciliation.py::test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1`; `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check` -> `MATCH` |
| `LIVE_ASSESSMENTS_EXECUTED` | `UNRESOLVED` | 3 | No rung-1 or rung-2 route exists (section 1.2's audit finding); reason `NO_CHECK_MEETS_THE_RUNG_ONE_CRITERION` |
| `EXTERNAL_REPOSITORIES_MODIFIED` | `0` | 2 | `ems_identity_comparison(build_time, phase_fifteen)` over commit/branch/latest_tag/dirty_path_count_raw/dirty_path_count_filtered -- diverged fields: `[]`; `no_contact` citations recorded alongside as supporting context |
| `PUSHES` | `0` | 2 | `walk_milestone_commits` from HEAD `dd00f660e0add5c458ef9088e90a57f25cc02691` to baseline `85ddb92825ec5f6484c425fdd9d34ec68057b6d9`: 367 commits walked, boundary commit `bf8ce1a4373848caad32d8add9e20e0dff1de5bf`; `anchor_status` over that boundary commit and HEAD found 0 distinct `refs/remotes/*` refs |
| `MERGES` | `0` | 2 | Same walk: 0 commits with two or more parents |

**Route implemented:** `walk-with-phase-seven-private-helper` -- `measure_pushes` and
`measure_merges` read commit parent lines and ancestry only through
`stream_git_object_provider`'s module-private `_run_git` (verbs `cat-file`, `merge-base`,
`for-each-ref`); neither that module nor its allowlist was changed.
`reconciliation_evidence.departures` now carries one entry, `subprocess_route`, recording this
departure from 19-CONTEXT.md's earlier sole-subprocess-route statement (`demo0_git_reader` only)
for the human reviewer.

**Differences from section 1.2:** none. `SOURCE_CONTROL_SEMANTICS_CHANGED`,
`LIVE_ASSESSMENTS_EXECUTED` and `EXTERNAL_REPOSITORIES_MODIFIED` are built exactly as section
1.2 proposed. `PUSHES` and `MERGES` were conditional on Task 3's checkpoint in section 1.2
("rung 3, `UNRESOLVED`, unless and until Task 3's checkpoint selects the private-helper route");
section 2's developer response selected that route, so both settle at rung 2 as section 1.2
itself anticipated for that branch -- this is the resolution of a declared condition, not a
deviation from what was proposed.

`git rev-list --count 85ddb92825ec5f6484c425fdd9d34ec68057b6d9..HEAD` measured `367` and
`git rev-list --count --merges 85ddb92825ec5f6484c425fdd9d34ec68057b6d9..HEAD` measured `0` at
build time, independently confirming the walk's own `commits`/`merge_commits` counts
(`tests/test_demo0_summary.py::test_the_real_milestone_walk_agrees_with_git_rev_list`). Both
`git for-each-ref --contains HEAD refs/remotes` and
`git for-each-ref --contains bf8ce1a4373848caad32d8add9e20e0dff1de5bf refs/remotes` printed no
output, confirming `PUSHES`'s measured `0`.

---

## Section 4 -- TEST-02 prior-test adequacy audit and section 14 arm mapping

Built 2026-09-14 by plan `19-06` Task 2, against `tests/test_demo0_terminal_refusals.py` as
committed by Task 1 (commit `4c32cf4071`).

### 4.1 The section 14 arm mapping

The governing spec's section 14 names four defect classes without naming which file or builder
in THIS repository reads them. Phase 19 reads no registry or catalog file directly -- the seven
`generated/demo/demo_0_*.json` artifacts are the surface it actually consumes. The table below
states, for each of the spec's four named arms, which Phase 19 input surface it lands on and why,
and cites the exact grid case (or pre-existing test) that proves the refusal, plus whether Task 1
observed that case RED before its satisfying branch existed.

| Spec arm | Phase 19 input surface | Why it lands there | Named test(s) | Observed RED in Task 1? |
|---|---|---|---|---|
| malformed registry | `demo_0_evaluator_code_manifest.json` (the registry-module surface: the untracked evaluator registry and family modules' own SHA-256 snapshot) and `demo_0_control_support_matrix.json` (the 80-control authority surface the registry binds against) | Phase 19 never reads `registry/*.yaml`/`*.json` directly; these two artifacts are what stand between Phase 19's builders and "the registry", per D19-26's own reconciliation | `test_a_defective_summary_input_is_refused_and_writes_nothing[evaluator_code_manifest-schema_invalid]`, `[control_support_matrix-schema_invalid]` | Not observed RED separately (collection-level `AttributeError`, per `19-RED-OBSERVATIONS.md` "Plan 19-06 Task 1") -- the underlying `INPUT_SCHEMA_INVALID` branch did not exist at all before Task 1's Part C |
| missing required source | all seven `generated/demo/demo_0_*.json` inputs, plus `../ems` (the EMS repository itself, an unresolvable required source) | "A required source" is broader than any one artifact -- every one of the seven files Phase 19 reads, and the one live repository read it performs, is a required source whose absence must refuse | the seven `[<input>-missing]` grid cases, plus `tests/test_demo0_summary.py::test_an_unresolvable_ems_repository_is_refused` | The seven grid cases: not observed RED separately (same collection failure), but their underlying `INPUT_MISSING` mechanism pre-dates this plan (plan 19-01) and was not touched by Part C. The EMS test: already collected and passing before this plan, confirmed independently (`19-RED-OBSERVATIONS.md`) |
| unknown control ID | `demo_0_control_support_matrix.json`'s `rows[].control_id` field, checked by `control_id_integrity` | The 80-control population is Phase 19's own re-validated surface (D19-28); an ID outside `EXPECTED_CONTROL_IDS` is this plan's own concern, not a registry lookup | `tests/test_demo0_summary.py::test_an_unknown_control_id_is_refused` | Already collected and passing before this plan (plan 19-03), confirmed independently (`19-RED-OBSERVATIONS.md`); unaffected by Task 1/Task 2 |
| unparseable catalog | `demo_0_control_support_matrix.json` and `demo_0_authority_record.json` (the two artifacts nearest the EMS control catalog in Phase 19's own read path) | Phase 19 does not read `registry/control_catalog.yaml` itself; these two are the closest artifacts standing in for "the catalog" from Phase 19's own vantage point | `test_a_defective_summary_input_is_refused_and_writes_nothing[control_support_matrix-unparseable]`, `[authority_record-unparseable]` | Not observed RED separately (collection failure), but the underlying `INPUT_UNPARSEABLE` mechanism pre-dates this plan (plan 19-01) and was not changed by Part C |

### 4.2 Prior-test adequacy audit

One row per test named in this plan's `<interfaces>` (`tests/test_demo0_population_gate.py`'s
`refus`/`blocked`-named tests, `tests/test_demo0_population_gate_mutation_kills.py`, and the
Grep-located `ControlSupportMatrixRefusedError` tests in `tests/test_demo0_control_support_
matrix.py`). No prior test file was edited to produce this audit -- see Task 2's acceptance
command naming `git merge-base --is-ancestor` against `1f1d46ed45` for all three files.

| file::test | Arm it covers | Asserts exact reason? | Exercises absence & emptiness? | Proves nothing written? | Verdict |
|---|---|---|---|---|---|
| `tests/test_demo0_population_gate.py::test_a_substituted_id_is_refused_even_at_eighty_unique` | None of the four section 14 arms -- a Phase 15 population-composition defect (a substituted/non-canonical ID at 80 unique) orthogonal to Phase 19's own input surface | Yes -- `assert result["BLOCKING_REASON"].startswith(g.POPULATION_ID_SET_MISMATCH)` plus `assert "EMS-CTRL-050" in result["BLOCKING_REASON"]` | No -- exercises substitution, not absence or emptiness of a field | N/A -- `evaluate_population` is a pure function; no writer is invoked at this layer | `NOT_A_TEST_02_ARM` |
| `tests/test_demo0_population_gate.py::test_an_entry_without_a_usable_control_id_is_refused_as_malformed` | None of the four -- a Phase 15 catalog-entry-shape defect (absent/`None`/non-string/empty/whitespace `control_id`) | Yes -- `assert result["BLOCKING_REASON"].startswith(g.POPULATION_CATALOG_MALFORMED)` plus an index-naming assertion | Partial -- exercises an absent key and an empty string, both at the catalog-ENTRY level (not a top-level required field) | N/A -- pure function, no writer | `NOT_A_TEST_02_ARM` |
| `tests/test_demo0_population_gate.py::test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused` | None of the four -- a Phase 15 corroborator-shape defect | Yes -- `assert result["BLOCKING_REASON"] == expected_unusable` (exact string equality, not merely a prefix) | Partial -- exercises unusable corroborator entries, not a Phase 19 required field | N/A -- pure function, no writer | `NOT_A_TEST_02_ARM` |
| `tests/test_demo0_population_gate.py::test_the_refusal_precedence_order_is_fixed_and_reported_deterministically` | None of the four -- Phase 15's own precedence-order proof over its population arms | Yes -- `assert result["BLOCKING_REASON"].startswith(g.POPULATION_ENDPOINT_MISSING)` | No | N/A -- pure function, no writer | `NOT_A_TEST_02_ARM` |
| `tests/test_demo0_population_gate.py::test_a_malformed_or_absent_commit_is_refused_before_any_read` | "missing required source" is the closest, but for a DIFFERENT source (the EMS commit string reaching Phase 15's own `evaluate_authoritative_population`, never Phase 19's `demo0_summary`) | Yes -- `assert result["BLOCKING_REASON"].startswith(f"{g.POPULATION_AUTHORITY_UNRESOLVED}:")`, plus a zero-call-count spy proving no read was attempted | Partial -- exercises `None`, empty string and malformed shapes, but of a commit parameter, not a Phase 19 required field | Proves no READ happened (call_count == 0); does not test a writer, since this layer has none | `NOT_A_TEST_02_ARM` |
| `tests/test_demo0_population_gate.py::test_a_loader_result_that_is_not_a_complete_blob_read_is_refused_not_raised` | None of the four -- a Phase 15 loader-result-shape defect (non-dict, missing keys) | Yes -- `assert non_dict_result["BLOCKING_REASON"].startswith(g.POPULATION_AUTHORITY_UNRESOLVED)` | Partial -- exercises a non-dict and (per the rest of the test, not reproduced above) missing-key shapes of a loader RESULT, not a Phase 19 required field | N/A -- pure function, no writer | `NOT_A_TEST_02_ARM` |
| `tests/test_demo0_population_gate_mutation_kills.py` (whole file) | None of the four -- proves Phase 15's OWN population-gate refusal branches are not inert, via mutation testing structurally identical to this plan's own harness | N/A -- a mutation-kill file, not a refusal-reason test; it proves branches are live, not that any one reason string is exact | N/A | N/A -- Phase 15's population gate is a pure evaluator, no writer at this layer | `NOT_A_TEST_02_ARM` |
| `tests/test_demo0_control_support_matrix.py::test_population_gate_blocked_record_refuses_the_matrix` | Closest to "missing required source" in spirit (a BLOCKED, short, empty-ID or malformed-commit authority record refuses `load_authority_population`), but at Phase 16's own loader, called before Phase 19's `demo0_summary.load_summary_inputs` ever runs, and never exercising Phase 19's own required-field/schema/contradiction pipeline | **No** -- every one of the four `pytest.raises(m.ControlSupportMatrixRefusedError)` blocks asserts only the exception TYPE, never a specific reason string or message | Partial -- exercises a `BLOCKED` status, a short (79-item) and an empty (`[]`) `VALIDATED_CONTROL_IDS`, and a malformed commit string; does not exercise a Phase 19 required field | Partial -- only the LAST of the four legs (via `main()`) checks `exit_code == m.EXIT_MATRIX_REFUSED`; none of the four checks that no output file exists | `NOT_A_TEST_02_ARM` |

**Reading.** None of these eight prior-test units is what TEST-02 rests on for Phase 19. Every
one operates on a different builder's own input surface (Phase 15's population gate, or Phase
16's authority-population loader called ahead of matrix construction) -- not
`hayes_verify.demo0_summary.load_summary_inputs` or `hayes_verify.demo0_report.load_summary`,
the two functions Task 1's grid actually exercises. Several assert only the exception TYPE with
no reason-string check at all (`test_population_gate_blocked_record_refuses_the_matrix`), and
none of the eight proves an output file was NOT written under every leg it exercises. Task 1's
own 99-case grid re-proves every one of the seven-input-by-six-defect arms, every declared
required field's absence, the twenty emptiness edges, and the eight report-input defects --
directly against Phase 19's own builders, each asserting the exact reason, the refused exit code,
and the absence of the output file. This audit exists so a later reader does not cite the eight
rows above as if they already covered Phase 19's TEST-02 obligation; they do not, and Task 1 does
not rely on them to.

---

## Section 5 -- Gap closure G1 (CR-02): null-legitimacy audit and section 14 addendum

Built 2026-09-15 by plan `19-10` Task 1, against `src/hayes_verify/demo0_summary.py` as committed
at HEAD `d626dcdc6b` (unmodified by this measurement).

### 5.1 Null-legitimacy audit of INPUT_REQUIRED_FIELDS

For every `(input, pointer)` in `INPUT_REQUIRED_FIELDS` (31 pairs across the seven inputs), the
committed record at `generated/demo/<file>` was loaded and the value at that pointer's type was
recorded. In an in-memory `copy.deepcopy` of the committed record, that pointer was then set to
`None` and the whole record was validated against `INPUT_SCHEMAS[input]` with
`jsonschema.Draft202012Validator`; zero errors means the schema accepts a null there.
`evaluator_code_manifest` declares no schema (`INPUT_SCHEMAS["evaluator_code_manifest"] is None`),
so its two pointers (`/file_count`, `/files`) are judged by their producer instead --
`demo0_execution_path_reconciliation.py`'s manifest writer (lines 423-424) sets
`"file_count": len(files)` and `"files": files`, where `files` is always the list the writer just
built; there is no code path that writes a null to either field.

The script run to produce this measurement (outside the repository, at
`$SCRATCH/audit_full_table.py`, invoked as `./.venv/Scripts/python.exe
$SCRATCH/audit_full_table.py`) was:

```python
import copy
import json
import pathlib
import sys

sys.path.insert(0, "src")
from hayes_verify import demo0_summary as s
from jsonschema import Draft202012Validator

REPO = pathlib.Path(".")
inputs_dir = REPO / "generated" / "demo"

records = {}
for name, filename in s.REQUIRED_INPUTS:
    records[name] = json.loads((inputs_dir / filename).read_text(encoding="utf-8"))


def set_null(record, pointer):
    r = copy.deepcopy(record)
    tokens = pointer.split("/")[1:]
    node = r
    for t in tokens[:-1]:
        node = node[t]
    node[tokens[-1]] = None
    return r


def schema_type_at(schema, pointer):
    node = schema
    for t in pointer.split("/")[1:]:
        node = node["properties"][t]
    if "type" in node:
        t = node["type"]
        return t if isinstance(t, str) else "/".join(t)
    if "const" in node:
        return f"const {json.dumps(node['const'])}"
    if "enum" in node:
        return "enum"
    return "?"


rows = []
for name, fields in s.INPUT_REQUIRED_FIELDS.items():
    schema_filename = s.INPUT_SCHEMAS[name]
    schema = None
    if schema_filename is not None:
        schema = json.loads((REPO / "schemas" / schema_filename).read_text(encoding="utf-8"))
    for pointer, empty_permitted in fields:
        value = s._resolve_json_pointer(records[name], pointer)
        vtype = type(value).__name__
        if schema is None:
            null_ok = "N/A (no schema)"
        else:
            validator = Draft202012Validator(schema)
            mutated = set_null(records[name], pointer)
            errors = list(validator.iter_errors(mutated))
            null_ok = "ACCEPTS_NULL" if len(errors) == 0 else "REJECTS_NULL"
        rows.append((name, pointer, empty_permitted, vtype, null_ok))

print("MEASURED_NULL_LEGITIMATE_SET",
      [(n, p) for n, p, _, _, ok in rows if ok == "ACCEPTS_NULL"])
```

Its output's decisive line was:

```
MEASURED_NULL_LEGITIMATE_SET [('authority_record', '/ems/latest_tag')]
```

The full 31-row measurement:

| input | pointer | empty_permitted | committed value type | schema accepts null | producer evidence | null legitimate |
|---|---|---|---|---|---|---|
| authority_record | /ems | False | dict | REJECTS_NULL | schema type `object` at this pointer | no |
| authority_record | /ems/resolved_commit | False | str | REJECTS_NULL | schema type `string` at this pointer | no |
| authority_record | /ems/branch | False | str | REJECTS_NULL | schema type `string` at this pointer | no |
| authority_record | /ems/latest_tag | False | str | ACCEPTS_NULL | `demo0_git_reader.resolve_latest_tag` returns `latest_tag: None` for a tagless repository (lines 398-411); schema type `string/null`, described "null means no tag is reachable from HEAD (D15-18) -- a genuinely tagless repository, not an unmeasured field" | yes |
| authority_record | /ems/dirty_path_count_raw | False | int | REJECTS_NULL | schema type `integer` at this pointer | no |
| authority_record | /ems/dirty_path_count_filtered | False | int | REJECTS_NULL | schema type `integer` at this pointer | no |
| authority_record | /source_ledger | False | list | REJECTS_NULL | schema type `array` at this pointer | no |
| authority_record | /component_inventory | False | list | REJECTS_NULL | schema type `array` at this pointer | no |
| authority_record | /population_gate_result | False | dict | REJECTS_NULL | schema type `object` at this pointer | no |
| authority_record | /population_gate_result/DEMO_0_STATUS | False | str | REJECTS_NULL | schema type `enum` at this pointer | no |
| authority_record | /population_gate_result/VALIDATED_CONTROL_IDS | False | list | REJECTS_NULL | schema type `array` at this pointer | no |
| control_support_matrix | /validation | False | dict | REJECTS_NULL | schema type `object` at this pointer | no |
| control_support_matrix | /validation/UNIQUE_CONTROL_IDS | False | int | REJECTS_NULL | schema type `const 80` at this pointer | no |
| control_support_matrix | /validation/DISCOVERED_CONTROL_COUNT | False | int | REJECTS_NULL | schema type `const 80` at this pointer | no |
| control_support_matrix | /rows | False | list | REJECTS_NULL | schema type `array` at this pointer | no |
| control_support_matrix | /derived_counts | False | dict | REJECTS_NULL | schema type `object` at this pointer | no |
| control_support_matrix | /derived_counts/demo_eligible_count | False | int | REJECTS_NULL | schema type `integer` at this pointer | no |
| control_support_matrix | /derived_counts/machine_ready_count | False | int | REJECTS_NULL | schema type `integer` at this pointer | no |
| control_support_matrix | /derived_counts/machine_support_state_counts | False | dict | REJECTS_NULL | schema type `object` at this pointer | no |
| control_support_matrix | /derived_counts/demo_eligible_control_ids | True | list | REJECTS_NULL | schema type `array` at this pointer | no |
| execution_path_reconciliation | /generic_cli_demo_ready | False | bool | REJECTS_NULL | schema type `boolean` at this pointer | no |
| execution_path_reconciliation | /answers | False | list | REJECTS_NULL | schema type `array` at this pointer | no |
| external_target_criteria | /external_target_class | False | str | REJECTS_NULL | schema type `const "BLOCKED"` at this pointer | no |
| external_target_criteria | /criteria | False | list | REJECTS_NULL | schema type `array` at this pointer | no |
| external_target_criteria | /candidates | True | list | REJECTS_NULL | schema type `array` at this pointer | no |
| evaluator_code_manifest | /file_count | False | int | N/A (no schema) | `demo0_execution_path_reconciliation.py` writer lines 423-424: `"file_count": len(files)`, `"files": files` -- `files` is always the list the writer built; there is no null-producing path | no |
| evaluator_code_manifest | /files | False | list | N/A (no schema) | `demo0_execution_path_reconciliation.py` writer lines 423-424: `"file_count": len(files)`, `"files": files` -- `files` is always the list the writer built; there is no null-producing path | no |
| component_reuse_matrix | /component_count | False | int | REJECTS_NULL | schema type `const 14` at this pointer | no |
| component_reuse_matrix | /components | False | list | REJECTS_NULL | schema type `array` at this pointer | no |
| runtime_gap_matrix | /gap_count | False | int | REJECTS_NULL | schema type `const 3` at this pointer | no |
| runtime_gap_matrix | /gaps | False | list | REJECTS_NULL | schema type `array` at this pointer | no |

**Why `empty_permitted` does not admit a null.** D19-27 declared an empty-but-present container at
`/candidates` and `/derived_counts/demo_eligible_control_ids` to be a measured result, because `0`
is an output, not an unmeasured gap -- a demo-eligible count of zero, or a no-target criteria set,
is a real finding the tooling must report, not a defect to refuse. A null is not an empty
container: it carries no measured value at all, and it is not what either field's own schema
permits when present -- the table above measures both pointers `REJECTS_NULL`. `empty_permitted`
therefore governs only the `[]` case; it never extends to `None`, at these two pointers or at any
other.

**Measured null-legitimate set.** Exactly one pointer accepts a null:
`{("authority_record", "/ems/latest_tag")}`. This becomes `INPUT_NULL_PERMITTED_POINTERS =
{"authority_record": frozenset({"/ems/latest_tag"})}`. This measurement agrees with this plan's
own pre-registered ground truth (`<interfaces>`, "Null set at each pointer"); no measured
disagreement to record under override 15.

**Out-of-scope finding, recorded and not fixed.** Setting `evaluator_code_manifest.file_count` to
the float `11.0` (list length 11) was measured, against the unmodified module at HEAD `d626dcdc6b`,
to pass: `./.venv/Scripts/python.exe -c "..."` (the file_count-11.0 probe) printed `EXIT_CODE 0
STDERR  WRITTEN True`, because `_evaluator_code_manifest_contradictions`'s
`record.get("file_count") != len(files)` check reads `11.0 != 11`, which Python evaluates `False`
(`11.0 == 11`). The developer's 2026-09-15 ruling authorized "files must be a list", not a
`file_count` type check; this finding is measured and recorded here, per this plan's own scope
boundary (G-6, "no file_count type check the developer did not authorize"), and is not fixed by
this plan.

### 5.2 Section 14 arm mapping addendum

Built 2026-09-15 by plan `19-10` Task 2, against `tests/test_demo0_terminal_refusals.py` as
committed by Task 1 (commit `cafca14b45`). Section 4.1's rows are unchanged by this addendum; it
extends the "malformed registry" arm with one additional surface CR-02 exposed.

| Spec arm | Surface | Why it lands there | Named test | Observed RED |
|---|---|---|---|---|
| malformed registry | `demo_0_evaluator_code_manifest.json` with `files` null and `file_count` 0 | CR-02: a registry-module manifest snapshot that has lost its own file list is exactly a malformed registry record -- a present-but-null `files` beside an unchanged `file_count: 0` previously passed and produced a written summary | `test_a_non_list_manifest_files_value_is_refused_and_writes_nothing[files-null-file_count-zero]` | yes -- `WROTE_A_SUMMARY`, `19-RED-OBSERVATIONS.md` "Plan 19-10 Task 1" |

Mutants `M19-32`, `M19-33` and `M19-34` (`19-MUTATION-LEDGER.md`) are all `kind: function`,
measured genuine kills -- none is `kind: surviving`. `M19-32` proves the null-check branch is not
inert, `M19-33` proves the non-list-`files` branch is not inert (the CR-02 defect itself), and
`M19-34` proves `INPUT_NULL_PERMITTED_POINTERS`'s one audited exception is load-bearing rather
than vacuous.
