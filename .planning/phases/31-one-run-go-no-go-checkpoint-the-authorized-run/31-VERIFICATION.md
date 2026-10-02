---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
verified: 2026-10-02T03:17:26Z
verified_at_head: c60b083310
status: passed
score: 4/4 roadmap success criteria verified; 4/4 ONERUN requirements satisfied (all 4 hand ticks earned); 37/37 plan must-have truths verified, one of them (31-04 phase-end regression) as of its own point only and carried at HEAD under the developer's DI-31-SUITE-01 ruling
overrides_applied: 0
---

# Phase 31: One Run -- Go/No-Go Checkpoint & The Authorized Run — Verification Report

**Phase goal:** A network-free preflight proves the full pipeline against recorded responses for the ruled
target tuple without consuming the authorization; a blocking go/no-go packet presents the pre-registered
prediction, the preflight result, the exact command and every credential scope; and, on a developer "go," the
developer starts the one authorized run, which writes a dated consumption record and produces exactly one
local, non-promoted assessment package.
**Verified:** 2026-10-02T03:17:26Z, against HEAD `c60b083310`
**Status:** passed. Every roadmap criterion is established by a named, passing test or by a record or file the
verifier inspected itself. Nothing below needs a human check for a criterion to hold. The open items under
Disclosures are carried findings, ruled deviations and limits of what a verifier can see. None defeats a
criterion.
**Re-verification:** No. Initial verification; no earlier `31-VERIFICATION.md` existed.

**What this report does not do.** It does not judge the run's outcome. The package reads 21 UNSUPPORTED and
`NO_CONTROL_RESOLVED`; that is recorded here as a fact of the file and nothing more. Whether the package meets
the charter's acceptance criterion is Phase 32's blocking checkpoint and the developer's ruling. The verifier
did not replay the package, did not compare it control by control with the prediction, did not start or
invoke `hayes_verify.demo1b_run`, and opened no network connection.

**The go/no-go checkpoint was not re-opened.** `31-CHECKPOINT-GO-NO-GO-GATE.md` was read in full and is
quoted, not re-ruled, rewritten or treated as suspect (CLAUDE.md § Never re-open a genuinely-performed
checkpoint). Only its shape and its commit were checked.

## Goal Achievement

### Observable Truths (ROADMAP success criteria, the contract)

| # | Truth | Status | Evidence at HEAD |
|---|-------|--------|------------------|
| 1 | A named test proves the network-free preflight runs the full pipeline over recorded responses for the ruled target tuple and does not write the consumption record or consume the authorization. | ✓ VERIFIED | `tests/test_demo1b_run.py::test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization` (`:999-1041`) calls `demo1b_run.build_run_inputs` then `demo1b_run.assess`, the route `main` takes (`demo1b_run.py:646`, `:688`), over a corpus rebuilt in memory around repository id `1147623580` with all four Q6 paths. It asserts exit 0, a written schema-valid package, 21 control results, 21 UNSUPPORTED, `NO_CONTROL_RESOLVED`, 13 GETs, the registry on `REPOSITORY_ID`, and `not record_path.exists()` on the redirected record. Companions: `test_the_preflight_matches_the_pre_registered_prediction` (prediction sha256 `33228caa...3704`, recomputed by the verifier: equal), `test_the_preflight_refuses_a_substituted_repository_id` (exit 6 over the unmodified `999999999` corpus), `test_the_preflight_is_unconditional` (no skip, `if`, `try` or `return` in the preflight). The "without consuming" half is made non-vacuous by `test_main_runs_the_full_pipeline_and_consumes_only_the_redirected_record` (both started points): `main` itself consumes only the redirected record and the real record's bytes are the same before and after. Verifier run: the whole file, `133 passed in 239.36s (0:03:59)`. |
| 2 | A blocking `checkpoint:human-verify gate="blocking"` packet presents the pre-registered prediction, the preflight result, the exact `!` command, and every token permission, and records the developer's verbatim ruling -- including what counts as "started" -- never agent-authored and never auto-approved. | ✓ VERIFIED | Packet `31-GO-NO-GO-PACKET.md`: § Prediction (`:36-43`, sha256 and per-control prediction), § Preflight (`:45-137`, the executor's run and the orchestrator's own run and full suite; 0 `NOT YET RUN BY THE ORCHESTRATOR` slots left), § Command (`:139-196`, `! ./.venv/Scripts/python.exe -m hayes_verify.demo1b_run`, every pinned input, the refusal order, every exit code), § Token (`:219-229`, `HAYES_DEMO1B_GITHUB_TOKEN`, fine-grained, `Contents: read` and `Metadata: read` and nothing else), § Conclusions (`:231-247`). Record `31-CHECKPOINT-GO-NO-GO-GATE.md`: GO_NO_GO "Go", STARTED "Before any request", ID_LOOKUP "Within amendment", each with the question as asked, the options offered and the provenance line "Asked by the orchestrator's own AskUserQuestion in the main session on 2026-10-01; not relayed through any subagent." Commit `7e0c5e413e` touches only that file (`1 file changed`); the only commit between K (`bed4e5075d`) and it is the ledger-only `3fbb9459c0`; `git diff --quiet K 7e0c5e413e -- src tests schemas docs <packet>` exits 0. `tests/test_demo1b_go_no_go_gate_record.py` (19 tests) pins the questions, labels, descriptions, the never-auto-approved statements, the required packet statements and the shape of every ruling section; all pass. The packet and the record are unchanged since `7e0c5e413e`. That the answers are the developer's own rests on the record's provenance lines; no artifact in the tree can show who answered, and the verifier does not treat the record as suspect. |
| 3 | A named test proves a dated consumption record is written the instant live acquisition starts, that a second start under the same authorization is refused, and that any start after v4.1's close is refused. | ✓ VERIFIED | Written at the ruled point: `test_main_consumes_before_any_request_at_the_entry_point` (the record is present, with its final bytes, at request 1), `test_consume_before_any_request_writes_the_record_at_its_point`; the other pre-built point by `test_main_consumes_at_the_first_request` and `test_consuming_fetch_writes_the_record_immediately_before_the_first_request`. Second start: `tests/test_demo1b_consumption_record.py::test_a_second_start_is_refused_when_the_record_exists`, and at `main`, `test_the_authorization_checks_come_before_every_other_entry_check[consumed-*]` and `test_a_consumed_authorization_is_refused_before_any_record_or_request`. After close: `test_a_start_after_v41_closes_is_refused`, `test_a_start_after_v41_closes_is_refused_at_either_marker_path` (both files; root and archived marker, both started points), `test_an_expired_authorization_is_refused_before_any_record_or_request`. Each refusal was disarmed by the verifier and the named tests failed; see § Refusal paths. |
| 4 | The developer starts the run with the prepared `!` command; checkable by the dated consumption record on disk and by exactly one sealed assessment package under `evidence/demo1a_runs/`, gitignored, never committed and never promoted. | ✓ VERIFIED | By the verifier's own read-only inspection (§ The record and the package). Record: present, tracked, committed alone at `a0117dfbeb`, sha256 `5804471d...3dec`, `started_at_utc` `2026-10-01T22:22:30Z`, byte-equal to what the module builds for `STARTED_POINT`. Package: `evidence/` holds exactly `demo1a_runs/demo1b-riskmvp-42aa362c7698/` (1 `package.json`, 24 retained-response files); sha256 `7b236e26...8e7e`, equal to the `package_sha256:` the developer's run printed; schema problems `[]`; canonical form. Ignored by `.gitignore:12`; `git ls-files evidence` 0; nothing staged; no commit on any ref touches `evidence/`. That the developer, not an agent, typed the command is the ledger's and the SUMMARY's account (§ 31-06 Task 2); the artifacts are consistent with it and cannot show it. |

