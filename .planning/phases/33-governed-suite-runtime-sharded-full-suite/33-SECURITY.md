---
phase: 33
slug: governed-suite-runtime-sharded-full-suite
status: verified
threats_total: 34
threats_closed: 34
threats_open: 0
asvs_level: 1
register_authored_at_plan_time: true
created: 2026-10-04
---

# Phase 33 - Security

> Per-phase security contract: threat register, accepted risks, and audit trail.
> Register authored at plan time (last `<threat_model>` block of 33-01, 33-02, 33-03 PLAN.md; 15 + 7 + 12 = 34 rows, 19 unique ids). Every row verified individually.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| manifest and run output into script and tests | parsed inputs; malformed line or stale number must fail loudly | node ids, counts, seconds |
| documents into the doc-gate test | commands an agent will copy and run | shell commands |
| executor into the protected worktree | banned git verbs, scratch files, config edits | file changes |
| baseline output / junit into `assign` (33-02) | parsed measurement; truncated output refused | run text |
| developer terminal into the record (D33-02) | human-run step the agent must not author | checkpoint outcome |
| shard/baseline outputs into `compare` and manifest (33-03) | measurement parsed into a committed contract | ids, counts |
| scratchpad outputs into committed records | must not carry credential-shaped content | text |

---

## Threat Register

Evidence key. Tests live in `tests/test_suite_shard_partition.py` (TSP) unless noted; each exists exactly once (Grep `def <name>`). Re-run in this audit: TSP `11 passed in 0.83s`. REDs: `33-RED-OBSERVATIONS.md` (LEDGER). Run commands: `.planning/suite-runtime/SUITE-SHARD-RUN-RECORD.md` (RECORD), 33-0N-SUMMARY.md, orchestrator notes. Re-measured now by the auditor: `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` EXIT=0; `git diff --quiet 92f3cde3df HEAD -- ...same paths` EXIT=0; conftest/init `ls|grep -vc` prints 0; porcelain 265; `src tests` diff EXIT=0; `scripts/` diff sha256 equals the pinned `45de1ecf...6e3b`; manifest `measured` is True.

### Plan 33-01 (15 rows)

| Threat ID | Category | Component | Disposition | Mitigation (verified evidence) | Status |
|-----------|----------|-----------|-------------|--------------------------------|--------|
| T-33-01 | Tampering | test file in no shard | mitigate | `test_every_test_file_is_assigned_to_exactly_one_shard` (TSP:338) and `test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file` (TSP:351) exist once; RED 2 (file dropped from manifest), RED 3a/3b (disarm) in LEDGER | closed |
| T-33-02 | Tampering | manifest lists missing/repeated/unsorted file | mitigate | same two tests (TSP:338, 351); RED 2, 3a, 3b (in-shard repeat disarm) in LEDGER; GREEN `11 passed` | closed |
| T-33-03 | Tampering | disk rule narrower than pytest | mitigate | `test_the_discovery_rule_matches_the_pytest_configuration` (TSP:368); RED 4 (walk made non-recursive) in LEDGER | closed |
| T-33-04 | Denial of service | shard over 60 min after later growth | mitigate | `test_every_measured_shard_is_under_the_sixty_minute_ceiling` (TSP:407); RED 6 (`<` to `<=` on 3600) in LEDGER; phase-close `measured is True` command EXIT=0 in RECORD and re-run here (True). Stated limit (judged on last measurement) documented in RECORD | closed |
| T-33-05 | Repudiation | equality claimed on counts alone | mitigate | `compare` (scripts/suite_shard_tools.py:171) and `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id` (TSP:419); RED 7 in LEDGER; real comparison `PROBLEMS 0` in RECORD and compare.out | closed |
| T-33-06 | Tampering | cut-off output read as result | mitigate | `parse_run_output` (script:121) raises at :126/:144; `test_the_summary_parser_refuses_a_cut_off_run_and_an_unparseable_line` (TSP:440); RED 8 in LEDGER | closed |
| T-33-07 | Tampering | recorded collected counts stale | mitigate | `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` (TSP:392), `test_the_collection_partition_check_reports_an_overlap_and_a_gap` (TSP:454); RED 5 and RED 9 in LEDGER; `collect-check` `PROBLEMS 0`, 4995 in RECORD. Limit (stale count above floor caught only by collect-check) stated in RECORD | closed |
| T-33-08 | Tampering | pytest config edited for speed | mitigate | `test_pytest_configuration_is_unmodified_and_declares_no_addopts_change` (tests/test_aa4_suite_lint.py:208), `test_pyproject_toml_is_byte_identical_to_its_v3_0_blob` (tests/test_demo1a_phase27_governance.py:278); both files in the 12-file governance run (LEDGER Task 4; only the known reconciliation failure); `git diff --quiet -- pyproject.toml` EXIT=0 (re-run here) | closed |
| T-33-09 | Tampering | production code changed | mitigate | `git diff --quiet -- src schemas contracts` EXIT=0 after each commit, recorded (33-01-SUMMARY:65, LEDGER baseline-ready record); re-run here EXIT=0 | closed |
| T-33-11 | Tampering | shard command carries selection flag | mitigate | `test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags` (TSP:487); RED 11 (planted `-k`) in LEDGER; basetemp/bare-interpreter doc greps 0 (LEDGER Task 1) | closed |
| T-33-12 | Elevation of privilege | bare `python` in procedure/template (T-1-28) | mitigate | same test (TSP:487), planted bare-python control, covers both documents; RED 11 in LEDGER | closed |
| T-33-13 | Information disclosure | credential-shaped text in new files | mitigate | `test_no_real_credential_or_key_material_in_the_repository` (tests/test_aa4_suite_credential_sweep.py:351) in the Task 4 governance run (no failure, LEDGER) and again after S (RECORD) | closed |
| T-33-14 | Tampering | line-length / network pins | mitigate | `test_no_tracked_python_file_carries_an_over_length_line` (tests/test_lint_line_length_regression.py:555), `test_the_gate_surface_and_the_ruff_config_reach_agree` (:744), `test_suite_wide_network_capable_imports_are_confined` (tests/test_aa4_suite_offline.py:559); governance run no failure; `ruff check` on both new .py files `All checks passed!` and `LONG []` (LEDGER) | closed |
| T-33-16 | Tampering | `.gitignore`/conftest/`tests/__init__.py` added | mitigate | `git diff --quiet -- .gitignore` EXIT=0 and `ls ... grep -vc` prints 0 after each commit (33-01-SUMMARY:65); config test as T-33-08; re-run here (0, EXIT=0) | closed |
| T-33-17 | Repudiation | template implies developer ruling | accept | Rationale documented in the plan row and Accepted Risks Log below; the template (EXECUTOR-DISPATCH-TEMPLATE.md:1-6) states it holds rules only, no checkpoint record or ruling | closed |

