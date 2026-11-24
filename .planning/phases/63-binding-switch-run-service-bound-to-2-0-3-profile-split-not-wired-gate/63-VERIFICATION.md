---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
verified: 2026-11-24T18:05:00Z
status: passed
score: 5/5 success criteria verified; 3/3 phase requirements (WBIND-01, WSPLIT-01, WGATE-01) satisfied; WREG-01 phase-63 share satisfied (verified in Phase 64 per Q12)
overrides_applied: 0
deferred:
  - truth: "WREG-01 verified across the whole suite (no unnamed outcome change after the 63-07..63-10 gap plans)"
    addressed_in: "Phase 64"
    evidence: "ROADMAP Phase 64 goal: 'WREG-01 is verified here. The full governed six-shard suite then runs once in the background, before the milestone audit (Q12).' Phase 63's runs A/B/C ran at EV63-K (7250e6b126), before 63-07..63-10; RV24's selected option text ends 'Then verifier and close.'"
---

# Phase 63: Binding Switch -- Run Service Bound to 2.0.3, Profile Split & Not-Wired Gate -- Verification Report

**Phase Goal:** The run service binds applicability only to 2.0.3 (Q3): the records sha pin in
`run_service_entry.py` and `tests/test_run_service_applicability_pin.py`, and the citation identity in
`run_service_request.py` and `_applicability_bound`. A records file citing 62a8955 or blob 26197f68 is refused.
The approved profile `347364b8` stays unchanged, and the split between its `ems_pin` and the applicability
authority is recorded and enforced (Q4). The not-wired gate is narrowed so that only the builder and its tests
name the reader (Q5, Q7). The run-service import closure and the crash-matrix module lists do not change.

**Verified:** 2026-11-24, at HEAD `4bdc7f7bdb` (branch `planning/aa4-d8-milestone`)
**Status:** passed
**Re-verification:** No. This is the first verification.
**Verifier:** gsd-verifier. It ran every command itself, with `./.venv/Scripts/python.exe`. Before each pytest the
process check printed 0. Scratch files are under `.../scratchpad/p63/63-V-*`. Nothing in the repository was written
except this file. `git status --porcelain -uall` printed 292 lines after the work, the same as the before-snapshots
in the SUMMARYs, and there are 0 `refs/replace`. The full suite was not run (Q12: it runs in Phase 64).

## Goal Achievement

### Observable truths (ROADMAP success criteria)