**Score:** 4/4 roadmap success criteria verified.

### Refusal paths (ONERUN-03): each named test fails when its refusal is removed

The verifier read each test body and then disarmed the refusal itself. No tracked file was edited: a scratch
pytest plugin (`<scratchpad>/verify31/rv31_mutant.py`, loaded with `-p rv31_mutant`) replaces attributes of
the imported `demo1b_run` module for the session. Under every mode the plugin refuses any record write aimed
at the real `.planning` or `evidence/`, and fails the session if the real record's bytes or the real
`evidence/` tree change; each run printed `real record unchanged=True real evidence unchanged=True`.
Selection: all of `tests/test_demo1b_consumption_record.py` plus 18 `main`-level cases of
`tests/test_demo1b_run.py` (41 tests).

| Disarm | Result | Tests that failed |
|--------|--------|-------------------|
| none (baseline, guard installed) | `41 passed, 115 deselected in 28.89s` | none |
| `marker`: `require_authorization_unconsumed` checks no close marker | `19 failed, 22 passed, 115 deselected in 81.08s (0:01:21)` | `test_a_start_after_v41_closes_is_refused`; `..._at_either_marker_path` (2 cases in the record file, 4 at `main`); `test_a_dangling_symlink_close_marker_is_refused` (2); `test_the_close_marker_is_checked_before_the_record_when_both_exist`; `test_an_expired_authorization_is_refused_before_any_record_or_request`; `test_a_start_with_both_the_record_and_the_close_marker_is_refused_as_expired` (2); `test_the_authorization_checks_come_before_every_other_entry_check[expired-*]` (2); `test_a_close_marker_or_record_appearing_after_step_1_...[*-marker-*]` (4) |
| `record`: the start check ignores the record; the `os.link` publish backstop stays | `4 failed, 37 passed, 115 deselected in 32.41s` | `test_a_second_start_is_refused_when_the_record_exists` (its `__cause__ is None` assertion tells the start check from the backstop); `test_a_dangling_symlink_record_is_refused`; `test_the_authorization_checks_come_before_every_other_entry_check[consumed-*]` (2) |
| `total`: `record`, plus a publish that overwrites | `11 failed, 30 passed, 115 deselected in 37.39s` | the four above, and `test_a_record_appearing_before_publish_is_refused_never_overwritten`, `test_a_consumed_authorization_is_refused_before_any_record_or_request`, `test_a_close_marker_or_record_appearing_after_step_1_...[record-*]` (2), and three publish-mechanics tests |
| `step1`: only `main`'s step-1 call is skipped; the later re-checks stay | `4 failed, 37 passed, 115 deselected in 59.55s` | `test_the_authorization_checks_come_before_every_other_entry_check` (all 4 cases) |

What this shows:

- **Second start.** The refusal has three layers: `main` step 1, the consumption functions' own re-check, and
  the exclusive `os.link` publish (`demo1b_run.py:245-249`, `:285-290`, `:604-610`). Each layer has a named
  test that fails when that layer alone is removed.
- **Start after v4.1 closes.** One function carries it (`:240-244`), called at step 1 and again at the
  consumption point. Removing it fails 19 tests.
- **One observation, not a gap.** `test_a_consumed_authorization_is_refused_before_any_record_or_request`, which
  the `c60b083310` tick derivation cites for ONERUN-03, stays green under the `record` disarm, because the
  publish backstop still returns exit 21. It fails only under `total`. Taken alone it proves "a second start
  ends in exit 21 with no request", not "the start check exists". `test_a_second_start_is_refused_when_the_record_exists`, which the same derivation cites, does prove that, so ONERUN-03 does not rest on it.

**The real tree today.** The record exists and the run directory exists, so by `main`'s code any further
start is refused at step 1 (`CONSUMPTION_RECORD_ALREADY_EXISTS`, exit 21), and would be refused at step 3
(`RUN_DIRECTORY_PRESENT`, exit 24) even without the record. This is by code reading and file presence; the
verifier did not invoke the command. Neither close-marker path exists yet (`.planning/v4.1-MILESTONE-AUDIT.md`,
`.planning/milestones/v4.1-MILESTONE-AUDIT.md`).

