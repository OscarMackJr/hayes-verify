---
phase: 49-contract-store-terminal-retained-hardening
verified: 2026-11-05T21:57:22Z
status: passed
score: 5/5 must-haves verified
overrides_applied: 0
deferred:
  - truth: "IN41-05 (the pin test checks the working tree, never HEAD) is fixed or recorded"
    addressed_in: "Phase 50"
    evidence: "ROADMAP Phase 50 goal: 'crash-matrix checks that ... accept CRLF-only drift (T-44-118/119/120 with IN41-05)'; HTST-03 (.planning/REQUIREMENTS.md:84); 49-CONTEXT.md <deferred> 'IN41-05 ... Phase 50, HTST-03'"
---

# Phase 49: Contract, Store, Terminal & Retained Hardening -- Verification Report

**Phase Goal:** The request contract, run store, terminal seal cross-check and retained module are
hardened item by item (WR41-02 and IN41; T-43-64, R2-IN42-02, W2; T-43-63, CR43-10, GC43; T-45-62,
CR45R3-W1, CR45/CR45R3 edge cases), each fork ruled by the developer (Q9), a ruled option authorizing
only what it names (Q8), with the certified demo3 code and the transport byte-unchanged.
**Verified:** 2026-11-05T21:57:22Z at HEAD `c9aea8d42a`
**Status:** passed
**Re-verification:** No. This is the initial verification; no earlier 49-VERIFICATION.md existed.

Method: every success criterion was checked against the source and test bytes at HEAD, not against
SUMMARY claims. The orchestrator's facts are cited, not re-run. Those facts are the D49-12 gate result
at `ec0c2c37d9` and the four admitted failures. The verifier did confirm three things:

- `git diff --quiet ec0c2c37d9 HEAD -- src schemas tests` prints `EXIT=0`.
- The gate output `$SP/49-06/g49.txt` exists with the sha256 the record cites,
  `d521be2e...debc26`.
- The output holds a `PASSED` line for each key named test below.

No pytest was run by the verifier: the one permitted invocation was not needed.

## Goal Achievement

### Observable Truths (ROADMAP success criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Fixture run ids are measured before and after WR41-02. Named tests drive case and `.git` variants through the request identity, the authorization scope check and the target pattern of all three schemas, asserting D49-01. Each IN41-01..07 is fixed with a named test or recorded with its file:line. | VERIFIED | See "Truth 1 evidence" below. |
| 2 | A named test shows `publish_package` refuses a package into a terminal run. The residual race is stated in the docstring and in a threat row. A non-file `manifest.json` and `read_journal` follow R2-IN42-02 / W2 (D49-04/05). | VERIFIED | See "Truth 2 evidence" below. |
| 3 | A named test swaps a SEALED run's `package.json` bytes and asserts the T-43-63 (D49-06) outcome. CR43-10 and each GC43 item is fixed with a named test or recorded with its file:line. | VERIFIED | See "Truth 3 evidence" below. |
| 4 | Retained provenance plants with `method` `"POST"`, `"get"` and a non-string are each refused, with a named load-bearing leg, while the recorded GET corpus still verifies. | VERIFIED | See "Truth 4 evidence" below. |
| 5 | The CR45R3-W1 look-alikes are driven and assert D49-10, and the normaliser docstring claims no more than the tests prove. CR45-I1..I5 and CR45R3-I1/I2 are each fixed or recorded. The 45-file pin and the transport sha pin pass. | VERIFIED | See "Truth 5 evidence" below. |

**Score:** 5/5 truths verified.

#### Truth 1 evidence

- **The pattern.** `TARGET_REPOSITORY_PATTERN` at `src/hayes_verify/run_service_request.py:56-58`
  carries `(?!.*\.git$)`. So do the three schema patterns, at `run_service_request.schema.json:71`,
  `run_service_authorization.schema.json:37` and `run_service_manifest.schema.json:151`.
- **Run ids.** `test_fixture_run_ids_do_not_move_under_the_target_rule`
  (`tests/test_run_service_identity.py:207`) pins both pre-registered ids as literals.
- **Stage 1 and the scope check.** `test_a_dot_git_target_is_refused_by_every_target_surface`
  (`test_run_service_request.py:850`) checks both. Its load-bearing leg is `:863`, which rebinds the
  P0 pattern in memory.