| # | Success criterion | Status | Evidence (measured by the verifier) |
|---|---|---|---|
| SC1 | The run service accepts the Phase 62 records file. A committed negative control shows that a records file citing 62a8955 / 26197f68 is refused with a named stop. | VERIFIED | **Install.** `sha256sum` gives `f1570977...ccc6` for both the installed `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` and the staged file. `run_service_entry.py:221-223` `PINNED_APPLICABILITY_SHA256` = `f1570977...`, and `tests/test_run_service_applicability_pin.py:57-58` holds the same value. `test_the_entry_constant_is_the_pinned_file_digest` (command :720) PASSED. **Citation identity.** `run_service_request.py:95-99` defines the three `APPLICABILITY_*` constants. `_applicability_bound` (entry :568-597, now at `:582-586`) and `_pinned_records_bound` (entry :852-875, `:866-870`) compare against them, and no longer against `CONFIRMED_*` or the manifest pin (git diff `1010daedf4..HEAD`). **Accepts.** `_pinned_records_bound(installed)` is True (`test_the_pinned_records_are_bound_to_the_confirmed_triple` PASSED). The carried-red failure messages show the run going on to EVALUATED rows and sealing a package; only the goldens and digests differ (R63-02). **Negative control.** The fixture `docs/ems_v2/ems_v2_run_records_v1_negative_control.json` hashes to `149c4187...d61d`. Leg 1, `test_the_real_v1_bytes_are_refused_by_the_sha_pin`, refuses it with `SVC_APPLICABILITY_FILE_DIGEST_MISMATCH`. Leg 2, `test_a_v1_citing_records_file_is_refused_by_the_citation_check`, refuses it with `SVC_APPLICABILITY_FILE_NOT_BOUND`. On the input path, the WSPLIT test returns `SVC_APPLICABILITY_NOT_BOUND`. All PASSED, and each leg was disarmed by the verifier (G1, G2). |
| SC2 | A named test shows that the profile `ems_pin` (62a8955) and the applicability authority (2.0.3) are each checked in their own place. The profile file and its ruling record are byte-unchanged, and a committed record states the split as ruled at Q4. | VERIFIED | **Named test.** `tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place` PASSED. It has legs S1, A, S1+A and B. The verifier's disarms G2, G3, G4 and G4b each turn it red at :471, :473 or :475. **Byte-unchanged.** `git diff --quiet f46c390cc9 HEAD` over the profile and `23-CHECKPOINT-PROFILE-REVIEW.md` exits 0, and the profile hashes to `347364b8...9d74` in the worktree. `test_the_approved_profile_is_byte_unchanged` PASSED (disarm G6). **Record.** `docs/ems_v2/ems_v2_pin_split_record.md` hashes to `1ee1f2fc...6056` and carries the lines `ruling_q4`, `decision: D63-01`, `profile_pin_checked_by` (both stages, as corrected under RV2) and `applicability_checked_by`. `test_the_pin_split_record_states_the_ruled_split` and `..._names_both_pin_checks` PASSED (disarm G5). |
| SC3 | `tests/test_ems_v2_decision_reader_purity.py` admits `ems_v2_run_records.py` and its tests as the only names of the reader, and asserts the reader is outside every `run_service_*` import closure, each with a load-bearing leg. | VERIFIED | **src half.** `:238-241` asserts `hits == [reader, ems_v2_run_records.py]`. **tests half.** `READER_NAMERS_TESTS` (`:261-266`) lists exactly five paths: the builder's two tests and the reader's own three (D63-05). `not_wired_problems` checks both directions. **Closure.** `test_the_reader_is_outside_every_run_service_import_closure` (`:321-329`) checks that there are 8 modules, that all are in the entry closure, that the reader is not in it, and that the closure equals `crash.RUN_SERVICE_IMPORT_CLOSURE`. **Load-bearing legs.** `test_the_test_side_not_wired_walk_is_load_bearing`, `test_the_closure_check_is_load_bearing` and `test_the_not_wired_walk_is_load_bearing` all PASSED. The verifier's own disarms G7, G8, G8b, G8c and G9 each turn the gate red. |
| SC4 | `RUN_SERVICE_IMPORT_CLOSURE`, `ENTRY_FIRST_PARTY`, `MEASURED_CLOSURE` and the crash-matrix module lists are unchanged. `tests/test_run_service_pins.py` passes. | VERIFIED | `git diff --quiet f46c390cc9 HEAD -- tests/test_run_service_crash_matrix.py tests/test_run_service_entry_gates.py tests/test_run_service_retained_closure.py tests/test_run_service_pins.py src/hayes_verify/run_service_chain.py schemas/` exits 0. The entry and request import lines are unchanged: the diff adds only the constants and changes the citation sites. In run `63-V-run1` the 9 `test_run_service_pins.py` nodes, all of `test_run_service_entry_gates.py` and `test_run_service_retained_closure.py`, and both crash-matrix closure nodes PASSED. |
| SC5 | Any WREG-01 outcome change against the Phase 62 baseline is named by a Phase 63 plan or put to the developer per test. | VERIFIED | `63-WREG-RESULT.md` (EV63-E `1b67a17ea3`) records `CHANGES 126`, classified as CARRIED 98, PACKET 1, RULED 1, NAMED 18, DERIVED 2, INFO 3 and FINDINGS 6. Each of F1-F6, and the classifier-input question N1, has a verbatim developer ruling in `63-WREG-RULINGS.md` (EV63-Q `634c58d781`). The verifier re-extracted the R63-02 list from `63-04-PLAN.md` § R63-02: 98 lines, sha256 `69647bf1...dfdf4`, 10586 B, which reproduces the pre-registered figure. The verifier's own seam runs at HEAD gave 14 reds (`63-V-run1`: 4 in `entry_sources`; `63-V-run2`: 7 in `entry`, 3 in `command`). `comm` against the 98 printed 0 nodes off the list. The phase-end runs predate 63-07..63-10 (see Deferred). |

**Score:** 5/5 success criteria verified.

### Requirements coverage

