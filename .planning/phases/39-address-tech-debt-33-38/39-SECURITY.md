---
phase: 39
slug: address-tech-debt-33-38
status: verified
threats_total: 80
threats_closed: 80
threats_open: 0
threats_closed_with_stated_limit: 11
asvs_level: 1
block_on: high
register_authored_at_plan_time: true
audited: 2026-10-13
created: 2026-10-13
---

# Phase 39 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail. Audited
> 2026-10-13 against HEAD `e66638ff65189f0677dfcdb74f0bc70ddfdb2aa1`. Standard applied: CLAUDE.md
> § "Threat models: a mitigation must name what enforces it", § "Human checkpoints", § "Never
> re-open a genuinely-performed checkpoint", § "Environment invariants", § "Scope".

Register source: the LAST `<threat_model>` block of each of the twelve plans (plans quote the
literal tag earlier in verify one-liners). A scripted parse (`sec-parse.py`) gives rows per plan
39-01..39-12 = 4, 5, 10, 7, 7, 5, 6, 8, 6, 8, 6, 8 = 80, every count non-zero. Ids are
T-39-01..T-39-80, contiguous, no gap, no duplicate. T-39-80 sits in plan 39-04's block after
T-39-25, so the ids are not in numeric order within that plan. Dispositions:
62 mitigate, 18 accept, 0 transfer. The register was authored at plan time; this audit adds no
row and scans for no new threat.

How each row was closed:

| Basis | Rows | Meaning |
|-------|------|---------|
| test-read | 51 | the mitigate row names a test function; it exists at module level in a file under `tests/` (searched there, not in the plan text); its body or planted-form table was read for the claim; a negative control exists where the row says one does |
| command-or-record | 10 | the mitigate row names only a command or an acceptance step (T-39-01, 02, 03, 08, 30, 31, 62, 63, 68, 70): re-run at HEAD where still meaningful, otherwise reconstructed from git history or from a committed record, with the limit stated (F-1) |
| checkpoint-structure | 1 | T-39-58, structure only (see "Human checkpoint" below) |
| accept-rationale | 18 | accept row; rationale present; every checkable claim in it checked against the tree |

Sixty-two rows are `mitigate`. Fifty-one of them name a test function and all of those functions
exist (script `sec-nodes2.py`: zero missing). Eleven name no test: T-39-01, 02, 03, 08, 30, 31, 58,
62, 63, 68, 70. T-39-58 is a `checkpoint:human-verify` row (valid by rule). The other ten are the
verifier's ten; I found no eleventh command-only row beyond T-39-58.