- **Identity.** `test_a_case_variant_target_gets_its_own_identity` (`:876`) checks that
  `identity_of` keeps the spelling and that each kept spelling mints its own run id.
- **Scope match for case variants.** `test_a_case_variant_target_fails_the_authorization_scope_match`
  (`test_run_service_authorization.py:842`) asserts `SVC_AUTHORIZATION_OUT_OF_SCOPE`.
- **All three schemas.** `test_a_dot_git_target_is_refused_by_all_three_schema_patterns`
  (`test_run_service_retained_gates.py:451`) uses refused and kept sets, so it carries its own
  negative control. The request agreement table (`test_run_service_request.py:332-341`) also covers
  the variants.
- **IN41 items.** IN41-03 is fixed at `run_service_lifecycle.py:66-72`, with the test at
  `test_run_service_lifecycle.py:245`. The others are recorded:

  | Item | Location |
  |---|---|
  | IN41-01 | `run_service_request.py:201` |
  | IN41-02 | `run_service_request.py:13` |
  | IN41-04 | `run_service_lifecycle.py:80` |
  | IN41-06 | `tests/test_run_service_request.py:387` |
  | IN41-07 | `run_service_request.py:286`, `:310`, `:319` |

  IN41-05 is deferred to Phase 50 (see Deferred Items).

#### Truth 2 evidence

- **The refusal.** `_publish_run_file` (`run_service_store.py:647-674`) raises `STORE_RECORD_EXISTS`
  when `file_name == PACKAGE_FILE_NAME and _terminal_record_present(...)`.
- **The race.** It is stated in the docstring (`:650-655`) and in threat row T-49-04 (`accept`,
  49-02-PLAN).
- **Refusal test.** `test_a_package_cannot_be_published_into_a_run_with_a_terminal_record`
  (`tests/test_run_service_store_sealed.py:297`). Its negative controls are the "package then
  terminal both publish" leg and the absent-run leg.
- **Disarm leg.** `test_the_package_into_terminal_refusal_is_load_bearing` (`:340`) rebinds
  `_terminal_record_present` in memory.
- **Non-file manifest.** `_manifest_bytes` (`:451-463`) answers ABSENT only if `lexists` is false and
  NOT_INTACT for a non-file. `test_a_non_file_at_manifest_json_is_not_intact`
  (`test_run_service_store_records.py:894`) drives all 5 readers, with an absent-run control.
  `test_the_non_file_manifest_check_is_load_bearing` (`:923`) swaps in the pre-D49-04 body.
- **Read side.** The `read_journal` docstring is at `:635-643`. The round-trip test is at
  `test_run_service_store_journal.py:488`.

#### Truth 3 evidence

- **The new code.** `TERMINAL_PACKAGE_CONTENT_MISMATCH` is the 14th code (`run_service_terminal.py:213`,
  `:228`), placed after PRESENCE as ruled.
- **The check.** `_package_content_ok` (`:591-605`) is wired into `seal_problems` through
  `globals()` (`:639-640`). The module docstring (`:42`) and the `seal_problems` docstring are
  corrected.
- **Swap test.** `test_a_swapped_sealed_package_is_a_content_mismatch` (`tests/test_run_service_terminal.py:821`)
  asserts the swapped package gives the content code, the golden package gives `()`, and BLOCKED and
  FAILED runs give presence only.
- **Disarm leg.** `test_the_package_content_check_is_load_bearing` (`:856`).
- **CR43-10.** `_condition_matches_row` (`:387-395`) is wired into `_row_value_ok` (`:406`).
  `test_the_row_condition_control_id_check_is_load_bearing` (`:867`) has an in-memory disarm.
- **GC43 items.** All are located in the record and spot-checked at HEAD:
  - B-01 is `test_run_service_entry_gates.py:563`, with the docstring at `:18-21`.
  - B-02 is `:597`, an 8-pair matrix with `ran == 8`.
  - D-01..D-04 are in `test_run_service_replay.py:604-779`: the `counting.refusals == [cause]`, all
    five residuals, `_bound_files_unchanged`, and the T-43-95 sentence.
  - GC43-IN-05 is closed by R49-04 (see Disclosures).

#### Truth 4 evidence

- **The method clause.** `_provenance_reads_ok` (`run_service_retained.py:517-526`) adds
  `type(record["method"]) is str and record["method"] == "GET"`.