### Plan 33-02 (7 rows)

| Threat ID | Category | Component | Disposition | Mitigation (verified evidence) | Status |
|-----------|----------|-----------|-------------|--------------------------------|--------|
| T-33-06 | Tampering | cut-off baseline read as result | mitigate | `summarize` run on the baseline: `{"failed":9,"passed":4985,"skipped":1,"error":0}, 6982.55 s` (notes-33-02.md Task 1; RECORD); refusal test TSP:440 with RED 8 | closed |
| T-33-10 | Tampering | two pytest processes / leftovers | mitigate | process count 0 and dangling-link count 0 recorded in notes-33-02.md (pre-flight) | closed |
| T-33-15 | Tampering | tree changes between baseline and shards | mitigate | porcelain 265 = N0 before and after baseline (notes-33-02.md); `git diff --name-only A B` prints exactly `tests/suite_shards.json` (notes-33-02.md Task 3; RECORD; 33-02-SUMMARY:30) | closed |
| T-33-09 | Tampering | production code changed | mitigate | `git diff --quiet -- src schemas contracts` EXIT=0 in Task 1 and Task 3 (notes-33-02.md; 33-02-SUMMARY:36) | closed |
| T-33-16 | Tampering | `.gitignore`/conftest added | mitigate | `.gitignore` diff EXIT=0 (Task 1) and conftest/init `ls` count 0 after B (notes-33-02.md; 33-02-SUMMARY:62) | closed |
| T-33-04 | Denial of service | file or shard cannot fit 3600 s | mitigate | `assign` predicted loads 2320.40 / 2320.39 / 2320.40 s, largest file 1226.43 s, all under 3600 (notes-33-02.md Task 3); enforcing test TSP:407 | closed |
| T-33-19 | Repudiation | D33-02 checkpoint mis-recorded or agent-authored | mitigate | Record check on notes-33-02.md executed by auditor: `grep -cxF 'Task 2 NOT TRIGGERED: the baseline completed under the tool limit'` prints 1; `grep -c '^Developer ruling'` prints 0. Basis for NOT TRIGGERED is a real fact (baseline completed, 6982.55 s) so no human action was owed | closed |

### Plan 33-03 (12 rows)