### The record and the package (verifier's own read-only inspection)

Scripts: `<scratchpad>/verify31/inspect31.py`, `inspect31b.py`, `inspect31c.py`, run with
`./.venv/Scripts/python.exe -B`, each EXIT=0. `hayes_verify` resolved to
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` (T-1-28 checked). Nothing was written under the
repository.

**Consumption record `.planning/v4.1-DEMO1B-CONSUMPTION.json`**

| Check | Result |
|-------|--------|
| sha256, size, CR bytes | `5804471d90df0c979951f5487a355e69dbd885b4b38f9ba3f4d761d0ec803dec`, 1239 bytes, 0 CR |
| Equals `demo1b_run.consumption_record(started_point=STARTED_POINT, started_at_utc=<its own instant>)` | True |
| Raw bytes equal `demo1b_run.record_bytes(...)` of that record | True |
| `started_point` against `demo1b_run.STARTED_POINT` and the ruling | `BEFORE_ANY_REQUEST` == `STARTED_BEFORE_ANY_REQUEST` (`demo1b_run.py:140`); the ruling reads "Before any request"; `test_the_started_point_is_the_ruled_value` passes |
| Target | `https://github.com/oscarmackjr-twg/RiskMVP`, `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, id `1147623580`, "Full profile: 21 controls", "All six classes" -- the Scope amendment's values |
| Authorization | `27-CHECKPOINT-DEMO1B-GATE.md` at `e92a5c7ad69653a36d3b977fa19e79033edbba5c` (a commit that exists and touches only that file), items `AUTHZ`, `SCOPE` |
| `run_directory`, `command`, `go_no_go_record` | `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698`; `./.venv/Scripts/python.exe -m hayes_verify.demo1b_run`; the gate record's path |
| Dated, and before acquisition | `2026-10-01T22:22:30Z`; the first retained response is `22:22:33Z` |
| Committed alone | `a0117dfbeb`: `1 file changed, 31 insertions(+)`; the blob at that commit and at HEAD both hash to the value above; the working file is clean |

**Package `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/`**

| Check | Result |
|-------|--------|
| Exactly one | `evidence/` holds only `demo1a_runs`; `demo1a_runs` holds only `demo1b-riskmvp-42aa362c7698`; one `package.json` under `evidence/`; no symlink; 25 files, 29 entries with the root |
| Digest | `7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`, equal to the developer's printed `package_sha256:` and to the pin in `tests/test_aa4_run_record_sink.py:99` |
| Schema-valid, offline | `demo1b_contracts.live_assessment_package_problems(package) == []`; `package_kind` `DEMO1B_LIVE_ASSESSMENT_PACKAGE` |
| Sealed form | bytes equal the `JSON_SORT_KEYS_INDENT_2_LF` canonical form the manifest names; 0 CR; one trailing LF |
| Bound to the target and the code that ran | `target_contract_sha256` `5a5aebce...54d2` (the frozen contract, recomputed: equal); `hayes_commit` `016d0e73d8...`; `src/hayes_verify/demo1b_run.py` is the same blob (`a7f61d8f`) at that commit and at HEAD; `git diff 016d0e73d8 HEAD -- src schemas docs` is empty |
| Outcome, recorded and not judged | 21 control results, all `UNSUPPORTED`; `per_state_counts` UNSUPPORTED 21, every other state 0; `run_status` `NO_CONTROL_RESOLVED`; started `22:22:30Z`, finished `22:22:40Z` |
| Not promoted | `known_limitations` carries `LIVE_PACKAGE_NOT_PROMOTED`; no `fixture:` tag, no acceptance, compliance or score field; the run id appears nowhere under `.planning/` |
| Gitignored | `git check-ignore -v`: `.gitignore:12:evidence/` |
| Untracked, unstaged, never committed | `git ls-files -- evidence` 0; `git status --porcelain --untracked-files=all -- evidence` 0; `git diff --cached --name-only` 0; `git log --all -- evidence` 0 commits |
| Retained responses | 12, each `GET`, status 200, `error` null, URL `https://api.github.com/repos/oscarmackjr-twg/RiskMVP` or beneath it; every body hashes to its provenance `body_sha256`; all three commit responses carry sha `42aa362c...`; every blob body decodes to its own git blob sha; every evidence record's `content_sha256` is the sha256 of a retained blob |
| No request outside the retained set by that credential | the retained `X-RateLimit-Remaining` values run 4999 down to 4988 with no gap across the 12 responses |
| Token shapes | 0 hits over 26 files (the record and the 25 run-directory files; blob bodies also swept after base64 decoding) for `github_pat_...`, `gh[pousr]_...`, `Bearer <value>`, `Authorization:`/`=`, `x-access-token`, and an assignment of the variable. No key named like a token, secret, password or credential in any retained body or in the package. Retained header names are only `X-GitHub-Request-Id`, `X-RateLimit-Remaining`, `X-RateLimit-Reset` |

### Plan must-have truths (31-01 .. 31-06)

