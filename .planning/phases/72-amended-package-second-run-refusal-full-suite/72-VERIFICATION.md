---
phase: 72-amended-package-second-run-refusal-full-suite
verified: 2026-12-06T04:18:53Z
status: passed
score: 4/4 SC verified
overrides_applied: 0
---

# Phase 72: Amended Package, Second-Run Refusal & Full Suite -- Verification Report

**Phase Goal:** (ROADMAP.md § Phase 72) The run package is amended for RFIX-02/03. This covers the request, the `RSA-` authorization draft, both `!` commands, the amendment draft and the walkthrough. The phase records whether that is a new directory or an in-place edit. Nothing in the package is applied, and no agent fills any slot. A fixture check refuses any fetch or run start once a v6.7 consumption record exists. The record is written when the first run starts, whatever the outcome. After that, the full governed six-shard suite runs once, before any gate.
**Verified:** 2026-12-06T04:18:53Z, at HEAD `beab740006`
**Status:** passed
**Re-verification:** No. No earlier 72-VERIFICATION.md exists, so this is the initial verification.
**Scope of judgement.** Each SC is checked as written. It is narrowed only by the developer rulings quoted below: R72-E1, R72-E22, R72-E23 and R-SR-S1..S4. The carried review findings are not gaps against this phase, by ruling. They are listed under § Carried debt.

## Goal Achievement

### Observable truths (ROADMAP SC1-SC4)

| # | Success criterion | Status | Evidence (summary; detail below) |
|---|---|---|---|
| 1 | The package location is recorded as a ruling. A committed check validates the amended request and `RSA-` draft and asserts the RFIX-02/03 content, with every owner-approval, authorization and window slot unfilled. CLAUDE.md is byte-unchanged. | VERIFIED | D70-02 ruling; `tests/test_v67_run_package.py` (3536c06cbf, 86ee7ba0e5), all 112 targeted nodes pass; `git diff --quiet 6c75d7306e~1 HEAD -- CLAUDE.md` exits 0 |
| 2 | Named tests show the fetch and the run service each refusing when a v6.7 record exists. A named test shows the record written at first run start whatever the outcome. In-memory load-bearing legs exist. | VERIFIED (narrowed by R72-E1) | `tests/test_v67_consumption_record.py`, `tests/test_riskmvp_fetch.py`; the legs print `RED ... AssertionError` and are restored green |
| 3 | Ground truth is pre-registered before shard 1. Six background shards run with Kernel-Power reads, after the last code and package change, as `git log` order shows. | VERIFIED (one D64-13 re-run; shard-3 seconds by R72-E23) | C72-COUNTS, C72-X and C72-K precede FROZEN `2e1403d439`; shard 1 started at 17:59:53, after FROZEN at 17:56:56; 7 KP reads, all `read ok events 0` |
| 4 | A written record compares the run with the v6.6 final suite. Every outcome change is named or ruled. No network access occurs. | VERIFIED (one figure in the record is wrong; see Warning W-1) | `72-COMPARE.md` (24e1d1722c); my own re-run of CLASS72 gives `FINDINGS 3`, byte-identical to `72-10-class.txt`; `-p tests.aa4_suite_netblock` on all 7 command blocks |

**Score:** 4/4 SC verified.

### SC1 / RPKG-01 -- evidence

- **Location ruling.** `.planning/phases/70-.../70-CONTEXT.md:68` records D70-02: [Selected: "New docs/v67_run_package/ (Recommended)"]. The same file says at :74-75: "This answers RPKG-01's 'new directory or in-place' question". `72-CONTEXT.md:40-42` carries D70-02 forward as SC1's ruling. `docs/v66_run_package/**` is not in the phase diff, which matches the seam exclusion in R72-10.
- **Drafts.** `docs/v67_run_package/RUN_REQUEST_DRAFT.json` and `RUN_AUTHORIZATION_DRAFT.json` were added in 3536c06cbf. Each carries `RSA-V67-RISKMVP-42AA362C`. The authorization draft has no `window_*` key, so the window slots are unfilled.
- **The check, `tests/test_v67_run_package.py`.**
  - `request_proof_problems` (:1007-1036) validates the request with `Draft202012Validator` against `schemas/run_service_request.schema.json`. It also checks `check_request`, `check_profile_and_control_set`, the profile digest at HEAD, the EMS pin, the 21 control ids and the commit.
  - `test_the_v67_request_draft_is_proven_against_head` (:1047) checks the request draft.
  - `test_the_v67_authorization_draft_validates_under_the_derived_schema_only` (:1061) asserts that no `window_*` name is present.
  - `test_the_request_proof_is_load_bearing` (:1077) is the load-bearing leg for the request proof.
