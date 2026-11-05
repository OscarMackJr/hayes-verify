# Phase 48 -- seal-path record (HSEAL-01, HSEAL-04, HSEAL-07)

**Status.** An agent (the plan 48-03 executor) wrote this record from the phase's rulings
(`48-CONTEXT.md` D48-01..08, `48-RULINGS-PLAN.md` R48-01..06, `48-RULINGS-EXECUTE.md` R48-07..10),
the two plan SUMMARYs (`48-01-SUMMARY.md`, `48-02-SUMMARY.md`) and the D48-08 gate run below. It
closes no debt id by record. It rules on nothing: every ruling below is quoted, byte for byte, from
its source file, and every agent reading is labelled "agent reading, not a ruling". It feeds the
Phase 51 packet. `48-PIN-DELTA-CHECK.py.txt` beside it checks the quotes, the labels and the
single pin commit.

Quote rule. Each quoted ruling line below is copied whole from one source line. An option line
has its list marker `- ` sliced off; the R48-03 question and selection lines are kept whole. The
D44-14 lines are copied whole with `> ` prefixed. The check asserts each quote's sha256 prefix and
its exact occurrence in its one source line and here, with no normalisation. Quote lines are the
only lines here longer than 100 columns.

`P0` is `4fb4473fe3`. The gate ran at `G` = `3547d8b27e`.

## Code and exit chosen under D48-03

- The new envelope code is `SVC_COMMAND_RAISED_UNEXPECTEDLY` and the new exit is
  `EXIT_COMMAND_RAISED = 36` (`src/hayes_verify/run_service_entry.py:205` and `:197`). This is
  the planner's choice, which D48-03 left to the planner (`48-CONTEXT.md` § Claude's Discretion;
  `48-RULINGS-PLAN.md` § Scope as read by the orchestrator, "Not ruled here").
- `exit_code_of` maps the code to 36 (`run_service_entry.py:1835-1836`). `main`'s guard answers
  with it (`:2082-2083`).
- Nothing else in the exit table changed. It now has 8 entries,
  `(0, 30, 31, 32, 33, 34, 35, 36)`.
- The `except Exception` handler count:
  - 2 -> 3 under D48-03, in `tests/test_run_service_entry_gates.py` (`handler_profile`) and
    `tests/test_run_service_ledger.py:635` (F3), both in `9d0cf6312e`;
  - then 3 -> 4 under R48-10, in the same two pins (`tests/test_run_service_entry_gates.py:596`,
    `tests/test_run_service_ledger.py:635`), in `f1fe2d4639`. The fourth handler is the R48-09
    fall-through in `_existing_run`'s VERIFY branch (`run_service_entry.py:1464`).
- At HEAD the count is therefore **4**, not the 3 the plan text states (the plan predates R48-10).
  These are handler-count pins, not the crash-matrix seal pin, so they do not count under HSEAL-07.

R48-09 and R48-10, selected options (verbatim):

`Fall through to rebuild (Recommended)` -- "An uncoded error inside the pre-check is treated as 'no refusal', so the existing VERIFY rebuild runs and seals FAILED interrupted as at HEAD. A new test plants it and pins that. This is a src change in 48-02's permitted file, with no new code."

`Fall through, pins 3 to 4 (Recommended)` -- "Keep the ruled behaviour: an uncoded pre-check error falls through to the rebuild and seals FAILED interrupted. Authorize both handler-count pins going from 3 to 4, and add test_run_service_ledger.py to 48-02's permitted paths for that one line. One new test pins the outcome."

## R48-03: the accepted race residue (verbatim)

From `48-RULINGS-PLAN.md` § R48-03, header "W2 residue":

**Question as asked:** CR45-W2 residue under concurrency: with the check moved before publish, a retained set that changes between the pre-check and _seal still leaves a package beside a FAILED record (the backstop fires after publish). Roadmap criterion 1 needs that residue accepted verbatim if it stays. How should it be ruled?

