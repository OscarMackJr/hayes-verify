# Phase 40: Six-Shard Governed Suite - Research

**Researched:** 2026-10-13
**Domain:** Repository-internal test-suite governance: a committed shard manifest, a stdlib-only assignment/verification tool, pinned assertions and records that must be superseded under a developer ruling, and a six-run measurement.
**Confidence:** HIGH for the pinned-edit inventory, tool contracts and governance sweeps (all read from code); MEDIUM for timing/slack predictions (derived from the Phase 39 close-run files, not re-measured); LOW only where marked `[ASSUMED]`.

Provenance tags used below: `[VERIFIED: read <file:line>]` (read in this session), `[VERIFIED: cmd]` (a read-only command I ran, shown in the text), `[CITED: file:line]` (quoted from a project document, not independently re-derived), `[ASSUMED]` (training knowledge or inference, needs confirmation). No pytest process was run by me; every figure below was derived from source, git objects or the junit/txt files.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

Phase boundary, fixed before the discussion and not re-opened (verbatim from 40-CONTEXT.md `<domain>`):

- six shards (RS2); Phase 39 close-run timings, no new unsharded baseline (RS3);
- fixture-only: no run against a target, no network, no credential, no push (CLAUDE.md § Scope, unamended; start ruling Q2);
- `pyproject.toml`, `.gitignore` and any `conftest.py` are not edited; no dependency or pytest plugin is added (REQUIREMENTS.md Out of Scope);
- `SUITE-MEASURE-PHASE-39.json`, `39-DISPOSITION.md` and the GATE-02 record stay byte-identical; rows TD33-01..03 are superseded in a new record, never rewritten;
- longest-first assignment with a path tie-break and no hashing; the manifest, not the script, is the contract; plain documented commands, nothing launches pytest on anyone's behalf (D33-07, D33-08, D33-11);
- an edit to any existing pinned assertion is a named developer stop, never decided by the planner or an executor (start ruling Q12; ROADMAP Phase 40 goal).

Out of scope: speeding up or splitting any individual test file; node-level sharding; the closing re-measurement (SHARD-05, Phase 45); anything in Phases 41-46.

All D40-01..16 were selected by the developer at the orchestrator's own AskUserQuestion in the main session on 2026-10-13 (verbatim selections in `40-DISCUSSION-LOG.md`). Rationale text below is the option description as offered, not the developer's words.

**Manifest and pin supersession**
- **D40-01 Edit the existing manifest.** `tests/suite_shards.json` becomes six shards and stays the one manifest, as SHARD-01 says. No second manifest file. The existing test files that pin it are re-keyed under the developer's ruling (D40-02..04, D40-05).
- **D40-02 Manifest-figure pin: history half only.** In `tests/test_demo3_debt_pins.py::test_the_manifest_recorded_figures_equal_the_base_blob` the assertion that the blob at `87b5711700` holds the Phase 33 figures stays; the working-tree lines are removed and nothing is added in their place. `RECORDED_FIGURES` is not edited. The developer did not select the offered option that adds a new test tying the manifest's figures to the new measurement record, so no such test is planned.
- **D40-03 Phase 39 measurement test reads the manifest at the run commit.** In `tests/test_demo3_debt_suite_measurement.py::test_the_measurement_record_holds_the_close_run_figures` both `snapshot_problems(...)` calls (lines 314 and 332 at HEAD `92ed4b1bdd`) read the manifest blob at `d0667e2278268d5721d66490372c3da5a63e0a42` instead of the working tree, using the reader the file already has for its files check. The record, the planted controls and the test name are unchanged.
- **D40-04 Partition test: the smallest edit.** In `tests/test_suite_shard_partition.py`, `SHARD_NAMES` becomes six names, the message at line 99 says six, and the shape test's planted manifests go from three to six with the wrong-count control from two to five. The planted three-shard manifests in the count, ceiling and partition-fire tests stay as written (their predicates never read the names). `CEILING_SECONDS = 3600` is untouched.

**Sign-off of the pinned-edit list**
- **D40-05 A blocking checkpoint before any pinned edit.** Today's answers fix the approach. The plan builds the full list from the code (every edited existing test node, both procedure documents, the TD33 rows and CARRIED_RESHARD, the shard tool's commands), and a `checkpoint:human-verify gate="blocking"` puts that list to the developer before the first existing assertion is edited. Anything found later that is not on the list is a new stop.
- **D40-06 "Touched" means any pre-existing file that differs.** The completeness test of success criterion 4 requires every file that existed at the phase's opening commit and differs at HEAD under `tests/`, `scripts/` and `.planning/suite-runtime/` to be on the signed list, and for test files every changed existing test function to be named. New files are not "touched". Nothing is exempt by being unlisted.
- **D40-07 Keep every test name.** Bodies are re-keyed; no existing test function is renamed or deleted. `test_the_manifest_has_the_pinned_shape_and_three_shards` keeps its name while checking six, and the signed list states that. The Phase 33 records citing it are not edited.
- **D40-08 One question per group at the checkpoint.** The items are grouped (as offered: the partition test, the Phase 39 pin tests, the shard tool commands, the procedure documents, the TD33 rows and CARRIED_RESHARD) and the developer answers each group. A group not approved stays NOT YET RULED and its edits are not made; the others proceed.

**Estimate rule for untimed files**
- **D40-09 The file's own single-file run time.** The one stated rule of SHARD-02: an untimed file's estimate is the seconds pytest reports when that file is run alone, recorded with the summary line it came from. Assignment refuses an untimed file with no recorded entry.
- **D40-10 A separate committed estimates file.** A new file beside the manifest lists each untimed file, its seconds and its source summary line; the `assign` command reads it. The manifest's pinned key sets (`MANIFEST_KEYS`, `SHARD_KEYS`) are not edited.
- **D40-11 Junit time as measured; "timed" means at least one junit testcase.** A file with at least one testcase in the close-run junit files is timed and needs no estimate, including the two files measured at 0.0 s. The three files that gained tests after the run keep their junit time, and the record names them as under-counted. The real six-shard run settles it.
- **D40-12 A later new file goes to the lightest shard.** Once the manifest is measured, a new test file goes to the shard whose recorded seconds are lowest (lowest index on a tie) and gets an estimates entry under D40-09. Existing files are not re-assigned between measurements. This is the rule for Phase 40's own late files and for Phases 41-45.

**Measurement and same-suite proof**
- **D40-13 Whole-tree collect-only is the reference.** At the frozen commit one whole-tree `--collect-only` gives the reference id set. The union of the six runs' ids must equal it, no id may appear in two shards, the failed set must equal the eleven known ids and no error id may appear. A new additive tool command does this; `compare` is left unchanged. `unsharded_collected` comes from that collection, never from the shard sum.
- **D40-14 A shard at 3600 s or more: one re-assignment and re-run, then stop.** The plan allows one automatic pass: re-assign from the new six-shard timings, commit, and run all six again at the new frozen commit. Both runs are recorded as measured, never adjusted. If a shard is still at or over 3600 s, stop for the developer. (The developer selected this over the recommended "record it and stop".)
- **D40-15 Figures go to the manifest and a new measurement record.** The six shards run at a frozen commit whose manifest reads `measured: false`. A following commit writes the new record beside `SUITE-MEASURE-PHASE-39.json`, built by code from the six output files, and sets the manifest to `measured: true` with the six collected counts, seconds and the collect-only total. The partition test's 3600 s ceiling then judges the new figures.
- **D40-16 The orchestrator runs the shards, in session.** As at the Phase 38 and 39 closes: each shard is launched in the background, one at a time, with the pre-shard checks before each and a check that the output file and a live process exist after each launch. No executor subagent runs a shard.

### Claude's Discretion