| Requirement | Source plans | Status | Evidence |
|---|---|---|---|
| WBIND-01 | 63-01, 63-04, 63-05 | SATISFIED | SC1 and SC4 above. The R63-03 exception is a one-line diff in `tests/test_run_service_command.py:182` (`CONFIRMED_AUTHORITY_BLOB` becomes `APPLICABILITY_AUTHORITY_BLOB`), and the 5 pinned-file nodes PASSED. `63-DISPATCH-CHECK.py.txt --end HEAD` printed `PLANS 18` / `PROBLEMS 0` (exit 0). |
| WSPLIT-01 | 63-05, 63-07 | SATISFIED | SC2 above. |
| WGATE-01 | 63-03 | SATISFIED | SC3 above. |
| WREG-01 | 63-04, 63-06 | SATISFIED for Phase 63's share; verified in Phase 64 (Q12) | SC5 above. At the git level: the profile, `.gitignore`, the `demo1a_*`/`demo1b_*` modules and `docs/demo1a` give 0 names in `git diff --name-only f46c390cc9 HEAD` and 0 in the worktree. `test_run_service_pins.py` passes. The goldens `TERMINAL_RECORD_GOLDEN.json` and `FIXTURE_RUN_PACKAGE.json` are diff-quiet against `1fa7bda9f2` (R63-02). |
| WREC-01 (install half, D62-03) | 63-04, 63-07..63-10 | Install half delivered | The installed bytes equal the staged bytes, and `test_the_installed_records_equal_the_staged_records_byte_for_byte` PASSED. The v1 bytes now exist only in git history and the R63-01 fixture. |

There are no orphaned requirements: REQUIREMENTS.md maps WBIND-01, WSPLIT-01 and WGATE-01 to Phase 63, and every plan names at least one of them.

### Required artifacts

| Artifact | Status | Details |
|---|---|---|
| `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` | VERIFIED | `f1570977...`, byte-equal to the staged file. |
| `docs/ems_v2/ems_v2_run_records_v1_negative_control.json` | VERIFIED | `149c4187...`. No src module names it (`test_no_src_module_reads_the_v1_negative_control` PASSED). |
| `docs/ems_v2/ems_v2_pin_split_record.md` | VERIFIED | `1ee1f2fc...6056`. It is read by the tests and pinned line by line. |
| `src/hayes_verify/run_service_request.py` `APPLICABILITY_*` | VERIFIED, WIRED | Read at call time by both entry citation checks. |
| `src/hayes_verify/run_service_entry.py` pin and citation sites | VERIFIED, WIRED | Reached through `_PINNED_CHECKS` and `_INPUT_CHECKS` (the leg tests). |
| `tests/test_ems_v2_decision_reader_purity.py` gate | VERIFIED | `16 passed` within run1. |
| `tests/test_ems_v2_run_records_purity.py` (D63-04 construct gate, RV1/RV4 capability gate, RV15 AST pin, RV17 byte pin, RV16/RV17 record checks, RV19/RV20 HEAD read) | VERIFIED | `60` nodes in run1, all PASSED. The builder is byte-unchanged at `bedd48b5...ce9d3`. |
| `63-DISPATCH-CHECK.py.txt` and the R63-03 append in `.planning/v6.5-DISPATCH-RULE.md` | VERIFIED | `--end HEAD` gives `PROBLEMS 0`. The verifier did not re-run `--self-test`; the 63-10 SUMMARY reports 93/93. |

### Gates proven load-bearing by the verifier (in-memory disarm)

Runner: `scratchpad/p63/63-V-disarm.py`; output: `63-V-disarm.txt`. Each leg ran the real test three times: armed, then
inside `with pytest.MonkeyPatch.context() as patch:` with the mutation applied, then restored. A leg counts only if
the test was GREEN armed, raised an **AssertionError** under the mutation, and was GREEN again once restored. Nothing
on disk was changed, and `hayes_verify` was confirmed to import from this repository. Result: `SUMMARY 24 OK, 0 BAD`,
then `RESTORED_STATE_OK`.