The selected option, with the description it was offered with (it was offered first of two):

`Accept the race residue (Recommended)` -- "Accept it as a residual race: the backstop keeps the outer record honest, and the package-beside-FAILED case needs a concurrent change to the retained set. Recorded verbatim, with a threat row carrying accept."

**Option selected (verbatim):** "Accept the race residue (Recommended)"

Free-text notes: none.

Where the residue lives at HEAD:
- `_seal`'s D45-03 backstop, `src/hayes_verify/run_service_entry.py:751` (the check), with its
  docstring at `:743-749` stating that the package stays beside the FAILED record and the next
  invocation answers `STORE_LOG_NOT_INTACT` ("the race residue accepted by R48-03").
- Threat row T-48-07 in `48-01-PLAN.md:845`, disposition `accept`, citing R48-03.
- The pre-publish check it backs up is `_pre_publish_problem`, called at
  `run_service_entry.py:1622` (D48-01).

## D44-14 and VERIFY_PACKAGE_THEN_SEAL (HSEAL-04)

D44-14, quoted verbatim from
`.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-CONTEXT.md:147-153`. That file
is not edited. Each line is copied whole, with `> ` prefixed:

> - **D44-14 A late crash finishes from what is durable.**
>   - If `terminal.json` exists without its final event, the final event that cites it is appended. A
>     record is never rewritten (D42-06), so it cannot be re-sealed.
>   - If `package.json` exists without a terminal record, the package is re-verified by rebuilding it
>     from the manifest-bound inputs, as `replay` does (D43-05). If the bytes match, the run is sealed
>     SEALED from that package; otherwise it is sealed FAILED with the D44-13 interrupted code.
>   - No second package is ever written, and no run ends FAILED beside a valid package.

D48-05's selected option (verbatim, from `48-CONTEXT.md:60`):

"Unbound inputs refuse, run stays open (Recommended)"

R48-01's selected option, with its description (verbatim):

`35 for fixture/corpus/set, 34 drift (Recommended)` -- "SVC_FIXTURE_MANIFEST_UNREADABLE (35) for a missing or wrong fixture dir, a different corpus and a retained-set mismatch. SVC_BOUND_FILE_DIGEST_MISMATCH (34) for bound-file drift, matching main. Unbound applicability stays 'rebuild differs', sealing FAILED. No new code, and exit 34 is added to the ruling's '33 or 35'."

Clause by clause at HEAD (`src/hayes_verify/run_service_entry.py`), with the named test per cause.
PASSED evidence is from the D48-08 gate's `-rA` list (`$SP/g48.txt`):