Tests: none run by this audit. I rely on two earlier runs and say so: the orchestrator's gate at
`7a8ebd7bb0`, `364 passed in 624.06s`, and the verifier's run, `301 passed in 247.33s` (the nine
`tests/test_demo3_debt_*.py` files plus `tests/test_suite_shard_partition.py`, at `d2f9cc9d00`).
`git diff --quiet 7a8ebd7bb0 HEAD -- src tests docs` exits 0 (the HEAD tree under those paths equals
the gate's), and `git diff --name-status d2f9cc9d00 HEAD -- src tests docs` prints nothing, so the
code both runs exercised is the code at HEAD. A passing run of a test is the basis only where the evidence
cell says "run (earlier)".

---

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| committed audit and UAT -> record | `.planning/v5.0-MILESTONE-AUDIT.md` and `35-UAT.md` enter history; a later record reads them | planning text; no credential |
| developer -> checkpoint record | the blocking human checkpoint of plan 39-10; the orchestrator relays the developer's answer into the record | a selection label and optional typed text |
| certified reader -> callers | `git cat-file blob` through `demo1a_git_reader`; git applies `refs/replace/*` | blob bytes, digests |
| tests-side modules -> `src` | the seam: no `src` closure may reach a tests-side `demo3_*` module | module names |
| Phase 38 builders -> network | import closure of seven tests-side builders | import names only; no runtime contact in this phase |
| shard run -> measurement record | a close run of three serial shards recorded as figures | counts, seconds, failed ids |
| working tree -> history | protected tree with Wave 2D paths (T-1-11) | file paths |

Scope (CLAUDE.md § Scope): no live run, no target contact, no credential, no push, merge or
dispatch was made by this phase. `git diff --quiet 87b5711700d9c5446c81c4686210d3860d4d17b8 HEAD --
.gitignore pyproject.toml CLAUDE.md src schemas contracts docs` exits 0 (re-run by this audit).

---

## Threat Register

Status: `closed` = the enforcing check or the true accept rationale was found and holds at HEAD.
`closed*` = closed, with a limit stated in the Findings section (the row's claim is weaker than its
wording, or its only control is a one-time observation). No row is `open`.

Abbreviations of test files (all under `tests/`): SEAM = test_demo3_debt_seam_and_schema.py,
CLOS = test_demo3_debt_closure_allowlist.py, CALL = test_demo3_debt_reader_callers.py, SECR =
test_demo3_debt_security_rows.py, CHK = test_demo3_debt_checkout_independence.py, PINS =
test_demo3_debt_pins.py, REC = test_demo3_debt_records.py, CKP = test_demo3_debt_checkpoint.py,
MEAS = test_demo3_debt_suite_measurement.py. B = base commit
`87b5711700d9c5446c81c4686210d3860d4d17b8`. "run (earlier)" = in the 364/301 runs above.

### Plan 39-01 (4 rows)

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-01 | Tampering | audit bytes altered on commit | mitigate | Named: verify command comparing `git rev-parse HEAD:<audit>` with `git hash-object`. Re-run at HEAD: both print `a43fe761465f7a35cca3fbf6696511f9d1a14e9a`. The audit was added alone by `a5fa4d30c6` (one `A` line, parent `8a54a59463`). Standing backing: `REC` reads the audit from the blob at the literal `AUDIT_COMMIT` and `test_every_audit_item_is_dispositioned_exactly_once` (REC:524) recomputes all 43 item digests from it. The "equals the H recorded before staging" half is a one-time step not re-runnable | closed |
| T-39-02 | Tampering | `35-UAT.md` altered or a test marked passed | mitigate | Named: same command for the UAT path. Re-run at HEAD: blob and working file both `b676614dc317b1b1cf6023f4cfcaae127b1ed18c`; added alone by `4d51311281`. Standing: `PINS::test_the_uat_record_is_tracked_and_unchanged` (PINS:223) pins that blob. The file still reads `status: testing`, results `[pending]` | closed |
| T-39-03 | Tampering | unrelated protected-tree path staged (T-1-11) | mitigate | Named: `git show --name-status --format= HEAD` prints exactly one `A`; staged diff empty. Reconstructed from history: `git show --name-status` of `a5fa4d30c6` and of `4d51311281` each lists one `A` path and nothing else. The "before staging" check cannot be re-run. No standing test detects a stray staged path in a later commit | closed* |
| T-39-04 | Repudiation | unperformed UAT read as performed | accept | Plan's disposition (not a developer acceptance). Rationale true: UAT text still pending (above); `39-DISPOSITION.md` row TD35-01b reads "The UAT was not performed. No agent marked a test passed." | closed |

### Plan 39-02 (5 rows)

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-05 | Elevation of Privilege | later tests-side `demo3_*` module not banned (G4) | mitigate | `SEAM::test_no_src_closure_reaches_any_tests_side_demo3_module` (SEAM:117), `::test_no_src_file_spells_any_tests_side_demo3_module_name` (:123), `::test_every_tests_side_demo3_module_is_in_the_banned_set` (:96; stems listed a second way by `os.listdir`, each stem planted, a dropped stem reported), control `::test_a_module_missing_from_the_banned_set_is_reported` (:135). `test_demo3_seam_isolation.py` is unchanged since B (hand-kept literal still five tops, as T-39-09 says). Run (earlier). Scope stops at `tests/demo3_*.py` (R2 audit item) | closed |
| T-39-06 | Tampering | `src` file naming a tests-side module as a string | mitigate | `SEAM::test_no_src_file_spells_any_tests_side_demo3_module_name` runs the seam's `name_spelling_problems` over `src/**/*.py` with the derived names; floor 28 names, over 50 files swept. Run (earlier) | closed |
| T-39-07 | Tampering | entry acquisition output drifts from its schema (I4) | mitigate | `SEAM::test_the_entry_acquisition_output_is_valid_under_its_schema` (clean and mismatch fixtures, output captured by a spy on the acquisition call) and control `::test_an_undeclared_key_in_the_entry_acquisition_output_is_refused` (injects an undeclared key at the root and at a class node); `::test_the_schema_under_test_is_the_committed_closed_one` asserts `additionalProperties: false`. Run (earlier). Two fixtures only | closed |
| T-39-08 | Tampering | manifest figures moved while a `files` row is added (D39-12) | mitigate | Named: Task 1 command printing `True True`. Re-run at HEAD (`sec-manifest.py`): `manifest_version`, `measured`, `unsharded_collected`, each shard's `collected` and `seconds` equal the blob at B (`True`); non-shard keys equal; file counts 69/86/77 at B and 69/86/86 now (only shard 3 gained rows). Standing: `PINS::test_the_manifest_recorded_figures_equal_the_base_blob` (PINS:252) with control `::test_a_moved_recorded_figure_is_reported` | closed |
| T-39-09 | Repudiation | hand-kept `TEST_ONLY_TOPS` still names five tops | accept | Plan's disposition (planner reading, not a developer acceptance). Rationale true: `git diff` of `tests/test_demo3_seam_isolation.py` against B is empty; `39-DISPOSITION.md` § Differences records D39-01 as a "planner reading" | closed |

### Plan 39-03 (10 rows). Superseding rows T-39-10..16 are in the next section.

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-10 | Information Disclosure | supersedes T-38-10 | mitigate | `CLOS::test_the_phase_38_builders_import_closure_is_allowlisted` (CLOS:219, one node per builder, 7 builders) and `::test_a_planted_import_outside_the_allowlist_is_refused` (CLOS:336, 11 planted forms incl. urllib3, ctypes, xmlrpc, multiprocessing, ssl, socket in a package init). Run (earlier) | closed |
| T-39-11 | Information Disclosure | supersedes T-38-19 | mitigate | Same two nodes. Import evidence only; the run-time netblock stays defence in depth, as the row says | closed |
| T-39-12 | Information Disclosure | supersedes T-38-27 | mitigate | Same two nodes, request builder's closure (`demo3_run_request_builder`, `_endpoints`, `_draft` in BUILDERS) | closed |
| T-39-13 | Information Disclosure | supersedes T-38-43 | mitigate | Same two nodes, draft module closure | closed |
| T-39-14 | Information Disclosure | supersedes T-38-66 | mitigate | Same two nodes, gate and packet modules | closed |
| T-39-15 | Information Disclosure | supersedes T-38-89 | mitigate | Same two nodes, ruling builder | closed |
| T-39-16 | Information Disclosure | supersedes T-38-94 | mitigate | The two nodes plus `CLOS::test_the_allowlist_holds_no_network_capable_top` (CLOS:228: no allowlisted top meets the 14-name network-capable set; the non-stdlib tops are exactly jsonschema, referencing, yaml) | closed |
| T-39-17 | Tampering | dynamic import hidden in a non-root closure file | mitigate | `CLOS::test_a_planted_import_outside_the_allowlist_is_refused[dynamic_in_sibling]` (also `aliased_dynamic_reference`, `aliased_importlib`); the driving test asserts `dynamic_import_sites == []` for every builder (CLOS:225). Names refused: `__import__`, `import_module`, `exec`, `eval` | closed |
| T-39-18 | Tampering | allowlist comparison weakened | mitigate | `CLOS::test_the_allowlist_comparison_is_load_bearing` (CLOS:344; rewrites the `tops - allowed` limb in memory, shows the planted urllib3 goes unreported, restores) and `::test_a_clean_planted_tree_is_not_reported` (CLOS:328). Also `test_the_package_init_resolution_is_load_bearing` (CR39-C7) | closed |
| T-39-19 | Information Disclosure | network module inside jsonschema, referencing or yaml | accept | Plan's disposition (not a developer acceptance). Rationale true: the walk stops at third-party tops (`_walk`); the module docstring states "Limit (accepted, T-39-19)"; `39-DISPOSITION.md` § Limits and residuals states it; `tests.aa4_suite_netblock` is loaded by every governed run | closed |

### Plan 39-04 (7 rows)

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-20 | Tampering | replace ref substituting a blob a `demo2_*`/`demo3_*` caller reads (G5) | mitigate | `CALL::test_a_planted_replace_ref_substitutes_bytes_and_the_digest_binding_refuses_them` (CALL:342; throwaway repo, replace ref planted, reader returns the substitute, the git blob id and sha256 of the returned bytes differ from the original's) and `::test_every_reader_caller_binds_its_blob_digest` (CALL:282; structural: a hash call, a comparison and the pin name occur). Run (earlier). The planted test proves a digest comparison would refuse the bytes, not that each caller makes that comparison. See Finding F-2 | closed* |
| T-39-21 | Tampering | new reader caller outside the tables, or a binding weakened | mitigate | `CALL::test_every_reader_caller_binds_its_blob_digest` (site set must equal `BINDINGS` plus `RECORDS_ONLY`; CR39-W8 also counts aliases, `getattr` strings, `partial`) and control `::test_a_caller_without_a_binding_is_reported` (4 planted forms: no hash, missing function, in neither table, no comparison); `::test_a_renamed_reference_to_the_read_is_a_read_site` (6 forms). Scope: `demo2_*`, `demo3_*`, the launcher and their tests only; thirteen other `src` modules (`demo0_*`, `demo1a_*`, `stream_git_object_provider`) also name the read and are outside the scope. See F-2 | closed* |
| T-39-22 | Information Disclosure | registers 37-SECURITY `network-loopback` flag: share leg retargeted to a remote host | mitigate | `SECR::test_the_loopback_legs_address_only_loopback_hosts` (SECR:214; floor 6 host sites in the seal and launcher tests; every host in `{localhost, 127.0.0.1}`; non-literal `host` keyword or default and f-string share path reported, CR39-W6) with controls `::test_a_planted_remote_host_is_refused[default, keyword, share_literal]` (SECR:232), `::test_a_host_that_is_not_a_literal_is_reported` (7 forms), `::test_a_lambda_host_default_is_read_like_a_def_default`. Run (earlier). CR39-W6 is open in part: positional hosts, `+` concatenation and forward-slash share paths are read by no rule. See F-4 | closed* |
| T-39-23 | Repudiation | supersedes T-37-90: sweep module weakened | mitigate | `SECR::test_the_four_existing_sweep_modules_are_unchanged_since_phase_37` (SECR:250; blobs at `787de8ac71` vs HEAD vs disk, raw bytes when the baseline holds CR) with control `::test_a_changed_sweep_module_is_reported` (SECR:261) and `::test_a_cr_bearing_baseline_is_compared_with_the_disk_by_raw_bytes`. Command re-run: `git diff --quiet 787de8ac71f0fd1f268cd2bb9b7f277784a1d092 HEAD --` the four files exits 0 (`T23=0`); porcelain for the four files is empty | closed |
| T-39-24 | Tampering | certified reader still applies replace refs | accept | Plan's disposition (Deferred in 39-CONTEXT; not a developer acceptance unless the checkpoint rows say so). Rationale true: `src/hayes_verify/demo1a_git_reader.py` unchanged since B (`src` diff empty); `CALL::test_no_caller_can_set_a_no_replace_environment` (CALL:358) exists and fails if the reader gains a replace-named env name or config override; limit named in `39-DISPOSITION.md` § Limits | closed |
| T-39-25 | Tampering | cross-file consumer of a tests-side read helper | accept | Plan's disposition. Rationale true: the `CALL` docstring states "functions in another file that consume a tests-side helper's return value are outside the table"; `39-DISPOSITION.md` § Limits repeats it | closed |
| T-39-80 | Tampering | `RECORDS_ONLY` caller hashes but compares no pin | accept | Plan's disposition. Rationale true: `CALL.RECORDS_ONLY` holds exactly four entries (criteria builder, ruling builder, run-request ruling builder, field measurement), each with a stated reason; `test_every_reader_caller_binds_its_blob_digest` asserts each has a hash call and a non-empty reason and does not call them bound; named in `39-04-SUMMARY.md` and `39-DISPOSITION.md` § Limits | closed |

### Plan 39-05 (7 rows)

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-26 | Denial of Service | GATE-02 binding fails falsely on a CRLF checkout, builder side | mitigate | `CHK::test_the_on_disk_checkpoint_comparison_is_checkout_independent` (CHK:91; CRLF copy synthesized from the blob, vacuity guard, planted via a `read_bytes` stub, nothing written). Run (earlier). RED observed once (T-39-30) | closed |
| T-39-27 | Denial of Service | same false failure through two header digests | mitigate | `CHK::test_the_skeleton_header_digests_are_checkout_independent` (CHK:120). Run (earlier). Precondition `test_the_header_inputs_hold_no_cr_at_head` (CR39-W9) | closed |
| T-39-28 | Tampering | normalisation hides a real content change | mitigate | `CHK::test_a_changed_on_disk_checkpoint_is_refused_under_both_line_endings` (CHK:98), `::test_a_changed_request_or_draft_moves_the_header_digest` (CHK:129), `::test_the_normalisation_never_hides_a_lone_cr_or_a_cr_bearing_blob` (CHK:140), `::test_the_on_disk_comparison_is_load_bearing` (CHK:152; rewrites the comparison limb in memory). One form is hidden by design for the header digests: a single CRLF among LF endings (the test comment says so) | closed |
| T-39-29 | Tampering | builder edit moves the ruling record's bytes | mitigate | `CHK::test_the_ruling_record_bytes_are_unmoved` (CHK:168; sha256 pinned, equal at HEAD and on disk, rebuild equals the file) plus the existing `test_demo3_run_request_ruling_record.py::test_run_request_record_binds_to_the_ruling_commit`. Command re-run: `git diff --quiet B HEAD -- docs` exits 0 | closed |
| T-39-30 | Repudiation | RED claimed from an import error | mitigate | Named: Task 1 acceptance (`2 failed` and no `error`; the ledger quotes assertion lines). Evidence: `39-RED-OBSERVATIONS.md` § "39-05 Task 1 -- RED" holds pytest's verbatim line `2 failed, 7 passed in 24.56s` and both `AssertionError` lines with test file lines. This is a one-time observation: the builders were edited afterwards and the RED cannot be reproduced. A record, not a standing control. See F-1 | closed* |
| T-39-31 | Tampering | existing assertion weakened to make the fix pass | mitigate | Named: `git diff B HEAD --stat --` the four existing test files prints nothing. Re-run at HEAD: prints nothing. No test enforces it; the command is standing only if someone runs it. See F-1 | closed* |
| T-39-32 | Denial of Service | three working-tree assertions in the ruling-record test still fail on CRLF | accept | Plan's disposition (D39-26 developer stop). Rationale true: the test file is unchanged since B; the assertions are named in `CHK` docstring and carried as row TD38-01b (`checkpoint:G5`) in `39-DISPOSITION.md`. What the checkpoint blob holds for G5 is not restated here | closed |

### Plan 39-06 (5 rows)

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-33 | Tampering | cited Scope-amendment section of CLAUDE.md altered | mitigate | `PINS::test_the_cited_scope_amendment_section_is_pinned` (PINS:112; length 1830 and sha256 at the commit, at HEAD and on disk; heading matches the request's cited section) with controls `::test_the_section_pin_refuses_an_edit[4 forms]` (PINS:160) and `::test_the_section_pin_survives_an_appended_section` (PINS:134). `CLAUDE.md` diff against B is empty. Run (earlier) | closed |
| T-39-34 | Tampering | shipped record of Phases 33 to 38 edited in place (D39-22) | mitigate | `PINS::test_the_shipped_records_of_phases_33_to_38_are_unchanged` (PINS:196; 210 base records by blob id, only `35-UAT.md` added) with control `::test_a_changed_shipped_record_is_reported[changed_blob, removed_path, extra_path]`. Command re-run: `git diff --name-status B HEAD -- ':(glob).planning/phases/3[3-8]-*/**'` prints exactly `A .planning/phases/35-acquisition-for-the-four-classes/35-UAT.md`. Compares committed blobs; an uncommitted edit is not seen | closed |
| T-39-35 | Tampering | `35-UAT.md` edited after commit | mitigate | `PINS::test_the_uat_record_is_tracked_and_unchanged` (PINS:223; HEAD blob id pinned, working file equal to the blob). Re-run of the blob comparison: equal | closed |
| T-39-36 | Tampering | manifest recorded figures moved | mitigate | `PINS::test_the_manifest_recorded_figures_equal_the_base_blob` (PINS:252) with control `::test_a_moved_recorded_figure_is_reported[seconds, collected, unsharded_collected]` (PINS:260); an added `files` row passes. Figures re-compared by `sec-manifest.py`: equal | closed |
| T-39-37 | Denial of Service | next milestone's appended amendment turns a pin red | accept | Plan's disposition. Rationale true: the section is bounded by the next `## ` heading and `PINS::test_the_section_pin_survives_an_appended_section` shows an appended section passes; the hand-off `39-HANDOFF-CR38R3-W3.md` exists and says the whole-file prefix pin (9477 bytes) passes appended bytes | closed |

### Plan 39-07 (6 rows)

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-38 | Spoofing | row reading `ruled` with no developer quote | mitigate | Named: Task 1's one-time command printing `43 True 14 12 []` (not re-run; the full command is in the plan; its tally pins are superseded by the later 15/36/5 state). Permanent: `REC::test_cited_rulings_match_their_source_bytes` (REC:983; 14 cites, quote on one line of its anchored block at the cited commit, ancestry, 12-character quote floor, anchors pinned, `CITES_DIGEST`) with controls `::test_a_planted_altered_quote_or_non_ancestor_is_refused[10 forms]` (REC:1044), `::test_a_short_quote_is_refused_for_every_cite` (REC:1099), `::test_a_row_ruled_on_a_citation_that_does_not_list_it_is_reported`. Run (earlier) | closed |
| T-39-39 | Repudiation | audit item dropped, duplicated or reordered | mitigate | Named: the same one-time command. Permanent: `REC::test_every_audit_item_is_dispositioned_exactly_once` (REC:524; 43 parents by digest, 56 leaves, order) with controls `::test_a_planted_row_defect_is_reported[10 forms]` (REC:543) and `::test_a_malformed_row_raises_rather_than_being_dropped` (REC:556). Run (earlier) | closed |
| T-39-40 | Tampering | Phase 33-38 record edited to fix a stale statement | mitigate | `PINS::test_the_shipped_records_of_phases_33_to_38_are_unchanged` and the `git diff --name-status` command; both as T-39-34 (command re-run: one `A` line) | closed |
| T-39-41 | Spoofing | GATE-02 ruling re-ruled, paraphrased or described as suspect | mitigate | The existing `test_demo3_run_request_ruling_record.py::test_the_record_is_judged_against_the_checkpoint_at_head` exists and the Phase 38 directory is byte-unchanged since B and since R39 (`git diff --quiet` exit 0). `REC` cites C01..C05 from the blob at `d667f67bdae58ed821e0758f7c6423d7d730e7a7` and pins them (`GATE_ANCHORS`, `GATE_QUOTE_CELL`). That the new record never describes the ruling as suspect is a reading by this audit of `39-DISPOSITION.md` § Cited rulings, not a test | closed |
| T-39-42 | Repudiation | relayed copy presented as the developer's original | accept | Plan's disposition (it cites D39-19 as the developer's listing; the cited content is not restated here). Rationale true: row TD38-07a and § Differences both say the words are cited from a relayed copy | closed |
| T-39-43 | Elevation of Privilege | hand-off read as authority to append the amendment | accept | Plan's disposition. Rationale true: `39-HANDOFF-CR38R3-W3.md` has a section "What this hand-off does not do" ("It does not apply the amendment ... is not a ruling"); `CLAUDE.md` unchanged since B and pinned by `PINS` and the whole-file prefix pin | closed |

### Plan 39-08 (8 rows)

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-44 | Repudiation | audit item missing, duplicated or reordered in the record | mitigate | `REC::test_every_audit_item_is_dispositioned_exactly_once` with controls `::test_a_planted_row_defect_is_reported` and `::test_a_malformed_row_raises_rather_than_being_dropped`. Run (earlier) | closed |
| T-39-45 | Spoofing | closed row names no test or a nonexistent one | mitigate | `REC::test_closed_rows_name_existing_test_nodes` (REC:536; `closed_row_problems` also checks file-name case via `_spelled_as_listed`); controls inside `test_a_planted_row_defect_is_reported[closed_without_a_node, closed_naming_a_missing_node]`; `test_the_closed_rows_and_their_test_nodes_are_pinned`. It proves a named function exists, not that it proves the row's claim | closed |
| T-39-46 | Tampering | quoted ruling differs from source, other block, or non-ancestor commit | mitigate | `REC::test_cited_rulings_match_their_source_bytes` with control `::test_a_planted_altered_quote_or_non_ancestor_is_refused` (altered quote, quote from another block, non-ancestor, unreadable, absent file) | closed |
| T-39-47 | Repudiation | hand-off names a nonexistent test | mitigate | `REC::test_the_handoff_names_the_authorizes_nothing_test` (REC:569; node id must be present and exist, headings present; planted absence, rename and heading removal each reported) | closed |
| T-39-48 | Repudiation | superseding statement asserts a current truth nobody re-read | mitigate | `REC::test_the_superseding_statements_rest_on_measured_facts` (REC:1214). Run (earlier) | closed |
| T-39-49 | Repudiation | re-audit lists an item the record never dispositioned | accept | Plan's disposition. Rationale true: nothing in the tree runs the comparison on the real re-audit. The function and its proof of firing exist (`REC::test_a_later_audit_item_absent_from_the_record_is_reported`, REC:1236). I ran the named comparison on `v5.0-MILESTONE-AUDIT-R2.md`: it returns 29 messages, not the `[]` the plan expected (3 reworded and 26 new items). The accept row's expected output is therefore not met; the control fired as designed. See F-7 | closed |
| T-39-50 | Denial of Service | new test file trips the consumption-record sweep | mitigate | Standing: `test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` exists; it was in the orchestrator's 364 (earlier) and the 39-11 readiness list (`1 passed in 19.43s`). The AST command is a one-time step not re-run | closed |
| T-39-51 | Spoofing | tests taken as proof wording is fair or an item accepted | accept | Plan's disposition. Rationale true: `REC` docstring: "It cannot tell whether a row's wording is fair, it records no acceptance and it rules on nothing" | closed |

### Plan 39-09 (6 rows)

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-52 | Spoofing | skeleton written with a filled ruling field | mitigate | `CKP::test_the_checkpoint_record_states_its_own_status` (CKP:446; status must equal the status derived from the blocks; every block valid). The `grep -c ... 7` / `1` counts were valid for the skeleton only and cannot be re-run on the performed record. Run (earlier) | closed |
| T-39-53 | Repudiation | question omits an id of its group or names another group's | mitigate | `CKP::test_each_checkpoint_question_names_exactly_its_groups_ids` (CKP:457; ids per group equal the routed set, no id twice) with planted forms `covers_rows_missing_an_id` and `follow_up_covering_a_row_outside_its_parent` in `::test_planted_checkpoint_defects_are_reported` (CKP:875, both strings present) | closed |
| T-39-54 | Tampering | question reworded or option relabelled | mitigate | `CKP::test_the_checkpoint_questions_are_pinned` (CKP:484; `QUESTIONS_DIGEST` over all blocks, headers, option line per block, the word "recommend" absent) with planted forms `question_reworded`, `options_reordered` | closed |
| T-39-55 | Tampering | seven Phase 38 decisions misquoted in G6 | mitigate | `CKP::test_the_decisions_question_quotes_the_seven_from_the_source_blob` (CKP:470; 7 bullets from the source blob; order swap, altered bullet and a short list each reported) | closed |
| T-39-56 | Spoofing | row `ruled` when its group was declined, Other or unasked | mitigate | `CKP::test_a_checkpoint_bound_row_reads_ruled_only_after_an_accept` (CKP:1216; planted: no commit, declined, unasked, typed Other, non-ancestor, commit changing more than the record, row outside the accepted group), `::test_the_ruled_row_rule_is_load_bearing` (CKP:1257), `::test_an_accept_in_another_groups_block_does_not_rule_a_row`. Run (earlier) | closed |
| T-39-57 | Spoofing | answer written by an agent that the developer did not give | accept | Plan's disposition; the control is the human checkpoint of plan 39-10. Rationale true: no test can tell; see "Human checkpoint". No ruling is recorded or described here | closed |

### Plan 39-10 (8 rows). Human checkpoint rows T-39-58..65.

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-58 | Spoofing | agent-authored or relayed answer recorded as the developer's (T-1-07) | mitigate | A `checkpoint:human-verify gate="blocking"` task in an `autonomous: false` plan. Structure verified (see "Human checkpoint"): `39-10-PLAN.md` line 10 `autonomous: false`, line 160 `<task type="checkpoint:human-verify" gate="blocking">`; the record was committed alone at `ac4940634d` (one parent `3069507ff4`, one `M` path, in HEAD's history, HEAD file byte-equal to that blob). Task 1's pre-gate command is a one-time step. Nothing here judges the answers | closed |
| T-39-59 | Elevation of Privilege | checkpoint skipped or auto-approved | mitigate | `CKP::test_the_gate_plan_is_not_autonomous_and_blocks_on_a_human` (CKP:498; `autonomous: true`, an `auto`-typed task and a missing `gate="blocking"` each reported; exactly one blocking task). Run (earlier). Plan file still carries both. It reads the plan text; it cannot see how a runner behaves | closed |
| T-39-60 | Repudiation | partial ruling read as full, one group inferred from another, Other turned into acceptance | mitigate | `CKP::test_a_checkpoint_bound_row_reads_ruled_only_after_an_accept` and `::test_planted_checkpoint_defects_are_reported` (named in the row, both exist); `::test_a_row_is_ruled_only_by_an_accept_in_its_routed_group`, `::test_the_two_labels_and_other_leave_the_other_blocks_unruled`. Run (earlier). The Task 2 verify command is a one-time step | closed |
| T-39-61 | Tampering | question or label reworded at ask time | mitigate | `CKP::test_the_checkpoint_questions_are_pinned` (digest over the committed record; fails on any differing question or options line) and `::test_the_skeleton_is_pinned_before_and_after_any_answer`. "Printed from the committed record, not retyped" is a procedure step, not checkable now | closed |
| T-39-62 | Tampering | tracking or disposition write between K39 and R39 | mitigate | Named: `git log --name-only K39..T` prints only the ledger path; `git rev-list --count K39..T` is 0 before R39. Reconstructed: `K39` = `3069507ff4`; `git log --format= --name-only 3069507ff4..ac4940634d` prints only `39-CHECKPOINT-DEBT-ACCEPTANCE.md`; `git rev-list --count` of that range is 1; `git show --name-status` of R39 lists exactly that file. Valid at one commit; no standing test | closed* |
| T-39-63 | Elevation of Privilege | an answer acted on: run started, CLAUDE.md edited, GATE-02 record changed | mitigate | Named: `git status --porcelain -- CLAUDE.md` is empty and `git diff --quiet K39 HEAD -- src tests docs <disposition> <phase 38>` exits 0 at R39. The second cannot be re-run: tests and the disposition record changed after R39 by plans 39-11 and 39-12, by design. Re-run what still holds: porcelain for `CLAUDE.md` is empty; `git diff --quiet ac4940634d HEAD -- src docs CLAUDE.md .planning/phases/38-closing-gate-run-request-blocking-ruling` exits 0. No run was started (Scope; `src` and `docs` unchanged since B) | closed* |
| T-39-64 | Spoofing | meaning of an answer changed in transcription | accept | Plan's disposition (not a developer acceptance). Rationale true as far as it claims: offered labels are pinned and fail closed (`test_every_offered_label_is_recordable`, `test_every_typed_answer_the_dialog_can_return_is_recordable`), the record is committed and readable. Transcription fidelity is not tested; not judged here | closed |
| T-39-65 | Repudiation | performed answer later re-ruled, rewritten or discarded | accept | Plan's disposition. Rationale true: R39 was last in the plan; afterwards `CKP::test_every_accepted_row_reads_ruled_and_every_ruled_row_was_accepted` (CKP:2163) binds each ruled row to the record's blob at its cited commit, requires that commit to change only the record, and compares the on-disk bytes (raw, no normalisation) with that blob; `git diff --quiet ac4940634d HEAD --` the record exits 0 | closed |

### Plan 39-11 (6 rows)

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-66 | Spoofing | row turned `ruled` that the developer did not accept | mitigate | `CKP::test_every_accepted_row_reads_ruled_and_every_ruled_row_was_accepted` (CKP:2163) with eight planted forms in `::test_a_disposition_that_disagrees_with_the_checkpoint_is_reported` (declined_but_ruled, other_but_ruled, accepted_left_open, missing_from_carried, carried_but_accepted, two_commits, disk_one_byte, listed_twice) and the existing `::test_a_checkpoint_bound_row_reads_ruled_only_after_an_accept`. Run (earlier) | closed |
| T-39-67 | Repudiation | accepted row left open or open row not carried by name (D39-20) | mitigate | Same test (reverse direction and `## Carried forward (NOT YET RULED)` list, `carried_forward`, `tally_problems`, `carried_section_problems`). Run (earlier). The fixes of rounds 4 and 5 for the carried section and tally ordering had no review after round 5 | closed |
| T-39-68 | Tampering | performed record edited, re-ruled or "re-verified" after R39 | mitigate | Named: `git diff --quiet R39 HEAD --` the record exits 0. Re-run: exit 0 (`CKPT_EXIT=0`). Standing: the test above reads the record's blob at each ruled row's commit and requires that commit to change only the record (`_real_commit_facts`), and compares disk bytes with the blob | closed |
| T-39-69 | Tampering | non-checkpoint rows changed by the update | mitigate | `REC::test_every_audit_item_is_dispositioned_exactly_once` (in the verify command) plus `REC::test_the_closed_rows_and_their_test_nodes_are_pinned` and `closed_pin_problems` (pinned closed rows stay on their pinned nodes; citation-ruled rows pinned). The "11 closed, sum 56" tally command was valid at 39-11 only; the later last tally line reads 15/36/5 and `test_the_latest_tally_line_must_equal_the_counted_states` (CKP:2300) checks it | closed |
| T-39-70 | Denial of Service | Phase 39 test or disturbed pin failing first in the close run | mitigate | Named: Task 2 verify over the eight files reads 0 failed, wave pins run on their own. Evidence: `39-11-SUMMARY.md` quotes `241 passed in 158.04s` and the individual pin runs. A one-time observation of a past state; the standing outcome is that the close run completed with only known failed ids (`MEAS::test_the_run_failures_are_only_the_known_ids`, MEAS:405). See F-1 | closed* |
| T-39-71 | Repudiation | row pulled out for a fix closed without a gap plan | accept | Plan's disposition. Rationale true: the five G2 rows (TD34-01, TD36-04, TD38-10, TDMS-02, TDMS-03) read NOT YET RULED in `39-DISPOSITION.md` and are listed by id under "Carried forward"; no gap plan exists | closed |

### Plan 39-12 (8 rows)

| Threat ID | Category | Component | Disposition | Mitigation (as named) and evidence | Status |
|-----------|----------|-----------|-------------|-------------------------------------|--------|
| T-39-72 | Tampering | figure typed from the prompt or adjusted | mitigate | `MEAS::test_the_measurement_record_holds_the_close_run_figures` (MEAS:308; canonical JSON, key sets, `measurement_problems`, snapshot equals the manifest, each shard's seconds equals its summary line; planted dropped id, shifted seconds and moved snapshot reported) and `::test_each_shards_counts_equal_its_summary_line_and_its_files_the_manifests` (MEAS:591). Run (earlier). Limit: the shard outputs the figures and `output_sha256` were taken from are not in the repository, so "read from the run's output" cannot be re-checked. See F-5 | closed* |
| T-39-73 | Denial of Service | shard over two hours unnoticed | mitigate | `MEAS::test_every_measured_shard_is_inside_the_two_hour_limit` (MEAS:340), controls `::test_a_planted_over_limit_shard_is_refused` (MEAS:387), `::test_shards_over_the_resharding_threshold_are_reported_not_failed` (MEAS:348), `::test_the_two_hour_limit_is_exclusive_and_the_shard_limbs_fire_alone`. Run (earlier). Recorded seconds 5959.28, 5070.82, 5269.63 | closed |
| T-39-74 | Repudiation | new failure hidden among the known ones | mitigate | `MEAS::test_the_run_failures_are_only_the_known_ids` (MEAS:405; 9 shard-tool ids plus 2 S13 ids = 11; planted unknown id and a shifted known list reported). Run (earlier) | closed |
| T-39-75 | Tampering | record bound to a commit that is not the one measured | mitigate | `MEAS::test_the_measured_run_commit_is_in_history` (MEAS:394) and, from round 5, `::test_the_record_names_the_measured_commit_and_is_absent_from_it` (MEAS:517; literal `RUN_COMMIT` d0667e2278, record and test file absent from that tree, file lists equal the manifest at that commit; planted base commit and HEAD each reported). Named command `git diff --quiet "$RUN_COMMIT" HEAD -- src tests docs`: `src` and `docs` still exit 0 against `d0667e2278`; `tests` does not, by design (the test file, the manifest and the checkpoint test changed). The in-history test alone passes for any ancestor (CR39R5-C1), which the round-5 test repairs. That fix had no later review. See F-6 | closed* |
| T-39-76 | Tampering | Wave 2D file committed or untracked set drifting | mitigate | `MEAS::test_the_manifest_untracked_files_are_pinned` (MEAS:424; 13 files) with control `::test_a_planted_tracked_or_extra_file_moves_the_untracked_set[2 forms]` (MEAS:444). Command re-run: `git ls-files tests` with the plan's three names prints `0`. Run (earlier) | closed |
| T-39-77 | Tampering | manifest recorded figures moved while the last `files` row is added | mitigate | `PINS::test_the_manifest_recorded_figures_equal_the_base_blob` (exists since 39-06); figures re-compared: equal; only shard 3 gained rows (77 to 86) | closed |
| T-39-78 | Repudiation | measured tree differs from the final tree by this plan's own commit | accept | Plan's disposition. Rationale true: `MEAS` docstring states the difference; the record binds `run_commit`; `git diff --name-status d0667e2278 HEAD -- src tests docs` lists only `tests/suite_shards.json`, `tests/test_demo3_debt_checkpoint.py` and the new `tests/test_demo3_debt_suite_measurement.py` | closed |
| T-39-79 | Denial of Service | clean checkout fails the partition test (13 untracked assigned files) | accept | Plan's disposition. Rationale true: D39-15 pins the set (T-39-76) and leaves the failure; the 13 files are untracked at HEAD. Row TD33-04b (`checkpoint:G1`) reads `ruled` in `39-DISPOSITION.md`; what the checkpoint blob holds for G1 is the blob's and is not restated here | closed |

---

## Superseding rows

Byte-unchanged check (run by this audit): `git diff --quiet
87b5711700d9c5446c81c4686210d3860d4d17b8 HEAD -- .planning/phases/37-fixture-end-to-end-package/37-SECURITY.md`
printed `EXIT=0`, and the same for `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-SECURITY.md`
printed `EXIT=0`. Both files are read-only here and were not edited.

| Superseding row | Supersedes | Row in the earlier file (read) | Test that exists and covers the claim |
|-----------------|-----------|---------------------------------|----------------------------------------|
| T-39-10 | T-38-10 (38-SECURITY line 92) | module importing the transport or a network-capable module; closed on `import_problems(strict=True)==[]` (a ten-head denylist, CR38-W3) | `CLOS::test_the_phase_38_builders_import_closure_is_allowlisted` for `demo3_run_request_endpoints` and the other six, exact top-set equality, plus the planted-form control |
| T-39-11 | T-38-19 (line 101) | run of the tests contacting the network through a module the phase added | same node; run-time netblock stays defence in depth |
| T-39-12 | T-38-27 (line 109) | agent contacting or resolving the target while building the request | same node for `demo3_run_request_builder`, `_endpoints`, `_draft`, `_imports` closures (import evidence only) |
| T-39-13 | T-38-43 (line 125) | draft module reaching a network-capable import | same node for `demo3_run_request_draft` |
| T-39-14 | T-38-66 (line 148) | gate or packet module reaching a network-capable import | same node for `demo3_run_request_gate`, `demo3_run_request_packet` |
| T-39-15 | T-38-89 (line 171) | ruling builder reaching a network-capable import | same node for `demo3_run_request_ruling_builder` |
| T-39-16 | T-38-94 (line 176) | a Phase 38 module reaching the transport or a network-capable import | same node for all seven, plus `test_the_allowlist_holds_no_network_capable_top` |
| T-39-22 | `network-loopback` flag of 37-SECURITY § Unregistered Flags (line 252; no row there) | share leg retargeted from loopback to a remote host | `SECR::test_the_loopback_legs_address_only_loopback_hosts` and controls; limited by CR39-W6 (F-4) |
| T-39-23 | T-37-90 (line 152, closed*; its named test over-claims, 37-SECURITY lines 188 and 214) | existing sweep modules weakened | `SECR::test_the_four_existing_sweep_modules_are_unchanged_since_phase_37` diffs four blobs; the earlier test did not diff anything |

The seven builders in `CLOS.BUILDERS` are exactly the seven `tests/demo3_run_request_*.py` files
the Phase 38 hygiene test counts (`assert len(helpers) == 7`), so the superseding set is the
superseded set. The old denylist test (`test_demo3_run_request_hygiene.py:518`) still exists beside
the new one (R2 audit). The prompt's "T-39-90" is read as T-37-90 of `37-SECURITY.md`; no T-39-90
exists (the register ends at T-39-80).

---

## Human checkpoint

CLAUDE.md: a `checkpoint:human-verify` gate is a valid mitigation and is never satisfied by agent
text. Verified, structure only, by git facts re-run in this audit:

- `ac4940634d5f80a7b71095f336d69a8ca6329503`: `git rev-list --parents -n1` shows one parent,
  `3069507ff4b5ca8eaaa5c277c19de6a3379b84ec`; `git show --name-status --format=` shows one path,
  `M .planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md`;
  `git rev-list HEAD | grep -cx <full sha>` prints `1` (in HEAD's history).
- `git diff --quiet ac4940634d... HEAD -- <that record>` exits 0: the record at HEAD is
  byte-identical to the blob at that commit. A raw-byte count of CR in the file is 0.
- `39-10-PLAN.md`: `autonomous: false` (line 10); one `<task type="checkpoint:human-verify"
  gate="blocking">` (line 160); `test_the_gate_plan_is_not_autonomous_and_blocks_on_a_human` is the
  standing check.
- The 39-10 SUMMARY states its deviations were orchestrator decisions, none a developer ruling.

I did not re-rule, re-ask, "re-verify the answers" or characterize any answer, and I record no
ruling here. Rows T-39-57, 64, 65 are the plan's accepted risks about the gate itself. Rows
elsewhere that cite a checkpoint group (T-39-32 via TD38-01b, T-39-79 via TD33-04b) are closed on
the record's structure and on the plan's own accept rationale; whatever the developer selected is
what the blob holds, and nothing in this file adds to it.

---

## Accepted Risks Log

All 18 accept rows. "Accepted By" is the PLAN's disposition (an accept row in the plan's
`<threat_model>`), not a developer acceptance, unless the cell names a developer record; where it
does, this file points to that record and repeats nothing from it.

| Risk ID | Threat Ref | Rationale (as written in the plan, checked true at HEAD) | Accepted By | Date |
|---------|------------|-----------------------------------------------------------|-------------|------|
| AR-39-01 | T-39-04 | UAT file text still pending; no test can show a human procedure was not carried out; disposition row TD35-01b states it was not performed | plan 39-01 disposition | 2026-10-13 |
| AR-39-02 | T-39-09 | D39-01 closed by a new test alone; hand-kept `TEST_ONLY_TOPS` literal not edited; derived set supersedes it | plan 39-02 disposition (planner reading) | 2026-10-13 |
| AR-39-03 | T-39-19 | allowlist walk stops at third-party tops (jsonschema, referencing, yaml); the run-time netblock is the defence behind it | plan 39-03 disposition | 2026-10-13 |
| AR-39-04 | T-39-24 | certified reader still applies replace refs; editing it is a ruled change, Deferred in 39-CONTEXT; guard test records the limit | plan 39-04 disposition; Deferred per 39-CONTEXT | 2026-10-13 |
| AR-39-05 | T-39-25 | cross-file consumers of a tests-side read helper are outside the caller table | plan 39-04 disposition | 2026-10-13 |
| AR-39-06 | T-39-80 | four `RECORDS_ONLY` callers record a digest and bind none; not claimed as bound | plan 39-04 disposition; limit carried to `39-DISPOSITION.md` | 2026-10-13 |
| AR-39-07 | T-39-32 | three working-tree assertions in the ruling-record test stay checkout-dependent (D39-26 developer stop); carried as TD38-01b | plan 39-05 disposition; row routed to checkpoint G5 | 2026-10-13 |
| AR-39-08 | T-39-37 | an appended CLAUDE.md section passes the section pin; the whole-file prefix pin is covered by the hand-off | plan 39-06 disposition | 2026-10-13 |
| AR-39-09 | T-39-42 | the original "leave it as is, keep going" message is in no committed file; cited from a relayed copy, disclosed in TD38-07a | plan 39-07 disposition (names D39-19) | 2026-10-13 |
| AR-39-10 | T-39-43 | the hand-off is prose; it says it authorizes nothing | plan 39-07 disposition | 2026-10-13 |
| AR-39-11 | T-39-49 | nothing in the tree runs the re-audit comparison; the function and its control exist; run once by the orchestrator and by this audit (29 messages) | plan 39-08 disposition | 2026-10-13 |
| AR-39-12 | T-39-51 | tests compare ids, states and bytes; they judge no wording and record no acceptance | plan 39-08 disposition | 2026-10-13 |
| AR-39-13 | T-39-57 | no test tells an agent-typed answer from the developer's; control is the blocking human checkpoint | plan 39-09 disposition | 2026-10-13 |
| AR-39-14 | T-39-64 | no test verifies the recorded label is the one given; labels are pinned and fail closed | plan 39-10 disposition | 2026-10-13 |
| AR-39-15 | T-39-65 | cannot occur within plan 39-10; after R39 carried by plan 39-11's test | plan 39-10 disposition | 2026-10-13 |
| AR-39-16 | T-39-71 | a gap plan not yet written cannot be shown; the five G2 rows are NOT YET RULED and listed by id | plan 39-11 disposition (D39-20 terms) | 2026-10-13 |
| AR-39-17 | T-39-78 | a test that reads the record cannot be in the tree the run measured; record binds `run_commit` | plan 39-12 disposition | 2026-10-13 |
| AR-39-18 | T-39-79 | clean checkout fails the partition test while 13 assigned files are untracked; set pinned | plan 39-12 disposition; row TD33-04b routed to checkpoint G1 | 2026-10-13 |

*Accepted risks do not resurface in future audit runs.*

---

## Findings (caveats on closed rows)

**F-1. Eleven `mitigate` rows name no test (T-39-01, 02, 03, 08, 30, 31, 58, 62, 63, 68, 70).**
CLAUDE.md says a `mitigate` row with no named enforcing check "must not be written". Per row:
T-39-58 is a human checkpoint (valid). T-39-01, 02, 08, 68 each have a standing test behind them
and the named command holds at HEAD (closed). T-39-03, 31, 62, 63 name commands: T-39-31 holds at
HEAD (empty diff) but nothing enforces it; T-39-03 and T-39-62 were valid at one commit and are
reconstructed from history; T-39-63's second half cannot be re-run because the disposition record
and tests moved afterwards by design. T-39-30 and T-39-70 describe one-time observations (a RED
once seen; a readiness run once made). These six are `closed*`: true when observed or re-derived,
not standing controls. They are a form defect in the plans, not a failed mitigation. No code
change is needed; a future plan should carry such rows as `accept` or add a test.

**F-2. G5 / T-39-20, 21 are weaker than their wording.** The certified reader still applies
replace refs (`demo1a_git_reader.py` unchanged; `test_no_caller_can_set_a_no_replace_environment`
records the limit). Of ten real callers, six are in `BINDINGS` and four in `RECORDS_ONLY` bind
nothing (T-39-80). The `BINDINGS` check is structural (a hash call, a comparison and the pin name
occur in the function), not proof the comparison is of that digest with that pin; the planted-ref
test proves the arithmetic of refusal, not any caller's behaviour. Scope is `demo2_*`/`demo3_*`,
the launcher and their tests; thirteen other `src` modules outside it (for example
`demo1a_applicability_resolution.py`) also name the read. The R2 audit and the verifier both
question the word "closed" for TD37-02; that is the developer's judgement and is not made here.

**F-3. Import allowlist (T-39-10..18).** It proves the top-level names reached by each builder's
static closure. It does not walk third-party insides (accepted, T-39-19), and the wide builders
(gate, packet, ruling builder) are allowed `subprocess`, `os` and `sys`, which are not in the
network-capable set; so "no network-capable import" is shown for the 14 named tops, not for every
way a process can be started. Calls other than `__import__`, `import_module`, `exec`, `eval` are
not inspected. This is at least as strong as the superseded ten-head denylist over the same seven
modules.

**F-4. CR39-W6 is open in part (T-39-22).** Non-literal `host` keywords and defaults, and f-string
share paths, are now reported. A positional host, a `+` concatenation and a forward-slash share path
are read by no rule (the module's docstring lists unread forms). The floor of six host sites
catches a retargeted existing leg, not a new leg written in an unread form.

**F-5. Raw run outputs are absent (T-39-72).** `output_sha256` and the figures cannot be
re-derived from the shard outputs because those files are not in the repository. The tests check
the record's internal consistency, its summary lines, its file lists against the manifest at the
run commit, and a literal commit pin. Measured figures are carried from `39-SUITE-RUN.md`.

**F-6. T-39-75's named command no longer exits 0 for `tests`.** Three test-side files changed after
`d0667e2278` as designed. `src` and `docs` still match. The standing control is the round-5 test.

**F-7. T-39-49.** The named comparison returns 29 messages on the real re-audit (the plan expected
`[]`). That is the control working: the re-audit holds 26 new items and three reworded ones.

**F-8. Stale text in records no check reads.** `39-DISPOSITION.md` row TD38-04 still says its test
is "not yet in the tree" and its § Limits ends "does not exist until plan 39-08"; both are false
now (the test exists). The preamble tally is stale; the last tally line (15/36/5) is checked.
TD35-01a calls a commit id a blob (CR39-I1). None affects a security row.

**F-9. Review and run coverage.** The round-5 fix commits `d5bccca7d3..7a8ebd7bb0` had no review
round after them. Tests added after the measured commit `d0667e2278` (the measurement test file
and the checkpoint test edits) ran in the orchestrator's gate and not in a shard run. Rows touched:
T-39-66, 67, 72, 74, 75, 76. I ran no test; both earlier runs were on a tree whose `src`, `tests`
and `docs` equal HEAD's.

**F-10. CR39R2-W2 (hand-edited line count of a stored note).** Not fixed in the test module. For
the real record it is bound by `disk_record_problems` inside the T-39-65/66 test, which compares
the working-tree bytes with the blob at `ac4940634d`; that comparison is checkout-dependent by
design (CR39R4-W4). No typed text arose at the gate per `39-10-SUMMARY.md`. Rows T-39-58, 60, 61
are not weaker for the real record.

**F-11. T-39-28.** A single CRLF among LF endings in the request or draft is hidden from the header
digest by design (the test comment says so). A lone CR, CR CR LF and CR inside a line each move it.

---

## Unregistered Flags

Threat Flags sections of the twelve SUMMARYs: only `39-10-SUMMARY.md` has one, and it reads "None.
No file under `src/`, `docs/`, `schemas/` or `contracts/` changed; no network or target contact was
made; no credential was used; no run was prepared or started." The other eleven SUMMARYs have no
`## Threat Flags` section at all (grep for the heading and for "attack surface" finds nothing); I
record that as absent, not as "none". Re-checked in this audit: `src`, `docs`, `schemas`,
`contracts` and `CLAUDE.md` are unchanged since B.

Flags with no covering row: none. Decisions the SUMMARYs label as orchestrator or planner readings
(the 39-04 loopback widening, the 39-10 counted fence, CR byte and typed-text handling, the 39-11
additions A, B and C) are each covered by a row (T-39-22; T-39-58..61; T-39-66..69).

---

## Stated Limits of This Audit

- No test, shard, full suite or `tests/test_demo0_*.py` was run. The 364 and 301 passes are relied
  on as stated at the top.
- Test bodies were read for the rows' named nodes in the debt files (seam, closure, callers,
  security rows, checkout, pins, the measurement file's key nodes, the checkpoint file's gate,
  question, ruled-row and consistency nodes, and the records file's coverage, closed-row, citation
  and hand-off nodes). Parametrised forms were counted from their tables, not each executed.
  Existence of every named function was checked by script across all 80 rows.
- I did not judge whether any developer answer was genuine, correct or wise, and I did not inspect
  the shard outputs (absent) or re-derive the close run's seconds.
- Not checked: `tests/test_demo3_run_request_ruling_record.py`, `_hygiene.py`, the lint
  line-length node and the credential sweep (all in the 364); the three-shard close run itself;
  whether any CRLF or clean checkout passes (read, not observed); the 28 Info items of the five
  review rounds (not individually dispositioned); no live evidence, network or target contact.
- Git Bash start-up crashes did not occur in this audit. The only Python used was
  `./.venv/Scripts/python.exe` through script files in the session scratchpad.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-10-13 | 80 (62 mitigate, 18 accept, 0 transfer) | 80 (69 closed, 11 closed with a stated limit) | 0 | gsd-security-auditor (Claude) |

Rows by plan: 39-01 4, 39-02 5, 39-03 10, 39-04 7, 39-05 7, 39-06 5, 39-07 6, 39-08 8, 39-09 6,
39-10 8, 39-11 6, 39-12 8.
Closed with a stated limit (`closed*`): T-39-03, 20, 21, 22, 30, 31, 62, 63, 70, 72, 75.

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-10-13 by the security auditor. This is an audit of mitigations, not a
developer acceptance of any limit above; the developer's open items remain those in
`39-HUMAN-UAT.md`.