- **The commands, amendment draft and walkthrough (RFIX-02/03).** These tests cover them:
  - `test_the_fetch_and_run_commands_parse_under_the_real_argument_parsers`;
  - `test_the_commands_use_distinct_placeholders_for_out_store_root_and_retained_set`;
  - `test_the_amendment_draft_and_walkthrough_name_the_base_by_length_and_sha256`;
  - `test_the_amendment_draft_is_not_adopted` (:475). It asserts the `<OWNER APPROVAL as ruled>` and `<RUN AUTHORIZATION as ruled>` slots, no window names, no ISO instants and no `RSA-`;
  - `test_the_package_describes_the_v67_consumption_record` (:1159), with its leg.
- **Slots in the tree.** `CLAUDE_MD_AMENDMENT_DRAFT.md:16,19` still holds the two unbound slots. The commands in `RUN_PACKAGE.md:26-27` keep `<ABS ...>`, `<YYYY-...>` and `<40 hex ...>` placeholders. `WALKTHROUGH.md:14-17` leaves the window for the developer to fill.
- **Committed form.** `git status --porcelain -- docs/v67_run_package` is empty, so the working-tree drafts the test reads equal HEAD. This is relevant to the carried CR72-IN-08.
- **CLAUDE.md is unchanged.**
  - The phase starts at `6c75d7306e`, the first Phase 72 commit (72-CONTEXT).
  - `git diff --quiet 6c75d7306e~1 HEAD -- CLAUDE.md` gives exit 0.
  - `git log 6c75d7306e~1..HEAD -- CLAUDE.md` lists 0 commits, and the working tree has no diff.
  - The file is 8091 bytes, sha256 prefix `0555b210`. The last CLAUDE.md commit is the developer swap `e1d67fed21`, which is earlier than the phase.

### SC2 / RREC-01 -- evidence

- **Run service.**
  - `run_service_entry.py:1841-1848` defines `_v67_start_refusal`: the close marker first, then `store.v67_consumption_record_exists`, which returns `SVC_CONSUMPTION_RECORD_EXISTS`.
  - It is called for new starts at `:1932`.
  - The write is at `:1695-1698`, `store.publish_v67_consumption_record`. It sits after the input checks and before `publish_consumption` (D44-02).
- **Fetch.** `riskmvp_fetch.py:899-901` calls `_consumption_problem()` (defined at `:699`) before `_output_problem`.
- **Named tests.**
  - Run-service refusal: `test_run_refuses_a_new_start_when_the_record_exists` (:372) and `test_run_refuses_a_new_start_after_the_v67_close[planning|archived]`.
  - Fetch refusal: `test_fetch_refuses_when_the_v67_consumption_record_exists` (test_riskmvp_fetch.py:2235). It asserts no request and an empty output parent.
  - Write whatever the outcome: `test_the_record_is_written_once_at_the_consumption_point_whatever_the_outcome` (:405) covers both SEALED and FAILED (`SVC_RUN_RAISED_UNEXPECTEDLY`). `test_a_start_refused_before_the_consumption_point_writes_no_record` covers the case where nothing is written.
- **In-memory legs (real disarms, not ImportError).**
  - `_leg` (:351-358) works in three steps: armed `holds()`; then `pytest.MonkeyPatch.context()` patches the store function and expects `pytest.raises(AssertionError)`; then `holds()` again after restore.
  - It is used by `test_the_close_marker_refusal_is_load_bearing`, `test_the_record_refusal_is_load_bearing` and `test_the_record_write_is_load_bearing`. The entry calls these store functions by attribute (`store.<fn>`), so the patch reaches the code under test.
  - The fetch leg is `test_the_fetch_consumption_refusal_is_load_bearing` (:2329-2343). It is armed, then disarmed with `_consumption_problem -> None` under `pytest.raises(AssertionError)`, then the identity is restored and the armed check passes again.
  - Output observed: `RED test_the_close_marker_refusal_is_load_bearing AssertionError`, `RED test_the_record_refusal_is_load_bearing AssertionError`, `RED test_the_record_write_is_load_bearing AssertionError`, `RED fetch_consumption_refusal AssertionError`.