- **Refusal test.** `test_a_retained_response_with_a_forged_method_is_refused`
  (`tests/test_run_service_retained_gaps.py:245`) plants `"POST"`, `"get"` and `None`. Each is
  `RETAINED_SET_UNREADABLE`.
- **The GET corpus verifies.** Each fresh set is asserted to verify (`_cause(...) is None`) before
  the plant. A fresh set is built by stage 1 from the recorded double
  `tests/fixtures/demo1b/transport/recorded_responses.json`, through the real transport and writer.
- **Load-bearing leg.** `test_provenance_method_check_is_load_bearing` (`:260`) rebinds the
  pre-D49-09 status/error body, and a POST plant then verifies.
- **The DEMO-1B files.** The 12 real DEMO-1B provenance files are read as all `"GET"`. Those files
  are untracked and git-ignored (CR49-W3).

#### Truth 5 evidence

- **The rule.** `_FIXTURE_SOURCE_ALLOWLIST` is at `run_service_retained.py:149`.
  `_source_names_retained` (`:332-349`) uses `re.sub` per R49-05.
- **Look-alikes.** `test_fixture_source_look_alikes_are_refused` (`test_run_service_retained_gaps_two.py:252`)
  drives all 8 spellings through `carries_retained_alias`, `_stage_two_arguments` (raising
  `RETAINED_OUTER_RECORD_ABSENT`) and a full run (exit 35, nothing written), with `driven == 8`.
- **Existing sources.** `test_every_existing_fixture_source_passes_the_allowlist` (`:276`) checks
  that all 24 sources are False, which is the negative control.
- **Load-bearing leg.** `test_source_names_retained_is_load_bearing` (`:209`), which includes the
  HEAD-body leg.
- **Docstrings.** `test_the_alias_normaliser_docstring_states_the_allowlist` pins both docstrings.
  Every claim the docstring makes is covered by a test: the eight W1 spellings, the four R2-W1
  `VARIANTS`, and the 24 sources False.
- **Edge cases.**

  | Item | Where | Test |
  |---|---|---|
  | I1 | docstring | `test_run_service_retained.py:334` |
  | I2 | `run_service_retained.py:474` | `:342`, with a disarm leg at `:355` |
  | I3 | `run_service_entry.py:388-392` | `test_run_service_retained_gaps.py:281` |
  | I4 and R3-I1 | `RecursionError` in `_READ_ERRORS` (`:158`) | `gaps_two.py:357`, with a disarm leg at `:364` |
  | I5 | sorted `required` | `test_run_service_retained_gates.py:486` |
  | R3-I2 | `run_service_entry.py:1873` | `test_run_service_retained.py:378` |

- **Pins.** `test_every_pinned_file_has_its_blob_at_the_v6_opening_commit` and
  `test_the_transport_is_byte_unchanged` are PASSED in g49.txt.

### Deferred Items