| Threat ID | Category | Component | Disposition | Mitigation (verified evidence) | Status |
|-----------|----------|-----------|-------------|--------------------------------|--------|
| T-33-04 | Denial of service | shard at or over 60 min | mitigate | TSP:407 passes (re-run, `11 passed`); phase-close `measured is True` command EXIT=0 (RECORD "Phase-close commands"; re-run here True); shard seconds 2375.44 / 2321.62 / 2423.84, headroom at least 1176 s (RECORD) | closed |
| T-33-05 | Repudiation | equality on counts alone | mitigate | `compare` printed `PROBLEMS 0` (RECORD; compare.out) plus an independent raw comparison (4985/9/1 equal, no duplicates); detection proven by TSP:419 / RED 7. Review gaps CR-33-02 (compare not tied to manifest shard count) are mitigated by collect-check against the manifest and the independent comparison (33-REVIEW-DISPOSITION.md:14); recorded as debt for future re-sharding | closed |
| T-33-06 | Tampering | cut-off shard/baseline | mitigate | `summarize` run on each shard, each parsed with exact counts and final line (notes-33-03.md Task 2; RECORD final-lines table); test TSP:440 | closed |
| T-33-07 | Tampering | stale collected counts | mitigate | `collect-check` `PROBLEMS 0`, whole 4995, shards 1985/1443/1567 (RECORD; collect-check.out); each shard summary sum equals its count (notes-33-03.md, RECORD); count test TSP:392 in the quick run `11 passed` | closed |
| T-33-10 | Tampering | concurrent pytest / leftovers | mitigate | process 0 and dangling 0 before every collection and shard (RECORD checks table; notes-33-03.md) | closed |
| T-33-15 | Tampering | tree changes between baseline and shards | mitigate | porcelain 265 before and after each shard (RECORD table); `git diff --name-only A B` and `B S -- <pathspec>` each print exactly `tests/suite_shards.json` (RECORD) | closed |
| T-33-18 | Tampering | harness killed mid-run leaves a mutant | mitigate | PLAN text named `git diff --quiet -- src tests scripts` EXIT=0 after each shard. That exact command printed EXIT=1 on this tree because of three pre-existing Wave 2D tracked modifications under `scripts/` (RECORD "Deviation"; 33-03-SUMMARY:70). Substitute recorded: `git diff --quiet -- src tests` EXIT=0 after every shard, plus sha256 of `git diff -- scripts` pinned after shard-1 and unchanged after shards 2 and 3, plus porcelain 265. Judgement: the substitute covers the same surface (any content change to a tracked file in `scripts/` changes the diff hash; any new file changes porcelain) and the auditor re-measured the hash now equal to the pin. Weakened in form, not in strength; one gap: shard-1's hash was pinned after the run, not before, so a change made during shard-1 itself that predates the pin is detectable only through the pre-run porcelain and the Wave 2D files' known state. The shard-1 mutation-harness test is in shard-2, whose before/after hashes bracket it. Judged met | closed (weakened check, see note) |
| T-33-09 | Tampering | production code changed | mitigate | `git diff --quiet 92f3cde3df HEAD -- pyproject.toml src schemas contracts .gitignore` EXIT=0 in RECORD; re-run here EXIT=0 | closed |
| T-33-08 | Tampering | pytest config edited | mitigate | `git diff --quiet -- pyproject.toml` inside phase-close command EXIT=0; config test in governance run after S (`1 failed, 367 passed`, only the known id; RECORD, governance.txt) | closed |
| T-33-13 | Information disclosure | records carry credential-shaped text | mitigate | credential sweep test in the governance run after S with the records written (RECORD "Governance regression after the records"; governance.txt tail: only the known reconciliation failure) | closed |
| T-33-16 | Tampering | `.gitignore`/conftest/init added | mitigate | `.gitignore` in phase-close diff EXIT=0; `ls ... grep -vc` prints 0 (RECORD; re-run here) | closed |
| T-33-19 | Repudiation | D33-02 outcome mis-recorded in run record | mitigate | Auditor ran on SUITE-SHARD-RUN-RECORD.md: `grep -cxF 'Task 2 NOT TRIGGERED: ...'` prints 1; `grep -c '^Developer-supplied paths:'` prints 0 (correct, as untriggered); `grep -c '^Developer ruling'` prints 0. Outcome matches notes-33-02.md | closed |

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-33-01 | T-33-17 | The dispatch template holds standing rules only and no checkpoint record; CLAUDE.md forbids agent-authored rulings, so any such text would be a visible defect. Residual risk accepted (plan 33-01 register, plan-time disposition). | plan author (33-01-PLAN.md) | plan time |

---

## Findings and Notes

- No OPEN threats. No BLOCKER.
- T-33-18: check weakened in form (see row); judged met, noted as the one non-clean closure.
- Known tool gaps (CR-33-02, CR-33-06 in 33-REVIEW-DISPOSITION.md): `compare` is not tied to the manifest shard count, and the tests do not force `measured: true`. Compensated by recorded collect-check, the independent comparison and the phase-close `measured` command. Debt for future re-sharding, not an open mitigation.
- 33-VERIFICATION.md states it did not audit 33-01 rows past T-33-14; this audit did, individually.
- Unregistered threat flags: none (33-01-SUMMARY:88 "Threat flags: none").
- The 33-02 and 33-03 run evidence (process counts, notes) is held in orchestrator scratch notes outside the repo; the committed RECORD reproduces the checks table and outputs.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-10-04 | 34 | 34 | 0 | gsd-security-auditor (Claude) |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-10-04