- **Targeted run (mine).**
  - Pre-check: `ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0`.
  - Command: `./.venv/Scripts/python.exe -m pytest tests/test_v67_consumption_record.py tests/test_riskmvp_fetch.py tests/test_v67_run_package.py -q -s -rA -p tests.aa4_suite_netblock -p no:cacheprovider`, run in the background.
  - pytest's summary line: **`112 passed in 16.05s`**.
  - The same 112 nodes are PASSED in 72-WREG-FINAL.txt.
  - Disclosure: my first invocation omitted `-p tests.aa4_suite_netblock` and gave `2 failed, 110 passed`. The two failures were `test_no_phase_68_test_opens_a_socket` and `test_a_real_shaped_redirect_through_the_fetch_opener_is_never_followed`. Both assert that the netblock is installed, so they fail by design without the governed flag. This was an invocation error on my part, not a defect.
- **Narrowing, R72-E1.**
  - SC2 as written: "a named test shows the record written at first run start on a fixture whatever the outcome".
  - R72-E1, selected verbatim: "D: v6.7 id only (Recommended)". Its option text: "Write the record at the D72-02 point only when the authorization id is RSA-V67-RISKMVP-42AA362C. The refusal is unchanged and checks every id. ... This narrows RREC-01's write to the v6.7 run".
  - So the write is verified for the v6.7 id only: `test_the_record_is_written_for_the_v67_authorization_id`, and `test_a_non_v67_id_writes_no_record_and_is_still_refused_once_the_record_exists`.
- **Narrowing, R72-03.** R72-03 "New starts only (Recommended)" limits the refusal to new starts. A duplicate of the consumed run is still answered: `test_the_record_refuses_only_new_starts_and_a_duplicate_is_still_answered`.

### SC3 / RREG-01 -- evidence

- **Order in `git log`, all ancestors of HEAD.**
  1. 86ee7ba0e5 (72-08, last docs/package change, 12:49:49).
  2. b95a6cf233 (72-04, the last src change, 11:33:35) is earlier than both.
  3. C72-COUNTS edf00be971 (17:55:31).
  4. C72-X 353cda07c8 (17:55:47).
  5. C72-K 1a8c13c1fa (17:56:17).
  6. FROZEN 2e1403d439 (17:56:56).
  7. Shard 1 `.start` at 12/05/2026 17:59:53.
- **Nothing else between 86ee7ba0e5 and FROZEN.** `git log 86ee7ba0e5..2e1403d439 -- src tests docs schemas contracts` returns only edf00be971. That commit's diff changes only `tests/suite_shards.json` `collected`/`unsharded_collected` values, so it is data-only.
- **After FROZEN.** The only code-dir commit is d9e196cd06, a data-only shard-6 `seconds` change made after the run, as planned in 72-10.
- **Pre-checks.** All eight SCRATCH `72-10-precheck-*.txt` show `head=2e1403d439...`, `pytest_procs=0` and `power=Online`. `precheck-3-falsepos.txt` shows `PRECHECK_FAIL conftest_added=10`. That is disclosed in 72-10-SUMMARY.md:105-109 (ignored `.pytest-temp` nested repos), and the real `precheck-3.txt` shows `PRECHECK_OK`.
- **Shards and Kernel-Power.**
  - There are six counted shards plus one D64-13 re-run of shard 3. The first shard-3 run had a `TimeoutExpired` in a `git cat-file` call, and 72-10-PLAN.md:90 allows one re-run in that case.
  - All 7 KP files hold `read ok events 0` (counted with grep: 7).
  - All `.err` files are empty (0 bytes).
  - SCRATCH output sha256 digests equal those in 72-WREG-FINAL.txt and 72-COMPARE.md.
- **Narrowing, R72-E23.** The plan treats any shard at or above 3600 s as a STOP. Shard 3 took 4242.12 s on the counted run. R72-E23, selected verbatim: "Accept run, carry reshard (Recommended)". This is not a gap.
- **Narrowing, R-SR-S4.** "Once, batch ruling (Recommended)". No unnamed outcome change arose, so no batch was needed.

### SC4 -- evidence

- **72-COMPARE.md (24e1d1722c).**
  - It compares against `69-WREG-FINAL.txt` (sha256 `0d66dff1...`). The classifier self-test reports `REAL-PINS OK`.
  - Its § "Every changed outcome and the record that covers it" covers four changes:
    - the R71-E1 node PASSED -> FAILED, under the developer ruling R71-E1;
    - 3 renames, by 71-04 and 71-06 SUMMARYs;
    - 181 new nodes, cited to a SUMMARY, or to the first PLAN under R72-E22 "Cite first PLAN (Recommended)";
    - one re-run node, under D64-13.