| # | Item | Addressed In | Evidence |
|---|------|-------------|----------|
| 1 | IN41-05 (pin test reads the working tree, not HEAD) | Phase 50 (HTST-03) | The ROADMAP Phase 50 goal names "CRLF-only drift (T-44-118/119/120 with IN41-05)". 49-CONTEXT.md marks IN41-05 as Phase 50's item, and the hardening record lists it as HTST-03's. |

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/run_service_request.py` | `.git` refusal; IN41-01/02/07 text | VERIFIED | `:13`, `:56-58`, `:201`, `:286/:310/:319` |
| `src/hayes_verify/run_service_lifecycle.py` | total `is_legal`; IN41-04 | VERIFIED | `:63-72`, `:80` |
| `src/hayes_verify/run_service_store.py` | T-43-64 refusal; non-file manifest; `read_journal` doc | VERIFIED | `:451-463`, `:635-674` |
| `src/hayes_verify/run_service_terminal.py` | 14th code; content check; CR43-10 | VERIFIED | `:213`, `:228`, `:387-406`, `:591-640` |
| `src/hayes_verify/run_service_retained.py` | method GET; allowlist; I1/I2/I4 | VERIFIED | `:149-159`, `:182`, `:332-356`, `:474`, `:517-526` |
| `src/hayes_verify/run_service_entry.py` | I3 refusal; GC43-IN-07; R3-I2 | VERIFIED | `:93-95`, `:388-392`, `:1873` |
| 3 schemas | `.git` pattern; sorted `required` | VERIFIED | Pattern lines `:71/:37/:151`. The `required` sort is pinned by test `:486`. |
| `49-HARDENING-RECORD.md` + `49-RECORD-CHECK.py.txt` | Per-item record and its check | VERIFIED | The verifier re-ran both: `PROBLEMS 0 / EXIT=0` and `SELF-TEST 10/10 / EXIT=0`. |

Phase footprint since Q0 `220e4a7c47`, from `git diff --stat`:

- **src.** Only six `run_service_*.py` files changed.
- **Untouched modules.** No `demo3_*` module and no `demo1b_github_transport.py` changed.
- **schemas.** Three schema files changed.
- **tests.** 16 `tests/test_run_service_*.py` files changed.
- **v6 packet.** `tests/v6_closing_packet.py` and `tests/test_v6_closing_packet.py` are unchanged,
  so the authorization D49-06 gave for them was not needed.

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `publish_package` | `_terminal_record_present` | `_publish_run_file` package-only branch | WIRED | `run_service_store.py:670` |
| `seal_problems` | `_package_content_ok` | `globals()` dispatch | WIRED | `run_service_terminal.py:639-640`; this is the dispatch the disarm leg rebinds. |
| `_row_value_ok` | `_condition_matches_row` | conjunct | WIRED | `:406` |
| `verify_retained_set` | `_provenance_reads_ok` (method) | provenance check | WIRED | The disarm leg flips the outcome end-to-end through `verify_retained_set`. |
| `_stage_two_arguments` | `carries_retained_alias` -> `_source_names_retained` | alias refusal | WIRED | `run_service_entry.py:381-385`; the end-to-end run gives exit 35. |
| `_stage_two_arguments` | None-directory refusal | `RETAINED_SET_BINDING_DIFFERS` | WIRED | `:388-392` |

### Data-Flow Trace (Level 4)

Not applicable. This phase changed refusal predicates and docstrings, and no artifact renders dynamic
data.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| The phase surface has not changed since the gate | `git diff --quiet ec0c2c37d9 HEAD -- src schemas tests` | `EXIT=0` | PASS |
| The record check passes | `./.venv/Scripts/python.exe $PH/49-RECORD-CHECK.py.txt` | `PROBLEMS 0`, `EXIT=0` | PASS |
| The record check's self-test passes | `... --self-test` | `SELF-TEST 10/10`, `EXIT=0` | PASS |
| The gate output is the recorded one | `sha256sum $SP/49-06/g49.txt` | `d521be2e...debc26`, equal to the record | PASS |
| 24 key named tests (SC1-SC5, both pins) passed in the gate | `grep -c "^PASSED .*::<name>"` on g49.txt | 1 for each of the 24; 4 FAILED/ERROR lines in total | PASS |
| Every cited commit exists and touches the claimed files | `git show --name-only` for 18 hashes | All exist; the file sets match the requirement rows | PASS |
| The threat registers satisfy CLAUDE.md | Verifier audit script over the last `<threat_model>` block of each plan | 61 rows (47 mitigate, 14 accept), every cited `test_*` exists, PROBLEMS 0 | PASS |

Notes on the threat audit:

- The script is at
  `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\f94c4009-e147-462f-8f4a-cafd953e9b5c\scratchpad\49-verify\threat_audit.py`.
- Agent reading, not a ruling: the "names a check" test in the script is heuristic. It looks for a
  backticked test, command or checkpoint, and does not judge whether each named command is adequate.

### Q8 audit: removed test lines

Every line removed from `tests/` since Q0 maps to a named authorization:

- **B-02** (D49-08): the `setitem` leg in `test_run_service_entry_gates.py`.
- **F1 and F3** (R49-01), set-up only in `test_run_service_resume.py`. The full diff was read: F1
  reorders publication in the `_unmatched` set-up, and F3 filters the content code in the stand-in.
- **F2** (R49-01): `REPLAY_PACKAGE_DIFFERS` became `REPLAY_SEAL_INCONSISTENT` in
  `test_run_service_replay.py`.
- **D-01 and D-02**: the leg-6 residual loop.
- **F4-F7** (R49-01) in `test_run_service_terminal.py`.

No unauthorized assertion removal was found.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|-------------|--------|----------|
| HCON-01 | 49-01 | Equivalent GitHub target spellings handled per ruling | SATISFIED | Truth 1. Cited commits `e4f54e6ec2` (src + 3 schemas) and `735b3848e0` (3 test files) confirmed. |
| HCON-02 | 49-01 | IN41-01..07 fixed or recorded | SATISFIED | Truth 1. `e4f54e6ec2`, `bc59b038ee` confirmed. IN41-05 is deferred to Phase 50. |
| HSTO-01 | 49-02 | `publish_package` refuses a terminal run | SATISFIED | Truth 2. `efe8c02366`, `31470e36ff` confirmed. |
| HSTO-02 | 49-02 | Non-file manifest and journal read side | SATISFIED | Truth 2. `efe8c02366`, `4c0af0dcce` confirmed. See CR49-W1/W2 under Disclosures. |
| HTRM-01 | 49-04 | SEALED seal binds package content | SATISFIED | Truth 3. `d657f8d44f`, `e02453ac76` confirmed. |
| HTRM-02 | 49-03, 49-04, 49-05 | CR43-10 and the GC43 items | SATISFIED | Truth 3. `1892a827bb`, `26977ec75d`, `0557b196a8`, `094eed0d83` confirmed. GC43-IN-05 is closed by R49-04. |
| HRET-01 | 49-05 | Method exactly `"GET"` | SATISFIED | Truth 4. `a1dd8bc25d`, `094eed0d83` confirmed. |
| HRET-02 | 49-05 | Look-alikes per CR45R3-W1 ruling | SATISFIED | Truth 5. `a1dd8bc25d`, plus `1f44d4219a` (the R49-05 `re.sub` respelling) confirmed. |
| HRET-03 | 49-01, 49-05 | CR45-I1..I5, CR45R3-I1/I2 | SATISFIED | Truth 5. `bc59b038ee`, `a1dd8bc25d`, `094eed0d83`, `4e364f44a7` confirmed. |

The citations in the REQUIREMENTS.md rows (ticked by hand at `c9aea8d42a`) were each checked with
`git show --name-only`. All 16 distinct hashes exist and touch the surfaces the rows name.

No orphaned requirement: REQUIREMENTS.md maps exactly these nine IDs to Phase 49.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| (all phase-added lines in src/schemas/tests) | -- | TBD/FIXME/XXX/TODO/HACK/PLACEHOLDER | none found | No debt marker gate trigger |

The review's carried items are listed under Disclosures. They are code-quality findings, not stub
patterns.

### Human Verification Required

None. Every criterion was settled by code inspection, the named tests and the recorded gate output.

The rulings (D49-01..12, R49-01..06) are recorded as given by the developer through the
orchestrator's own `AskUserQuestion`. Agent reading, not a ruling: this verifier did not re-adjudicate
their authenticity, which is outside a goal-backward code check.

## Disclosures (carried in full)

### D49-12 gate: four known failures and the rulings admitting them

This is an orchestrator-established fact, cited and not re-run. The gate ran once at `ec0c2c37d9`:
`4 failed, 2636 passed in 6863.76s (1:54:23)`. It collected 2640 tests: 1408 run-service, 50 v6
packet, 63 v6 gate and 1119 demo0. The four failures are:

- `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`
- `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`

  These two are admitted by **R49-03**, "Pass if only those 2 fail (Recommended)". They fail with an
  `AssertionError` on `ems_commit` first, because they read the live EMS HEAD.
- `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
- `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`

  These two are admitted by **R49-06**, "Accept as known (Recommended)". Each is a
  `subprocess.TimeoutExpired` at the 180 s `_SUMMARY_BUILD_TIMEOUT`, not an assertion.

