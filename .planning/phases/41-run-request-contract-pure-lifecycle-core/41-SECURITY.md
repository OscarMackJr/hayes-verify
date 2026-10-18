---
phase: 41
slug: run-request-contract-pure-lifecycle-core
status: verified
threats_total: 58
threats_unique_ids: 35
threats_closed: 58
threats_open: 0
register_authored_at_plan_time: true
asvs_level: 1
block_on: open
audited_at_commit: fae96b088b
created: 2026-10-18
---

# Phase 41 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

The register is the last `<threat_model>` block of each of 41-01..41-04-PLAN.md. Each plan has exactly
one block. There are 9 + 12 + 18 + 19 = 58 rows, 35 unique ids, 52 `mitigate` and 6 `accept`. The 13
ids that recur across plans are judged separately, row by row, in their own plan's context.

How this audit verified the rows:

- Every named test was checked to exist as `def <name>(` in the named file. That is 73 of 73
  `file::name` references, and the threat-block text was not searched.
- Every named test was read to confirm that it enforces what its row claims, not merely that it
  exists.
- The named tests were run in this session with `./.venv/Scripts/python.exe`:
  - The seven phase files, plus `tests/test_suite_shard_partition.py` and
    `tests/test_aa4_launcher_purity.py::test_first_party_origin_outside_repo_is_rejected`, gave
    `139 passed in 17.07s` with 0 FAILED and 0 ERROR.
  - `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` gave
    `1 passed in 8.44s`.
- Every per-commit acceptance command was re-run against the real commits.
- Long-run evidence is **cited, not re-run**.
- Porcelain was 268 before this audit and 268 after it.

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| caller → `run_service_request.evaluate_request` | An untrusted request object, an authorization record, a consumed-id ledger and an injected `now` cross into the pure three-stage refusal chain | Request fields, authorization id, window instants, scope (no credentials) |
| EMS applicability authority ↔ run authorization | The EMS pin (commit, path, blob) names the applicability source. It must never stand in for the permission to run | Commit and blob ids, authority path |
| `run_service_*` modules ↔ I/O, network, clock | The modules must stay pure: no file, network, process or clock access | None (asserted by import-closure gates) |
| Phase 41 edits ↔ certified AA4/DEMO code | The certified code must be byte-unchanged since v6.0 opening commit `ba327723bc` | 45 pinned files |

---

## Threat Register

Status for every row: **closed**. Evidence was verified on 2026-10-18 at HEAD `fae96b088b`.

### Plan 41-01 (9 rows)