- **Counted failures in the node record: 11.** They are exactly the 10 R66-C* PRIOR nodes plus R71-E1 (checked with awk over 72-WREG-FINAL.txt, excluding the uncounted block).
- **Classifier re-run (mine, read-only).**
  - Command: `./.venv/Scripts/python.exe -B 72-WREG-CLASSIFY.py.txt --baseline 69-WREG-FINAL.txt --expected 72-WREG-EXPECTED.txt --shards <six SCRATCH outputs> --shard-kp n=... --rerun 3=... --rerun-kp 3=... --collected 57,1534,1667,1498,1311,3646`.
  - Result: exit 1, `FINDINGS 3`, `COUNTS ... ACCEPTED=181 NAMED=8 PRIOR=11 ASK_IF_RED=0 BASELINED=9513`.
  - The three findings are exactly the three `GONE` lines pre-registered at 72-WREG-EXPECTED.txt:9-12.
  - `cmp` against the executor's `72-10-class.txt` reports IDENTICAL.
  - `--self-test` gives `SELF-TEST 31/31`, `COVERAGE OK sub-rules=20 mutated=20`, exit 0.
  - The committed sha256 values are equal to the 72-COMPARE.md digests: CLASSIFY `834ba514...`, EXPECTED `2c4b472e...` and FINAL `04d72503...`.
- **No network access.**
  - All 7 `# command:` lines in 72-WREG-FINAL.txt carry `-p tests.aa4_suite_netblock`.
  - `test_no_phase_68_test_opens_a_socket` and the netblock offline nodes are PASSED in the record.
  - 72-COMPARE.md:512 says no live run, network, token, fetch or run command was used.
- **Rule for outcome changes.** SC4 says "named by a v6.7 plan or ruled per test by the developer, verbatim". R-SR-S4 replaced per-test rulings with one batch ruling, but no batch was needed. R72-E22 lets 73 new nodes (37 functions) cite the first PLAN instead of a SUMMARY.

### Required artifacts

| Artifact | Status | Details |
|---|---|---|
| `docs/v67_run_package/RUN_REQUEST_DRAFT.json`, `RUN_AUTHORIZATION_DRAFT.json` | VERIFIED | Committed (3536c06cbf); proven against HEAD by the package test |
| `docs/v67_run_package/RUN_PACKAGE.md`, `WALKTHROUGH.md`, `CLAUDE_MD_AMENDMENT_DRAFT.md` | VERIFIED | Consumption statements are pinned; the slots are unbound |
| `src/hayes_verify/run_service_entry.py` / `run_service_store.py` | VERIFIED | Refusal at :1932; write at :1695; store functions at :918, :930, :939 |
| `src/hayes_verify/riskmvp_fetch.py` | VERIFIED | `_consumption_problem` at :699, called at :900 before any output or request |
| `tests/test_v67_consumption_record.py`, `tests/test_riskmvp_fetch.py`, `tests/test_v67_run_package.py` | VERIFIED | 112 passed (mine) and 112 PASSED in the suite record |
| `72-WREG-EXPECTED.txt`, `72-WREG-CLASSIFY.py.txt`, `72-WREG-FINAL.txt`, `72-COMPARE.md` | VERIFIED | Committed in order; digests match; classifier output reproduced |

### Key links

| From | To | Via | Status |
|---|---|---|---|
| `run()` new start | `store.v67_close_marker_exists` / `v67_consumption_record_exists` | `_v67_start_refusal` at entry :1932 | WIRED (shown load-bearing by the legs) |
| `_run_opened` consumption point | `store.publish_v67_consumption_record` | entry :1695, v6.7 id only (R72-E1) | WIRED (write leg) |
| fetch `main` | `_consumption_problem` | riskmvp_fetch :900 | WIRED (fetch leg) |
| package test | request schema and contracts at HEAD | `request_proof_problems` | WIRED (request-proof leg) |

### Behavioral spot-checks and probes

| Behavior | Command | Result | Status |
|---|---|---|---|
| Refusals, write and package proof | targeted pytest of 3 files, with netblock, in the background | `112 passed in 16.05s` | PASS |
| Classifier reproduces FINDINGS 3 | CLASS72 over the SCRATCH outputs | exit 1, `FINDINGS 3`, identical to `72-10-class.txt` | PASS |
| Classifier integrity | `--self-test` | `SELF-TEST 31/31`, exit 0 | PASS |
| CLAUDE.md unchanged | `git diff --quiet 6c75d7306e~1 HEAD -- CLAUDE.md` | exit 0 | PASS |