The judgements of the gate were:

- Under R49-03 alone, the gate failed (`49-06-STOP-1.md`: `GATE FAIL`, `PROBLEMS 2`).
- Re-judged over the same unchanged output with R49-06 applied, it passes: `GATE PASS`,
  `PROBLEMS 0`.
- All four failures are carried as debt to the Phase 51 gate.
- Every `tests/test_run_service_*.py` node (1408) and both v6 files passed.
- No `ERROR` line follows the summary header.

### Execution rulings

- **R49-04** ("Closed by R44-14 (Recommended)", answering `49-05-STOP-1.md`). GC43-IN-05 is closed by
  R44-14 change 1, and no GC43-IN-05 sentence was written. Under R49-04 the evidence is:
  - `tests/test_run_service_duplicate.py:414`,
    `test_a_refused_store_root_answers_33_before_a_34_or_35_refusal`, which the verifier confirmed is
    present;
  - the `run` docstring at `src/hayes_verify/run_service_entry.py:1726-1729`, which the verifier
    confirmed reads "a refused store root answers 33 before an applicability (34) or fixture (35)
    refusal ... (R44-14, change 1)".

  49-05's must-have truth and its criterion-3 part are waived for the GC43-IN-05 half only.
- **R49-05** ("Respell with re.sub (Recommended)", answering `49-05-STOP-2.md`). The retained-segment
  rule's `str.replace` spelling tripped the `BANNED_CALLS` closure gate. It was respelled
  `re.sub("[._-]", "", segment.lower())` in fix `1f44d4219a`. `a1dd8bc25d` carried one red test
  (`test_run_service_retained_closure.py::test_the_retained_module_calls_no_writing_function`)
  until that fix. The verifier confirmed the `re.sub` form at `run_service_retained.py:347`.
