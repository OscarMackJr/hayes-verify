---
phase: 39
slug: address-tech-debt-33-38
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-10-12
---

# Phase 39 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution. Drafted by the orchestrator
> from `39-RESEARCH.md` § Validation Architecture before planning. Test node names below are the
> researcher's proposals; the planner may rename them, and the per-task map is filled from the plans.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (8.4.2 inferred from cached pyc names, not measured), plain functions, `monkeypatch` / `tmp_path`; no `conftest.py`, no `tests/__init__.py` |
| **Config file** | `pyproject.toml` (byte-unchanged in this phase) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/<the task's new test file>` |
| **Full suite command** | the three serial shards of `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, background only |
| **Estimated runtime** | quick: under 60 s per new file (unmeasured until written); full: Phase 38 measured 5186 / 4663 / 4711 s per shard |

---

## Sampling Rate

- **After every task commit:** the task's own new test file with the quick command. Background any run
  expected over one minute; one pytest process at a time; never `--basetemp`; pass/fail read from
  pytest's own summary line, never from a piped exit code.
- **After every plan wave:** the affected existing pins, one file at a time, in the background:
  `tests/test_suite_shard_partition.py`, `tests/test_demo3_seam_isolation.py`,
  `tests/test_demo3_run_request_ruling_record.py`, `tests/test_demo3_run_request_ruling_builder.py`,
  `tests/test_demo3_run_request_hygiene.py`,
  `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`,
  `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`.
- **Phase gate:** the three-shard close run, run by the orchestrator (D39-13), compared to the
  known-failure ids only (D39-16). No unsharded run.
- **Max feedback latency:** 60 s for a task's own file. The wave pins and the close run are slower
  and are stated as such, not ticked as quick.

---

## Per-Task Verification Map

Task ids are filled when the plans exist. Rows are the requirement-level contract.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | TBD | TD-01 | TBD | every one of the 43 audit items appears exactly once, in the audit's order, as closed / ruled / NOT YET RULED; a closed row names an existing test node; a ruled row cites file and commit | unit | `test_every_audit_item_is_dispositioned_exactly_once` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TD-01 | TBD | every cited commit is in HEAD's history and every quoted answer is in the blob at that commit; a planted altered quote and a planted non-ancestor are refused | unit | `test_cited_rulings_match_their_source_bytes` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TD-01 / TD-04 | TBD | each checkpoint question's id list equals its group's rows | unit | `test_each_checkpoint_question_names_exactly_its_groups_ids` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TD-02 (D39-01) | TBD | every `tests/demo3_*.py` stem is in the enforced banned set; a planted missing stem is refused | unit | `test_every_tests_side_demo3_module_is_in_the_banned_set` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TD-02 (D39-02) | TBD | the Phase 37 entry's acquisition output is valid under `ACQUISITION_OUTPUT.schema.json`; an undeclared key is refused | unit | `test_the_entry_acquisition_output_is_valid_under_its_schema` | ❌ W0 | ⬜ pending |
| — | — | — | TD-02 (D39-03) | TBD | each history condition of `binding_problems` can fire | unit | `tests/test_demo3_run_request_ruling_record.py::test_each_history_limb_of_the_binding_check_is_load_bearing`; `tests/test_demo3_run_request_ruling_builder.py::test_the_changed_path_comparison_is_load_bearing` | ✅ | ⬜ pending |
| TBD | TBD | TBD | TD-02 (D39-04) | TBD | the cited Scope amendment section's digest is pinned; an appended section does not break it; a one-byte edit does | unit | `test_the_cited_scope_amendment_section_is_pinned` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TD-02 (D39-05) | TBD | the on-disk comparison accepts a CRLF checkout of the blob and refuses a one-byte change; the ruling record rebuilds byte-identical | unit + command | `test_the_on_disk_checkpoint_comparison_is_checkout_independent`; `git diff --quiet <BASE> HEAD -- docs/demo3/RUN_REQUEST_RULING_RECORD.json` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TD-02 (D39-06) | TBD | the Phase 38 builders' full import closure equals an explicit allowlist; a planted extra import is refused | unit | `test_the_phase_38_builders_import_closure_is_allowlisted` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TD-02 (D39-07) | TBD | every `demo2_*` / `demo3_*` caller of the certified reader binds its blob digest; a planted replace ref is refused | unit (scratch git in `tmp_path`) | `test_every_reader_caller_binds_its_blob_digest` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TD-02 (D39-08) | TBD | the loopback legs address only loopback hosts; the T-37-90 correction names a test that exists | unit | `test_the_loopback_legs_address_only_loopback_hosts` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TD-03 | TBD | each measured shard is under 7200 s; shards over 3600 s are reported without failing; the manifest's untracked set is pinned with a planted control | unit | suite-measurement test file, landed with its record after the close run | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TD-04 | TBD | the checkpoint record holds verbatim developer answers or says it has not been performed | unit (structure only) + human | `test_the_checkpoint_record_states_its_own_status` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | TD-05 | TBD | the records of Phases 33 to 38 and `35-UAT.md` are byte-unchanged; the hand-off names the "authorizes nothing" test | command + unit | `git diff --quiet <BASE> HEAD -- <the Phase 33-38 record pathspec>`; `test_the_handoff_names_the_authorizes_nothing_test` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [ ] The new Phase 39 test files, each with a negative control or an in-memory
      `test_<rule>_is_load_bearing` leg (on-disk disarm edits are not used)
- [ ] The disposition record and its coverage test
- [ ] A `files` row in `tests/suite_shards.json` for each new test file, in shard 1 or 3 (research:
      shard 2 has 39 functions of headroom under the AST-floor check); the recorded figures untouched
- No framework install. No `conftest.py` is added or edited.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Acceptance of each carried item | TD-04 | A judgement no test can settle (CLAUDE.md § Human checkpoints). Never satisfied by agent text, never auto-approved | The developer answers the orchestrator's own AskUserQuestion; answers are written verbatim and committed alone. If not performed, the record says so |
| The Phase 35 UAT | TD-05 | Not performed in this phase (D39-23) | None. `35-UAT.md` is committed unchanged and the disposition record states it was not performed |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 60 s for each task's own file
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