| Gate | Disarm (in memory) | Test turned red (file:line) |
|---|---|---|
| G1 records sha pin | `entry.PINNED_APPLICABILITY_SHA256` set to the v1 sha `149c4187...` | `test_the_real_v1_bytes_are_refused_by_the_sha_pin` (applicability_pin:261) |
| G2 citation identity | `request_contract.APPLICABILITY_{EMS_COMMIT,AUTHORITY_PATH,AUTHORITY_BLOB}` set to the v1 triple | leg 2 (:294); installed-records bound test (:108); WSPLIT test (entry_sources:475) |
| G3 `_applicability_bound` split | replaced by the pre-63 form, which takes the wanted citation from `manifest["ems_authority_pin"]` | WSPLIT test (entry_sources:475) |
| G4 / G4b profile pin checks | `_ems_pin_matches` set to accept anything; `_ems_authority_path_ok` set to accept anything | WSPLIT test (:473; :471) |
| G5 split record | `SPLIT_RECORD_PATH` pointed at another committed doc | `test_the_pin_split_record_states_the_ruled_split` (:403) |
| G6 profile byte pin | `PROFILE_PATH` pointed at another file | `test_the_approved_profile_is_byte_unchanged` (request:905) |
| G7 not-wired, src half | the walk returns an extra src namer (`run_service_entry.py`) | `test_no_other_src_module_names_the_decision_reader` (:240) |
| G8 / G8b / G8c not-wired, tests half | the walk returns an extra namer; an admitted namer is dropped; `READER_NAMERS_TESTS` is widened | `test_no_other_test_module_names_the_decision_reader` (:281), all three |
| G9 reader outside the closures | `crash._hayes_imports` wraps `run_service_chain` so its imports include the reader | `test_the_reader_is_outside_every_run_service_import_closure` (:328) |
| G10 RV15 AST pin | `_mod_text` gets a code statement appended | `test_the_builder_is_pinned_by_its_parsed_code` (purity:1231) |
| G11 RV17 byte pin | `_mod_bytes` and `_mod_text` get a comment-only edit. The RV15 test stays GREEN under the same edit, which shows the byte pin adds coverage. | `test_the_builder_is_pinned_by_its_bytes` (:1334) |
| G12 RV16 record check | `_rulings_text` returns the record without its `**Ruled pin value:**` line | parsed-code pin test (:1236) |
| G13 RV17 record check | `RULINGS_RECORD` pointed at another committed phase file, so the real git read finds no ruled line | byte-pin test (:1338) |
| G14 RV20 argv | `_rulings_text` reverted to the 63-09 argv `git -C <root>` | byte-pin test (:1394, the argv assertion) |
| G15 RV19 committed read | `_rulings_text` reverted to a working-tree read | byte-pin test (:1391) |
| G16 / G17 pin constants | `BUILDER_BYTE_SHA256` / `BUILDER_AST_SHA256` set to `"0"*64` | :1334 / :1231 |
| G18 D63-04 construct gate | `_construct_refusal` returns `[]` | `test_the_construct_gate_is_load_bearing` (:690) |
| G19 RV1/RV4 capability gate | `_capability_problems` returns `[]` | `test_the_capability_gate_is_load_bearing` (:1075) |

What these legs do not prove: the env and object-store routes (`GIT_OBJECT_DIRECTORY`, `GIT_COMMON_DIR`, a rewritten loose object), PATH-resolved git, `.pyc` and import-time rebinding. These are carried under RV18, RV22 and RV24, below. The record checks raise the bar for a re-pin, but they do not prove that a human ruled it (RV16 option text, T-63-147).

### Behavioural spot-checks (the verifier's own runs)

| Run | Command (all `-q -rA -p tests.aa4_suite_netblock`) | Result | Judgement |
|---|---|---|---|
| 63-V-run1 | the applicability pin, entry_sources, request, both ems_v2 purity files, pins, entry_gates, retained_closure, and the two crash-matrix closure nodes | `4 failed, 177 passed in 16.15s`, exit 1 | The 4 reds are the carried masked-row nodes in `entry_sources` (R63-02). |
| 63-V-run2 | entry, command, request_gates | `10 failed, 61 passed in 25.17s`, exit 1 | entry 7 and command 3, all on the R63-02 list. The R63-03 pinned-file nodes PASSED. |
| 63-V-run3 | `tests/test_demo1a_profile_boundaries.py` | `2 failed, 21 passed in 3.58s` | The same 2 pre-existing reds disclosed in 63-RULINGS-PLAN.md. |
| 63-V-run4 | `test_v6_closing_packet.py`, `test_v62_closing_packet.py` | `2 failed, 72 passed in 309.22s`, exit 1 | The 2 reds are the R63-04 known node `test_the_committed_packet_passes_every_sweep` and the ruled P1 node `test_the_committed_packet_is_the_render_of_the_committed_inputs`, both in v62. All 50 v6 nodes PASSED. |
| dispatch | `63-DISPATCH-CHECK.py.txt --end HEAD` | `PLANS 18`, `PROBLEMS 0`, exit 0 | |
| disarm | `63-V-disarm.py` | `24 OK, 0 BAD`, `RESTORED_STATE_OK` | |