- **R49-06** ("Accept as known (Recommended)", answering `49-06-STOP-1.md`). It admits the two
  determinism timeout nodes. It admits exactly those two nodes, and only as `TimeoutExpired` failures
  of the existing g49.txt output.

### R49-06 node-count correction

The R49-06 preamble and the question as asked say the determinism file's "other 11 nodes" passed in
the orchestrator's solo run. That run actually read `2 failed, 12 passed in 380.18s`, so 12 other
nodes passed. The question is kept verbatim. The correction is recorded in
`49-RULINGS-EXECUTE.md` (commit `7ab0184857`). It does not change what R49-06 admits.

### C-02 line drift

T-43-88's genuine unchanged-tree evidence is leg 4 of
`test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run`.

- 49-03 reported the leg at `tests/test_run_service_replay.py:677`.
- 49-04's one added replay line (F2, `:215`) moved it to `:678`.
- The verifier confirmed `# Leg 4` at `:678` and `"FIXTURE_MANIFEST_UNUSABLE"` at `:686` at HEAD.
- `43-13-PLAN.md` is not edited.

### Review carried debt (CR49, 0 Critical; carried per the standing 2026-09-17 ruling, none fixed)

| ID | Severity | Item |
|----|----------|------|
| CR49-W1 | Warning | A non-not-found `OSError` reads as absent in `_manifest_bytes` / `_terminal_record_present` (`lexists`). This regresses a refusal path relative to pre-D49-04. The orchestrator could not make it reachable on Windows; the reviewer's reproduction patched `os.lstat`. |
| CR49-W2 | Warning | A directory at `package.json` / `terminal.json` still reads as absent in `read_sealed_files`. This disagrees with `_terminal_record_present`. |
| CR49-W3 | Warning | The forged-method test's 12-file GET leg depends on untracked, git-ignored local evidence (`evidence/demo1a_runs/...`). |
| CR49-W4 | Warning | The `is_legal` disarm leg rebinds the function and never runs production unguarded. The positive test `test_is_legal_is_false_for_non_str_states` does call production `lifecycle.is_legal`. |
| CR49-W5 | Warning | The T-49-32 str-package leg asserts only `type(...) is tuple`. |
| CR49-I1 | Info | The `.git` "every target surface" test skips `manifest_is_well_formed`. The schema pattern is covered by the three-schema test. |
| CR49-I2 | Info | The `.git` rule applies to stored manifests without a version bump. |
| CR49-I3 | Info | `retained_set_directory=""` reads the working directory; it is still a coded refusal. |

Agent reading, not a ruling:

- CR49-W1 and CR49-W2 sit on refusal paths adjacent to HSTO-02.
- Neither contradicts a ROADMAP criterion. SC2 names the non-file `manifest.json` case, and that case
  is refused and pinned with a negative control.
- This verifier's checks probe the paths the criteria name. They do not settle refusal-path
  completeness beyond them; the code review is the authority for that.
- Both items are carried as disclosed debt under the standing ruling, and a later phase should pick
  them up.

## Gaps Summary

No gaps.

- All five ROADMAP success criteria are met in code, with named tests that carry positive legs,
  negative controls and in-memory load-bearing legs.
- All nine requirements are satisfied, and their commit citations check out.
- The certified demo3 code and the transport are byte-unchanged, with both pins PASSED in the gate.
- The gate passes under R49-03 plus R49-06.
- IN41-05 is deferred to Phase 50 by ruling.
- The eight review items are carried as disclosed debt.

---

_Verified: 2026-11-05T21:57:22Z_
_Verifier: Claude (gsd-verifier)_