| Threat ID | Category | Disposition | Mitigation (named check) | Evidence | Status |
|-----------|----------|-------------|--------------------------|----------|--------|
| T-41-09 | Tampering | mitigate | `test_every_pinned_file_has_its_blob_at_the_v6_opening_commit`, `test_the_glob_set_equals_the_set_at_the_v6_opening_commit`; D41-15 `git diff --stat ba327723bc HEAD -- <globs> <2 named>` | `tests/test_run_service_pins.py:122,132`. Blob compare through `demo1a_git_reader`; set-equality via `completeness_problems`. Both PASSED. The `git diff --stat` re-run printed 0 lines (HEAD) and 0 lines (working tree) | closed |
| T-41-12 | Tampering | mitigate | `test_the_pinned_set_is_enumerated_by_glob_and_is_not_vacuous` | `:110`. Asserts `len == 45`, ≥1 hit per prefix, both named paths. PASSED | closed |
| T-41-18 | Tampering | mitigate | `test_a_planted_drift_is_reported` | `:140`. CRLF on LF blob not reported; CR change on CR blob, changed byte, missing, added and removed are all reported. PASSED | closed |
| T-41-26 | Tampering | mitigate | `test_the_pin_file_holds_no_literal_blob_list_and_spawns_no_process` | `:186`. The only 40-hex is `OPENING_COMMIT`, and there is no process-spawn token. PASSED | closed |
| T-41-14 | Tampering | mitigate | `git show --name-status --format= 0d70e257aa` lists exactly three paths | Re-run: `M tests/suite_estimates.json; M tests/suite_shards.json; A tests/test_run_service_pins.py`. Exact match | closed |
| T-41-15 | Spoofing | mitigate | `test_first_party_origin_outside_repo_is_rejected`; venv interpreter | `tests/test_aa4_launcher_purity.py:182` PASSED. `_require_in_repo` is called inside `import_closure` (`:85`), which the run-service gates use. The guard hook `scripts/claude_hooks/guard.py:23` denies bare `python`, and it fired live in this audit session | closed |
| T-41-16 | DoS | mitigate | `test_every_test_file_is_assigned_to_exactly_one_shard`; `test_the_manifest_untracked_files_are_pinned` | Both PASSED in this session | closed |
| T-41-17 | Info Disclosure | accept | Rationale: no credential handled; ids only; credential sweep as backstop | See Accepted Risks Log. The backstop passed in the 41-01 run (b), the 41-04 phase gate and the full suite (cited) | closed |
| T-41-SC | Tampering | accept | Nothing installed; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` | Re-run: working tree `EXIT=0`. `git diff --quiet ba327723bc HEAD -- pyproject.toml` `EXIT=0`. `git diff --quiet ba327723bc HEAD -- pyproject.toml contracts .gitignore` `EXIT=0` | closed |

### Plan 41-02 (12 rows)

| Threat ID | Category | Disposition | Mitigation (named check) | Evidence | Status |
|-----------|----------|-------------|--------------------------|----------|--------|
| T-41-07 | Tampering | mitigate | `test_every_ordered_state_pair_is_classified`, `test_the_totality_check_fires_on_a_planted_unclassified_and_a_planted_accepted_pair`, `test_blocked_is_refused_after_consumption_and_failed_before_it` | `tests/test_run_service_lifecycle.py:184,197,212`. The classifier is independent of the module (81 pairs, 12 legal / 69 illegal), and planted unclassified/accepted/refused pairs are reported. All PASSED | closed |
| T-41-27 | Tampering | mitigate | `test_the_legal_set_is_the_twelve_ruled_pairs` | `:141`. Equality to an in-test literal, plus an AST check: one `frozenset(Set)` of 12 `Tuple(Name, Name)` and no loop or comprehension nodes. PASSED | closed |
| T-41-08 | Tampering | mitigate | `test_state_is_a_fold_over_the_entered_states`; `test_lifecycle_module_closure_is_exactly_future_and_typing` | `:220` (fold; `:238` no `status` name); `tests/test_run_service_gates.py:85` (`tops == {__future__, typing}`, `dynamic == []`). PASSED | closed |
| T-41-19 | Tampering | mitigate | `test_lifecycle_module_closure_is_exactly_future_and_typing`, `test_the_purity_gate_fires_on_planted_impure_modules` | `tests/test_run_service_gates.py:85,92`. Planted `import os`, an impure real module and `open()` each fire. PASSED | closed |
| T-41-10 | EoP | mitigate | `test_every_run_service_module_closure_is_network_free`, `test_the_network_sweep_fires_on_planted_violations` | `:103,129`. Globs `run_service_*.py`. Plants are direct (each forbidden module), aliased, local, transitive (own tops == `{hayes_verify}`) and dynamic. All parametrisations PASSED | closed |
| T-41-13 | Tampering | mitigate | `test_service_modules_spell_no_discovery_token_and_no_outcome_token`; every `tests/test_demo0_*.py` | `:141`, with planted discovery and outcome controls. PASSED. The DEMO-0 run is **cited**: the 41-02 SUMMARY run (b), the 41-04 phase gate, and the full suite union-check PROBLEMS 0 at `a353365f67`. The only DEMO-0 failures are the 4 known `EXPECTED_FAILED_IDS` (provenance drift, timeouts), none token-related | closed |
| T-41-20 | Tampering | mitigate | `git diff --numstat` prints `9 2`; `== 35` present once; `test_the_module_scope_figures_are_the_measured_set` | Re-run `git show --numstat 1309144b78 -- tests/test_demo1a_profile_boundaries.py` gave `9 2`. The 2 removed lines are the docstring tail and `== 52`→`== 53`. `grep -c "assert len(outside - new_since_phase_23) == 35"` = 1. The test PASSED | closed |
| T-41-09 | Tampering | mitigate | The pins test, re-run by Task 1 and Task 2 verifies | The pins test PASSED at HEAD. The D41-15 diff is empty | closed |
| T-41-14 | Tampering | mitigate | Name-status lists exactly the named paths | `1309144b78`: A lifecycle.py, M estimates, M shards, M profile_boundaries, A gates.py. `451e560b67`: M estimates, M shards, A lifecycle tests. Both match the plan's lists exactly | closed |
| T-41-15 | Spoofing | mitigate | As in 41-01 | As in 41-01 | closed |
| T-41-16 | DoS | mitigate | As in 41-01 | As in 41-01 | closed |
| T-41-SC | Tampering | accept | Nothing installed; `EXIT=0` | See Accepted Risks Log; commands re-run `EXIT=0` | closed |

### Plan 41-03 (18 rows)

| Threat ID | Category | Disposition | Mitigation (named check) | Evidence | Status |
|-----------|----------|-------------|--------------------------|----------|--------|
| T-41-01 | Tampering | mitigate | `test_each_field_degenerate_value_is_refused_with_its_own_code` | `tests/test_run_service_request.py:350`. Asserts `set(FIELD_CODES) == set(schema["properties"])` and the pin equivalent, with ≥10 cases per field (absent/None/empty/wrong type/bool/malformed). All 9 parametrisations PASSED | closed |
| T-41-28 | Tampering | mitigate | `test_an_unknown_field_is_refused_by_the_closed_schema`; `test_the_request_schema_is_closed_and_every_string_is_constrained` | `:365,333`. Root and pin unknown fields are refused by both the hand check and the validator. `additionalProperties is False` at both levels. PASSED | closed |
| T-41-02 | Tampering | mitigate | `test_hand_checks_agree_with_the_request_schema` with `HAND_STRICTER_THAN_SCHEMA` empty | `:118` (`frozenset()`), `:373`. Covers trailing newline, Unicode digit, tuple, bool. PASSED | closed |
| T-41-22 | EoP | mitigate | `test_profile_and_control_set_mismatches_have_their_own_codes` | `:663`. Covers wrong digest, extra/missing/duplicate/empty ids, wrong commit/blob, each with its own code. PASSED | closed |
| T-41-23 | Tampering | mitigate | `test_injected_constants_equal_their_sources` | `:646`. Digest, 21 ids, EMS commit, blob and path are each compared to an independent source. PASSED | closed |
| T-41-06 | Info Disclosure | mitigate | `test_request_module_closure_is_exactly_the_declared_set`; `test_no_refusal_path_creates_a_file` | `tests/test_run_service_request_gates.py:72` (closure == `{__future__, typing, json, hashlib, re, datetime}`, no `os`/`pathlib`/`io`, `dynamic == []`); `test_run_service_request.py:680` (`open` patched to raise, >100 refusals, tree unchanged). PASSED | closed |
| T-41-29 | Tampering | mitigate | `test_the_request_module_imports_no_first_party_module`, `test_the_exact_set_check_fires_on_planted_impure_modules` | `tests/test_run_service_request_gates.py:79,101`. Four plants (os, jsonschema, open, re.compile) each give the exact message. PASSED | closed |
| T-41-10 | EoP | mitigate | `test_the_request_module_is_in_the_swept_set` | `:108`. Membership is asserted, the sweep is clean, and a planted socket is reported. PASSED | closed |
| T-41-11 | Repudiation | mitigate | `test_each_request_check_is_load_bearing`, `test_every_request_code_has_exactly_one_load_bearing_leg` | `tests/test_run_service_request.py:564,579`. In-memory disarm of each of the 15 predicates. `LEGS + (LEGS[0],)` and `LEGS[1:]` controls fire. PASSED | closed |
| T-41-24 | Tampering | mitigate | `test_stages_one_and_two_run_in_the_ruled_order` | `:599`. A counting stub shows 0 stage-2 calls from stage 1, and the stage-2 order is digest → set → pin. PASSED | closed |
| T-41-21 | Tampering | mitigate | `test_each_identity_member_changes_the_digest`, `test_request_digest_agrees_with_serialize_record`, `test_the_run_id_carries_the_full_digest` | `:735,711,765`. Every member changes the digest, there are no volatile key words, it agrees with `serialize_record`, and the run id is 68 characters with the full 64-hex digest. PASSED | closed |
| T-41-13 | Tampering | mitigate | The run-service gates discovery/outcome test (globs `run_service_*.py`); `test_codes_equal_their_names_and_carry_no_outcome_token`; DEMO-0 files | `tests/test_run_service_gates.py:42,141` (the glob covers the request module); `test_run_service_request.py:633`. PASSED. The DEMO-0 run is **cited** as in 41-02 | closed |
| T-41-20 | Tampering | mitigate | numstat `2 1`; `== 35` once; tripwire test | Re-run `git show --numstat 02a22c5732 -- tests/test_demo1a_profile_boundaries.py` gave `2 1` (`== 53`→`== 54` plus one name). The `== 35` count is 1, and it is the last commit to touch the file. PASSED | closed |
| T-41-09 | Tampering | mitigate | The pins test | PASSED; the D41-15 diff is empty | closed |
| T-41-14 | Tampering | mitigate | Name-status lists exactly the named paths | `02a22c5732`: A request schema, A request.py, M estimates, M shards, M profile_boundaries, A request_gates.py. `8b7d4eefc6`: M estimates, M shards, A request tests. Both match exactly | closed |
| T-41-15 | Spoofing | mitigate | As in 41-01 | As in 41-01 | closed |
| T-41-16 | DoS | mitigate | As in 41-01 | As in 41-01 | closed |
| T-41-SC | Tampering | accept | Nothing installed; jsonschema used in tests only | See Accepted Risks Log. `git diff --quiet ba327723bc HEAD -- pyproject.toml` gave `EXIT=0` | closed |

### Plan 41-04 (19 rows)

| Threat ID | Category | Disposition | Mitigation (named check) | Evidence | Status |
|-----------|----------|-------------|--------------------------|----------|--------|
| T-41-03 | Spoofing | mitigate | `test_ems_authority_supplied_as_the_authorization_is_refused`, `test_authorization_id_pattern_is_disjoint_from_every_ems_pin_value`, `test_the_authorization_schema_is_closed_and_every_string_is_constrained` | `tests/test_run_service_authorization.py:459,493,315`. The EMS triple, the counts basis and the request's own pin are each refused MALFORMED. An EMS commit as the id is refused. The `RSA-` pattern is disjoint from 40/64-hex values. The schema is closed at both levels with `required == properties`. PASSED | closed |
| T-41-30 | EoP | mitigate | `test_five_defects_give_five_distinct_codes`, `test_all_refusal_codes_are_pairwise_distinct_and_equal_their_names` | `:338,707`. Five cases give five distinct codes, through both `check_authorization` and `evaluate_request`. All 21 codes are distinct. PASSED | closed |
| T-41-04 | Tampering | mitigate | `test_window_boundaries_start_inclusive_end_exclusive`, `test_a_missing_or_unparseable_window_is_malformed_never_valid`, `test_an_unparseable_now_is_refused_first_and_is_not_a_defect_code` | `:406,422,372`. `start` is accepted and `end` is EXPIRED. 12 missing or unparseable window cases are MALFORMED. A bad `now` gives `SVC_CLOCK_INSTANT_INVALID`, which is outside the defect codes. PASSED | closed |
| T-41-31 | Spoofing | mitigate | `test_an_authorization_for_another_id_is_refused_absent`; scope leg of the five-defects test | `:395` gives ABSENT for another id, and `:348` gives the scope (commit_sha) leg. PASSED. **Note:** see Audit Notes (CR41-01): the named checks proved only `commit_sha` scope. All three members are now proved by the unregistered node `test_each_scope_member_mismatch_is_out_of_scope` (`:830`, commit `25140402d3`), PASSED | closed |
| T-41-05 | EoP | mitigate | `test_an_id_in_the_consumed_set_is_refused`, `test_a_ledger_that_is_not_a_frozenset_is_a_type_error` | `:432,446`. A list, set, tuple, None or dict ledger raises TypeError in both entry points (`_require_ledger` is called first in `check_authorization` and in `evaluate_request`, `run_service_request.py:444,452`). PASSED | closed |
| T-41-25 | Tampering | mitigate | `test_the_module_reads_no_clock`; `grep -cE "re\.compile\|\.now\(\|utcnow\|\.today\(\|time\.time"` on the module prints 0 | `:809`. AST check, with planted `datetime.now()` and `import time` reported. PASSED. Grep re-run: `0` | closed |
| T-41-02 | Tampering | mitigate | `test_hand_checks_agree_with_the_authorization_schema` (non-empty, direction-checked); `test_each_authorization_field_degenerate_value_is_refused` | `:531` (disagreements == declared set; each `(False, True)`); `:516` (property-set coverage asserts). PASSED. The post-review change `8fbc6ab2df` widened the declared set from 2 to 14 entries, additively. Equality to the observed disagreements still holds, so the check was not weakened | closed |
| T-41-11 | Repudiation | mitigate | `test_each_authorization_check_is_load_bearing`, `test_every_authorization_code_has_exactly_one_load_bearing_leg` | `:642,657`. Six in-memory disarms, with duplicate and gap controls. PASSED | closed |
| T-41-24 | Tampering | mitigate | `test_stages_run_in_the_ruled_order` | `:671`. Counting stubs show 0 stage-3 calls when stage 1 or 2 refuses. PASSED | closed |
| T-41-06 | Info Disclosure | mitigate | `test_no_refusal_path_of_any_stage_creates_a_file` | `:751`. `open` raises, >100 cases cover all six codes, and the tree is unchanged. PASSED | closed |
| T-41-32 | Tampering | mitigate | Module numstat 0 removed; `test_request_module_closure_is_exactly_the_declared_set` green | Re-run: `8c093f6f78` gave module `164 0`, and post-review `c295c2396f` gave module `5 0`. The closure test PASSED unchanged (`tests/test_run_service_request_gates.py` was last touched by `02a22c5732`) | closed |
| T-41-33 | Tampering | mitigate | `AUTHORIZATION_OF_RECORD` absent from schema; `grep -c "FIXTURE-NOT-A-GRANT-"` = 0; `test_aa4_one_run_authorization_artifact.py` and DEMO-0 run | Re-run greps: schema `0`, test file `0`; the schema test `:331` also asserts it. The `test_aa4_one_run_authorization_artifact.py` and DEMO-0 runs are **cited** (41-04 phase gate `UNEXPECTED []`, `ERRORS []`; full suite union-check PROBLEMS 0 at `a353365f67`) | closed |
| T-41-09 | Tampering | mitigate | The pins test; D41-15 diff prints nothing | PASSED; re-run diff 0 lines | closed |
| T-41-14 | Tampering | mitigate | Name-status lists exactly five paths | `8c093f6f78`: A auth schema, M request.py, M estimates, M shards, A auth tests. Exact match | closed |
| T-41-15 | Spoofing | mitigate | As in 41-01 | As in 41-01 | closed |
| T-41-16 | DoS | mitigate | As in 41-01 | As in 41-01 | closed |
| T-41-34 | Repudiation | mitigate | Affected-sweep with final summary line; membership check prints `UNEXPECTED []`, `ERRORS []` | **Cited, not re-run:** the 41-04 SUMMARY records `4 failed, 1584 passed in 4605.38s (1:16:45)`, all 4 IN_EXPECTED, `UNEXPECTED []`, `ERRORS []`. Superseded and strengthened by 41-FULL-SUITE.md: 7336/13/1, union-check `PROBLEMS 0` at `a353365f67` | closed |
| T-41-17 | Info Disclosure | accept | Rationale: no credential handled; ids, digests and synthetic auth ids only | See Accepted Risks Log | closed |
| T-41-SC | Tampering | accept | Nothing installed | See Accepted Risks Log; `EXIT=0` | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Post-review commits: no mitigation weakened

| Commit | numstat | Effect on register |
|--------|---------|--------------------|
| `c295c2396f` (WR41-01) | `run_service_request.py 5 0`; `test_run_service_request.py 9 0` | It is additive and stricter: `_ems_pin_matches` now also compares `authority_path`. There were 0 removed lines. The closure, load-bearing, stage-order and no-file tests all PASSED. T-41-32 holds |
| `8fbc6ab2df` (WR41-03) | `test_run_service_authorization.py 16 0` | The declared hand-stricter set grew from 2 to 14 and the window degenerate cases were extended. The equality assertion is unchanged. T-41-02 holds |
| `25140402d3` (CR41-01) | `test_run_service_authorization.py 20 0` | Adds per-scope-member OUT_OF_SCOPE cases, which strengthens T-41-31 |

None of the three commits removed a line.

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-41-01 | T-41-17 (41-01) | Phase 41 handles no credential. The new file holds only commit and blob ids. Backstop: `test_no_real_credential_or_key_material_in_the_repository` (exists, `tests/test_aa4_suite_credential_sweep.py`) | Plan-time register, 41-01-PLAN.md (not a developer ruling) | 2026-10-18 |
| AR-41-02 | T-41-17 (41-04) | The new files hold ids, digests and synthetic authorization ids only. The credential sweep backstop ran in the 41-04 phase gate and in the full suite (cited) | Plan-time register, 41-04-PLAN.md (not a developer ruling) | 2026-10-18 |
| AR-41-03 | T-41-SC (41-01, 41-02, 41-03, 41-04) | No package is installed. jsonschema is an existing dependency used in tests only. Verified: `git diff --quiet ba327723bc HEAD -- pyproject.toml` `EXIT=0`, `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` `EXIT=0` | Plan-time register, 41-01..41-04-PLAN.md (not a developer ruling) | 2026-10-18 |

All six `accept` rows carry a rationale, as CLAUDE.md option 2 requires.

---

## Unregistered Flags

None. No 41-0N-SUMMARY.md has a `## Threat Flags` section. Each has a `## Threat register coverage`
section that maps only to registered ids.