Pass and fail were judged from pytest's own summary lines and from exit files, never from a piped exit code.

### Anti-patterns

There are no `TBD`, `FIXME` or `XXX` markers, and no `TODO`, `HACK` or `PLACEHOLDER` markers, in any file Phase 63 changed. Two known stale texts exist; both are recorded and carried:
- `run_service_entry.py:26` ("the request's EMS triple ... (D43-04)") and the first line of the `_applicability_bound` docstring (CR63-IN-01, RV3);
- the `_rulings_text` docstring and comment, which say "of this repository" and "neither a foreign repository" (RV24's recorded correction; the wording fix is carried to Phase 64).

## Carried items and their rulings (not gaps)

| Item | Ruling | Where recorded |
|---|---|---|
| The 98 digest/golden reds, 14 of them in the seam files (entry 7, entry_sources 4, command 3) | R63-02 "Fix B in 63, carry 98 (Recommended)" | 63-RULINGS-PLAN.md; list sha `69647bf1`, reproduced by the verifier |
| The known R63-04 packet node `test_the_committed_packet_passes_every_sweep` | R63-04 "Carry red, measure first (Recommended)" | 63-RULINGS-PLAN.md; 63-PACKET-RESULT.md |
| P1 `test_the_committed_packet_is_the_render_of_the_committed_inputs` | P1 "Carry red to Ph 64 (Recommended)" | 63-PACKET-RULINGS.md (`31ca27df43`) |
| F1/F5 (follow F2), F2 shard-6 floor, F3/F4 TimeoutExpired, F6 (follows F3/F4); N1 CR-stripped classification | "Carry red to Ph 64", "Carry, re-measure Ph 64", "Follows ..."; N1 "Accept CR-stripped" | 63-WREG-RULINGS.md. F2 is widened by the nodes that 63-07..63-09 added (23, +1, +1), as disclosed in those SUMMARYs; `tests/suite_shards.json` is unedited. |
| CR63-IN-01..04 | RV3 "Carry to Phase 64 (Recommended)" | 63-REVIEW-RULINGS.md |
| N2, the module-level/class-body container rule | RV5 "Carry, not planned (Recommended)" | same |
| CR63R2-IN-02, CR63R2-IN-03 | RV8 "Carry to Phase 64 (Recommended)" | same |
| CR63R2-WR-01/02, U1, U2 (RV6, RV9-RV13 unrealised) | RV14 "Stop and rethink"; RV15 "Pin the builder" names all seven routes; RV17 byte pin | same. The routes are closed by the pins (G10, G11, G16, G17). |
| CR63R2-IN-01 (no rebind-only plant) | RV7 "Add plant with WR fix", superseded in effect by RV14 (recorded effect: "RV6, RV7, RV9..RV13 stay recorded ... no plan realising them is committed") | Advisory: the coverage is indirect. RV15's question did not name IN-01. The 63-08..63-10 SUMMARYs carry it as "RV7, unrealised under RV14". |
| CR63R3-WR-01 (`.pyc`), CR63R3-WR-02 (import-time rebinding) | RV18 "Carry to Phase 64 (Recommended)"; rows T-63-108/109 | same |
| CR63R3-IN-01..03 | RV19 (IN carried); T-63-119/120 | same |
| PATH-resolved git (N1 of 63-10) | RV22 "Carry with RV18 (Recommended)"; row T-63-138 | same |
| T-63-139 / T-63-140 | RV23 "Accept both"; T-63-139's premise corrected under RV24 (carried with the RV18 class, not as "fail closed") | same |
| CR63R5-WR-01 (`GIT_OBJECT_DIRECTORY`/`GIT_COMMON_DIR` forgery), CR63R5-WR-02 (overwritten loose object) | RV24 "Carry both with RV18 (Recommended)" | same, with agent-written corrections |
| CR63R5-IN-01 (`head_read` shares `REPO_ROOT`) | RV25 "Carry to Phase 64 (Recommended)" | same |
| CR62-IN-01..07, CR62R2-IN-01..04, CR62R3-IN-01 | D63-04 "Fix WR in 63, carry Info (Recommended)" | 63-CONTEXT.md |
| 2 pre-existing reds in `tests/test_demo1a_profile_boundaries.py` | Disclosed, not ruled; routed to Phase 64 or the v6.5 audit | 63-RULINGS-PLAN.md "Disclosed, not ruled". Re-measured: the same 2 nodes. |
| T-63-98: 63-REVIEW-RULINGS.md is a test input read at HEAD | agent pick (disclosed) | Whoever closes the milestone must keep the record in place. Moving or re-encoding it turns the purity tests red. |
| Dispatch-check self-test fragility (s56, s36) | relayed developer rulings (63-01; `86f35301dd`; the s36 text is in the commit message and code comment only, as 63-04-SUMMARY discloses) | Phase 64's close must re-run `63-DISPATCH-CHECK.py.txt --self-test`. |
| Classifier CRLF handling | N1 "Accept CR-stripped (Recommended)", carried as debt | 63-WREG-RULINGS.md |

## Record-honesty check

| False claim | Disproved by | Recorded correction | Status |
|---|---|---|---|
| 63-07-SUMMARY / T-63-50: CR63-WR-02 closed | 63-REVIEW-R2 CR63R2-WR-01/02 (RV6 question) | 63-08-SUMMARY.md:127 "Correction: ... only partly true", agent-written and labelled as such. A further correction is in 63-09-SUMMARY.md:150. | Corrected |
| 63-08-SUMMARY: routes pinned, CR63-WR-02 "now closed", T-63-80..83/86 close their routes | 63-REVIEW-R3 CR63R3-CR-01 / WR-04 (RV19) | 63-09-SUMMARY.md:150, agent-written and labelled | Corrected |
| 63-08 docstrings, T-63-89, SUMMARY: "committed" record read | CR63R3-WR-03 | 63-09-SUMMARY.md:152 (RV19: "at 63-08 the read was of the working tree") | Corrected |
| 63-09-SUMMARY: both ruled-line checks read committed bytes; the git leg enforces T-63-105 | 63-REVIEW-R4 CR63R4-WR-01/02 | 63-10-SUMMARY.md:156-158, agent-written and labelled; T-63-105 re-attributed to row T-63-132 | Corrected |
| 63-10-SUMMARY: "No env scrubbing: measured unneeded"; docstring "of this repository" | 63-REVIEW-R5 CR63R5-WR-01/02 | 63-REVIEW-RULINGS.md § RV24 "Recorded corrections (agent-written, under RV24)" | Corrected in the record. The test-file wording is still uncorrected, and its fix is carried to Phase 64. |
| RV23 question premise: GIT_COMMON_DIR / GIT_OBJECT_DIRECTORY "fail closed" | CR63R5-WR-01 | RV24 question text and its recorded corrections | Corrected |
| 63-05 WSPLIT test and record: the profile pin is checked "only" by `_ems_pin_matches` | CR63-WR-03 | RV2; the test was rewritten in 63-07 and the record has a `profile_pin_wording_ruling` line | Corrected |
| 63-WREG-RULINGS F2 question: the 12-node floor rise is attributed to Phase 63 tests | n/a (an attribution, not a measurement) | 63-WREG-RULINGS.md § Disclosure | Disclosed |

Every false claim the verifier found has a recorded correction, and no correction is missing. The verifier left all
closed records as they are.

## Human verification required

None. Every developer checkpoint in this phase was performed and recorded verbatim:
- R63-01..04;
- P1;
- F1-F6 and N1;
- RV1-RV25.

No item depends on visual or real-time behaviour.

## Gaps summary

**There are no gaps.** Every success criterion and every requirement mapped to Phase 63 holds in the codebase, and
every gate the phase claims was disarmed in memory and shown to be load-bearing. Every red seen at HEAD is on a
ruled carried list. Three notes follow; none of them is a gap.

1. **Deferred (Phase 64).** The phase-end runs A/B/C were made at EV63-K, before gap plans 63-07..63-10. Since
   then, the evidence is each plan's seam and sweep runs plus this verifier's targeted runs. Whole-suite WREG-01 is
   Phase 64's (Q12).
2. **Advisory.** CR63R2-IN-01 is covered only indirectly, by RV7 together with RV14's recorded effect. The
   orchestrator may wish to confirm this when the debt list is carried to Phase 64.
3. **Housekeeping, not a gap.** The orchestrator still has to update three records:
   - the ROADMAP Phase 63 entry still says "6 plans", and its plan checkboxes are unticked;
   - STATE.md still reads "Phase 63 PLANNED";
   - REQUIREMENTS.md still shows WBIND-01, WSPLIT-01 and WGATE-01 as Pending.

---

_Verified: 2026-11-24_
_Verifier: Claude (gsd-verifier)_