| Plan | Truth (short) | Status | Evidence |
|------|---------------|--------|----------|
| 31-01 | D31-01: pinned record path, exclusive publish, never overwritten; second start refused whenever the file exists | ✓ | `demo1b_run.py:66-68`, `:260-294`; `test_a_second_start_is_refused_when_the_record_exists`; disarms `record` and `total` |
| 31-01 | D31-02: start refused when the pinned close marker exists; no clock, no network | ✓ | `:69-74`, `:240-244`; `test_a_start_after_v41_closes_is_refused`; disarm `marker` |
| 31-01 | Both started points are separate functions with their own tests; `STARTED_POINT` is `None` until the ruling | ✓ | `:297-350`; `STARTED_POINT` reads `None` at `7e0c5e413e` (`git show`), set only at `016d0e73d8` |
| 31-01 | Every test redirects the paths; `test_no_test_writes_the_real_consumption_record` | ✓ | autouse fixture `:81-98` asserts the real record, markers and run directory unchanged at teardown; the AST sweep and its planted-source control pass |
| 31-01 | `demo1b_run.py` lands in one commit with SEC-23-01 43 -> 44, the import row, the environment carve-out and the helper pin | ✓ | `6a6d54f67d` adds the module and modifies `test_demo1a_profile_boundaries.py` (`len(outside) == 44`, `:1089`) and `test_demo1b_phase30_governance.py` (`_SANCTIONED_DEMO1B_ENVIRONMENT_READERS`, `:61`); both files pass |
| 31-02 | No arguments, no mode; inputs pinned; prints exit code, package path, sha256, record path | ✓ | `test_the_command_takes_no_arguments_and_has_no_mode`; `test_main_prints_exactly_the_exit_code_package_path_sha256_and_record_path`; the developer's four printed lines have that shape |
| 31-02 | The token is read in one place, `main`, and never printed, logged or written | ✓ | `:618`; `test_the_token_is_read_only_in_main_from_the_named_variable`; `test_no_exit_path_prints_or_writes_the_token`; `test_the_token_sweep_fires_on_a_planted_token` |
| 31-02 | `REPOSITORY_ID` 1147623580, pinned to the recorded value | ✓ | `test_the_repository_id_is_the_recorded_value`; `.planning/v4.1-RISKMVP-REPOSITORY-ID.md:10` |
| 31-02 | The frozen contract, refused unless sha256 `5a5aebce...54d2` | ✓ | `:396-401`; `test_the_live_target_contract_is_the_frozen_approved_bytes`; `test_a_changed_target_contract_is_refused_before_any_record_or_request`; the fixture is unchanged since `9678ca7e08` |
| 31-02 | Every pre-consumption refusal writes no record and issues no request | ✓ | the `..._is_refused_before_any_record_or_request` family (expired, consumed, unruled point, absent and malformed credential, run directory, contract, failing pre-request checks) |
| 31-02 | Once written, the record stays whatever the exit code | ✓ | `test_the_record_survives_a_run_refused_after_its_first_request`; `test_a_check_failing_only_in_the_run_consumes_with_no_request` |
| 31-02 | Q6: the four acquisition paths mirror the fixture's `evidence_paths` | ✓ | `:124-129`; `test_the_acquisition_paths_mirror_the_fixture_evidence_shape` |
| 31-03 | The named preflight drives `build_run_inputs` and `assess`: exit 0, 21 UNSUPPORTED, no record | ✓ | Criterion 1 |
| 31-03 | The corpus is built in memory; the `999999999` file and `tests/demo1b_recorded_github.py` are byte-unchanged | ✓ | `git diff --stat 9678ca7e08 HEAD -- tests/fixtures/demo1b tests/demo1b_recorded_github.py` is empty; `test_the_preflight_corpus_differs_from_the_frozen_corpus_only_by_the_id_and_the_two_added_paths` |
| 31-03 | Over the unmodified corpus the same route refuses, exit 6 | ✓ | `test_the_preflight_refuses_a_substituted_repository_id` |
| 31-03 | The preflight matches the prediction control by control and in its run block | ✓ | `test_the_preflight_matches_the_pre_registered_prediction` |
| 31-03 | An absent path is skipped and the run completes | ✓ | `test_the_preflight_records_an_absent_evidence_path_as_missing_and_completes` (5 cases). The live run met this case: `SECURITY.md` and `CODEOWNERS` absent, exit 0, package written |
| 31-03 | An absent path makes no consumption-relevant difference | ✓ | `test_the_preflight_absent_path_makes_no_consumption_difference` (both points) |
| 31-03 | The preflight is neither skippable nor conditional | ✓ | `test_the_preflight_is_unconditional` |
| 31-04 | The packet presents prediction, preflight, command, permissions, conclusions, and the frozen contract file | ✓ | Criterion 2; `test_checkpoint_packet_carries_every_required_statement` and its dropped-statement control |
| 31-04 | The record skeleton asks three independent items, written unruled by an agent | ✓ | the record at K (`bed4e5075d`) carries the unruled markers; `test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled` |
| 31-04 | STARTED offers exactly the two pre-built points; the ruled-value test fails after a Go until the line is set | ✓ | `test_every_offered_started_label_maps_to_a_pre_built_point`; `test_the_started_point_check_fires_on_every_inconsistent_pairing` pins ("Go", "Before any request", `None`) as a problem; the ledger records `1 failed, 18 passed` then `19 passed` (orchestrator's figure, not re-run) |
| 31-04 | ID_LOOKUP is asked without pre-deciding it | ✓ | `test_checkpoint_no_label_description_or_question_carries_a_recommendation`; `(Recommended)` appears nowhere in the record or the packet |
| 31-04 | The packet says in plain words what happens if a ruled file is absent | ✓ | packet § If RiskMVP lacks any of the four files (`:198-217`) |
| 31-04 | Slots for the orchestrator's own preflight and full-suite run | ✓ | filled at `2dd38c6edd`; 0 `NOT YET RUN BY THE ORCHESTRATOR` strings remain |
| 31-04 | Phase-end regression: DEMO-0, DEMO-1A certification and governance, the aa4 gates, the credential sweep and every demo1b file green | ✓ at its own point; **carried at HEAD by ruling** | At the K step (`2dd38c6edd`) the orchestrator's suite read `6 failed, 4865 passed, 1 skipped`, the known six only (quoted in the packet, not re-run). At HEAD three DEMO-1A certification tests fail because `evidence/` exists. The developer ruled "Fix 9, carry 3 (Recommended)" (ledger § DI-31-SUITE-01, `b4e853cb38`). Read as a statement about HEAD, this truth does not hold and stands only on that ruling; see Disclosures |
| 31-05 | One blocking gate; the orchestrator alone asks each item in its own call, as pinned | ✓ (written record) | the three provenance lines; `test_checkpoint_every_asked_item_records_its_pinned_question_and_options` |
| 31-05 | Never auto-approved; an executor reaching the task halts | ✓ (written record) | `test_checkpoint_record_states_it_is_never_auto_approvable`; 31-05-SUMMARY § Task 2 |
| 31-05 | The started ruling is recorded verbatim; a partial ruling closes only its item | ✓ | the record's three sections, each with its own quoted selection and "none" notes |
| 31-05 | The ruling record is committed alone, before any tracking write | ✓ | `7e0c5e413e` lists one file; K..R holds one earlier commit, ledger only; the first tracking write is `492c8ae5ae`, after it |
| 31-05 | Nothing under `src/`, `tests/`, `schemas/`, `docs/` or the packet changes between K and the ruling | ✓ | `git diff --quiet` exit 0 |
| 31-05 | No run starts at the gate | ✓ | at `7e0c5e413e`: `STARTED_POINT` `None`, no record in the tree (`git cat-file -e` fails). That `evidence/` was absent then is the ledger's measurement; every instant the run directory carries (manifest and retained responses, `22:22:30Z` to `22:22:40Z`) is after the gate commit (`21:23:44Z`) |
| 31-06 | Runs only on a committed Go with a pre-built point | ✓ | `ruled_selection` over the record; `016d0e73d8` follows `7e0c5e413e` |
| 31-06 | The only code change after the gate is the one line | ✓ | `git show 016d0e73d8 -- src`: one line removed, one added; `git diff 016d0e73d8 HEAD -- src schemas docs` empty |
| 31-06 | The developer, not an agent, starts the run; the token is never typed into the `!` line | ✓ (written record) | ledger § 31-06 Task 2; 31-06-SUMMARY § Task 2 -- Checkpoint Status. Not observable from the tree |
| 31-06 | The record is committed alone, by hand | ✓ | `a0117dfbeb` |
| 31-06 | By inspection: the record, exactly one sealed package, gitignored, untracked, never committed or promoted; no second run, no replay | ✓ | § The record and the package |

**Score:** 37/37, with the 31-04 regression truth qualified as stated.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo1b_run.py` (708 lines) | the record, the refusals, both started points, the pinned inputs, `main` | ✓ VERIFIED | `STARTED_POINT: Final[str \| None] = STARTED_BEFORE_ANY_REQUEST` (`:140`), which supersedes 31-01's `= None`; `def main() -> int:` (`:590`). The only `src/` file the phase changed. It produced the package on disk |
| `tests/test_demo1b_consumption_record.py` | ONERUN-03's named tests over redirected paths | ✓ VERIFIED | 23 tests pass |
| `tests/test_demo1b_run.py` | the entry's tests, the preflight, `redirected_run_paths` | ✓ VERIFIED | 133 tests pass (the plans' 31 and 43 predate review rounds 1-6) |
| `tests/test_demo1b_go_no_go_gate_record.py` | the gate constants and 19 record, packet and ruling-pin tests | ✓ VERIFIED | 19 tests pass |
| `tests/test_demo1b_phase30_governance.py`, `tests/test_demo1a_profile_boundaries.py` | the widened module set, import row, environment carve-out; SEC-23-01 at 44 | ✓ VERIFIED | both pass |
| `31-GO-NO-GO-PACKET.md` | the packet, with `## Questions as they will be asked` | ✓ VERIFIED | unchanged since the ruling |
| `31-CHECKPOINT-GO-NO-GO-GATE.md` | the record, `### Developer Ruling` written by the orchestrator only | ✓ VERIFIED | three ruled sections; 0 CR bytes |
| `.planning/v4.1-DEMO1B-CONSUMPTION.json` | the dated record, committed alone | ✓ VERIFIED | see above |
| `31-RED-OBSERVATIONS.md` | § 31-05 Task 1, § 31-06 Task 3 | ✓ VERIFIED | both headings present; the later sections record the follow-ups and rulings |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| `demo1b_run.consuming_fetch` | `write_consumption_record` | the record is published before the first delegated call (`:336-348`) | ✓ WIRED |
| `test_the_module_scope_figures_are_the_measured_set` | `demo1b_run.py` | `len(outside) == 44` | ✓ WIRED |
| `demo1b_run.main` | `run_live_assessment` | `build_run_inputs` then `assess` (`:646`, `:688`, `:476`) | ✓ WIRED (it ran: the package exists) |
| `demo1b_run.main` | `demo1b_github_transport.CREDENTIAL_ENV_VAR_NAME` | the one `environ` read (`:618`) | ✓ WIRED |
| the preflight test | `demo1b_run.build_run_inputs` | called directly (`:1005`) | ✓ WIRED |
| `tests/test_demo1b_run.py` | `docs/demo1b/DEMO_1B_W1_PREDICTION.json` | `_PREDICTION_PATH` (`:898`), sha256-checked | ✓ WIRED |
| the gate record | `demo1b_run.STARTED_POINT` | `test_the_started_point_is_the_ruled_value` | ✓ WIRED |
| the packet | the gate tests | § Questions reproduces the pinned text | ✓ WIRED |
| the gate record | the packet | `Question as asked` equals the pinned question per item | ✓ WIRED |
| the consumption record | the package | `run_directory` names the directory that holds it | ✓ WIRED |

### Data-Flow Trace (Level 4)

| Artifact | Data | Source | Real data | Status |
|----------|------|--------|-----------|--------|
| the consumption record | target, authorization, instant | `demo1b_run`'s pinned constants and `utc_clock` | Yes: byte-equal to the module's own output | ✓ FLOWING |
| the package's `evidence_records` | 5 live-marked records | 12 retained live responses, each body hashing to its provenance | Yes | ✓ FLOWING |
| the package's `control_results` | 21 results | the demo1a evaluators, unchanged | Yes | ✓ FLOWING |

### Test runs (verifier, at HEAD c60b083310, one pytest process at a time, `-q -p tests.aa4_suite_netblock`, no `--basetemp`, output redirected to a scratchpad file and judged from the summary line)

| Scope | Summary line |
|-------|--------------|
| `tests/test_demo1b_consumption_record.py`, `tests/test_demo1b_go_no_go_gate_record.py`, `tests/test_aa4_run_record_sink.py` | `65 passed in 4.01s` (23 + 19 + 23) |
| `tests/test_demo1b_run.py`, in full | `133 passed in 239.36s (0:03:59)` |
| `tests/test_demo1a_profile_boundaries.py`, `tests/test_demo1b_phase30_governance.py`, `tests/test_aa4_suite_credential_sweep.py`, `tests/test_aa4_suite_offline.py`, `tests/test_lint_line_length_regression.py` | `97 passed in 7.65s` |
| The five disarm runs | tabled under § Refusal paths |

`ps -W | grep -i venv | grep -ic "pytho[n]"` read 0 before every run.

**Full suite (orchestrator-measured, quoted, not re-run).** At `f0712c56ef`,
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` gave
`9 failed, 4866 passed, 1 skipped in 5988.56s (1:39:48)`. The verifier read the raw output
(`<scratchpad>/suite_31_close_2.txt`) and confirmed the nine names and the failing assertions of the first
three:

- The three carried under DI-31-SUITE-01, each failing on an assertion that `evidence/` or
  `evidence/demo1a_runs` is absent:
  - `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
  - `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
  - `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`
- DI-28-SUITE-01's four:
  - `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
  - `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`
  - `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`
  - `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`
- DI-26-01: `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
- DI-26-02: `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`

One test-only commit follows that suite: `09f495ebde`, 56 added lines and 0 removed in
`tests/test_aa4_run_record_sink.py`. No full suite covers it. The verifier re-ran that file (23 passed, in the
first row above).

### Probe Execution

The phase declares no `scripts/*/tests/probe-*.sh`. Nothing to run.

### Frozen-bytes and isolation checks (verifier)

- `git diff --stat 9678ca7e08 HEAD` over `tests/fixtures/demo1b`, `tests/demo1b_recorded_github.py`, `schemas`,
  `src/hayes_verify/demo1b_contracts.py` and `tests/aa4_suite_netblock.py` is empty.
- Since the run's commit `016d0e73d8`, only `tests/test_aa4_run_record_sink.py` and `tests/test_demo1b_run.py`
  changed under `src`, `tests`, `schemas` and `docs`. `git diff -U0 f0712c56ef HEAD -- tests` removes 0 lines.
- `core.autocrlf` is `false` (effective and repo-local). The record's `text` attribute is unspecified.
- No `.planning/.consumption-*.tmp` stray and no `demo1b-pre-check-*` scratch directory is left behind.
- Porcelain was 265 before this report and is 266 after it, the one addition being this file.
  The real record and `package.json` hash to the same values after every verifier run as before; `evidence/`
  still has 29 entries.

### Requirements Coverage

ONERUN-01..04 were ticked by hand at `c60b083310`. The verifier checked whether each tick is earned.

| Requirement | Source plans | Status | Tick earned? | Evidence |
|-------------|--------------|--------|--------------|----------|
| ONERUN-01 | 31-03, 31-04 | ✓ SATISFIED | Yes | Criterion 1 |
| ONERUN-02 | 31-04, 31-05 | ✓ SATISFIED | Yes | Criterion 2. The packet also states what the run can and cannot conclude (§ Conclusions), and the STARTED ruling is recorded. Its wording about workflow files had a gap, ruled on by the developer afterwards (Disclosures) |
| ONERUN-03 | 31-01, 31-02, 31-04, 31-06 | ✓ SATISFIED | Yes | Criterion 3 and § Refusal paths; the real record, dated and written before request 1. "Whatever the outcome" is proven by test for a failing run; the real run exited 0 |
| ONERUN-04 | 31-02, 31-06 | ✓ SATISFIED | Yes | Criterion 4 |

No orphaned requirement: REQUIREMENTS.md maps only ONERUN-01..04 to Phase 31, and every one is claimed by a
plan. All four ticks are earned. None was unticked.

### Anti-Patterns Found

Scanned: `src/hayes_verify/demo1b_run.py`, `tests/test_demo1b_run.py`, `tests/test_demo1b_consumption_record.py`,
`tests/test_demo1b_go_no_go_gate_record.py`, `tests/test_aa4_run_record_sink.py`.

| Pattern | Result |
|---------|--------|
| `TBD` / `FIXME` / `XXX` | 0. No debt-marker blocker |
| `TODO` / `HACK` / `PLACEHOLDER` / "not yet implemented" | 0 |
| Empty or stub returns | none. `pre_request_refusal` returning `None` means "every check passed" and is tested |
| Swallowed exceptions | `_remove_temporary` (`:252-257`) ignores a cleanup `OSError` by design, pinned by `test_a_record_write_failure_leaves_no_record_and_no_temporary_file` |

### Disclosures carried forward

Every item the orchestrator named is carried. Each was re-read at its source; "re-checked" marks what the
verifier measured itself.

| ID | Source | Disclosure | Status at HEAD |
|----|--------|------------|----------------|
| The nine suite failures | ledger § Phase 31 close, second suite | Listed by name under § Test runs: the carried three, DI-28-SUITE-01's four, DI-26-01, DI-26-02 | Re-checked against the raw suite output. Not re-run |
| DI-31-SUITE-01 | ledger, `b4e853cb38` | The developer's ruling "Fix 9, carry 3 (Recommended)". Three DEMO-1A certification tests fail while `evidence/` exists; no certified file was edited. The option carried the orchestrator's "(Recommended)" label, and the ledger says so | Carried. The failing line is the last assertion of two of the tests. In the third (`test_demo1a_certification_gate_record.py:1549`) it sits in a loop and is followed by one more assertion, `_replay_output_problems(replay) == []` (`:1551`), which is not reached while it fails. 31-CONTEXT lists "DEMO-1A stays certified" as out of scope for change; the certification files are unedited, and these three tests are red |
| P31R5-WR-06 | 31-REVIEW-5.md; carried in FIX-5 | A fresh clone under a system-wide `core.autocrlf=true` would check the record out as CRLF and fail the byte pin. Fails closed. The remedy (`-text` in `.gitattributes`) touches a pinned DEMO-1A path and was not applied | Re-checked: here `core.autocrlf` is `false`, the attribute is unspecified, and the record has 0 CR bytes. Open |
| P31R5-IN-02 | 31-REVIEW-5.md | NTFS alternate data streams are invisible to the `evidence/` state | Not re-checked. Open Info |
| P31R5-IN-03 | 31-REVIEW-5.md | Two comments still say the sink test asserts `evidence/` is absent: `tests/test_demo1a_run_entrypoint.py:1098` and `tests/test_demo1a_certification_replay.py:33` (a certification-digested file) | Not re-checked. Open Info |
| P31R5-IN-05 | 31-REVIEW-5.md | The record control binds the digest to the commit object `a0117dfbeb`, not to HEAD's history | Re-checked in part: the blob at HEAD and at `a0117dfbeb` hash alike today. Open Info |
| P31R6-IN-01 | 31-REVIEW-6.md | Four low-value surviving mutants of the sink helpers: nothing creates an `other`-kind entry (m5, m20); dropping `sorted` is equivalent on these trees (m13); a prefix compare of the package digest (m26) | Not re-run. Open Info |
| P31R6-IN-02 | 31-REVIEW-6.md | `Path.is_junction()` needs Python 3.12 while `pyproject.toml` declares `>=3.11`; under 3.11 the helper raises, which fails closed | Not re-checked. Open Info |
| P31R6-IN-04 | 31-REVIEW-6.md | The package constant is tied to the developer's printed digest only by a comment. The whole-tree pin covers 24 retained-response digests that are an agent measurement taken hours after the run, corroborated by file modification times | Re-checked in part: the package on disk hashes to the constant, and the seven real-tree sink cases pass, so the tree still matches the pin. The retained bodies also hash to the `body_sha256` values their own provenance files carry, which is a second, in-directory consistency check. Open Info |
| P31R5-WR-07 / P31R6-IN-05 | ledger, `b3071d2c5c` | The orchestrator tightened the record check to reject a missing record without a prior ruling; the developer then ruled "keep the record check tight, keep going" | Ruled. The comment at `tests/test_demo1b_run.py:88-91` still omits the CRLF state (tied to WR-06) |
| P31-IN-02 | 31-REVIEW.md; reopened in 31-REVIEW-FIX.md § Post-script | `.planning/.consumption-*.tmp` is not gitignored. The fix was reverted on the developer's ruling "Revert the 2 lines (Recommended)" because `.gitignore` is a pinned DEMO-1A population path | Re-checked: no such stray exists now. Open as disclosed debt |
| P31R4-IN-05 | 31-REVIEW-4.md | Three handlers in the step-6 chain (`demo1b_run.py:416-424`, `:449-450`, `:451-456`) are behaviourally dead under the final `except Exception` and yield permanent equivalent mutants; one is told apart only by an AST count pin | Re-checked by reading: the code is as described. Open Info |
| Packet wording gap | ledger § 31-06 follow-up (both sections), `1e53ee1c3b` | The packet listed four acquisition paths and said `Contents: read` covers "the workflow file", singular. It did not say the platform provider reads every `.yml`/`.yaml` directly under `.github/workflows/`. The developer ruled, verbatim: "the wording doesn't matter to my Go ruling, record that". The ruling covers that wording as it bears on GO_NO_GO; it does not edit the gate record and is not an acceptance of the result | Ruled. The packet is unchanged, so the wording still reads as it did |
| `deploy.yml` (EV-1003); absent files | ledger § 31-06 Task 3 and follow-up | The platform provider read `.github/workflows/deploy.yml`, which is not one of the four ruled acquisition paths, under D30-04 for EMS-CTRL-042. `SECURITY.md` and `CODEOWNERS` are absent from the target tree at the pinned commit, so they have no evidence record | Re-checked: EV-1003's `content_sha256` is the sha256 of the retained blob `8446cea6...`, which decodes to its own git blob sha. All three retained tree listings have 488 entries, `truncated` false, list `README.md` and `.github/workflows/ci.yml`, and list no path containing `CODEOWNERS` or `SECURITY.md`. Under `.github` they list `workflows/README.md`, `ci.yml` and `deploy.yml` only. The run made 12 GETs; no row of the packet's preflight table is this case |
| `evidence/` pinned by digest | 31-REVIEW-FIX-5.md § Consequence | `tests/test_aa4_run_record_sink.py` pins the whole `evidence/` tree (29 entries) by `_AUTHORIZED_EVIDENCE_STATE_SHA256` `bf72b537...25a7` and the package by its digest. Any write into the run directory fails `test_sink_refuses_paths_outside_its_root` (7 cases). **Phase 32's replay (ACCEPT-01) must write elsewhere** | Re-checked: the seven cases pass against the real tree, and the verifier wrote nothing there |
| The run's outcome | ledger § 31-06 Task 3 | 21 UNSUPPORTED, `NO_CONTROL_RESOLVED`, exit 0 | Recorded, **not judged**. Acceptance is Phase 32's blocking checkpoint |
| P31R2-CR-01 | packet § Command; `demo1b_run.py:594-601` | At "Before any request" the run's pre-request checks execute twice, and a check failing only the second time would consume the authorization with no request made | Did not occur: the real run exited 0. Disclosed to the developer in the packet before the ruling |
| Count deviations | ledger § 31-05 Task 1, § 31-06 Task 1 | The plans pre-registered 15, 43 and 31 tests; review rounds added tests | Now 23 and 133. All pass |

### Disclosures new in this report

None defeats a criterion. Items marked for the developer are choices, not checks.

| # | Disclosure |
|---|------------|
| 1 | **The package exists in one place only, and its presence is not pinned.** `evidence/` is gitignored and untracked by design, so the run directory is the only copy of the package and of the 12 retained responses, and there is no second run. The sink test accepts an absent `evidence/` (`evidence_after == () or ...`, `tests/test_aa4_run_record_sink.py:237`), as 31-REVIEW-FIX-5.md § Limits says it must. So no test fails if the directory is lost, while Phase 32 depends on it. Whether to keep a copy outside the repository is the developer's call. |
| 2 | **The target repository is private.** The retained repository response reads `private: true`. The run directory therefore holds private content: three 488-path tree listings, the repository metadata (with its `permissions` object), `README.md`, `ci.yml` and `deploy.yml`. It is ignored and untracked. This bears on what Phase 32's packet may quote. |
| 3 | **One cited test does not by itself prove the start check.** `test_a_consumed_authorization_is_refused_before_any_record_or_request` stays green when the record check is removed and only the publish backstop remains (§ Refusal paths). ONERUN-03 is still proven, by `test_a_second_start_is_refused_when_the_record_exists` and `test_the_authorization_checks_come_before_every_other_entry_check`. |
| 4 | **The after-close refusal fires only on a marker file.** A start is refused as expired when `.planning/v4.1-MILESTONE-AUDIT.md` or `.planning/milestones/v4.1-MILESTONE-AUDIT.md` exists (D31-02, the developer's ruled design). A v4.1 close that writes neither would not trip it. This is now moot in practice: the record and the run directory each refuse any start on their own. |
| 5 | **Fix round 6 has had no reviewer round and no full suite.** `09f495ebde` adds control cases only; `31-REVIEW-FIX-6.md` says a full run "would be expected to read `4867 passed`" and labels that a prediction. The verifier ran the file, not the suite. |
| 6 | **Written-record items the tree cannot show.** Who answered the three gate questions, who typed the `!` command, and that the token was never typed into the `!` line or seen by an agent are established only by the gate record, the ledger and the SUMMARYs. The artifacts are consistent with them: the record predates the first response by three seconds, the package names the commit that was HEAD then, and the rate-limit headers show 12 contiguous requests. The verifier neither doubts nor independently confirms these accounts. |
| 7 | **Token revocation.** The packet tells the developer to revoke the token after the run. Nothing in the tree records whether that was done, and no test can. |
| 8 | **Tracking is not closed.** ROADMAP.md `:169` still reads `- [ ] **Phase 31` and the Progress row (`:1692`) reads `6/6 | In Progress | -`. The verifier used no tracking helper and edited neither file. |
| 9 | **`31-VALIDATION.md` is stale.** It is still `status: draft` with `wave_0_complete: false`, every row "pending", and it names `tests/test_demo1b_31_gate_record.py`, which does not exist (the file is `tests/test_demo1b_go_no_go_gate_record.py`). It also describes the preflight corpus as "a new file"; plan 31-03 built it in memory instead. |
| 10 | **No `31-SECURITY.md` exists yet.** The verifier did not audit the plans' threat registers against CLAUDE.md § Threat models; that is the security audit's work. |
| 11 | **One environment fault during verification.** The Git Bash tool failed to start seven times in a row (`add_item ... failed, errno 1`) and then recovered. No command ran during the fault, and every check was re-issued afterwards. |

### Not checked

- The full suite was not run. Its figures are the orchestrator's, read from the raw output.
- The package was not replayed and was not compared control by control with the prediction (Phase 32).
- `hayes_verify.demo1b_run` was not invoked; the "any start now refuses" statement is by code reading.
- The review rounds' mutants (17 in round 5, 4 in round 6, 27 by the round-6 reviewer) were not re-run. The
  verifier's own disarms cover the two ONERUN-03 refusals only, not `main`'s other entry checks.
- `ruff` was not run; the verifier edited no source or test file.
- The non-Windows link arm, Python 3.11, a CRLF checkout, NTFS alternate data streams and file modification
  times were not exercised or examined.
- The retained workflow and README contents were swept for token shapes and hashed, not read for meaning.
- The threat registers of the six plans were not audited.

### Human Verification Required

None. No plan carries a deferred `<human-check>` block, both human checkpoints (the 31-05 gate and the
developer's own run in 31-06) are recorded as performed, and every success criterion is settled by a test,
a record or a file. Disclosures 1, 7 and 8 are items for the developer or the orchestrator to act on; none
is a check that a criterion waits for.

### Gaps Summary

There are no gaps. The entry module refuses a second start and a start after the v4.1 close, and the named
tests fail when either refusal is removed. The preflight runs the command's own route over recorded responses
for the ruled target and leaves the authorization untouched. The packet presents what ONERUN-02 requires and
the gate record carries three verbatim rulings, committed alone. The consumption record on disk is byte-equal
to what the module builds for the ruled started point and the pinned target and authorization, and is dated
three seconds before the first retained response. Exactly one package exists, schema-valid, in canonical
form, hashing to the digest the developer's run printed, ignored, untracked and absent from every ref, with
no token shape in it or in the record. The hand ticks of ONERUN-01..04 are earned.

What stands on a developer ruling rather than on a green test: the three DEMO-1A certification tests that
fail while `evidence/` exists (DI-31-SUITE-01), and the packet's workflow-file wording. The run's outcome, 21
UNSUPPORTED and `NO_CONTROL_RESOLVED`, is recorded and not judged here.

---

_Verified: 2026-10-02T03:17:26Z_
_Verifier: Claude (gsd-verifier)_