- **"the package is re-verified by rebuilding it from the manifest-bound inputs"**:
  the VERIFY branch of `_existing_run`, `:1449-1486`. It first calls `_verify_inputs_refusal`
  (`:1135-1168`, called at `:1456`), then `_verified_rebuild` (`:1171-1230`: the rebuild at
  `:1204`, the byte compare at `:1216`). Per cause:
  - bound-file drift refuses, 34 `SVC_BOUND_FILE_DIGEST_MISMATCH` (`:1156-1157`), run left open:
    `tests/test_run_service_resume.py`,
    `test_verify_over_bound_file_drift_refuses_at_34_and_leaves_the_run_open`,
    `PASSED`;
  - a missing fixture dir refuses, 35 `SVC_FIXTURE_MANIFEST_UNREADABLE` (`:1158-1160`):
    `tests/test_run_service_resume.py`,
    `test_verify_over_a_missing_fixture_directory_refuses_and_leaves_the_run_open`,
    `PASSED`;
  - a wrong fixture dir refuses, 35 (`:1158-1162`): `tests/test_run_service_resume.py`,
    `test_verify_over_a_wrong_fixture_directory_refuses_and_leaves_the_run_open`,
    `PASSED`;
  - a different corpus refuses, 35 (`:1161-1162`): `tests/test_run_service_resume.py`,
    `test_verify_over_a_different_corpus_refuses_and_leaves_the_run_open`,
    `PASSED`; also F6's
    second leg, `test_a_durable_package_that_differs_seals_failed_and_unbound_inputs_refuse`;
  - a retained set omitted refuses, 35 (`:1163-1167`):
    `tests/test_run_service_retained_recovery.py`,
    `test_a_retained_run_rebuilds_through_the_uncounted_seam` (F7),
    `PASSED`;
  - another retained set refuses, 35 (`:1163-1167`):
    `tests/test_run_service_retained_recovery.py`,
    `test_verify_with_another_retained_set_refuses_and_leaves_the_run_open`,
    `PASSED`;
  - a mismatched retained set refuses, 35 (`:1163-1167`):
    `tests/test_run_service_retained_gaps.py`,
    `test_the_rebuild_target_recheck_is_load_bearing` (F8),
    `PASSED`;
  - the pre-check is load-bearing: `tests/test_run_service_resume.py`,
    `test_the_verify_input_binding_check_is_load_bearing`,
    `PASSED`;
  - an uncoded error in the pre-check is no refusal and falls through to the rebuild (R48-09,
    R48-10, `:1462-1465`): `tests/test_run_service_resume.py`,
    `test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed`,
    `PASSED`.
- **"If the bytes match, the run is sealed SEALED from that package"**: `:1468-1485`.
  `tests/test_run_service_resume.py`,
  `test_a_durable_package_is_verified_by_rebuilding_and_sealed`,
  `PASSED`.
- **"otherwise it is sealed FAILED with the D44-13 interrupted code"**: `:1486`, for a
  manifest-bound rebuild that differs, and for unbound applicability records (R48-01):
  - `tests/test_run_service_resume.py`,
    `test_verify_over_a_bound_rebuild_that_differs_still_seals_failed`,
    `PASSED`;
  - `tests/test_run_service_resume.py`,
    `test_verify_over_unbound_applicability_records_still_seals_failed`,
    `PASSED`;
  - `tests/test_run_service_resume.py` (F6, first leg),
    `test_a_durable_package_that_differs_seals_failed_and_unbound_inputs_refuse`,
    `PASSED`.
- **"No second package is ever written, and no run ends FAILED beside a valid package"**: a
  refusal returns at `:1467` before any seal or write, and the VERIFY branch writes no package.
  `tests/test_run_service_resume.py`,
  `test_no_recovery_path_writes_a_second_package_or_rewrites_a_record`,
  `PASSED`.

Agent reading, not a ruling: D44-14 says the package is re-verified "from the manifest-bound
inputs". After D48-05 (R48-01) the code checks first that the supplied inputs *are* the
manifest-bound ones, and refuses (34 or 35, nothing written, run left open) when they are not.
Only a rebuild from bound inputs that differs seals FAILED with the D44-13 interrupted code. On
this reading the text and the code agree; D44-14's text is not edited.

## Movement notes for the Phase 51 packet (agent reading, not a ruling)