Not asked in the discussion. Each is the planner's to propose; where a choice edits an existing file it goes on the D40-05 list and reaches the developer at the checkpoint.
- The shard tool's additive changes: a repeatable `--junit`, a shard-count argument, the estimates input, the name of the new union-check command. `assign(table, 3)` keeps its positional signature; `compare`, `summarize` and `collect-check` keep their behaviour.
- Where the eleven known failed ids are held for the new command (the tool's `KNOWN_FAILED_IDS` holds nine; the two S13 timeout ids are in `test_demo3_debt_suite_measurement.py`).
- The name and path of the estimates file, the new measurement record and its judging test, and the signed supersession record; the run order of the six shards; whether the standalone DEMO-0 pass is repeated.
- The wording by which the two procedure documents state six shards and the RS3 departure from the unsharded-baseline step, within `ALLOWED_PYTEST_TOKENS`.
- The form of the record that supersedes rows TD33-01..03 and CARRIED_RESHARD going forward.

### Deferred Ideas (OUT OF SCOPE)

- Splitting or speeding up `tests/test_demo0_summary_mutation_kills.py`, the file that sets the floor of any file-level shard. Not this phase; a separate lever if the one-file shard runs out of headroom.
- Finding the cause of the 7 to 13 minute per-shard slow-down between the Phase 38 and Phase 39 closes. Still unmeasured.
- The closing six-shard re-measurement is SHARD-05 in Phase 45, with its own record.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| SHARD-01 | Six serial shards from one committed manifest; every collected test file in exactly one shard; a named test fails on a dropped or duplicated file | Existing nodes already fire on both defects and need no edit (`test_every_test_file_is_assigned_to_exactly_one_shard`, `test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file`); only `SHARD_NAMES`, `manifest_shape_problems` and the shape test are re-keyed (§ Pinned-Edit Inventory). New files must land in the same commit as their manifest row (Pitfall 1). |
| SHARD-02 | Close-run timings; an untimed file carries a recorded estimate under one stated rule; assignment refuses an untimed file with no estimate | One file is untimed by testcase count (`tests/test_demo3_debt_suite_measurement.py`), two are timed at 0.0 s [VERIFIED: cmd]. Tool additions in § Shard Tool Contract: per-file testcase count, repeatable junit merge, estimates input, refusal. |
| SHARD-03 | Six shards measured at one frozen commit, each under 3600 s, failed ids equal the eleven; new record; Phase 39 record byte-unchanged | New union-check command, new record + judging test, blob pins for the three byte-identical records (none exists today, § Byte-identical records), measurement protocol and pre-registered trial loads. |
| SHARD-04 | Every touched pinned assertion/document/record named and superseded under a recorded developer ruling; Phase 39 record, 39-DISPOSITION.md and GATE-02 record byte-identical | 7 code nodes + 2 whole-file rewrites (+1 optional) inventoried with file:line; checkpoint record pattern from Phase 39; D40-06 completeness test and its bounding options (§ D40-06). |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Threat-model rule.** Every `mitigate` row in a plan's `<threat_model>` names the executable check that enforces it (a test function name, schema constraint or runnable command) or carries `accept` with a rationale. A gate the plan describes must be created by a task in that same plan, and the cell names the task. The plan-checker audits the whole register, not a sample (memory: plan-checker-samples-threat-rows; parse the last `<threat_model>` block and assert the row count).
- **Human checkpoints.** `checkpoint:human-verify` is never satisfied by agent-authored text and never auto-approvable. If not performed, the record says "not performed". A partial ruling closes only the part ruled on (matches D40-08).
- **Interpreter binding.** Always `./.venv/Scripts/python.exe`; never bare `python` (T-1-28). The workflow's own default test sniff emits bare `python`; substitute.
- **Protected worktree.** Never `git clean`, `git reset`, `git stash`, `git checkout --`; never `ruff check --fix` or repo-wide `ruff check src tests`; lint only files the task edits (T-1-11).
- **Scope.** Fixture-only: no live run, network, credential, push, merge, dispatch or binding activation. Every success criterion is checkable by fixture test, code inspection or written record.
- **Never re-open a performed checkpoint.** The Phase 02-06 ruling is genuine and is not touched.
- **Bash cwd persistence / code-review fallback / bare python** advisories: use absolute paths in verification commands; scope review explicitly (`--files`).
- Memory-derived operating rules that bind this phase (project MEMORY.md): no `state.*`/`roadmap.*`/`requirements.*`/`phase.*` helpers; gsd-sdk commit with explicit `--files`; one pytest process at a time, background only via `run_in_background`, never judge a piped exit code; the guard hook denies bare `python`, `--basetemp`, banned git verbs and concurrent pytest; the guard also denies any Bash command that contains the bare word "pytest" outside `-m pytest` (it denied one of my read-only commands). Context-monitor hook can rewrite STATE.md at ~75% context (check before every commit, and during the six-shard freeze).

## Summary

The phase is mostly mechanical once the pinned edits are signed: the tool is already N-shard generic where it matters (`_manifest_dict`, `collect-check`, `collection_partition_problems`, `parse_run_output`), and the three Phase 39/33 test files that pin the manifest need seven node-level edits in total (`SHARD_NAMES`, `manifest_shape_problems`, the shape test, the figure test, the Phase 39 snapshot test, and in the tool `_cmd_assign` and `main`). The research found items CONTEXT does not name (§ Hits CONTEXT.md missed): the pins test needs three lines removed, not two; `manifest_shape_problems` and `SHARD_NAMES` are not test functions yet change; the manifest is touched by every new test file's row (including Phases 41-45), which is the real driver of D40-06's bounding problem; the manifest is in none of the five D40-08 checkpoint groups; and the manifest commit is only green if the partition-test group and the Phase 39 pin group are both approved.

Measured by me from the Phase 39 close-run files: 7141 testcases over 240 files with at least one case, 241 files in the manifest, junit total 16244.21 s, one file with no case (`tests/test_demo3_debt_suite_measurement.py`), two timed at 0.0 s. A trial six-way assignment (that one untimed file at its recorded 43.26 s) gives one 1-file shard of 2862.69 s and five shards of 2684.96 s each (file counts 1/46/47/49/50/48). The close-run wall time per shard exceeded its junit sum by only about 18 s, so the 1-file shard is predicted near 2881 s, about 12 minutes under 3600 s. The 1-file shard cannot be improved by re-assignment (the 2862.69 s file is a floor), which matters for D40-14 (Open Question 4).

A trap that will bite later phases: once the manifest is `measured: true`, `count_problems` requires each shard's recorded `collected` to be at least the AST function-name floor of its files. Adding any test file to a shard raises that floor. Trial slack (close-run collected minus current AST floor) is 38 on the 1-file shard and 477 to 1059 on the others, so a late file with more than 38 test functions cannot go on the 1-file shard, and the D40-12 "lightest shard" rule is not always safe (Pitfall 3). Two new bounded decisions go to the checkpoint rather than being made here: the D40-06 bounding mechanism (three options below) and whether the optional template edit is wanted.

**Primary recommendation:** Build in this order: (1) additive tool functions plus the new test file(s) with their manifest rows in one commit each (green on the three-shard manifest); (2) the unruled checkpoint record and its structural tests; (3) the blocking checkpoint, with the manifest and the D40-06 bound added to the groups; (4) one commit holding the six-shard `measured: false` manifest, the estimates file and the three re-keyed pins (they cannot land separately and stay green); (5) the freeze, the six runs, the whole-tree collect-only and the union-check at that one commit; (6) the record, `measured: true` and the late judging test.

## Architectural Responsibility Map

The domain is repository tooling, not a web stack; tiers are the project's own layers.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Which file runs in which shard (the contract) | Manifest `tests/suite_shards.json` | — | D33: "the manifest, not the script, is the contract" |
| Computing an assignment from timings and estimates | Tool `scripts/suite_shard_tools.py` | Estimates file beside the manifest | Pure functions, launches nothing |
| Proving the six runs are the same suite | Tool (new union-check command) | Whole-tree `--collect-only` output | RS3 removed the unsharded baseline, so `compare` cannot run |
| Judging the manifest's shape, partition, counts, ceiling | Governance tests (`tests/test_suite_shard_partition.py`) | — | Predicates are module-level pure functions shared by assertions and planted controls |
| Judging a measurement record | New judging test (clone of the Phase 39 pattern) | Record in `.planning/suite-runtime/` | Record built by code, canonical JSON, planted control per limb |
| Procedure and dispatch rules | Documents in `.planning/suite-runtime/` | Docs test in the partition file | Commands must use the bound interpreter and the flag allowlist |
| Ruling on pinned-edit supersession | Human checkpoint (developer) | Unruled skeleton record built by code | CLAUDE.md: agent text never satisfies a checkpoint |
| Running the six shards | Orchestrator, in session, background | Pre-shard checks, post-launch checks | D40-16; no executor runs a shard |
| Completeness of the signed list (D40-06) | New completeness test over committed trees | Signed-list record | Reads git objects via the in-repo pure-Python reader, no subprocess in the test |

## Standard Stack

### Core

| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib (`argparse`, `json`, `re`, `ast`, `xml.etree.ElementTree`, `runpy`, `hashlib`, `pathlib`) | 3.12.10 [VERIFIED: cmd `./.venv/Scripts/python.exe --version`] | Tool and test code | Already what `suite_shard_tools.py` and the shard tests use; `pyproject.toml` stays untouched |
| pytest | 8.4.2 [CITED: `tests/__pycache__/*cpython-312-pytest-8.4.2.pyc` file names; I did not invoke pytest] | Test runner; config `testpaths=["tests"]`, `addopts="--basetemp=.pytest-temp"` [VERIFIED: read pyproject.toml] | Existing; no plugin added. The suite loads `-p tests.aa4_suite_netblock` (exists: `tests/aa4_suite_netblock.py`) |
| `hayes_verify.demo1a_git_reader` | in-repo | Committed-tree reads (`walk_blobs`, `diff_tree_blobs`, `is_ancestor`, `read_commit`, `resolve_head_commit`) | The Phase 39 tests read git objects through it, so the new tests need no `subprocess` import [VERIFIED: read src/hayes_verify/demo1a_git_reader.py:347,421,513,579,626] |
| `tests/demo3_run_request_ruling_builder.blob_bytes_at(commit, relative, *, repository_root=REPO_ROOT)` | in-repo | Bytes of a path at a commit (raises `ValueError` when unresolvable) | Already imported by the pins and measurement tests [VERIFIED: read tests/demo3_run_request_ruling_builder.py:246] |

### Supporting

| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| ruff | 0.16.3 [VERIFIED: cmd] | Lint only the files a task edits | Never repo-wide, never `--fix` |
| Git for Windows | 2.54.0 [VERIFIED: cmd] | Read-only commands in procedures | Commit, `git show --name-status`, `git ls-files --eol` |

### Alternatives Considered

| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| New union-check command | Extend `compare` | Rejected by D40-13; `compare` is pinned by `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id` and requires a baseline |
| Estimates inside the manifest | — | Rejected by D40-10 (would edit `MANIFEST_KEYS` and the shape predicate) |

**Installation:** none. `pip`/`npm` are not used; `pyproject.toml` is byte-unchanged (`git diff --quiet -- pyproject.toml` must exit 0).

**Version verification:** no external package is recommended, so no registry check applies.

## Package Legitimacy Audit

No external packages are installed or recommended by this phase. The slopcheck gate does not apply.

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| (none) | — | — | — | — | — | — |

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
Phase 39 close-run junit x3 (outside repo: C:\temp\standars\hayes-verify-run39-close-outputs\shard-{1,2,3}.xml)
        | repeatable --junit (NEW: sum per file; files are disjoint across the three)
        v
 per-file seconds  +  per-file testcase COUNT (NEW)  ---- "timed" = count >= 1 (D40-11)
        |                                              untimed file (count 0)
        |                                                 | needs entry in estimates file (NEW, beside manifest)
        |                                                 | no entry -> REFUSED (non-zero exit)
        v                                                 v
 assign(table, 6)  (positional signature kept)  <-- single-file seconds + summary line (D40-09)
        |  longest-first, ties by path then lowest index
        v
 tests/suite_shards.json  (measured:false, six shards)  ---- partition / shape / ceiling / count tests
        |
        |  FREEZE: commit F (no edit, no commit until the sixth shard ends)
        v
 whole-tree --collect-only (1 run) ----------------------+
 six serial -rA --junitxml runs (background, 1 at a time) |
        |                                                 |
        +--------> union-check (NEW) <--------------------+
                     union(ids of 6 runs) == collect-only ids; no id in 2 runs;
                     failed set == the eleven; no error id
        |
        v  (if any shard >= 3600 s: ONE re-assignment from the six new junit files -> commit F2 -> rerun all six; then stop)
 record built by code (NEW, SUITE-MEASURE-style JSON) + manifest measured:true (figures, collect-only total)
        v
 judging test (late file, lightest shard by recorded seconds + estimates entry)  ---- ceiling test now judges real figures
```

Signed-list path (parallel): unruled skeleton record (built by code) -> structural tests -> blocking human checkpoint (orchestrator's AskUserQuestion, one question per group) -> ruled record committed alone -> D40-06 completeness test reads it.

### Recommended Project Structure

New files only (names are proposals; the planner owns them):

```
scripts/suite_shard_tools.py                      # EDITED (existing): see § Shard Tool Contract
tests/suite_shards.json                           # EDITED (existing): six shards
tests/suite_estimates.json                        # NEW (beside the manifest, D40-10); swept by two tests/**/*.json sweeps
tests/test_suite_shard_six_tools.py               # NEW: tool additions, estimate refusal, union-check, byte-identical pins
tests/test_suite_shard_signed_list.py             # NEW: signed-list structure + D40-06 completeness test
tests/test_suite_shard_six_measurement.py         # NEW, LATE (after the run): judges the new record
.planning/suite-runtime/SUITE-MEASURE-PHASE-40.json   # NEW: record built by code
.planning/phases/40-six-shard-governed-suite/40-CHECKPOINT-SHARD-EDITS.md   # NEW: unruled skeleton, then ruled form
.planning/phases/40-six-shard-governed-suite/40-SHARD-SUPERSESSION.md       # NEW: supersedes TD33-01..03 / CARRIED_RESHARD going forward
```

Name constraints (measured, § Governance Sweeps): no `aa4_` / `test_aa4_` prefix, nothing containing `demo3_`, nothing under `generated/`, `src/`, `schemas/`, `contracts/`.

### Pattern 1: Pure predicate shared by assertion and planted control
**What:** Module-level pure function decides; the real assertion and the planted negative control both call it, so a disarmed predicate disarms both. **When to use:** every new check. **Example:** `manifest_shape_problems`, `partition_problems`, `ceiling_problems`, `count_problems` in `tests/test_suite_shard_partition.py:83-195` [VERIFIED: read].

### Pattern 2: Record built by code, judged by a separate test with one planted dict edit per limb
**What:** canonical JSON (`json.dumps(indent=2, sort_keys=True) + "\n"`, LF), `RECORD_KEYS`, per-shard keys, exact-message planted controls (`MORE_PLANTS`), `run_commit` pinned as a literal and proven in history, the tree at `run_commit` must hold neither the record nor the judging test, shard `files` must equal the manifest blob at `run_commit` [VERIFIED: read tests/test_demo3_debt_suite_measurement.py:171-224,477-546,744-848].

### Pattern 3: Unruled checkpoint record, then ruled form, committed alone
**What:** Phase 39's `39-CHECKPOINT-DEBT-ACCEPTANCE.md` and `tests/test_demo3_debt_checkpoint.py` (status line `NOT PERFORMED | PARTLY PERFORMED | PERFORMED`, one block per group, four ruling fields all unruled or all filled, questions pinned by digest) [VERIFIED: read tests/test_demo3_debt_checkpoint.py:1-60]. Memory: rehearse the gate tests over answered forms in memory before asking (Phase 39: 19 of 40 failed once answered).

### Anti-Patterns to Avoid
- **Editing `RECORDED_FIGURES`** to the new numbers: makes the pin repeat the manifest (rejected by D40-02).
- **Adding a test file without its manifest row in the same commit** (red `test_every_test_file_is_assigned_to_exactly_one_shard`) or listing it before it is tracked (red `test_the_manifest_untracked_files_are_pinned`).
- **Filling `unsharded_collected` from the shard sum** (circular; D40-13).
- **Piping a pytest command and reading its exit code**; judging a run without its final summary line.
- **A hash or random tie-break** in assignment (D33-07).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Reading a path or tree at a commit | `subprocess` + `git show` in a test | `reader.walk_blobs` / `diff_tree_blobs` / `rb.blob_bytes_at` | The network-capable-import gate and the lint gate constrain `subprocess`; the Phase 39 tests already use the reader |
| Parsing a pytest `-rA` run | A new regex parser | `parse_run_output` (refuses cut-off runs; cross-checks final-line counts against ids) | Verified on all three close-run files: 7141 ids, 11 failed, equal to the nine plus two S13 ids [VERIFIED: cmd] |
| Disjoint/gap check of id sets | New set code | `collection_partition_problems(whole_ids, shard_id_lists)` | Already N-shard generic |
| Per-file seconds from junit | A second XML mapper | `file_seconds_from_xml` (keep unchanged; pinned return shape) plus one sibling for counts | Test line 481 pins `{path: float}`; stems are unique across the 241 files [VERIFIED: cmd] |
| Longest-first assignment | New algorithm | `assign(seconds_by_file, shard_count)` | Pinned by `test_the_assignment_is_longest_first_with_a_path_tie_break` (calls `assign(table, 3)` and `assign(..., 2)`) |
| Canonical JSON check | New serializer | `canonical_problems` pattern (sorted keys, indent 2, one trailing LF, no CR) | Same bytes discipline as the Phase 39 record |
| Checkpoint record machinery | New format | Phase 39 checkpoint pattern | Statuses, group blocks, ruling-field rules already tested |

**Key insight:** every piece of this phase except the estimates rule, the union-check and the completeness test already exists as a pattern; the risk is in the pins around them, not in the algorithms.

## Pinned-Edit Inventory

**How I searched** (so the planner can judge completeness):
1. `git ls-files tests scripts .planning/suite-runtime | wc -l` = 773 tracked paths in the three directories D40-06 watches [VERIFIED: cmd].
2. `git grep -lIE "suite_shards|suite_shard_tools|SHARD_NAMES"` over the whole repo excluding `.planning/phases` and `.planning/research`: 14 files, only 3 test files + the tool + `.planning/suite-runtime/*` + planning prose [VERIFIED: cmd].
3. `grep -rInE "shard-[0-9]|three shards|three-shard|SHARD_NAMES|RECORDED_FIGURES|\b4995\b|2375\.44|2321\.62|2423\.84|CARRIED_RESHARD|reshard|re-shard"` over `tests scripts .planning/suite-runtime`: per-file counts: SUITE-DURATIONS-RECORD.md 182, test_demo3_debt_suite_measurement.py 55, SUITE-SHARD-RUN-RECORD.md 30, test_demo3_run_request_gate.py 12, SUITE-MEASURE-PHASE-39.json 12, demo3_run_request_gate.py 9, SUITE-SHARD-PROCEDURE.md 8, suite_shards.json 7, test_demo3_debt_pins.py 5, test_suite_shard_partition.py 4, test_demo3_run_request_packet.py 2, test_demo3_debt_records.py 1, demo3_run_request_packet.py 1, EXECUTOR-DISPATCH-TEMPLATE.md 1 [VERIFIED: cmd].
4. Basename search for every file the change edits (`suite_shard_tools`, `test_suite_shard_partition`, `test_demo3_debt_pins`, `test_demo3_debt_suite_measurement`, `suite_shards.json`) across `tests scripts src`: only the manifest rows and `test_demo3_debt_records.py:464,875,925` reference them [VERIFIED: cmd].
5. Path-string search for `suite-runtime` and for each runtime file name across `tests scripts src`: only the partition test (procedure and template paths) and the measurement test (record path, procedure path) [VERIFIED: cmd].
6. `KNOWN_FAILED_IDS|nine known|eleven` search: the nine-length pin is `tests/test_demo3_debt_suite_measurement.py:409`; no other test reads it.
7. Full reads: the tool (all 337 lines), the partition test (all 500), the measurement test (all 869), pins test lines 1-120, 120-435, procedure and template (all).

**Limits.** The greps match literals. A path built from fragments (the pins test builds the audit path that way, line 280) would not match; I read the three test files in full, so those are covered, but a fourth file building such a string is not excluded. `.planning/phases/**` documents are outside D40-06's directories and were searched only through the tests that read them (`test_demo3_debt_records.py`, `test_demo3_debt_checkpoint.py`, `test_demo3_debt_pins.py`).

### A. Edits the six-shard change forces (each needs a line on the signed list)

| # | File:line | Node / content | Why it fails or changes | In CONTEXT? |
|---|-----------|----------------|-------------------------|-------------|
| E1 | `tests/test_suite_shard_partition.py:34` | `SHARD_NAMES = ["shard-1","shard-2","shard-3"]` (module constant, not a test function) | Six names. Used by `manifest_shape_problems` (:98) and the shape test (:323) | yes (constant), but not as a node |
| E2 | `tests/test_suite_shard_partition.py:83-115` (message at :99) | `manifest_shape_problems` (helper, not a test function) | Message "shards are not exactly shard-1, shard-2, shard-3" and the `!= SHARD_NAMES` condition | message only |
| E3 | `tests/test_suite_shard_partition.py:320-335` | `test_the_manifest_has_the_pinned_shape_and_three_shards` | Planted `* 3` at :324,328,331,332,333,334 become `* 6` (sum 9 becomes 18); the wrong-count control `* 2, 6` at :335 becomes `* 5, 15` | yes |
| E4 | `tests/test_demo3_debt_pins.py:252-257` | `test_the_manifest_recorded_figures_equal_the_base_blob` | Lines 254 (`current = ...`), 256 (`assert recorded_figures(current) == RECORDED_FIGURES`) and 257 (`recorded_figure_problems(base, current)`) all use the working tree; 256 fails by design with six shards, and removing 254 and 256 leaves 257 with an undefined name, so **three** lines go | CONTEXT says "the working-tree lines"; the exact set is three |
| E5 | `tests/test_demo3_debt_suite_measurement.py:308-337` (calls at :314, :332) | `test_the_measurement_record_holds_the_close_run_figures` | `snapshot_problems(record, _manifest())` reads the working tree. Needs the full manifest dict at `RUN_COMMIT`. The file's `manifest_files_at` (:482) returns only `{shard: files}`, so a new additive helper returning the parsed manifest (via `rb.blob_bytes_at(commit, MANIFEST_RELATIVE)`) is also needed; `_manifest()` (:300) stays, it still serves :428 | yes; the helper is not named |
| E6 | `scripts/suite_shard_tools.py:259-275` | `_cmd_assign` | calls `assign(seconds)` with the default 3 and reads one `--junit` | yes (commands) |
| E7 | `scripts/suite_shard_tools.py:311-332` | `main` | `--junit` is `required=True` single; add repeatable form, `--shards`, `--estimates`, the new subparser | yes (commands) |
| E8 | `tests/suite_shards.json` | whole file | three shards, figures `4995 / 1985,1443,1567 / 2375.44,2321.62,2423.84`; becomes six shards, `measured:false` at the frozen commit, then `measured:true` with figures. It is rewritten by `assign --write-manifest`, byte-equal to `json.dumps(indent=2, ensure_ascii=True)+"\n"` today [VERIFIED: cmd] | yes (D40-01), but in none of the five D40-08 groups |
| E9 | `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` | whole file | lines 3-5 ("three serial shards"), 40-52 (unsharded baseline), 54-67 (rebalance from `baseline.xml`), 75-86 (collection check, "shards 2 and 3"), 88-105 ("The three shards"), 107-115 (compare, "the nine known ids", already stale since Phase 39's eleven), 117-120 (re-sharding rule: "never settled by an agent", contradicts D40-14's one automatic pass), 122-126 (limits) | yes |
| E10 | `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` | optional | contains no "three"; only "baseline" (rules 1, 15) and `shard-1.txt` (rule 36 line). Rule 4 (lines 24-26) forbids editing "any existing file under `tests/` or `scripts/`", which Phase 40 executors must do under the signed list (rule 14 already makes a forced change a stop). Whether to edit it is a checkpoint question (Open Question 3) | named as "both procedure documents" |

Total: 7 code nodes (E1-E7) in 4 files, 2 whole-file rewrites (E8, E9), 1 optional (E10). Plus the new helper in E5's file and new functions/constants in the tool (additive, but both files are then "touched").

### B. Pinned and cited, must stay green, no edit (this is what constrains the edits above)

| File:line | What it pins | Constraint on the change |
|-----------|--------------|--------------------------|
| `tests/test_suite_shard_partition.py:338-348` | every disk test file is in exactly one shard | each new test file needs its row in the same commit; rows sorted within the shard |
| `:351-365`, `:392-404`, `:407-416` | planted 3-shard manifests into partition/count/ceiling predicates | predicates read neither names nor shard count (`count_problems` does `zip(strict=True)` over shards and floors, equal lengths in the plants) [VERIFIED: read :180-195] |
| `:392-404` real-manifest half | `count_problems(manifest, floors)`: measured false -> every shard's AST floor > 0; measured true -> sum equals `unsharded_collected` and each `collected >= floor` | slack hazard (Pitfall 3) |
| `:407-416` real-manifest half | `ceiling_problems`: unmeasured -> seconds must be null; measured -> `0 < seconds < 3600` | judges the new figures after D40-15 |
| `:419-437`, `:440-451`, `:454-460`, `:463-484` | `compare`, `parse_run_output`, `collection_partition_problems`, `assign(table, 3)` / `assign(..., 2)`, `file_seconds_from_xml` return `{path: float}` | the tool's existing signatures and return shapes are frozen |
| `:487-499` | `command_problems(procedure) == []`, same for the template, `pytest_command_count(procedure) >= 3` | every fenced command in both documents obeys the allowlist (`ALLOWED_PYTEST_TOKENS`, `--junitxml=` and `tests/` prefixes, redirections) and the bound interpreter |
| `tests/test_demo3_debt_pins.py:196-205`, `:223-231`, `:296-` | Phase 33-38 records unchanged since `87b5711700` (210 records, one allowed addition), UAT blob, audit blob, goldens | Phase 40 must add nothing under `.planning/phases/3[3-8]-*` |
| `tests/test_demo3_debt_pins.py:260-273` | moved-figure controls read the base blob only | unaffected |
| `tests/test_demo3_debt_suite_measurement.py:340-346`, `:48`, `:197`, `:343`, `:380` | the Phase 39 record has exactly three shards | the Phase 39 judging code stays three-shard; the new record gets its own judge |
| `:405-421` | `len(TOOLS["KNOWN_FAILED_IDS"]) == 9`, `_known_ids()` = nine + two S13 | tool's `KNOWN_FAILED_IDS` must stay nine; the eleven live in a new constant |
| `:424-433` | `untracked_manifest_files(_manifest(), tracked_at_HEAD) == the 13 pinned Wave 2D files` | all 13 stay listed; every other listed file must be tracked at HEAD |
| `:477-546`, `:591-636` | run commit pinned, record absent from the run tree, shard files equal the manifest blob at `RUN_COMMIT` | unaffected (reads blob) |
| `:639-741` | sha256 of the Evidence cells of TD33-01, TD33-02, TD33-04a, TDMS-01c | `39-DISPOSITION.md` must stay byte-identical |
| `tests/test_demo3_debt_records.py:922-930`, `:875`, `:593`, `:462-560`, `:768`, `:800`, `:1282-1360`, `:1497-1600` | TD33 row states, `CLOSE_RUN_NODES_TODAY` cites `test_every_measured_shard_is_under_the_sixty_minute_ceiling`, `C01` heading `## CARRIED_RESHARD` | satisfied if no test is renamed (D40-07) and the disposition file is unchanged |
| `tests/demo3_run_request_gate.py:61-130,303-308`, `tests/test_demo3_run_request_gate.py:55-183,249,280,441`, `tests/demo3_run_request_packet.py:64,74`, `tests/test_demo3_run_request_packet.py:34,112` | the Phase 38 gate's CARRIED_RESHARD question, "Let stand", RESHARD-NOTE source | pin the Phase 38 record; no manifest dependence; **not named in CONTEXT**; supersession "going forward" is a new record, these stay unedited |

### C. Hits CONTEXT.md does not name (flag for the planner)

1. `manifest_shape_problems` and the constant `SHARD_NAMES` change but are not test functions; D40-06's "name every changed existing test function" misses them unless the rule is widened to top-level named nodes (§ D40-06).
2. E4 is three lines, not two.
3. E5 needs an additive helper (the existing reader returns file lists only).
4. The manifest is touched by every new test file's row, now and in Phases 41-45, and in Phase 45 by the re-measured figures. This is what makes D40-06 unbounded without a rule.
5. The manifest is in none of the five D40-08 groups, and the manifest commit is green only if the partition-test group (E1-E3) and the Phase 39 pin group (E4, E5) are both approved; a NOT YET RULED answer on either blocks the manifest commit.
6. Procedure line 113 says "nine known ids" (stale since Phase 39) and lines 117-120 conflict with D40-14.
7. Template rule 4 conflicts with the signed edits (authorisation must come from the signed list plus rule 14).
8. `SUITE-DURATIONS-RECORD.md` (182 hits) and `SUITE-SHARD-RUN-RECORD.md` (30 hits) carry Phase 33 three-shard history, no test reads them, they must remain unedited (D40-06 would flag an edit).
9. `.planning/PROJECT.md:466` repeats "three serial shards (2375 / 2322 / 2424 s)"; unpinned and outside D40-06's directories, so a hand-edit at close is allowed but not required.
10. Eleven known ids need a new constant because the nine-length pin (:409) forbids growing `KNOWN_FAILED_IDS`.
11. Pre-checkpoint ordering: any new test file needs a manifest row, so the manifest is edited (row addition only) before the checkpoint. This is not an assertion edit and D39-12 anticipated it ("a whole-file diff cannot hold once `files` rows are added"), but D40-06 lists it and the checkpoint should disclose it.

## Shard Tool Contract (`scripts/suite_shard_tools.py`, read from source)

Current surface [VERIFIED: read]:

| Name | Signature | Behaviour | Pinned by |
|------|-----------|-----------|-----------|
| `assign` :82 | `assign(seconds_by_file, shard_count=3) -> (list[list[str]], list[float])` | sort by `(-secs, path)`; to the shard with minimum `(load, index)`; each shard's files sorted | partition test :463-484 (`assign(table, 3)`, `assign(..., 2)`) |
| `file_seconds_from_xml` :94 | `(xml_text, known_files) -> {path: float}` | seeds every known file 0.0; stem = `Path(path).stem` matched against dotted `classname` parts; unmapped testcase raises `RunOutputError` | :481-484 |
| `parse_run_output` :121 | `(text) -> {passed, failed, skipped, error, xfail, xpass: set, counts, seconds}` | refuses a run without the summary block or final line; checks counts against ids | :440-451 |
| `compare` :171 | `(baseline_text, shard_texts, expected_failed=KNOWN_FAILED_IDS)` | requires a baseline | :419-437 |
| `collection_partition_problems` :221 | `(whole_ids, shard_id_lists)` | overlap, gap, stray; N-shard generic | :454-460 |
| `_manifest_dict` :242 | `(shards)` | `measured:false`, `unsharded_collected:null`, names `shard-{i}` for any count | none direct |
| CLI :311 | `assign --junit X --manifest M [--write-manifest P] [--table-out P]`; `summarize --run`; `compare --baseline --shard+`; `collect-check --whole --shard+` | `_cmd_assign` derives `known` from the manifest's listed files and calls `assign(seconds)` with the default 3 | none direct |
| `KNOWN_FAILED_IDS` :56 | tuple of 9 | | measurement test :409 (`== 9`) |

Additive changes the decisions require:

| Need | Decision | Change | Existing behaviour that must survive |
|------|----------|--------|--------------------------------------|
| Six shards | D40-01 | `--shards N` on `assign` (default 3 keeps the old command valid; the procedure always passes `--shards 6`) | `assign(table, 3)` positional |
| Several junit files | RS3 | `--junit` with `action="append"`; sum per-file seconds across files (the three close-run files cover disjoint files, so the sum is exact; a conservation test: merged total equals the sum of the inputs) | `file_seconds_from_xml` unchanged |
| "Timed" by testcase count | D40-11 | new sibling `file_case_counts_from_xml(xml_text, known_files) -> {path: int}` with the same stem mapping and the same `RunOutputError` | return shape of `file_seconds_from_xml` frozen by :481 |
| Estimates input | D40-09/10 | `--estimates PATH`; JSON with a closed key set per entry (`path`, `seconds`, `summary_line`), `seconds` equal to the `in S.SSs` figure parsed from `summary_line` (reuse the `_FINAL_RE` idea), entries only for known files, no duplicates; an untimed file without an entry raises a refusal error and the CLI prints `REFUSED ...` and exits 1 (as `_cmd_summarize` does) | `RunOutputError(ValueError)` style |
| Estimate for a file that is timed | not decided by CONTEXT | recommend refuse (fail closed): a stale entry that silently outranks or is outranked by junit hides which source set the weight. Phase 45's re-measurement then deletes the entry as the file becomes timed. Planner's discretion | — |
| Union check | D40-13 | new subcommand (e.g. `union-check --whole W --run R ...`): parse each run with `parse_run_output`; per-run ids = passed + failed + skipped + error + xfail + xpass; report ids in two runs, ids missing from or extra to the whole-tree set, failed union not equal to the eleven, any error id; print the counts and `PROBLEMS N`, exit 1 on any problem. Reuse `collection_partition_problems` for the id-set part and `_ids()` for the collect-only text | `compare`, `collect-check`, `summarize` untouched |
| Eleven ids | Discretion | new constants in the tool (`S13_TIMEOUT_IDS`, `EXPECTED_FAILED_IDS = KNOWN_FAILED_IDS + S13_TIMEOUT_IDS`); a new test asserts equality with the measurement test's `_known_ids()` (importing it, or recomputing the literal) so two copies cannot drift | `KNOWN_FAILED_IDS` stays nine |
| Lightest shard (D40-12) | D40-12 | small pure function over the measured manifest, `min(range(n), key=lambda i: (seconds[i], i))`, with a planted tie | — |
| Record builder | D40-15 | by code from the six outputs and the collect-only text (a tool subcommand or a function in the new test module's helper); the record names the output sha256s, the collect-only sha256 and `source: "collect-only"` | the Phase 39 record's canonical-JSON discipline |

Edits to existing nodes: `_cmd_assign` and `main` only (E6, E7). Everything else is new functions/constants. A fully additive alternative (a separate `assign-six` subcommand) avoids touching `_cmd_assign`, at the price of two assign commands; that is a planner choice that goes on the list either way.

CLI facts for the planner: `main(argv)` returns `args.func(args)`; exit codes are 0/1 only; output uses `print`. `_read` opens with UTF-8; files are written LF via `_write_text`.

Float note: summing junit seconds yields noise such as `2862.6860000000006` [VERIFIED: cmd]; rounding each file's seconds to 3 decimals (junit's resolution) before `assign` keeps the tie-break deterministic. Optional hardening, not required by any decision.

## Governance Sweeps a New File Is Subject To

Measured by reading each test; node names are exact.

| Sweep | Node | What it constrains for Phase 40 |
|-------|------|---------------------------------|
| Line length, tracked `.py` under `src/` and `tests/` | `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line` | No physical line over 100 columns except the pinned single-token carve-out. The carve-out set is pinned by identity (`_SINGLE_TOKEN_CARVE_OUT_LINES`, 16 lines, asserted equal): **a new file must not contain any over-length line that is one whitespace-delimited token**, or the node goes red even though ruff is clean (memory: ruff clean is not the lint contract). The gate sees tracked files only: run it after committing. |
| Line length, `scripts/` | `::test_the_gate_surface_and_the_ruff_config_reach_agree` | `scripts/` is the "ungated" remainder with pinned counts `_PINNED_UNGATED_FILE_FLOOR=137`, `_PINNED_UNGATED_E501_LINE_COUNT=345`, `_PINNED_UNGATED_E501_FILE_COUNT=94` [VERIFIED: read :243-245,823-833]. Any new over-100 line in `scripts/suite_shard_tools.py` (currently none: `awk length>100` printed nothing [VERIFIED: cmd]) moves the pinned count and fails the node. Keep every new tool line at or under 100 columns. |
| Tab / wide / divergent terminator | `::test_the_swept_surfaces_contain_no_tab_or_wide_character` | no tab, no East-Asian wide character, none of eight divergent terminator code points in any `.py` under `src/`, `tests/`, `scripts/` |
| Credential sweep | `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` | scans tracked plus untracked paths (all new files, including JSON and Markdown): no `gh[pousr]_` token with 36+ payload characters, no PEM header/footer pair; every path must be readable as UTF-8 (the unreadable set is pinned exactly: nine `.vs/` files). Hex digests are fine. |
| Consumption-record sweep | `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (rules (a)-(x), :640-1155) | Sweeps every `.py` under `tests/` recursively. A new test file must not contain a string constant with `CONSUMPTION` + `.json`, `AUDIT` + `.md`, `demo1b-riskmvp-`, `DEMO1B-CONSUMPTION` or `v4.1-MILESTONE-AUDIT` (the pins test builds `.planning/v5.0-MILESTONE-` + `AUDIT` + `.md` from fragments for this reason); must not name the run module; `monkeypatch` may be bound only as a test parameter (a `with ... as monkeypatch:` failed Phase 37 shard 2, memory); no star import; no `exec`/`eval`/`importlib`/`runpy`/`subprocess` in a source that also knows the run module (a source that does not mention it is outside that rule) |
| Phase 37/38 discovery globs | `tests/test_demo3_fixture_run_file_hygiene.py` (`DISCOVERY_PATTERNS`), `tests/test_demo3_run_request_hygiene.py::test_no_phase_38_file_matches_a_phase_37_discovery_glob` | Names containing `demo3_fixture_run_`, `demo3_run_request_`, or under `tests/demo3_run_fixtures/` or `docs/demo3/` are claimed by those lists. Use `test_suite_shard_*` names. |
| AA4 surface sweeps | `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`, `tests/test_aa4_suite_lint.py::test_the_extended_pin_names_every_prior_phase_test_file_this_phase_reads`, phase 2/3/4 purity derivations | Membership is by name: `aa4_` / `test_aa4_` prefix or an `aa4_*` fixture directory; the prior-phase markers all contain `aa4_`. A name without `aa4` is outside them [VERIFIED: read test_aa4_suite_offline.py:524-535 and the three `_NAME_MARKERS` tuples] |
| JSON under `tests/` | `tests/test_aa4_evidence_contract.py::test_no_duplicate_contracts_schema_exists_under_schemas_src_or_tests` and `tests/test_aa4_one_run_authorization_artifact.py::test_no_committed_artifact_outside_the_fixture_directory_uses_the_reserved_prefix` | The estimates file (and any JSON in `tests/`) is parsed by the first (must not be a dict with `$id` `wave2d_evidence_record.schema.json` or the Wave 2D title) and read as text by the second (must not contain the reserved fixture-id prefix `FIXTURE-NOT-A-GRANT`) |
| Phase 15 discovery tokens | `tests/test_demo0_component_discovery.py` (and `src/hayes_verify/demo0_component_discovery.py`) | Searches `src/hayes_verify`, `schemas`, `contracts`, `generated` only [VERIFIED: read :118-123,794]. Phase 40 adds no `src` module, so it does not apply; do not create anything under `generated/`. The CONTEXT mention is satisfied by "no src module". |
| Gap matrix / reconciliation walkers | `tests/test_demo0_runtime_gap_matrix*.py`, `tests/test_demo1a_reconciliation*.py` | Whole-repo walkers use `os.walk` with `onerror` raising; the classifier surface is `AA4_SURFACE_PREFIXES`. Non-`aa4` names are outside it. A dangling junction under `.pytest-temp` failed six gap-matrix tests only in the full suite (Phase 31, memory): walk `.pytest-temp` for dangling links before every shard. |
| `tests/test_*.py` AST sweep | `tests/test_governance_coverage_phase_seven_security.py` (`_all_collected_test_function_names`) | parses every `tests/test_*.py`; a syntax error or non-UTF-8 byte in any new test file breaks it |
| Function-presence gate | `tests/test_demo1a_phase27_governance.py::test_no_test_function_present_at_the_phase_start_is_missing_at_head` | Protects functions present at commit `860f6aa110`; none of the five Phase 40 pinned files existed there (`git cat-file -e` failed for all five [VERIFIED: cmd]), so re-keying bodies is permitted by it. This resolves ARCHITECTURE § 7.2's "[inferred]" note. |

Test-name and tracked-file rule for the executor: run the line-length node only after the new file is committed; run the partition test and the three pinned files before committing (a new file that is listed but not yet tracked is red in `test_the_manifest_untracked_files_are_pinned`, which compares the manifest with the **committed** HEAD tree).

## D40-06: Completeness Test and How to Bound It

What the test needs [VERIFIED: read reader APIs]: `reader.walk_blobs(commit, repository_root=)` returns `{path: (mode, blob)}`; `reader.diff_tree_blobs(base, target, repository_root=)` returns `{path: {status, base_blob, target_blob, mode}}`; `rb.blob_bytes_at(commit, relative)` gives bytes. All read git objects in-process, so the test needs no `subprocess` import and sees committed content only (uncommitted edits are invisible).

Opening commit: any commit whose `tests/`, `scripts/` and `.planning/suite-runtime/` trees equal today's. `92ed4b1bdd` and `409ceff8a2` have an empty diff over those paths [VERIFIED: cmd `git diff --name-only 92ed4b1bdd 409ceff8a2 -- tests scripts .planning/suite-runtime | wc -l` = 0]. The planner pins a 40-hex literal (`409ceff8a261ff3277b10a16daf0138bcebef48b` is the current HEAD), as `RUN_COMMIT` is pinned in the Phase 39 file, with an `is_ancestor` proof.

Limbs the test should carry (each with a planted control, per the project pattern): (1) every pre-existing path under the three prefixes that differs between the opening commit and the bound commit (blob changed or removed) is on the list; (2) for `.py` files, every pre-existing top-level named node (def, class, assign target) whose `ast.dump` differs or which is gone is named; module docstring and imports as pseudo-nodes `<module docstring>` and `<imports>`; (3) new files are not required on the list; (4) an entry for a file that did not change: choose whether to fail (over-inclusion hides nothing but weakens the list's meaning); (5) planted dropped entry, planted unnamed function, planted unnamed helper/constant (the E1/E2 shapes).

Because `ast.dump` ignores comments and whitespace, a comment-only edit is caught at file level (the blob differs) but not at node level; the file is then on the list with no node named. State that as a limit.

### The bounding problem (decision belongs to the developer at the checkpoint)

Phases 41-45 add rows to the manifest (every new test file), Phase 45 changes its figures (SHARD-05), and a "HEAD vs opening commit" comparison goes red the first time. Options:

| Option | Mechanism | For | Against |
|--------|-----------|-----|---------|
| B1 Pinned closing commit | Compare the opening commit with a literal `BOUND` commit (the last Phase 40 code commit), proven an ancestor of HEAD | Immune to Phases 41-45; same shape as `RUN_COMMIT`; no machinery | The literal can only be written after `BOUND` exists, so the completeness test is a late file (placed by D40-12 and subject to slack). Edits after `BOUND` by other phases are not caught by this test (their own gates and forks apply). |
| B2 HEAD-relative with the manifest compared as parsed data, minus `files` rows | Compare opening commit with HEAD; for `tests/suite_shards.json` compare the non-`files` fields only (as D39-12 did for figures) | No literal; works pre-run | Phase 45's re-measured figures trip it, so Phase 45 must supersede the list again; any other later edit to a listed file also trips it (arguably the wanted behaviour) |
| B3 Per-phase lists | Each phase appends its signed list; the test compares opening vs HEAD against the union of all lists | Strictest | Adds a signing duty to Phases 41-45 that CONTEXT does not impose; more machinery |

This research does not choose. B1 forces a late test file; B2 and B3 allow the test before the frozen commit. Add the choice to the checkpoint as its own question.

## Commit Order That Keeps Every Committed State Green

Checked against the real test code. "Green" means the three pinned files, the partition file, the new tests and the governance sweeps above, not the full suite.

1. **Additive tool commit + first new test file + its manifest row.** New functions/constants and subcommands in the tool; new tests exercising them. The manifest row is a `files` addition to the existing three-shard manifest (sorted, in some shard). `test_the_manifest_recorded_figures_equal_the_base_blob` still passes because its parsed-figure comparison ignores `files` (D39-12) [VERIFIED: read pins:234-249]. Constraint: do **not** yet change `_cmd_assign` or `main` if those edits are treated as signed-list items (E6/E7 wait for group G3). Keep every tool line at or under 100 columns.
2. **Unruled checkpoint record + its structural test file + manifest row.** Built by code; tests pass over unruled and over rehearsed answered forms.
3. **Blocking checkpoint (human).** Orchestrator's AskUserQuestion, one per group. Groups to put: (G1) partition test E1-E3; (G2) Phase 39 pin tests E4-E5; (G3) tool commands E6-E7 (+ new subcommand and constants); (G4) procedure documents E9 (+ E10 if wanted); (G5) supersession record for TD33-01..03 / CARRIED_RESHARD; plus the items CONTEXT omits: the manifest (E8, including the repeated D40-14 re-assignment so the second pass is not a new stop), the D40-06 bound option, and the disclosure of pre-checkpoint row additions. Dependency: **G1 and G2 must both be approved before the manifest commit exists**; if either is NOT YET RULED the manifest cannot move and the phase stops there.
4. **The six-shard commit.** One commit with: the `measured:false` six-shard manifest from `assign --shards 6 --estimates ...`, `tests/suite_estimates.json`, the E1-E5 re-keys (they must land with the manifest: with six names and the old shape test, `manifest_shape_problems` rejects the real manifest and E4's line 256 fails). Docs (E9) can follow as a separate commit; they affect only the docs test.
5. **Freeze and measurement at the commit F** (see § Measurement Protocol). All Phase 40 test files except the record's judging test must already be in F: otherwise they are not in the measured tree and add floor without collected.
6. **Record commit(s):** record built by code; manifest to `measured:true` with the six `collected`, `seconds` and `unsharded_collected` from the collect-only total; the late judging test with its manifest row (lightest shard by recorded seconds, plus an estimates entry) subject to the slack check; byte-identical pin tests may be pre-F. Then supersession record, STATE/ROADMAP/REQUIREMENTS by hand.

If D40-14's second pass triggers: after step 5, step 4' is a commit holding only a re-assigned manifest (`measured:false`), then a second freeze and six runs.

## Measurement Protocol

- **Pre-flight** (before each shard and the collect-only): process count `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0 (measured now: 0); `git status --porcelain | wc -l` equals `N0` (now **265** [VERIFIED: cmd]; equal to Phase 39's N0); `git diff --quiet -- pyproject.toml src schemas contracts .gitignore; echo EXIT=$?` prints `EXIT=0`; `ls conftest.py tests/conftest.py tests/__init__.py 2>&1 | grep -vc "No such file"` prints 0 (measured now: 0); `.pytest-temp` walked for dangling links; `.gitignore` covers `.pytest-temp/` (line 9) [VERIFIED: cmd]. Never pass `--basetemp`: `addopts` already sets `.pytest-temp`, and two pytest processes delete each other's live `tmp_path`.
- **Collect-only reference:** one whole-tree `--collect-only` plus (optionally) the per-shard `--collect-only` for the existing `collect-check`. At Phase 39 close: whole 7141, shards 2138/2214/2789, `PROBLEMS 0` [CITED: close-run `collect-check.txt`, `39-SUITE-RUN.md`]. Its duration is not measured by me ("a few minutes" is CONTEXT's figure).
- **Launch:** each shard through `run_in_background`, output to the scratchpad, `--junitxml` per shard, command shape from the procedure (`-q -rA --no-fold-skipped --durations=0 --junitxml=... -p tests.aa4_suite_netblock <FILES>`). After every launch confirm the output file exists and is non-empty and a live process exists (Git Bash start-up crash, exit 5 "add_item", runs nothing; memory). Read the final summary line from the file; a run without it is cut off and is never a result.
- **Freeze:** no repository edit and no commit between the first launch and the end of the sixth shard (about 16300 s of runs plus six pre-flights). Observations go to scratchpad notes. The context-monitor hook can rewrite `STATE.md` at ~75% context; check `STATE.md` against HEAD after each shard (Phase 39 did).
- **Run order:** pre-register one that differs from the Phase 39 close (which ran 1, 2, 3); record it in the record (`run_order`). PITFALLS 8a rationale: shard N sees shard N-1's leftovers, and the whole-repo walkers move to different shards.
- **Mutation harness:** if a run is killed while `tests/test_governance_gate_mutation_kills.py` runs, compare the sha256 of the tracked modules it edits with HEAD before any further run (procedure line 104). In the trial assignment this file (2.6 s in the close run) lands on shard 6.
- **S13 timeouts:** both ids are in `tests/test_demo0_terminal_determinism.py` and take 180.03 s each in the close run [VERIFIED: cmd on shard-3.xml]; the file totals 365.8 s. At file granularity they cannot be separated.
- **Standalone DEMO-0 pass:** recommend not repeating it, with the Phase 39 reasoning (no `src/` change, no `tests/test_demo0_*` edit; the same files run inside the shards and the union-check covers every id). This is the orchestrator's disclosed decision, not a developer ruling; Phase 39 did the same [CITED: 39-SUITE-RUN.md "The DEMO-0 pass"].
- **Ground truth to pre-register before the run** (memory: a figure you measured first is evidence; one the executor derived is circular). From this research, with the one untimed file at its recorded 43.26 s and none of Phase 40's own files: loads `[2862.69, 2684.96 x5]`, file counts `[1, 46, 47, 49, 50, 48]` [VERIFIED: cmd]. These move once Phase 40's own files and their estimates are added; re-measure before registering. Trial walker placement: `test_aa4_suite_credential_sweep.py` shard 5, `test_aa4_suite_offline.py` shard 6, `test_demo0_runtime_gap_matrix.py` shard 2, `test_demo1a_reconciliation.py` shard 5, `test_lint_line_length_regression.py` shard 6.
- **Predicted wall time:** the close run's per-shard wall minus its junit sum was about 18 s, so the 1-file shard is near 2881 s, about 719 s under 3600 s; the others near 2703 s, about 897 s under. The 7 to 13 minute inter-close drift (unmeasured cause) is the open risk: a 13 minute drift on the 1-file shard would exceed 3600 s if it were additive, though the earlier drift was on shards twice as long. Wall time for six shards is about 4.5 hours; quote a range (CONTEXT: 4.6 h; D40-14's second pass doubles it).

## Common Pitfalls

### Pitfall 1: New file and manifest row in different commits
**What goes wrong:** `test_every_test_file_is_assigned_to_exactly_one_shard` (file on disk, not listed) or `test_the_manifest_untracked_files_are_pinned` (listed, not yet tracked at HEAD) goes red. **Why:** the first walks disk, the second compares the manifest with the committed HEAD tree. **Avoid:** one commit per new file with its row; row inside a sorted `files` list. **Warning sign:** running the pinned node before committing shows red; it is expected, judge after commit.

### Pitfall 2: Manifest moves but a re-key is missing or withheld
**What goes wrong:** a six-shard manifest with `SHARD_NAMES` still three fails `manifest_shape_problems`; line 256 of the pins test fails; the Phase 39 snapshot test fails. **Avoid:** E1-E5 and E8 in one commit. If G1 or G2 is NOT YET RULED the manifest commit does not exist.

### Pitfall 3: AST-floor slack after `measured: true`
**What goes wrong:** `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` requires `collected >= ast_floor(shard files)` per shard. The floor counts distinct `def test_` names (and `Test*` class methods), not parametrized expansions, and each new file in a shard raises it. Current manifest: floors `[1425, 1404, 1236]` vs collected `[1985, 1443, 1567]` [VERIFIED: cmd], so shard 2 has only 39 spare. Trial six-way slack (close-run collected minus current floor, per shard): 38, 1059, 478, 506, 477, 518 [VERIFIED: cmd, an approximation: the three files that gained tests since the run have larger floors than the run counted]. **Avoid:** put every Phase 40 test file except the judging test inside F; count a late file's `def test_` names before placing it; D40-12's "lightest shard by seconds" can name a shard with too little slack (never the 1-file shard unless the file has at most about 38 functions). The rule needs a stated tie-in with the slack check; this is Open Question 5. **Warning sign:** `shard-N records C below floor F`.

### Pitfall 4: Changing a frozen tool signature
`assign(table, 3)` and `assign(..., 2)`, `file_seconds_from_xml` returning `{path: float}`, `KNOWN_FAILED_IDS` length nine, `compare(..., expected_failed=KNOWN_FAILED_IDS)` are all pinned. Add beside, do not alter.

### Pitfall 5: Over-length lines in `scripts/`
The ungated E501 count is pinned (345 lines, 94 files). Ruff clean is not the contract; the line-length node is. One new 101-column line in the tool fails `test_the_gate_surface_and_the_ruff_config_reach_agree`.

### Pitfall 6: Governance fragments in a new test file
The consumption-record sweep rejects string constants with the record/marker fragments and any `with ... as monkeypatch`. Build such strings from fragments (pins test line 280) or avoid them.

### Pitfall 7: First real use of union-check compares run output ids with collect-only ids
`parse_run_output` handles `-rA` lines; `_ids()` handles collect-only lines (anything with `::`). The close-run id count from `-rA` (7141) equals the collect-only count (7141), but I could not compare ids one-to-one because the whole-tree collect-only text was not retained (only `collect-check.txt`, the result line). Parametrize ids with unusual characters could render differently between modes. **Avoid:** a planted-control test for the command, and a cheap rehearsal on one small file (collect-only versus a `-rA` run of the same file, one pytest process at a time) before the six-shard commit. Treat a first-use format mismatch as a stop, not as a reason to loosen the check.

### Pitfall 8: Estimate recorded before the file is final
An estimate is the seconds a single-file run reports; any later edit to that file changes it. Run each new file alone once it is final and committed, record the summary line verbatim. The measurement file's 43.26 s is from `39-VALIDATION.md:67` (`42 passed in 43.26s`), measured before E5 touches the file.

### Pitfall 9: Wrong source for "timed"
The tool seeds every file at 0.0, so a 0.0 s file and an untimed file look identical by seconds. Two files are timed at 0.0 s with 3 and 2 testcases (`tests/test_branch_rationale_consistency.py`, `tests/test_github_api_invocation.py`) [VERIFIED: cmd]. Use the testcase count.

### Pitfall 10: Line endings
All five edited files are LF in index and worktree (`git ls-files --eol` shows `i/lf w/lf`) and `core.autocrlf` is `false` here. New files must be written LF (`newline="\n"`); check `git ls-files --eol` after an executor writes. The Phase 39 record's `canonical_problems` rejects any CR byte.

### Pitfall 11: Executors reach for forbidden git undo; scratch files escape
Name the hand-revert path (backup in the scratchpad, Write/Edit back, compare sha256, `git diff --quiet -- <file>`); compare the full porcelain count to `N0` after every executor (memory). The dispatch template's rule 4 forbids editing existing tests and scripts: the dispatch prompt must cite the signed list, and rule 14 makes anything off the list a stop.

### Pitfall 12: Phase 33-38 record prefixes
`test_the_shipped_records_of_phases_33_to_38_are_unchanged` flags any added path under `.planning/phases/3[3-8]-*` ("unexpected added path"). Phase 40 writes only under its own directory and `.planning/suite-runtime/`.

## Code Examples

Design sketches, not verified by execution. They use only APIs read in this session.

### D40-03 helper (additive) and the two call sites
```python
# tests/test_demo3_debt_suite_measurement.py (existing file; helper is new, test body is edited)
def manifest_at(commit: str) -> dict:
    """The parsed manifest blob at a commit (the full dict, not only the file lists)."""
    return json.loads(rb.blob_bytes_at(commit, MANIFEST_RELATIVE).decode("utf-8"))

# inside test_the_measurement_record_holds_the_close_run_figures:
#   assert snapshot_problems(record, manifest_at(RUN_COMMIT)) == []
#   assert snapshot_problems(moved, manifest_at(RUN_COMMIT))[0].startswith("manifest_snapshot {")
# RUN_COMMIT (line 470) and MANIFEST_RELATIVE (line 474) are module constants resolved at call time.
```

### Estimate refusal (tool, additive)
```python
class EstimateError(ValueError):
    """An estimates file or an untimed file that cannot be weighted."""

def weigh(junit_seconds, case_counts, estimates):
    """seconds per file: junit where the file has >= 1 testcase, else its estimate, else refuse."""
    table = {}
    for path, seconds in junit_seconds.items():
        if case_counts[path] >= 1:
            if path in estimates:
                raise EstimateError(f"estimate for a timed file: {path}")
            table[path] = seconds
        elif path in estimates:
            table[path] = estimates[path]
        else:
            raise EstimateError(f"untimed file with no estimate: {path}")
    return table
```

### Union check (tool, additive)
```python
def union_problems(whole_ids, run_texts, expected_failed):
    runs = [parse_run_output(text) for text in run_texts]           # refuses a cut-off run
    ids = [set().union(r["passed"], r["failed"], r["skipped"], r["error"], r["xfail"], r["xpass"])
           for r in runs]
    problems = collection_partition_problems(whole_ids, [sorted(i) for i in ids])
    failed = set().union(*(r["failed"] for r in runs))
    if failed != set(expected_failed):
        problems.append(f"failed set differs: unexpected {sorted(failed - set(expected_failed))} "
                        f"absent {sorted(set(expected_failed) - failed)}")
    problems += [f"error id: {n}" for r in runs for n in sorted(r["error"])]
    return problems
```

### Completeness comparator (test, committed trees only)
```python
def touched_paths(opening, bound, prefixes, root):
    before = reader.walk_blobs(opening, repository_root=root)
    after = reader.walk_blobs(bound, repository_root=root)
    return sorted(
        path for path, (_mode, blob) in before.items()
        if path.startswith(prefixes) and after.get(path, (None, None))[1] != blob
    )

def changed_nodes(old_source, new_source):
    """Names of pre-existing top-level nodes whose ast.dump differs or that are gone."""
    def table(source):
        return {n.name: ast.dump(n) for n in ast.parse(source).body
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))}
    old, new = table(old_source), table(new_source)
    return sorted(name for name, dump in old.items() if new.get(name) != dump)
```
Assign targets and imports need the same treatment (pseudo-node names) as E1 shows.

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| Three shards, unsharded baseline, `compare` | Six shards, close-run junit, collect-only reference, union-check | RS2/RS3, 2026-10-13 | `compare` stays for history but cannot run without a baseline |
| Manifest holds the last measurement as a snapshot (D39-12) | Manifest `measured:true` with the six-shard figures; Phase 39 record preserved by blob read | D40-02/03/15 | The working-tree half of the figure pin goes; the history half stays |

**Deprecated/outdated:** procedure text "nine known ids" (eleven since Phase 39); procedure re-sharding rule "never settled by an agent" (D40-14 permits one automatic pass for Phase 40).

## Runtime State Inventory

Re-shard/migration phase: the question is what still carries the three-shard shape after every file is updated.

| Category | Items Found | Action Required |
|----------|-------------|------------------|
| Stored data | None. The manifest and records are files in git. | None |
| Live service config | None. No external service, CI workflow or scheduler references the manifest or the tool (`git grep` over the repo excluding `.planning/phases` and `.planning/research`: only planning prose, `.planning/suite-runtime/*`, the tool and three tests) [VERIFIED: cmd] | None |
| OS-registered state | None found (no scheduled task or pm2 entry names the shards in the repo) [ASSUMED for the machine itself; the repo has no registration code] | None |
| Secrets/env vars | None. Fixture-only; no credential is read | None |
| Build artifacts / leftovers | `.pytest-temp/` (gitignored) holds earlier runs' temp dirs and is shared by every shard; `__pycache__`; the close-run outputs outside the repo are inputs and stay outside | Walk `.pytest-temp` for dangling links before each shard; never delete leftovers while a gate runs; never copy the close-run files in |
| Historical documents describing three shards | `SUITE-DURATIONS-RECORD.md`, `SUITE-SHARD-RUN-RECORD.md`, `SUITE-MEASURE-PHASE-39.json`, `.planning/PROJECT.md:466`, the Phase 33 records, ROADMAP/REQUIREMENTS prose | Leave unedited; the new supersession record says which statements are history |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The six-shard wall time per shard is about junit sum plus ~18 s, as at the Phase 39 close | Measurement Protocol | The 1-file shard could land closer to or over 3600 s than predicted |
| A2 | Run-output ids and collect-only ids render identically for every parametrized id | Pitfall 7 | First real union-check fails on a format mismatch rather than a real difference |
| A3 | pytest is 8.4.2 (from `.pyc` file names, not from invoking it) | Standard Stack | None for planning; version only informational |
| A4 | Slack figures (38, 1059, 478, 506, 477, 518) approximate the real six-shard slack | Pitfall 3 | A late test file placed on a shard with less slack than counted turns the count test red |
| A5 | No scheduled task or machine-level registration names the shards | Runtime State Inventory | An unrelated reminder stays stale; no test effect |
| A6 | Recommend refusing an estimate for a timed file | Shard Tool Contract | Planner may prefer junit-wins; either is fine if tested |
| A7 | Not repeating the standalone DEMO-0 pass is acceptable | Measurement Protocol | The orchestrator's decision must be disclosed, as in Phase 39 |

## Open Questions

1. **D40-06 bound (B1/B2/B3).**
   - What we know: later phases add manifest rows, Phase 45 changes its figures; a HEAD-relative comparison goes red in Phase 41 unless bounded.
   - What's unclear: which cost the developer accepts (late test file, or a signing duty in later phases).
   - Recommendation: put to the developer at the checkpoint as its own question. Do not decide in the plan.
2. **Manifest group.** The manifest (E8, including the D40-14 second assignment) belongs to none of the five D40-08 groups; add it to a group or make it a sixth. Also disclose the pre-checkpoint `files`-row additions. Recommendation: ask at the checkpoint.
3. **Template edit.** Is `EXECUTOR-DISPATCH-TEMPLATE.md` edited (rule 4 wording, baseline mentions), or left unedited and named on the list as "not edited"? Recommendation: ask; both satisfy the docs test.
4. **D40-14 second pass when the offending shard is the one-file shard.** Re-assignment cannot reduce a shard whose weight is one 2862.69 s file, so the automatic pass would spend about 4.5 hours to learn nothing. CONTEXT records that the developer did not select the option that exempted this case. Recommendation: ask whether the pass applies when the over-3600 shard holds a single file; do not narrow D40-14 on the planner's own authority.
5. **D40-12 versus floor slack.** The lightest-by-seconds rule can name a shard whose AST-floor slack is smaller than the new file's function count. Recommendation: state the slack check as part of the rule's mechanics and ask whether it overrides the lightest-shard choice or stops for a ruling.
6. **Optional tool hardening** (rounding seconds, refusing an estimate for a timed file): planner's discretion, goes on the G3 list if it edits `_cmd_assign`.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | none (never bare `python`) |
| git | procedures, reader tests | yes | 2.54.0.windows.1 | none |
| ruff | lint of edited files | yes | 0.16.3 | none |
| Close-run outputs | assignment input | yes (`shard-{1,2,3}.xml`, `.txt`, `collect-check.txt`, `run-commit.txt`) | outside the repo | none; never copy in |
| `ps -W` process check | pre-shard checks | yes (prints 0) | — | none |
| Git Bash background launch | shard runs | yes, intermittently crashes at start-up (exit 5 "add_item") | — | relaunch, or PowerShell (memory) |
| Network | not needed | n/a | — | fixture-only |

**Missing dependencies with no fallback:** none. **Missing with fallback:** none.

## Validation Architecture

(`workflow.nyquist_validation` is absent from `.planning/config.json`, which holds only `use_worktrees`, `_auto_chain_active`, `test_command`, `build_command`, `test_gate_timeout`; treated as enabled.)

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 (see Standard Stack) |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]`: `testpaths=["tests"]`, `addopts="--basetemp=.pytest-temp"` (not edited) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py tests/test_demo3_debt_pins.py tests/test_demo3_debt_suite_measurement.py <new test files>` (single-file gate timings from `39-VALIDATION.md:59-67`: pins 42.44 s, measurement 43.26 s; the partition file's time and the sweeps' times are not measured by me) |
| Governance sweep commands | the nodes listed in § Governance Sweeps, run after each new file is committed |
| Full suite command | six serial shards from the manifest per the procedure; background only, hours (about 4.5 h); never run concurrently |

### Phase Requirements -> Test Map

Existing nodes are verified by reading; new nodes are **proposed names**, created by the plan's tasks.

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| SHARD-01 | Every disk test file is in exactly one shard of six | unit | `.../tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` | exists (E1-E3 and the manifest make it six) |
| SHARD-01 | Dropped / duplicated file fires | unit (planted) | `::test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file` | exists, no edit |
| SHARD-01 | Exactly six, names shard-1..6, shape | unit | `::test_the_manifest_has_the_pinned_shape_and_three_shards` (keeps its name, D40-07) | exists, re-keyed (E3) |
| SHARD-01 | The 13 untracked Wave 2D files stay listed | unit | `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` | exists, no edit |
| SHARD-02 | Assignment refuses an untimed file with no estimate | unit (planted) | proposed `test_assign_refuses_an_untimed_file_with_no_estimate` | Wave 0 |
| SHARD-02 | "Timed" is testcase count; the two 0.0 s files need no estimate | unit | proposed `test_a_file_with_cases_at_zero_seconds_is_timed` | Wave 0 |
| SHARD-02 | Merged junit equals the sum of the inputs; six shards returned, each file once | unit | proposed `test_merged_junit_seconds_equal_the_sum_of_the_inputs`, `test_assign_with_six_shards_returns_six_and_every_file_exactly_once` | Wave 0 |
| SHARD-02 | `assign(table, 3)` and the tie-break unchanged | unit | `::test_the_assignment_is_longest_first_with_a_path_tie_break` | exists, must stay green |
| SHARD-02 | Estimates file shape: closed keys, seconds equals the summary line's figure, known paths only | unit | proposed `test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line` | Wave 0 |
| SHARD-02 | Lightest-shard rule with lowest-index tie | unit | proposed `test_a_new_file_goes_to_the_lightest_shard_lowest_index_on_a_tie` | Wave 0 |
| SHARD-03 | Union equals collect-only; overlap, gap, failed set, error id each fire | unit (planted) | proposed `test_union_check_reports_overlap_gap_failed_set_and_error_id` | Wave 0 |
| SHARD-03 | The eleven ids equal the measurement test's nine + two | unit | proposed `test_the_eleven_expected_failed_ids_equal_the_measurement_tests_known_ids` | Wave 0 |
| SHARD-03 | New record: six names, each shard under 3600 s, failed ids = eleven, run commit pinned and absent from its tree, files equal the manifest blob at the run commit, collect-only source and hash, per-limb planted controls | unit | proposed `tests/test_suite_shard_six_measurement.py::...` (late file) | Wave 0 (after the run) |
| SHARD-03 | Manifest ceiling judges the new figures | unit | `::test_every_measured_shard_is_under_the_sixty_minute_ceiling` | exists, no edit |
| SHARD-03 | Recorded counts sum and clear the AST floor | unit | `::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | exists, no edit; slack hazard |
| SHARD-03 | `SUITE-MEASURE-PHASE-39.json`, `39-DISPOSITION.md`, GATE-02 record byte-identical (blob ids at `409ceff8a2`: `27e9acbc81a1215870d2e44e583b5b4d08fe14bf`, `1e8a21ccf2a8e2a7615c26a132be8c36b727bbe2`, `1a62803a69036396552b6aaf19e7f8d9ca25e650` [VERIFIED: cmd]) | unit | proposed `test_the_three_records_are_byte_identical_to_their_pinned_blobs` using the `record_unchanged_problems` pattern; no existing whole-file pin for these three exists (grep for the blob prefixes found none) | Wave 0 |
| SHARD-03 | `pyproject.toml` unchanged | command + existing test | `git diff --quiet -- pyproject.toml; echo EXIT=$?` prints `EXIT=0`; `tests/test_demo1a_phase27_governance.py::test_pyproject_toml_is_byte_identical_to_its_v3_0_blob` | exists |
| SHARD-04 | Signed list structure; status derived from group blocks; pinned questions | unit | proposed `tests/test_suite_shard_signed_list.py::...` (Phase 39 checkpoint pattern) | Wave 0 |
| SHARD-04 | Completeness: every touched pre-existing file and changed top-level node is on the list; planted dropped entry and unnamed node fire | unit (planted) | proposed `test_every_touched_pre_existing_file_and_node_is_on_the_signed_list` | Wave 0 |
| SHARD-04 | Phase 39 rows and cited nodes still resolve | unit | `tests/test_demo3_debt_records.py::test_closed_rows_name_existing_test_nodes`, `tests/test_demo3_debt_suite_measurement.py::test_the_evidence_of_the_four_rows_the_close_run_closed_is_pinned` | exist, no edit |
| SHARD-04 | Docs obey the interpreter binding and flag allowlist | unit | `::test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags` | exists |
| SHARD-04 | Re-keyed Phase 39 snapshot test reads the manifest at the run commit | unit | `tests/test_demo3_debt_suite_measurement.py::test_the_measurement_record_holds_the_close_run_figures` | exists, re-keyed (E5) |
| SHARD-04 | History half of the figure pin stays | unit | `tests/test_demo3_debt_pins.py::test_the_manifest_recorded_figures_equal_the_base_blob` | exists, re-keyed (E4) |

### Sampling Rate
- **Per task commit:** the quick run command above plus the new file(s); after the commit, the line-length and consumption-record nodes.
- **Per wave merge:** add the governance sweep nodes (credential sweep, `tests/**/*.json` sweeps, line-length trio) and `tests/test_demo0_*.py` only if a `src` module were added (none is).
- **Phase gate:** the six-shard measurement itself (the phase's own deliverable) green by the union-check and the judging test before `/gsd-verify-work`; the re-run of the 31 DEMO-0 files is covered inside the shards.

### Wave 0 Gaps
- [ ] `tests/test_suite_shard_six_tools.py` - covers SHARD-02, SHARD-03 (tool additions, byte-identical pins)
- [ ] `tests/test_suite_shard_signed_list.py` - covers SHARD-04 (structure + completeness)
- [ ] `tests/test_suite_shard_six_measurement.py` - covers SHARD-03 (late, judges the new record)
- [ ] `tests/suite_estimates.json` - the estimates (needs single-file runs of each new file)
- [ ] No framework install; no `conftest.py` (forbidden to add)

## Security Domain

`security_enforcement` is absent from the config, so it is treated as enabled.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | no credential is read; fixture-only |
| V3 Session Management | no | — |
| V4 Access Control | no (local files) | protected-worktree rules; guard hook |
| V5 Input Validation | yes | the tool's inputs are local files: junit XML, run text, JSON estimates, collect-only text. Fail closed: `parse_run_output` refuses a cut-off run; the estimates reader uses a closed key set; `ET.fromstring` on a trusted local file (no network; adding `defusedxml` would be a dependency and is out of scope) |
| V6 Cryptography | limited | sha256 for output hashes and record binding via `hashlib`; nothing hand-rolled |
| V14 Configuration | yes | `pyproject.toml`, `.gitignore`, `conftest.py` untouched |

### Known Threat Patterns for this stack

Each `mitigate` row in the plan must name the enforcing check and the task that creates it (CLAUDE.md). The names below are existing nodes or proposed ones to create.

| Pattern | STRIDE | Standard Mitigation (enforcing check) |
|---------|--------|---------------------------------------|
| A file silently dropped or doubled by the new manifest | Tampering | `test_every_test_file_is_assigned_to_exactly_one_shard` (exists) with `test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file` (exists, planted) |
| An untimed file given weight 0 and piled on one shard | Tampering | proposed `test_assign_refuses_an_untimed_file_with_no_estimate` (planted) |
| `unsharded_collected` filled from the shard sum (circular) | Repudiation | proposed record test asserting `source == "collect-only"` and the collect-only output hash, plus union-check against the whole-tree ids |
| A recorded figure adjusted after the run | Tampering | record carries each output's sha256; proposed judging test checks the shard `seconds` equals the summary line's figure (Phase 39 `_shard_problems` pattern) |
| Forged or auto-approved ruling at the checkpoint | Spoofing | `checkpoint:human-verify gate="blocking"`, not auto-approvable (CLAUDE.md); the unruled skeleton test proposes pinned questions; no agent text is a ruling |
| An existing assertion edited without being on the list | Tampering | proposed `test_every_touched_pre_existing_file_and_node_is_on_the_signed_list` with planted controls |
| Phase 39 record, disposition, GATE-02 record edited | Tampering | proposed `test_the_three_records_are_byte_identical_to_their_pinned_blobs`; `git diff --quiet -- pyproject.toml` |
| A shard run killed mid-mutation leaves a mutated tracked module | Tampering | procedure step: sha256 of the tracked modules against HEAD before any further run (procedure line 104); porcelain count equals `N0` after each shard |
| Executor runs a forbidden git undo | Tampering | guard hook deny list (`scripts/claude_hooks/guard.py`) is the real gate; dispatch prompt names the hand-revert path; porcelain count audit after every executor |
| Credential-shaped text enters a new file | Information disclosure | `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` (exists) |
| Bare `python` in a document or command | Elevation | `test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags` (exists) for both documents |

## Sources

### Primary (HIGH confidence) - read in this session
- `scripts/suite_shard_tools.py` (all lines), `tests/test_suite_shard_partition.py` (all), `tests/test_demo3_debt_suite_measurement.py` (all), `tests/test_demo3_debt_pins.py` (all), `tests/test_demo3_debt_records.py` (lines 82-90, 915-980, 1120-1235 and node/row greps), `tests/test_demo3_debt_checkpoint.py` (1-60)
- `tests/test_lint_line_length_regression.py` (80-200, 243-245, 490-640, 744-1010), `tests/test_aa4_suite_credential_sweep.py` (1-140), `tests/test_demo1b_consumption_record.py` (640-720, 925-1215), `tests/test_aa4_suite_offline.py` (524-580), `tests/test_aa4_evidence_contract.py` (495-525), `tests/test_aa4_one_run_authorization_artifact.py` (180-220), `tests/test_demo3_fixture_run_file_hygiene.py` (40-100), `tests/test_demo3_run_request_hygiene.py` (73-90, 215-233), `tests/test_demo1a_phase27_governance.py` (200-300), `src/hayes_verify/demo0_component_discovery.py` (115-130, 290-320, 740-800), `src/hayes_verify/demo1a_git_reader.py` (function headers), `tests/demo3_run_request_ruling_builder.py:246`
- `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `EXECUTOR-DISPATCH-TEMPLATE.md` (all), `SUITE-MEASURE-PHASE-39.json` (parsed)
- `40-CONTEXT.md`, `40-DISCUSSION-LOG.md`, `.planning/RESHARD-RULINGS-2026-10-13.md`, `.planning/REQUIREMENTS.md` (SHARD-01..05, Out of Scope), `.planning/ROADMAP.md` 1900-1925, `.planning/STATE.md` head, `.planning/research/v6.0/ARCHITECTURE.md` § 7, `PITFALLS.md` Pitfall 8, 9, 15, `.planning/phases/39-address-tech-debt-33-38/39-SUITE-RUN.md`, `39-VALIDATION.md:55-70`
- Close-run files `C:\temp\standars\hayes-verify-run39-close-outputs\shard-{1,2,3}.xml|.txt`, `collect-check.txt`, `run-commit.txt` (read through the tool's own functions)

### Secondary (MEDIUM confidence)
- ARCHITECTURE § 7.2's note that the Phase 27 function-presence gate does not reach these files: now verified by `git cat-file -e` (above), so upgraded.

### Tertiary (LOW confidence)
- None used.

Commands I ran (all read-only; no pytest; Python only through `./.venv/Scripts/python.exe -c`; nothing written to the repository except this file): `git ls-files`, `git grep`, `grep -rIn`, `git diff --name-only`, `git show <commit>:<path>`, `git rev-parse <commit>:<path>`, `git cat-file -e`, `git ls-files --eol`, `ps -W | grep -i venv | grep -ic "pytho[n]"`, `git status --porcelain | wc -l`, and inline Python calling the tool's `assign`, `file_seconds_from_xml`, `parse_run_output` and the partition test's `discover_test_files` / `ast_floor` through `runpy.run_path`.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH - stdlib and in-repo modules only, versions read.
- Pinned-edit inventory: HIGH - three test files and the tool read in full; limited by literal greps (stated).
- Governance sweeps: HIGH - each sweep read to its rules; consumption-record sweep rules (a)-(x) read in summary, not every clause.
- Timing and slack predictions: MEDIUM - derived from close-run files, not a fresh run; the real run settles them.
- D40-06 options: MEDIUM - trade-offs reasoned from the code, no decision made.

**Research date:** 2026-10-13
**Valid until:** until the first Phase 40 code commit changes any file in § Pinned-Edit Inventory; re-run the inventory greps if HEAD's `tests/`, `scripts/` or `.planning/suite-runtime/` trees differ from `409ceff8a2`.
