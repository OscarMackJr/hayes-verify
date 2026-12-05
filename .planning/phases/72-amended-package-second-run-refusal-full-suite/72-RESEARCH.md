# Phase 72: Amended Package, Second-Run Refusal & Full Suite - Research

**Researched:** 2026-12-04
**Domain:** governance-gated Python test/package work (stdlib only; no installs)
**Confidence:** MEDIUM (static reading plus a scratch-copy seam proof; the RREC-01 write point was NOT prototyped to a measured result, see Open Questions 1)

<user_constraints>
## User Constraints (from 72-CONTEXT.md)

Decisions D72-01..12 are binding (read at 72-CONTEXT.md; summarised faithfully, the planner must re-read the file for verbatim text):

- D72-01: the second-run record is a fixed repo path (e.g. `.planning/v6.7-RISKMVP-CONSUMPTION.json`), published once, never overwritten. Fetch and run service both check it. The store-root ledger (D44-04) is unchanged.
- D72-02: the run service writes the record at its consumption point (D44-02), after the input checks and before it reads target material.
- D72-03: the fetch may be repeated until the run starts, and is refused once the record exists.
- D72-04: both are also refused when the v6.7 milestone audit file exists at `.planning/` or `.planning/milestones/` (D31-02 pattern, no clock).
- Agent pick: exact path, fields, reason codes are the planner's, following `demo1b_run.py` (mkstemp, fsync, os.link; refused whether or not committed; close markers checked first). A sweep like `test_no_test_writes_the_real_consumption_record` must cover the v6.7 path.
- D72-05: authorization id `RSA-V67-RISKMVP-42AA362C`.
- D72-06: copy the v6.6 request values (commit 42aa362c76980a934fbaa470e603b48c7ef4b0b7, 21 controls, EMS pin 1544dc19ba235d732c832d1651895550ed5a265d, authority blob e8637ed0aa94f616be1edcb96edb65a4d5a6843e, profile digest 7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c, target https://github.com/oscarmackjr-twg/RiskMVP). A committed test recomputes the digest, checks the EMS pin against the run service's pin, 21 controls, and validates both drafts against their schemas. Any mismatch is a STOP.
- D72-07: amendment draft, RUN_PACKAGE.md, WALKTHROUGH.md describe the record (path, when written, both refusals, fetch repeatable until the run starts, record committed in Phase 74). All slots stay unfilled. The "added in Phase 72" sentence in RUN_PACKAGE.md § Files is updated.
- D72-08: fix CR71-WR-03/04/05/07, each with a named test and load-bearing leg. IN-01..05, IN-07, IN-08 asked one at a time as fix/carry/close. A fix that leaves the seam or touches a byte-pinned file is also asked (WR-07 is in tests/test_ems_v2_output_regen.py).
- D72-09 (IN-06 ruled): the overlap refusal moves into one shared guard used by main(), run(), replay(), with a test per entry.
- D72-10: every fix lands before the suite. D72-11: order is code and package plans, review and gap fixes, then the suite plan last.
- D72-12: any unnamed outcome change is ruled per test. Only touched shards re-run.

### Claude's Discretion
Record path, fields, reason codes, where the shared check lives, test names.

### Deferred Ideas (OUT OF SCOPE)
Gates (RGATE-01..03), CLAUDE.md amendment append (RAMD-01), the run (RRUN-01) and RREC-02 are Phases 73-74.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| RPKG-01 | Amended package: request, RSA- draft, `!` commands, amendment draft, walkthrough; nothing applied, no slot filled | § RPKG-01 design |
| RREC-01 | Fetch and run start refused once a v6.7 consumption record exists; named test; record written when the run starts | § RREC-01 design, Open Questions 1-3 |
| RREG-01 | Full six-shard suite once, after fixes, ground truth pre-registered, unnamed flips ruled | § RREG-01 design |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- Threat-model rule: every `mitigate` row names an executable check (test function, schema constraint, command) or is `accept` with rationale; a gate a plan describes must be created by a task in the same plan; human checkpoints are never agent-satisfied or auto-approved.
- Python only as `./.venv/Scripts/python.exe`; never bare python. Never `git clean/reset/stash/checkout --`; never `ruff check --fix` or repo-wide ruff; lint only edited files.
- No live run, fetch, network, result persistence, push, merge, dispatch in this phase. Every success criterion must be fixture/inspection checkable. (The v4.1 amendment is for v4.1 only.)
- Memory-derived guard facts: guard hook denies `--basetemp`, concurrent pytest, `merge-base`, state/roadmap SDK helpers; background any pytest over ~1 min; `.gitignore`, CLAUDE.md, first 8091 CLAUDE.md bytes, v6.6 gate records are never edited; CLAUDE.md is in no Phase 72 seam.

## Summary

Phase 72 has three deliverables on top of a fixed baseline (the v6.6 final suite, 69-COMPARE.md, FROZEN f82ae03ab0: 10 failed, 9524 passed, 1 skipped). The package work (RPKG-01) is low risk: two JSON drafts copied from the v66 drafts with a new id, three doc edits and extra checks inside `tests/test_v67_run_package.py`. The suite work (RREG-01) is a procedural repeat of 69-11 over six serial background shards with a pre-registered expected set. The risky work is RREC-01: the run service entry is a closed, gated module (no os/io/tempfile/shutil, no clock, no env, import allowlist of exactly 8 modules) and the crash matrix asserts that the case repository tree changes only by entitled files. A new repo-level write inside the run service at the D44-02 point therefore very likely turns regen byte-pinned tests red (crash matrix and neighbours). This was NOT measured; the plan must open with a prototype-and-measure task, and the developer must rule if any byte-pinned test needs an edit.

The CR71 carry-over: WR-03/04/05 reviews' fixes are valid at HEAD and in-seam (test_demo1a_profile_boundaries.py). WR-07's suggested fix is WRONG as stated (measured: no ruling section names its commit short hash; R67-03's section names neither file name nor path), and the harness file is outside the proposed seam. IN items are classified below.

**Primary recommendation:** Seam as drafted below (proven: `check_rule` returns `[]`, self-test 70/70 on a scratch rule copy); put the shared refusal check and the repo-record write in `run_service_store.py` (appended after line 904, separate from `_publish_exclusive`) and the fetch's own check in `riskmvp_fetch.py`; make plan 1 a measure-first prototype that decides, with a developer ruling, how the crash-matrix tree gate is satisfied.

## Architectural Responsibility Map

| Capability | Primary | Secondary | Rationale |
|---|---|---|---|
| Record refusal (run side) | `run_service_entry.main()/run()` maps codes | `run_service_store` holds existence check and write | Entry cannot import os/tempfile; store is the only writer in the closure |
| Record refusal (fetch side) | `riskmvp_fetch._output_problem`-style pre-check | module-level path constants redirected by test fixture | Fetch cannot be imported by entry (urllib) |
| Close-marker refusal | same two modules, checked before the record | - | D72-04 / D31-02 pattern, no clock |
| Consumption sweep | new `tests/test_v67_consumption_record.py` | - | Mirrors v4.1 sweep for the v6.7 path |
| Package drafts and proof | `docs/v67_run_package/*` + `tests/test_v67_run_package.py` | schemas read-only | v66 pattern |
| Suite | shard runner, classifier in `.planning/` | `tests/suite_shards.json` | 69-11 procedure |

## Standard Stack

Stdlib only plus the repo's existing pytest, jsonschema (`Draft202012Validator`, already used by test_v66_run_package.py). **No package installs.**

## Package Legitimacy Audit

Not applicable: no external package is installed or recommended. slopcheck not run. **Packages removed:** none. **Flagged:** none.

## Architecture Patterns

### Flow (RREC-01)

```
developer `! fetch`  -> riskmvp_fetch.main
   -> [close marker present?] -> refuse FETCH_AUTHORIZATION_EXPIRED (exit 3)
   -> [record exists?]        -> refuse FETCH_CONSUMPTION_RECORD_EXISTS (exit 3)
   -> existing _output_problem checks -> fetch (repeatable until run starts)
developer `! run`    -> run_service_entry.main
   -> parse, absolute, overlap guard (shared, D72-09)
   -> [close marker] -> SVC_AUTHORIZATION_EXPIRED   (envelope-only, exit 35 group)
   -> [record exists] -> SVC_CONSUMPTION_RECORD_EXISTS
   -> input checks ... -> _run_opened consumption point (:1666)
        -> store.publish_repo_consumption_record (mkstemp/os.write/fsync/os.link) BEFORE store.publish_consumption
        -> target material read
```

### Recommended structure
No new `src/hayes_verify/run_service_*.py` module (crash matrix pins four module-name lists; the dispatch check forbids it). Additions: functions appended to `run_service_store.py` after line 904 (the store gate pins sites at 167/200/317 by line, so never insert before 317); constants and a pre-check in `riskmvp_fetch.py`; entry maps codes in `exit_code_of` (:1926).

### Anti-patterns
- Routing the repo record through `_publish_exclusive` (:383): changes the derived write set and breaks `test_every_write_boundary_has_two_rows`.
- `os.fdopen`, `write_text`, `replace`, `rename` in the store (banned; use `os.write(fd, ...)`, `os.fsync`, `os.close`, `os.link`, `os.unlink` only).
- Naming `demo1b_run`, using `sys.modules`/`globals`/`importlib`/`exec`/`eval`/`__import__` in any new test file naming it; binding `monkeypatch` other than as a parameter (use `with pytest.MonkeyPatch.context() as patch`); writing the literal fragments `"CONSUMPTION"+".json"` or `"AUDIT"+".md"` as one string constant outside the two home files (build names from fragments, precedent tests/test_demo3_debt_pins.py:277).

## Don't Hand-Roll

| Problem | Use Instead | Why |
|---|---|---|
| Atomic exclusive publish | mkstemp + os.write + fsync + os.link pattern as `demo1b_run.write_consumption_record` | link fails on existing file; no overwrite |
| Canonical JSON | sorted keys, indent 2, trailing LF as `record_bytes` | byte-stable |
| Schema validation | `Draft202012Validator` as in test_v66_run_package.py | existing pattern |

## RREC-01 design

**Path.** `.planning/v6.7-RISKMVP-CONSUMPTION.json` (contains `CONSUMPTION.json` as a suffix, so tests must build it from fragments; alternative `v6.7-RISKMVP-RUN-RECORD.json` avoids rule (q) entirely. Recommend keeping the ruled-example name and building it from fragments [agent pick; Open Question 5]).
**Close markers** (convention measured: v4.1-v6.6 audits live at `.planning/v<N>-MILESTONE-AUDIT.md`; v1.0/v2.0/v2.1 are archived under `.planning/milestones/`): `.planning/v6.7-MILESTONE-AUDIT.md` and `.planning/milestones/v6.7-MILESTONE-AUDIT.md`. Checked first, with `exists() or is_symlink()`.
**Fields** (canonical JSON): `record_kind` (`V67_RISKMVP_CONSUMPTION`), `schema_version` 1, `authorization_id`, `run_id`, `target` {repository, commit_sha}, `profile_digest`, `started_point`. No `started_at_utc`: the entry reads no clock (docstring and gate), a deliberate departure from demo1b_run [ASSUMED acceptable; Open Question 5]. No absolute paths (would leak the machine).
**Reason codes:** entry `SVC_AUTHORIZATION_EXPIRED`, `SVC_CONSUMPTION_RECORD_EXISTS` (envelope-only, added to the exit-35 tuple in `exit_code_of`); write failure maps to existing store codes (exit 33). Fetch: `FETCH_AUTHORIZATION_EXPIRED`, `FETCH_CONSUMPTION_RECORD_EXISTS` (exit 3, via `FetchRefusedError`). Check pinned code-list tests (grep `SVC_STORE_RETAINED_OVERLAP` and `FETCH_OUTPUT_EXISTS` in tests) before finalising; Phase 71 added the overlap code the same way and is the precedent.
**Fetch redirect.** Every `main()` call in tests/test_riskmvp_fetch.py goes through the `recorded_fetch` fixture; the fixture must redirect the fetch's module-level record and marker path constants to tmp, else every fetch test reds once the real record or the v6.7 audit exists. The fetch derives the repo root from its own module location (no repository-root argument).
**Run-side path.** Derived from the `--repository-root` argument (not `__file__`); a repository copy therefore evades the check (accept, T-72-05).

**Measured/unmeasured hazards.**
1. Crash matrix: `FAULT_TREE_ENTITLEMENT` (:4837), `_tree_change_problems` (:4861), `CASE_TREE_FILES/DIRECTORIES` (:5504-5519 include `.planning/`), `PRISTINE_CASE_TREE` (:5522) assert unentitled tree changes. Every `_case(tmp_path)` repo carries an empty `.planning/`, so a new record file there is an unentitled change. Affected candidates (all regen byte-pinned; editing each is RULING-NEEDED): crash_matrix, entry, command, and any test asserting the case tree. Not measured; first task of the plan must prototype in a scratch copy (a scratch copy method works: copy src/tests/docs/schemas/contracts/examples, add `pythonpath = ["src"]` to a pyproject copy; baseline entry-gates run 19 passed).
2. Options to rule if red: (A) edit the byte-pinned tests via `ADMISSION_CHAIN` rows (ruled per file); (B) write the record from `main()` before `run()` (still before target reads, but moves the "consumption point" of D72-02 and needs a ruling); (C) skip the write when the record directory is absent (environment-dependent; NOT recommended).
3. Duplicate/resume paths answered from stored files must still work after the record exists, else an interrupted run can never be sealed: the refusal belongs only on the start path (Open Question 2).
4. Gates: entry gates require the first-party import set to be exactly 8 modules (no new import in entry), no os/tempfile/shutil/io imports, no location names, handler profile {exception 5, base 0, bare 0}, exit values disjoint; store gates allowlist os.{unlink,path,link,lstat,fsync,close,write}, tempfile.mkstemp, pathlib.Path, store imports exactly chain/lifecycle/request. `STORE_ROOT_UNDER_PLANNING` exists: the store deliberately never writes under `.planning/`; confirm the new function does not trip it (Open Question 6).
5. `test_every_swept_src_file_matches_its_head_blob` (:8802) needs src edits committed before it runs.

**Sweep mirror.** New `tests/test_v67_consumption_record.py`: (a) no test file contains the real v6.7 record/marker names or the real-path constants; (b) a load-bearing leg per rule: plant the name, assert refusal, disarm in memory, assert pass, restore; (c) record published once (second link refused); (d) close marker beats record; (e) fetch refuses on record; (f) run service refuses on record and writes it at the consumption point exactly once, using tmp repository roots only. It must not name `demo1b_run` or the decision reader, and must sit in `suite_shards.json`.

## RPKG-01 design

- `RUN_REQUEST_DRAFT.json`: copy `docs/v66_run_package/RUN_REQUEST_DRAFT.json`, id `RSA-V67-RISKMVP-42AA362C`. `RUN_AUTHORIZATION_DRAFT.json`: copy, same id, `window_start_utc`/`window_end_utc` omitted (invalid under the byte-pinned auth schema, valid under the in-memory derived schema with those two dropped from `required`, exactly as test_v66_run_package.py's `derived_schema` / `authorization_problems`; auth schema sha256 670167991158243971f36185bebf024b16d32f3155b5c83cf427fc1d16ff946e).
- HEAD-proof test in `tests/test_v67_run_package.py`: recompute digest from `request_contract` constants (`APPROVED_PROFILE_DIGEST`, `EMS_PIN_2_0_3`, `APPROVED_CONTROL_IDS`, `fetch.COMMIT_SHA`) and compare to the draft; 21 controls; schema validation; owner/window slots unfilled; `RSA-` absent from the amendment draft (existing assertion), exactly 2 `! ` lines in RUN_PACKAGE.md (existing), placeholder counts (1,1,1) (existing).
- Docs: RUN_PACKAGE.md § Files ("not in this directory yet ... Phase 72") and WALKTHROUGH.md step 3 ("both drafts are added ... in Phase 72") updated; add record path, when written, both refusals, fetch repeatable until the run starts, record committed in Phase 74. Keep ASCII, no ISO dates in the amendment draft (`instant_problems`), keep the required sentences (`PATH_SPELLING_SENTENCE`, `CWD_SENTENCE`, `R69_01_SENTENCE`, synthetic label) and forbid `<ABS NEW DIR>` and "past byte". Amendment draft must still extend the 8091-byte base (`test_head_claude_md_is_the_8091_byte_base`). CLAUDE.md is never edited. `docs/v66_run_package/**` and `tests/test_v66_run_package.py` stay byte-unchanged. No byte-pin test over `docs/v67_run_package` found beyond test_v67_run_package.py itself [grep by planner to confirm].

## RREG-01 design

Procedure from 69-11-PLAN.md / 69-COMPARE.md: pre-register an expected-set file (format of `69-WREG-EXPECTED.txt`: header `#` lines then PRIOR/ACCEPTED/NAMED/GONE entries plus COLLECTED and WHOLE) and commit it BEFORE shard 1; then six serial background shards: `./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 -p tests.aa4_suite_netblock --junitxml=<out> <shard files>`, unpiped, exit code to `.exit` files (never judge from a piped command); Kernel-Power 506/507 read per shard; classifier `69-WREG-CLASSIFY.py.txt` (`--baseline --expected --shards --shard-kp --collected`) against the 69-WREG-FINAL.txt base (9535 nodes); 66-04 judge (sha256 21a96e1e...0b84) with the 67-12 merge. Exactly one pytest at a time (check `ps -W | grep -i venv | grep -ic "pytho[n]"`). Baseline ruled reds: `.planning/v6.6-RULED-REDS.json`.
Nodes the expected set must name: R71-E1 (`tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`, expected red), the three Phase 71 renames (71-04, 71-06), the 8 D70-01 re-pinned tests (must be green), every new Phase 70-72 node, and any new Phase 72 node.
`tests/suite_shards.json` HEAD: unsharded 9672; shards 57/1534/1663/1498/1310/3610 (files 1/47/61/49/50/101). Update (count per touched file via collect-only, one plan, one commit) when new tests are added; pinned by `test_suite_shard_partition.py` (every test file in exactly one shard, counts sum, AST floor, 3600 s ceiling) and `test_suite_shard_six_measurement.py`. Shard-6 seconds is a data-only commit after the run. Shard 6 is already at 3610 vs a 3600 ceiling reference: planner must re-read the partition test before adding tests to shard 6 [VERIFY].

## Per-item classification (CR71 carry-over)

| Item | HEAD location | Review fix | Verdict | In seam? | Ruling |
|---|---|---|---|---|---|
| WR-03 | tests/test_demo1a_profile_boundaries.py:1211-1258 `reader_import_problems` only sees Name `__import__`/`import_module` or `importlib.import_module` with a string-constant first arg | flag any dynamic-import call regardless of argument; plants for `"ems_v2_" + "decision_reader"` and aliased importlib | VALID | yes | no |
| WR-04 | :1156-1164 `decision_reader_collection_names` has no import-alias branch (the sibling `_assigns_an_outcome` :619-622 has it) | add Import/ImportFrom alias branch; aliased plant in `test_the_decision_reader_outcome_pin_is_load_bearing` (:1187) | VALID | yes | no |
| WR-05 | :525-554 `_tracked_module_names` reads HEAD tree; measured: untracked working-tree module `evaluator_registry.py` exists and is invisible (it holds no outcome token) | add untracked-module assertion | VALID with caution: do NOT assert over real untracked files (protected worktree, would be environment-dependent); add an in-memory leg proving an untracked outcome-bearing module is surfaced by a second population | yes | no (agent pick on the in-memory form) |
| WR-07 | tests/test_ems_v2_output_regen.py:184-202, :1392-1399 `_is_ruling_heading`, :1430-1462 `admission_chain` | require ruling section to name `commit[:10]` and `Path(path).name` | WRONG as stated: probe measured short hash named in 0/3 sections, file name in 2/3, R67-03 names neither name nor path. Replacement that holds for all 3 rows: the commit's subject (`git log -1 --format=%s`) names the ruling id (verified: edc3132a4c "R65-01", 7b4c3b05ab "R65.1-E4", 2df4ee02fc "R67-03") and the commit changes the row's path | harness file NOT in Phase 72 seam draft | RULING-NEEDED (seam add; harness is the byte-pin tooling) |
| IN-01 | entry control-id exact-str clause (~run_service_entry.py:621) / test_run_service_applicability_pin.py:1426 | add `control_id_type` leg with `_LiarEqStr` | valid | yes | no; recommend FIX |
| IN-02 | tests/test_v61_closing_packet.py:71-82; test_v66_gate_records.py:190-197, 324-339 re-state own construction | derive expectation independently | valid | yes | recommend FIX |
| IN-03 | tests/test_v67_repin.py dead `digest` param, P6 not section-scoped | remove param, scope P6 | valid | yes | recommend FIX |
| IN-04 | tests/test_ems_v2_output_regen.py:2669-2690 (entries but not questions/containers) | extend | byte-pin harness, outside seam | RULING-NEEDED; recommend CARRY with WR-07 decision |
| IN-05 | run_service_entry.py `path_key` :995-998 uses `.lower()` | NTFS fold is upper-case: use `.upper()` plus a table row/test | valid, in-seam (entry); behaviour change only for non-ASCII case folding | recommend FIX |
| IN-06 | ruled D72-09 | shared overlap guard in main(), run(), replay(); a test per entry | open design: replay is read-only, return `(REPLAY_RECORDS_UNREADABLE,)` or raise; a new REPLAY_* code risks pinned replay tests | Open Question 4 |
| IN-07 | tests/test_v66_gate_records.py:318-323; test_v67_gate_records.py:204-207 compare raw bytes to blobs, line-ending sensitive | normalise or compare blob ids only | valid | yes | recommend CLOSE-as-accept (blob-id comparison already present at :312-317; bytes comparison is the intended pin under autocrlf) unless developer prefers FIX |
| IN-08 | tests/test_v66_gate_records.py:6-7 broken docstring wrap | rewrap | valid, trivial (verified broken: `form:` split onto its own line) | yes | recommend FIX |

IN-01..05, 07, 08 are asked fix/carry/close one at a time (D72-08); recommendations above are agent picks, not rulings. RULING-NEEDED set: WR-07, IN-04, plus any regen-candidate test edit RREC-01 needs, plus the seam line additions for them.

## Phase 72 seam proposal (R70-01)

Proven on a scratch copy of the real rule bytes (12530 B, first 11827 B pinned) plus the append (scratch 13352 B), real rule file untouched: `check_rule(scratch) -> []`; self-test `SELF-TEST 70/70`, `COVERAGE OK`.

```
## Seam -- Phase 72
- existing: `src/hayes_verify/run_service_entry.py`, `src/hayes_verify/run_service_store.py`, `src/hayes_verify/riskmvp_fetch.py`, `tests/test_riskmvp_fetch.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_v66_gate_records.py`, `tests/test_v61_closing_packet.py`, `tests/test_v67_repin.py`, `tests/test_run_service_applicability_pin.py`, `tests/test_run_service_entry_gates.py`, `tests/test_run_service_store_gates.py`, `tests/suite_shards.json`
- new: `tests/test_v67_gate_records.py`, `tests/test_v67_run_package.py`, `tests/test_v67_consumption_record.py`, `docs/v67_run_package/RUN_PACKAGE.md`, `docs/v67_run_package/WALKTHROUGH.md`, `docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md`, `docs/v67_run_package/RUN_REQUEST_DRAFT.json`, `docs/v67_run_package/RUN_AUTHORIZATION_DRAFT.json`
```

Notes: (1) mirrors Phase 71's convention of listing files absent at base e1d67fed21 on `new`. (2) Deliberately EXCLUDED, each needing a ruling and a seam amendment if used: `tests/test_ems_v2_output_regen.py` (WR-07/IN-04), the 17 `tests/test_run_service_*.py` regen candidates and the two goldens and `tests/test_v62_closing_packet.py` (any RREC-01 crash-matrix fallout), `tests/test_v67_gate_records.py` is listed on `new` as in Phase 71. (3) Never edited and absent from the seam: CLAUDE.md, `.gitignore`, `pyproject.toml`, `docs/v66_run_package/**`, `tests/test_v66_run_package.py`, the five R70-03 frozen modules, `demo1a_*/demo1b_*`, `scripts/`. (4) No new `run_service_*` module. (5) The seam is appended by ruling before the first plan; the plans' `files_modified` must stay inside it (the dispatch check enforces this per plan).

## Pinned tests a change could turn red

| Change | Test at risk |
|---|---|
| repo-record write in a tmp case repo | crash matrix tree gate (`_tree_change_problems`, `PRISTINE_CASE_TREE`), possibly entry/command tests (regen candidates) |
| new `run_service_*` module | four crash-matrix module name lists (avoid) |
| new publish through `_publish_exclusive` | `test_every_write_boundary_has_two_rows` (avoid) |
| insertion before store line 317 or entry gate-pinned sites | store/entry gate line pins (append after 904) |
| new test file | `suite_shards.json` completeness/partition tests; line-length gate (<=100, ASCII, no tabs); `test_no_other_test_module_names_the_decision_reader`; Phase 15 discovery tokens (`applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`) via tests/test_demo0_*.py |
| any test naming real record/marker | the v4.1 sweep rules (a), (l), (q), (u), (w), (x) and the new mirror |
| src edit uncommitted | `test_every_swept_src_file_matches_its_head_blob` |
| fetch tests without redirect | all of tests/test_riskmvp_fetch.py once real record/marker exists |

## Common Pitfalls

1. Prototyping against the real `.planning/`: tests write to tmp repo roots only; never create the real record or marker (also forbidden by scope).
2. A refusal on the start path that also blocks duplicate/resume answers from stored files.
3. Close-marker refusal checked after the record (must be first).
4. Hardcoding RESEARCH/plan line numbers into plan tasks (memory): keep planning-doc edits line-neutral.
5. Piped pytest exit codes; executors reaching for `git checkout --`; scratch files escaping tracked-only baselines (compare full porcelain count, 266 expected).
6. Subset verification hiding mutation-kill regressions: run the consumption sweep and entry/store gates in every plan that touches src or tests.

## Code Examples

Pattern source: `src/hayes_verify/demo1b_run.py` `require_authorization_unconsumed` (markers first, then record) and `write_consumption_record` (mkstemp, write, fsync, `os.link`; FileExistsError -> already-exists code, other errors -> write-failed). In the store, replace `os.fdopen` with `os.write(fd, data)` then `os.fsync(fd)` and `os.close(fd)` (allowlist).

## Environment Availability

| Dependency | Available | Note |
|---|---|---|
| `./.venv/Scripts/python.exe` | yes | editable install points at real src, so scratch copies need `pythonpath = ["src"]` |
| network / git remote | not used | fixture-only |
| pytest concurrency | one at a time | check with the `ps -W` command |

## Validation Architecture

### Test Framework
| Property | Value |
|---|---|
| Framework | pytest via `./.venv/Scripts/python.exe -m pytest` |
| Config | `pyproject.toml` (`testpaths = ["tests"]`, addopts basetemp already set; never pass `--basetemp`) |
| Quick run | `./.venv/Scripts/python.exe -m pytest -q tests/test_v67_consumption_record.py tests/test_v67_run_package.py` |
| Full suite | six serial shards per 69-11 (hours; background only) |

### Phase Requirements -> Test Map
| Req | Behavior | Type | Command | Exists |
|---|---|---|---|---|
| RREC-01 | fetch refused when record exists | unit | `pytest -q tests/test_v67_consumption_record.py -k fetch_refuses` | Wave 0 |
| RREC-01 | run refused when record or close marker exists, marker first | unit | `-k run_refuses` | Wave 0 |
| RREC-01 | record written once at D44-02 point, before ledger | unit | `-k record_written_once` | Wave 0 |
| RREC-01 | sweep forbids real path in tests | sweep | `-k no_test_writes_real_v67_record` | Wave 0 |
| RPKG-01 | drafts equal v66 values with new id; digest recomputed; schemas | unit | `tests/test_v67_run_package.py -k drafts` | extend |
| RPKG-01 | slots unfilled | unit | same | extend |
| D72-09 | overlap guard in main, run, replay | unit | one test per entry | Wave 0 |
| WR-03/04/05 | named plants with disarm legs (in-memory) | unit | `tests/test_demo1a_profile_boundaries.py` | extend |
| RREG-01 | classifier verdict over six shards equals pre-registered set | manual-run + record | classifier command | Wave 0 (expected-set file) |

### Sampling
Per task: the touched file plus the consumption sweep and entry/store gates (one pytest at a time). Per wave: all tests listed above. Phase gate: the one full suite, last (D72-11), after the review round.

### Wave 0 Gaps
- [ ] `tests/test_v67_consumption_record.py`; [ ] prototype measurement of the crash-matrix/entry/command red set; [ ] expected-set pre-registration file; [ ] `recorded_fetch` redirect for the new constants.

## Security Domain

| ASVS | Applies | Control |
|---|---|---|
| V5 input validation | yes | JSON schemas, exact-type checks, absolute-path checks |
| V6 cryptography | yes (digests only) | recompute sha256 from constants, never hand-write |
| V2/V3/V4 | no | no auth/session in scope |

### Threat model inputs (every mitigate row names an enforcing check; checks to be created by the named plan task)

| ID | Threat (STRIDE) | Disposition | Mitigation / enforcing check |
|---|---|---|---|
| T-72-01 | Repudiation: second run after consumption | mitigate | `test_run_refuses_when_the_record_exists` and `test_fetch_refuses_when_the_record_exists` (created in the RREC-01 test task) |
| T-72-02 | Tampering: refusal disarmed silently | mitigate | in-memory load-bearing leg `test_<rule>_is_load_bearing` per refusal (disarm, assert red, restore) |
| T-72-03 | Tampering: a test writes the real record/marker | mitigate | `test_no_test_writes_the_real_v67_record` sweep (new) over every test file |
| T-72-04 | Tampering: close marker ignored | mitigate | `test_close_marker_is_checked_before_the_record` |
| T-72-05 | Spoofing: repository copy evades the repo-derived path | accept | the run service takes the repository root from its caller by design; developer starts the run (Q4) |
| T-72-06 | Tampering: slot filled by an agent | mitigate | `test_run_authorization_draft_slots_are_unfilled` (v66-style derived-schema assertion) |
| T-72-07 | Tampering: drafts drift from HEAD pins | mitigate | `test_drafts_equal_head_pins` (digest recomputed, EMS pin, 21 controls) |
| T-72-08 | Elevation: v66 package or CLAUDE.md edited | mitigate | `git diff --quiet -- docs/v66_run_package tests/test_v66_run_package.py CLAUDE.md` exits 0 (named command in the verify of the package plan) and the dispatch check `PROBLEMS 0` |
| T-72-09 | Info disclosure: record leaks absolute paths | mitigate | `test_record_holds_no_absolute_path` |
| T-72-10 | Tampering: unnamed outcome change in the suite | mitigate | classifier `FINDINGS` must equal the pre-registered set; each unnamed flip is a STOP |
| T-72-11 | Tampering: human gate auto-satisfied | n/a to this phase (gates are Phase 73) | - |

Audit rule (memory): parse the LAST `<threat_model>` block and assert the row count; exclude the threat block when scanning for named checks.

## Assumptions Log

| # | Claim | Section | Risk if wrong |
|---|---|---|---|
| A1 | No `started_at_utc` field because the entry reads no clock | RREC design | developer may want a time field; would need a clock-free alternative |
| A2 | Store is the right home for the shared check/write | RREC design | `STORE_ROOT_UNDER_PLANNING` gate may refuse; seam may need amending |
| A3 | Crash matrix and neighbours turn red from the repo write | RREC design | unmeasured; could be fewer or more files |
| A4 | Record filename built from fragments (keeps ruled example name) | RREC design | alternative name removes rule (q) friction |
| A5 | No byte-pin over docs/v67_run_package | RPKG | a pin test would need the files' bytes |
| A6 | IN recommendations (fix 01/02/03/05/08, carry 04, close 07) | classification | developer asks one at a time |
| A7 | Shard 6 at 3610 s vs ceiling 3600 | RREG | partition test details to re-read |

## Open Questions

1. **RREC-01 write point and crash-matrix fallout (RULING-NEEDED).** Prototype in a scratch copy first; if crash_matrix/entry/command go red, the developer rules A (edit byte-pinned tests via chain rows), B (write from main() before run(), moving the D72-02 point) or C. Recommendation: measure, then ask; prefer B only if A touches more than a few files.
2. Should the start-path refusal exempt duplicate/resume answered from stored files? Recommend yes, apply only when no manifest exists for the run.
3. Does the run service refuse before or after the `SVC_STORE_RETAINED_OVERLAP` guard? Recommend after, before any file read.
4. IN-06: replay is read-only; what does it return on overlap (new REPLAY_* code vs reuse)? Check pinned replay tests before choosing.
5. Record name and fields (clock-free; fragment-built name).
6. Does the store gate `STORE_ROOT_UNDER_PLANNING` permit a function writing under `<repo>/.planning/`? Check test_run_service_store_gates.py before coding.
7. WR-07 replacement design and seam amendment (ruling).
8. Shard-6 ceiling vs new tests (see A7).

## Sources

Primary (read in this session): 72-CONTEXT.md, CLAUDE.md, `.planning/v6.7-DISPATCH-RULE.md` and `-CHECK.py.txt` (run), 71-REVIEW.md, 71-RULINGS-EXECUTE.md, 71-RESEARCH.md, 69-COMPARE.md, 69-11-PLAN.md, `src/hayes_verify/{demo1b_run,run_service_entry,run_service_store,riskmvp_fetch}.py`, `tests/{test_demo1b_consumption_record,test_run_service_entry_gates,test_run_service_store_gates,test_run_service_crash_matrix,test_run_service_entry,test_ems_v2_output_regen,test_riskmvp_fetch,test_v66_run_package,test_v67_run_package,test_v66_gate_records,test_v67_gate_records,test_demo1a_profile_boundaries}.py`, docs/v66 and v67 package files, `tests/suite_shards.json`. All HIGH confidence for what they state; claims about red tests from the new write are LOW (unmeasured).

## Metadata

**Confidence:** seam HIGH (check run); classification MEDIUM-HIGH (HEAD re-read); RREC-01 design MEDIUM (placement unmeasured); RREG-01 MEDIUM (procedure read, not re-run).
**Research date:** 2026-12-04. **Valid until:** until Phase 72 plans freeze (HEAD 923aa9ece8).