- **T-43-34** (`.planning/phases/43-terminal-records-the-run-entry/43-04-PLAN.md:639`, accept).
  - At P0 (the row's text; one source line, wrapped here): "the corpus changes between the
    input check and build_document"; mitigation text
    "build_document re-reads the corpus and binds its own `bindings.fixture_corpus_sha256` in
    the package; replay (plan 43-05) compares that binding with the manifest's".
  - At HEAD: a corpus that changes between the input check and `build_document` is now compared
    before publish by `_pre_publish_problem` (D48-02, `run_service_entry.py:420-435`, called at
    `:1622`). The run seals FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED` with no package
    (`tests/test_run_service_retained_seal.py`,
    `test_a_fixture_only_package_whose_corpus_differs_is_failed_before_publish`,
    `PASSED`).
- **T-43-89** (`.planning/phases/43-terminal-records-the-run-entry/43-13-PLAN.md:1326`, accept).
  - At P0 (the row's text; one source line, wrapped here): "a mid-run change that makes demo3
    raise an uncoded error (package schema `[]`) seals
    SVC_RUN_RAISED_UNEXPECTEDLY, not the bound-file code"; "widening the `except Exception`
    handler is CR43-07's territory, unruled".
  - At HEAD: an uncoded demo3 error raised in the body still seals RAISED
    (`_run_opened` ordinal 4, `terminal.SVC_RUN_RAISED_UNEXPECTEDLY`). A failure inside a coded
    seal now escapes `run()` to `main`'s guard, `SVC_COMMAND_RAISED_UNEXPECTEDLY`, exit 36
    (D48-03). `tests/test_run_service_entry.py`,
    `test_a_failure_in_each_coded_seal_is_never_recoded_raised`,
    `PASSED` (5 nodes);
    `tests/test_run_service_command.py`, `test_a_failure_escaping_run_prints_one_envelope`,
    `PASSED` (2 nodes).
- Both stay OPEN with owner `51 gate` in
  `.planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md:242`
  (T-43-34) and `:253` (T-43-89). That file is not edited.

## R48-06: replay outcome

Selected option, with its description (verbatim):

`Accept and pin it (Recommended)` -- "Accept the new replay outcome as a consequence of D48-01 and D48-02. A test pins REPLAY_STOP_DIFFERS for that case, and the change is listed in the Phase 51 packet."

Pinned by `tests/test_run_service_retained_seal.py`,
`test_a_fixture_only_binding_refusal_replays_as_stop_differs`,
`PASSED`. The replay
findings equal `(REPLAY_STOP_DIFFERS,)`, where P0 reported `REPLAY_SEAL_INCONSISTENT`.

## R48-05: the cause-name misnomer

Selected option, with its description (verbatim):

`Keep the existing cause (Recommended)` -- "Keep RETAINED_OUTER_RECORD_ABSENT, so the FAILED record is byte-identical to HEAD's. The misnomer is stated in the docstring and in the Phase 51 packet."

Stated in `_pre_publish_problem`'s docstring, `src/hayes_verify/run_service_entry.py:430-433`
("That name is a misnomer for a run with no retained set", `:431`). The FAILED record stays
byte-identical to the one the `_seal` backstop wrote before Phase 48.

## Pin-delta evidence (HSEAL-07)

The crash-matrix seal pin (`EXPECTED_SEAL_CALL_SITES`, `SEAL_CALL_SITE_SOURCES` in
`tests/test_run_service_crash_matrix.py`) changed in exactly one commit, `aea8725498` (48-01
Task 3). The handler-count pins that `f1fe2d4639` moved 3 -> 4 (R48-10) are a different pin and do
not touch the crash matrix.

`./.venv/Scripts/python.exe .planning/phases/48-entry-seal-path/48-PIN-DELTA-CHECK.py.txt`:

```
FILE COMMITS 1
PIN COMMIT aea8725498371a14b89873e623b0406bea0d1776
PIN COMMITS 1
QUOTES 15
PROBLEMS 0
```

`... 48-PIN-DELTA-CHECK.py.txt --self-test`:

```
BASELINE PROBLEMS 0
m1 MATCHED: PIN COMMITS 2, expected 1
  got: PIN COMMITS 2, expected 1
m2 MATCHED: quote missing from record: R48-03
  got: quote missing from record: R48-03
m3 MATCHED: HEAD pin differs from Design B: SEAL_CALL_SITE_SOURCES
  got: HEAD pin differs from Design B: SEAL_CALL_SITE_SOURCES
m4 MATCHED: missing heading: ## Agent readings (agent reading, not a ruling)
  got: missing heading: ## Agent readings (agent reading, not a ruling)
m5 MATCHED: quote missing from source: D44-14-joined
  got: quote missing from source: D44-14-joined
SELF-TEST 5/5
```

## Forced assertion changes made (R48-02)

R48-02 selected "Authorize all nine as listed (Recommended)". Commits and nodes are from the two
SUMMARYs. Each name was re-checked by grep at HEAD and at P0 (a renamed test greps 0 at HEAD
under its old name and 1 at P0):

- **F1**, `9d0cf6312e`: `tests/test_run_service_retained_seal.py`,
  `test_the_next_invocation_after_an_outer_record_refusal_is_a_failed_duplicate`. Renamed from
  `test_the_next_invocation_after_an_outer_record_refusal_is_not_intact`.
- **F2**, `9d0cf6312e`: `tests/test_run_service_entry.py`,
  `test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record`, disarmed leg only.
  Not renamed.
- **F3**, `9d0cf6312e`: `tests/test_run_service_ledger.py`,
  `test_the_shared_tail_keeps_one_exception_handler`, `:635` `== 2` -> `== 3`. Not renamed. The
  same line went `== 3` -> `== 4` in `f1fe2d4639` under R48-10.
- **F4**, `aea8725498`: `tests/test_run_service_crash_matrix.py`,
  `test_a_fault_after_the_package_publish_never_seals_raised`. Renamed from
  `test_a_raised_seal_beside_its_package_finishes_under_r44_110`.
- **F5**, `aea8725498`, set-up only, no assertion changed:
  - `tests/test_run_service_single_use.py`,
    `test_sc3_a_second_consumption_attempt_leaves_the_ledger_byte_identical`;
  - `tests/test_run_service_resume.py`,
    `test_the_ledger_race_loser_seals_blocked_at_once_and_consumes_nothing` and
    `test_the_race_loser_seal_is_load_bearing` (via `_stale_run`);
  - `tests/test_run_service_crash_matrix.py`, the `_run_sealing` driver's set-up.
- **F6**, `5adf641ca3`: `tests/test_run_service_resume.py`,
  `test_a_durable_package_that_differs_seals_failed_and_unbound_inputs_refuse`. Renamed from
  `test_a_durable_package_that_does_not_rebuild_seals_failed`.
- **F7**, `5adf641ca3`: `tests/test_run_service_retained_recovery.py`,
  `test_a_retained_run_rebuilds_through_the_uncounted_seam`. Not renamed.
- **F8**, `5adf641ca3`: `tests/test_run_service_retained_gaps.py`,
  `test_the_rebuild_target_recheck_is_load_bearing`, refused and restored legs. Not renamed.
- **F9**, `aea8725498`: `tests/test_run_service_crash_matrix.py`, the seal pin and plant tables
  read by `test_every_seal_call_site_is_pinned_and_named`. Not renamed. This is the HSEAL-07 pin
  commit.

Beyond F1-F9, each under its own developer ruling:
- R48-07, `2cb1f71102`:
  `tests/test_run_service_duplicate.py::test_the_duplicate_check_is_load_bearing`, an F5-style
  stale-read stand-in around the disarmed `_run`, no assertion changed. Selected option (verbatim):

`F5-style stand-in (Recommended)` -- "Add tests/test_run_service_duplicate.py to 48-01's permitted paths for one change: wrap the disarmed _run (:391) in the same stale-read stand-in for store.read_consumed_ids that F5 uses, with every assertion unchanged. 48-01 resumes at Task 2 with this node added to the predicted red set."

- R48-10, `f1fe2d4639`: `tests/test_run_service_entry_gates.py:596` (`handler_profile` exception
  3 -> 4) and `tests/test_run_service_ledger.py:635` (`== 3` -> `== 4`).

## Items added per shard

Shard-6 only; no other shard changed.
- 48-01 added 24 (Task 2 14, Task 3 10).
- 48-02 added 11: the 10 the plan counted (Task 2 8, Task 3 2) plus R48-09's
  `test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed`.
- Total **35**. The plan's "48-02 added 10, total 34" predates R48-09.
- Shard-6 AST floor: 1602 at P0 -> 1616 after 48-01 -> 1627 after 48-02 (48-02-SUMMARY), re-measured
  here at `G`: **1627**, against 1735 recorded (headroom 108).

## D48-08 gate

- Command (one background run, no timeout wrapper, output in `$SP/g48.txt`):
  `./.venv/Scripts/python.exe -m pytest -q -rA --durations=25 -p tests.aa4_suite_netblock
  tests/test_run_service_*.py tests/test_v6_closing_packet.py tests/test_v6_closing_gate.py`
- `G` = `3547d8b27e`; 41 files (39 `tests/test_run_service_*.py` and the two v6 closing tests).
- Final line, verbatim: `1487 passed in 928.25s (0:15:28)`
- Collected: 1487, the sum of the final line's counts (`-q` prints no collected header).
- Seconds: 928.25 s.
- Per file (PASSED lines in the `-rA` list):

- `tests/test_run_service_applicability_pin.py`: 4 PASSED
- `tests/test_run_service_authorization.py`: 34 PASSED
- `tests/test_run_service_chain.py`: 20 PASSED
- `tests/test_run_service_chain_gates.py`: 7 PASSED
- `tests/test_run_service_command.py`: 20 PASSED
- `tests/test_run_service_consumption.py`: 9 PASSED
- `tests/test_run_service_crash_matrix.py`: 691 PASSED
- `tests/test_run_service_duplicate.py`: 13 PASSED
- `tests/test_run_service_entry.py`: 45 PASSED
- `tests/test_run_service_entry_gates.py`: 18 PASSED
- `tests/test_run_service_entry_sources.py`: 9 PASSED
- `tests/test_run_service_gates.py`: 14 PASSED
- `tests/test_run_service_identity.py`: 5 PASSED
- `tests/test_run_service_ledger.py`: 21 PASSED
- `tests/test_run_service_lifecycle.py`: 6 PASSED
- `tests/test_run_service_pins.py`: 6 PASSED
- `tests/test_run_service_recovery.py`: 13 PASSED
- `tests/test_run_service_recovery_gates.py`: 7 PASSED
- `tests/test_run_service_replay.py`: 14 PASSED
- `tests/test_run_service_request.py`: 39 PASSED
- `tests/test_run_service_request_gates.py`: 5 PASSED
- `tests/test_run_service_resume.py`: 51 PASSED
- `tests/test_run_service_retained.py`: 9 PASSED
- `tests/test_run_service_retained_closure.py`: 5 PASSED
- `tests/test_run_service_retained_entry.py`: 9 PASSED
- `tests/test_run_service_retained_gaps.py`: 14 PASSED
- `tests/test_run_service_retained_gaps_two.py`: 15 PASSED
- `tests/test_run_service_retained_gates.py`: 12 PASSED
- `tests/test_run_service_retained_recovery.py`: 8 PASSED
- `tests/test_run_service_retained_refusals.py`: 25 PASSED
- `tests/test_run_service_retained_seal.py`: 9 PASSED
- `tests/test_run_service_single_use.py`: 10 PASSED
- `tests/test_run_service_store.py`: 33 PASSED
- `tests/test_run_service_store_gates.py`: 105 PASSED
- `tests/test_run_service_store_journal.py`: 17 PASSED
- `tests/test_run_service_store_records.py`: 20 PASSED
- `tests/test_run_service_store_sealed.py`: 10 PASSED
- `tests/test_run_service_terminal.py`: 14 PASSED
- `tests/test_run_service_terminal_gates.py`: 8 PASSED
- `tests/test_v6_closing_gate.py`: 63 PASSED
- `tests/test_v6_closing_packet.py`: 50 PASSED
- 41 files, 1487 outcome lines in the `-rA` list.

## Research open questions resolved (W7)

`48-RESEARCH.md` § Open Questions (not edited):

| # | Question (short title) | Resolved by | State |
|---|---|---|---|
| 1 | the D48-05 codes | R48-01 | RESOLVED |
| 2 | the CR45-W2 residue under concurrency | R48-03 | RESOLVED |
| 3 | the cause name for a fixture-only corpus difference | R48-05 | RESOLVED |
| 4 | the forced assertion changes F1-F9 | R48-02 | RESOLVED |
| 5 | the replay moving to REPLAY_STOP_DIFFERS | R48-06 | RESOLVED |
| 6 | unbound applicability records on VERIFY | R48-01 | RESOLVED |

Question 6's resolution is the R48-01 option text quoted above, which reads "Unbound applicability
stays 'rebuild differs', sealing FAILED". R48-04 resolves no numbered open question. It settles
research § 1's Design B / Design C fork (assumption A3).

Rulings made during execution, none of them a research open question: R48-07 (the duplicate leg),
R48-08 (script files for guarded literals for the rest of v6.1), R48-09 and R48-10 (the pre-check
fall-through, and the handler pins 3 -> 4). R48-08's selected option (verbatim):

`Script files, rest of v6.1 (Recommended)` -- "For the rest of v6.1, any check or search whose text names a guarded literal (the bare interpreter name or the EMS tree path) goes in a scratchpad script file, and the command names only the file. Every guard rule still stands; a denial of anything else is still a stop."

## Agent readings (agent reading, not a ruling)

Each item below is an agent reading, not a ruling, stated so it can be corrected.
- F2's, F3's and `test_the_entry_catches_exception_once_and_never_base_exception`'s names were
  judged still true by the 48-01 executor, so not renamed. Under R48-10 that last test pins
  `{"exception": 4, ...}`. Its "once" is read as one handler per guarded region, not one in the
  module. That reading is for the developer to confirm or correct at the Phase 51 gate.
- The envelope shape of the D48-05 refusal follows the R44-28 precedent: a reason code and no run
  id (`return _envelope(reason_code=refusal)`, `run_service_entry.py:1467`).
- `_verify_inputs_refusal` checks bound files first (`:1156`), so drift answers 34 before any
  fixture or retained cause answers 35, in `main`'s order.
- D48-06 reads the ledger only when `consumed_ids` is a frozenset (research Pitfall 4), and unions
  it with the fresh read.
- The T5 crash legs (F4) moved to the next invocation: `D48_04_NEXT_CRASHES` = `(1, "after")`,
  `(2, "before")`.
- A consumed run whose bound inputs can never be supplied again stays open (T-48-14 in
  `48-02-PLAN.md:504`, accept). That is the named cost of D48-05.
- `main`'s outcomes are pinned across two tests. `OUTCOMES` in
  `test_every_command_outcome_prints_one_json_envelope` holds the seven ruled outcomes unchanged.
  `test_a_failure_escaping_run_prints_one_envelope` holds the eighth, in two cases: a second
  failure inside the handler, and a failure in the SEALED seal (W2).
- The planted-failure tests cover all eight coded or SEALED seal sites of the two tails:
  `_run_opened` ordinals 2, 3, 5, 6 and 7 through
  `test_a_failure_in_each_coded_seal_is_never_recoded_raised`, and `_existing_run` ordinals 3, 4
  and 5 through `test_a_failure_in_each_existing_run_seal_is_never_recoded_raised`.
  `_existing_run`'s BLOCKED seals (ordinals 0-2) and `_run_opened`'s BLOCKED seals (ordinals 0-1)
  are covered only by the module-wide AST rule
  `test_no_coded_seal_sits_in_a_try_body_that_catches_exception` (W2).
- An uncoded error inside the VERIFY pre-check falls through to the rebuild (R48-09, R48-10,
  `run_service_entry.py:1464-1465`), so it seals FAILED interrupted as at P0, pinned by
  `test_an_uncoded_error_in_the_verify_input_check_falls_through_and_seals_failed`.