## Audit Notes (advisory, non-blocking)

1. **T-41-31 / CR41-01: the named mitigation was narrower than the threat.** As written at plan time,
   the row's scope leg exercises only `scope.commit_sha`. The code review (CR41-01) showed that a
   comparison dropping `target_repository` or `profile_digest` stayed green. The code itself was
   always correct (`_authorization_in_scope` loops over all of `SCOPE_FIELDS`). The test gap was
   closed by `test_each_scope_member_mismatch_is_out_of_scope` (`25140402d3`), which this audit ran
   and saw pass. That node is **not named in the register**. Under the CLAUDE.md rule, a future
   register revision should cite it in T-41-31.
2. **WR41-02, deferred to Phase 44 by developer ruling:** the byte-exact identity gives
   case-variant and `.git`-variant repository URLs different run ids. No Phase 41 threat row covers
   it. It is recorded as a deferred contract input, not as an open threat of this phase.
3. **T-41-15:** the guard hook (`scripts/claude_hooks/guard.py:23`) denied a command in this audit
   because the command contained the bare interpreter word. That is live confirmation that it is
   enforcing.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-10-18 | 58 rows (35 ids) | 58 | 0 | gsd-security-auditor (agent), HEAD `fae96b088b` |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-10-18 (agent audit; this is not a developer ruling)