There are no `scripts/*/tests/probe-*.sh` probes declared for this phase.

### Requirements coverage

| Requirement | Status | Evidence |
|---|---|---|
| RPKG-01 | SATISFIED | SC1 evidence. The tick at beab740006 is earned. |
| RREC-01 | SATISFIED (write narrowed to the v6.7 id by R72-E1) | SC2 evidence. The tick is earned. |
| RREG-01 | SATISFIED | SC3 and SC4 evidence. "Only if a v6.7 plan names it": every change is covered (R71-E1, the renames, R72-E22, D64-13). The tick is earned. |

No orphaned requirement is mapped to Phase 72 in REQUIREMENTS.md:137-144.

### Anti-patterns and warnings

| File | Line | Finding | Severity |
|---|---|---|---|
| `72-COMPARE.md` | 94 | **W-1.** "Counted total: 20 failed / 9692 passed / 1 skipped = 9713 nodes" is wrong. The counted summary lines add up to 2+5+1+3 = **11 failed** and 57+1532+1662+1498+1310+3642 = **9701 passed**, plus 1 skipped, = 9713. awk over 72-WREG-FINAL.txt confirms 11 counted FAILED nodes. The seconds total (13473.34) and every per-shard row are correct, and the classification is unaffected. | WARNING (record error, not an SC failure) |
| Phase src/tests diff (`6c75d7306e~1..HEAD`) | -- | No added `TBD`/`FIXME`/`XXX`/`TODO`/`HACK` | -- |

W-1 does not falsify SC4. The per-node comparison, the change table and the classifier result in the record are correct, and I reproduced them. However, the figure may be cited downstream, for example at the Phase 73 gates. I recommend correcting that one line. The correct reading is 11 failed / 9701 passed / 1 skipped.

### Human verification required

None.

## Carried debt (not gaps, by ruling)

These are the findings in `72-REVIEW.md` (665129393b). They are carried, not gaps against Phase 72:

- **CR72-CR-01** (the close-marker refusal is skipped on resume of an unconsumed run) and **CR72-CR-02** (the run-service refusal is keyed to the caller-supplied `--repository-root`). Both are **accepted and carried** by **R-SR-S2**, selected verbatim: "Accept, carry (Recommended)". This supersedes R72-E2, R72-E3, R72-E14..E16, R72-E18, and R72-E17 as it applies to CR-01.
  - Relevance to SC2: SC2 holds on fixtures, with the record under the argument root. Under CR-02, a deliberately different root bypasses the refusal. The ruling accepts that risk because only the developer starts the run, using the prepared command.
- **CR72-WR-01..04** and **CR72-IN-01..08** are **carried** to the post-demo cleanup milestone by **R-SR-S3**, selected verbatim: "Carry + withdraw (Recommended)". This supersedes R72-E4..E13 and R72-E19..E21, and R72-E17 as it applies to WR-01. Two items touch the SCs:
  - CR72-WR-02 says R72-03's resume side has no test.
  - CR72-IN-06 says the package's "before any target read" wording is broader than the code. The pinned `RECORD_WRITE_STATEMENT` still carries that wording.
- **The 72-11 and 72-12 gap drafts** were withdrawn unexecuted under R-SR-S3 and moved to `withdrawn/` (95c5c40200). They are not plans and are not counted as missing.
- **The shard-3 reshard** is carried by **R72-E23**, selected verbatim: "Accept run, carry reshard (Recommended)". Shard 3 took 4242.12 s (counted) and 4379.85 s (first run). Every shard ran 1.2-1.8x slower than in 69-11, with 0 Kernel-Power events.
- **R-SR-S1**, selected verbatim: "Adopt short rule (Recommended)". No further review or fix round runs in v6.7, and findings that do not stop the run are carried.

## Gaps summary

There are no gaps. All four SCs are met as written. Three rulings narrow them, and each narrowing is stated above with its quotation:

- R72-E1 narrows the write to the v6.7 id;
- R72-E23 accepts the shard-3 seconds;
- R72-E22 allows PLAN citations.

One record defect is reported as a warning: the 72-COMPARE.md:94 counted total (W-1).

---

_Verified: 2026-12-06T04:18:53Z_
_Verifier: Claude (gsd-verifier)_

**Orchestrator note (after verification):** W-1 corrected at 7b4fc6b12a -- 72-COMPARE.md:94 now reads 11 failed / 9701 passed / 1 skipped = 9713. No other line of either file changed.
