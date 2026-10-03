# Phase 32 -- RED and GREEN observations

Append-only, LF-only ledger (P32-H10). Digests, pointers, counts and test identifiers only; never
retained content. Each RED is a disarm of the named check, run under
`./.venv/Scripts/python.exe -m pytest -q -x -p tests.aa4_suite_netblock <test id>`, followed by a
restore whose sha256 is compared with the pre-mutation backup.

## 32-01 Task 1 -- helper and hygiene pins

**P32-H0.** `git status --porcelain | wc -l` at the start of plan 32-01: `N0 = 265` (required 265).

Helper under mutation: `tests/demo1b_sealed_package.py`, sha256
`be63ad7fd5dfe6cbfb99636c4d48d1bbc532fbcce0cbd47cd1360e676ecb5b80` (pre-mutation backup, recorded
before every RED below).

**RED (i)** -- `package_is_absent` with its `is_symlink` clause dropped (returns
`not run_directory.exists()`):
`test_package_is_absent_is_true_only_for_a_missing_path` fails for its own reason.
- Failing assertion line: `assert sealed.package_is_absent(_DanglingLinkStub()) is False` ->
  `E       assert True is False`
- Summary: `1 failed in 0.31s`
- Restore: sha256 `be63ad7fd5dfe6cbfb99636c4d48d1bbc532fbcce0cbd47cd1360e676ecb5b80`, equal to
  the backup.

**RED (ii)** -- `skip_site_problems` with its first-statement rule disarmed (the sanctioned `if`
admitted anywhere inside a module-level function):
`test_the_skip_site_check_fires_on_planted_sources` fails for its own reason.
- Failing assertion line: `assert sealed.skip_site_problems(planted) != [], label` ->
  `E           AssertionError: skip inside a for loop` / `E           assert [] != []`
- Summary: `1 failed in 0.11s`
- Restore: sha256 `be63ad7fd5dfe6cbfb99636c4d48d1bbc532fbcce0cbd47cd1360e676ecb5b80`, equal to
  the backup.

**RED (iii)** -- rule L2b disarmed whole (`_sealed_alias_problems` call replaced by an empty
extension; it carries the import alias, the assignment alias and the `getattr` checks):
`test_the_leak_scope_check_fires_on_planted_sources` fails for its own reason.
- Failing assertion line: `assert problems != [], label` ->
  `E           AssertionError: L2b import by name with as` / `E           assert [] != []`
- Summary: `1 failed in 0.12s`
- Restore: sha256 `be63ad7fd5dfe6cbfb99636c4d48d1bbc532fbcce0cbd47cd1360e676ecb5b80`, equal to
  the backup.

**RED (iv)** -- rule L3 disarmed: the wrapper handler's `from None` requirement dropped
(`from_none = True`) and the handler re-raise rule dropped (`ExceptHandler` branch guarded by
`and False`):
`test_the_leak_scope_parse_rule_fires_on_planted_sources` fails for its own reason.
- Failing assertion line:
  `assert sealed.leak_scope_problems(planted, governed_functions=None) != [], label` ->
  `E           AssertionError: bare re-raise in a handler` / `E           assert [] != []`
- Summary: `1 failed in 0.12s`
- Restore: sha256 `be63ad7fd5dfe6cbfb99636c4d48d1bbc532fbcce0cbd47cd1360e676ecb5b80`, equal to
  the backup.

**GREEN** (before the commit, restored tree):
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_package_replay.py`
-> `4 passed in 0.10s`.

**Task verify run** (replay file + governance + consumption record + line length):
`46 passed in 25.12s`. Governance dict length `20`; `grep -c "^\s*assert "` on the helper `0`.

## 32-01 Task 2 -- driver identity

Driver file under mutation: `tests/test_demo1b_live_package_replay.py`, sha256
`96ddd2c1c1bcb076106f3c06bb62f8372db0850bf37fddfed193530d04a37af8` (pre-mutation backup, recorded
before every RED below). First GREEN of the eight tests: `8 passed in 55.60s`.

**RED (i)** -- the driver compares the package only: `json_bytes_equal` and `body_bytes_equal`
forced `True` per artifact. `test_the_replay_reproduces_a_synthetic_run_byte_for_byte` fails on
its planted leg (one changed trailing byte in a copy of `RESP-0001.json`).
- Failing assertion: `assert [a["artifact_id"] for a in planted["artifacts"] if not
  a["json_bytes_equal"]] == ["RESP-0001"]` -> `E       AssertionError: assert [] == ['RESP-0001']`
- Summary: `1 failed in 19.08s`
- Restore: sha256 `96ddd2c1c1bcb076106f3c06bb62f8372db0850bf37fddfed193530d04a37af8`, equal to
  the backup.

**RED (ii)** -- `inject_head` ignored (always patch): `if inject_head:` -> `if True:`.
`test_the_head_injection_is_load_bearing_and_named_in_the_report` fails.
- Failing assertion: `assert bare["package_differing_pointers"] == ["/run_manifest/hayes_commit"]`
  -> `E       AssertionError: assert [] == ['/run_manifest/hayes_commit']`
- Summary: `1 failed in 19.46s`
- Restore: sha256 `96ddd2c1c1bcb076106f3c06bb62f8372db0850bf37fddfed193530d04a37af8`, equal to
  the backup.

**RED (iii)** -- the clock returns its first reading twice (`reading = readings[0]`). The mutation
also changes the clock that makes the synthetic source run, so the source's two readings coincide;
`test_the_clock_injection_is_load_bearing_and_named_in_the_report` fails at its first guard.
- Failing assertion: `assert start != finish` -> `E       AssertionError: assert
  '2026-09-28T00:00:00Z' != '2026-09-28T00:00:00Z'`
- Summary: `1 failed in 7.30s`
- Restore: sha256 `96ddd2c1c1bcb076106f3c06bb62f8372db0850bf37fddfed193530d04a37af8`, equal to
  the backup.

**RED (iv)** -- `identity_holds` ignores `replay_exit_code` (its first conjunct replaced by
`True`). `test_a_tampered_retained_body_fails_the_replay` fails on the exit-code-only control (an
otherwise identical report whose only change is `replay_exit_code` 14). The tampered-body report
itself is refused by other fields as well, which is why the test carries this control: without it
this disarm could not be seen.
- Failing assertion: `assert identity_holds({**identical, "replay_exit_code": 14}) is False` ->
  `E       AssertionError: assert True is False`
- Summary: `1 failed in 16.39s`
- Restore: sha256 `96ddd2c1c1bcb076106f3c06bb62f8372db0850bf37fddfed193530d04a37af8`, equal to
  the backup.

**GREEN** (restored tree):
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_package_replay.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py`
-> `50 passed in 79.58s (0:01:19)`. `ls "$TEMP" | grep -c "demo1b-replay-"` -> `0`.

## 32-01 Task 3 -- driver hygiene

Driver file under mutation: `tests/test_demo1b_live_package_replay.py`, sha256
`71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07` (pre-mutation backup, recorded
before every RED below). First GREEN of the twelve tests: `12 passed in 70.46s (0:01:10)`.

**RED (i)** -- the driver calls `pytest.skip("absent")` instead of raising when the source has no
readable `package.json`. `test_a_present_but_wrong_run_directory_fails_and_never_skips` fails (the
skip outcome is observed by `_outcome_of`, not allowed to skip the test).
- Failing assertion: `assert isinstance(raised, ReplayIdentityError), type(raised).__name__` ->
  `E           AssertionError: Skipped`
- Summary: `1 failed in 7.49s`
- Restore: sha256 `71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07`, equal to
  the backup.

**RED (ii)** -- the output-root-removed check disarmed (`output_root_removed` reported `True`
unconditionally) while the temporary directory is held open past the report (`mkdtemp` in place of
the context manager). `test_the_replay_output_root_is_outside_the_repository_and_leaves_nothing_behind`
fails.
- Failing assertion: `assert leftovers == []` ->
  `E       AssertionError: assert ['demo1b-replay-3svbe_gp'] == []`
- Summary: `1 failed in 14.51s`
- Restore: sha256 `71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07`, equal to
  the backup. The one OS-temp directory this mutation deliberately left behind was removed by hand;
  `ls "$TEMP" | grep -c "demo1b-replay-"` -> `0`.

**RED (iii)** -- the string rule of `_leaf_is_admissible` disarmed (returns `True` for every leaf).
`test_the_replay_report_is_digest_only` fails on its planted report.
- Failing assertion: `assert problems != [], label` ->
  `E           AssertionError: free-text value` / `E           assert [] != []`
- Summary: `1 failed in 13.01s`
- Restore: sha256 `71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07`, equal to
  the backup.

**RED (iv)** -- one `assert` planted inside `replay_run_directory`.
`test_the_replay_driver_and_the_sealed_helper_are_leak_scope_clean` fails.
- Failing assertion: `assert (sealed.leak_scope_problems(this_source,
  governed_functions=GOVERNED_DRIVER_FUNCTIONS) == [])` -> `E       AssertionError: assert ['L1 line 541...overned code'] == []`
  (the problem text is `L1 line 541: assert statement in governed code`)
- Summary: `1 failed in 1.15s`
- Restore: sha256 `71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07`, equal to
  the backup.

**GREEN** (restored tree, sha256 `71ad2205e53c9c3382640ea38da053262f600f1352032437f91e0e4db291ce07`):
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_package_replay.py`
-> `12 passed in 69.41s (0:01:09)`; `ls "$TEMP" | grep -c "demo1b-replay-"` -> `0`;
`grep -c "demo1b_run" tests/test_demo1b_live_package_replay.py` -> `0`.

**P32-S1** (governance, consumption record, line length):
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_phase30_governance.py tests/test_demo1b_consumption_record.py tests/test_lint_line_length_regression.py`
-> `42 passed in 24.59s`.

**P32-S2 plan sampling** (once, after the plan's last commit that adds a file; sequential):
1. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py tests/test_aa4_run_record_sink.py tests/test_aa4_suite_credential_sweep.py tests/test_demo1a_certification.py`
   -> `92 passed in 56.20s`.
2. `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py`
   -> `1119 passed in 3382.25s (0:56:22)`. A first attempt of this run was stopped by the
   background time limit I had set (50 minutes) at about 90 percent, before any summary line; it
   was rerun from the start with a longer limit and the line above is the rerun's own.

## 32-02 Task 1 -- the sealed package

**P32-H0.** `git status --porcelain | wc -l` at the start of plan 32-02: `N0 = 265` (required 265).

Replay file under mutation: `tests/test_demo1b_live_package_replay.py`, sha256
`ac21da57ef0764d5abeb556bab7e2240cd0d7d960716d5721ea2f7e88f957871` (pre-mutation backup).

**RED (i)** -- `inject_head=False` passed in the fixture's driver call:
`test_the_sealed_live_package_replays_byte_identically_from_its_retained_responses` fails.
- `E       AssertionError: assert ['/run_manifest/hayes_commit'] == []`
- Summary: `1 failed in 7.40s`. Restore sha256 `ac21da57ef0764d5abeb556bab7e2240cd0d7d960716d5721ea2f7e88f957871`, equal to the backup.

**RED (ii)** -- `clock_readings` of the sealed start given twice:
the same test fails.
- `E       AssertionError: assert ['/run_manife...ished_at_utc'] == []` (the pointer is `/run_manifest/finished_at_utc`)
- Summary: `1 failed in 7.29s`. Restore sha256 equal to the backup.

**RED (iii)** -- the fixture's guard predicate replaced by `if True:`:
`test_every_skip_in_this_file_is_guarded_by_the_absence_predicate` fails.
- `E       AssertionError: assert ['line 1052: skip form .skip'] == []`
- Summary: `1 failed in 0.36s`. Restore sha256 equal to the backup.

**RED (iv)** -- `main` added to `RUN_ENTRY_ALLOWED_ATTRIBUTES`:
`test_the_replay_driver_never_references_the_run_entry_main` fails on its planted source.
- `E           AssertionError: reads main` / `E           assert [] != []`
- Summary: `1 failed in 0.37s`. Restore sha256 equal to the backup.

**First P32-S1 attempt** (before the ruling): `1 failed, 64 passed in 25.63s`; the failure was
`tests/test_demo1b_consumption_record.py::test_the_binding_reach_sweep_fires_on_planted_sources`
(`binders` held the extra item `test_demo1b_live_package_replay`). Stopped under D32-17; the
developer ruled "Add to pinned set (Recommended)" through the orchestrator. One additive line was
added to `_RUN_BINDING_TEST_MODULES`.

**GREEN:** replay file `16 passed in 76.40s (0:01:16)`, 0 skipped. Named test alone
(`CERTIFYING_COMMAND`) `1 passed in 7.25s`, one BEGIN and one END marker. Printed canonical report
(CRLF normalised to LF) sha256 `ca8e761febd7ee64921f0a6baab1e424dd884ea9aa48f625a2e4b8671d1c106c`.
The report names 25 sealed digests: 1 package, 12 `.json` (12 distinct), 12 `.body` (6 distinct);
sealed and replayed package sha256 both
`7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`.
**P32-S1 + run-record sink after the ruling:** `65 passed in 23.97s`.

## 32-02 Task 2 -- certifying replay record

Certifying measurement (the plan's command, backgrounded, log outside the repository): `1 passed in 8.09s`,
exit code 0, measured at HEAD `8d8ff98f62afd5854cb86c59e3db20d41eb3399d`. Printed canonical report
(CRLF normalised to LF) sha256 = `output_sha256`
`ca8e761febd7ee64921f0a6baab1e424dd884ea9aa48f625a2e4b8671d1c106c` (identical to the Task 1
run's). Record sha256 `71d73e2c4fe1795a0dc09c0db0d5fde32c1f5364f3082df692c96edc6ac78082`; schema
sha256 `fff7f76327cef40e591686035de36bfc0e2301bef8363b6186a35fbdb35ae20c`.

**RED (i)** -- `output_root_removed` computed inside the `with` block (where the directory still
exists): `test_the_sealed_tree_is_byte_identical_before_and_after_a_replay` fails.
- `E       assert False is True` at `assert report["output_root_removed"] is True`
- Summary: `1 failed in 7.71s`. Replay file restore sha256
  `0f8c97f676ea8d40a5c439879bbf1b1f400c88d7fcf4c6dedbeef2e5cd0b3eaf`, equal to the backup.

**RED (ii)** -- record `output_sha256` changed by its first hex character:
`test_the_replay_record_is_pinned_to_the_printed_report` fails.
- `E       AssertionError: assert 'ca8e761febd7...4b8671d1c106c' == 'ba8e761febd7...4b8671d1c106c'`
- Summary: `1 failed in 0.84s`. Record restore sha256
  `71d73e2c4fe1795a0dc09c0db0d5fde32c1f5364f3082df692c96edc6ac78082`, equal to the backup.

**RED (iii)** -- first character of `artifacts[0].sealed_json_sha256` changed in `output`, with
`output_sha256` recomputed to match: `test_the_committed_replay_record_equals_a_fresh_replay_report`
fails.
- `E       AssertionError: assert 'ca8e761febd7...4b8671d1c106c' == '84e31b52a113...3453f99e16a77'`
- Summary: `1 failed in 8.13s`. Record restore sha256 equal to the backup.

**RED (iv)** -- `additionalProperties` removed from the schema file's root:
`test_the_replay_record_schema_rejects_an_undeclared_key_at_every_level` fails.
- `E           AssertionError: undeclared key accepted at ()` / `E           assert [] != []`
- Summary: `1 failed in 0.29s`. Schema restore sha256
  `fff7f76327cef40e591686035de36bfc0e2301bef8363b6186a35fbdb35ae20c`, equal to the backup.

**GREEN:** replay file `21 passed in 79.78s (0:01:19)`; the plan's verify run (replay file,
governance, consumption record, line length) `63 passed in 101.12s (0:01:41)`. Record
sha256 `71d73e2c4fe1795a0dc09c0db0d5fde32c1f5364f3082df692c96edc6ac78082`. Digest check prints
`True True 12 12 6 24 []`; `$id` grep for `result|evidence` prints `0`; CR counts `0 0`.

## 32-02 Task 3 -- what the record says

Replay file under mutation (pre-mutation backup): sha256
`854b351f5d294c995ae5dcc74841352d9c1c39ae3f821fbd611f312aab413482`. The record and schema still hash
to `71d73e2c4fe1795a0dc09c0db0d5fde32c1f5364f3082df692c96edc6ac78082` and
`fff7f76327cef40e591686035de36bfc0e2301bef8363b6186a35fbdb35ae20c` (unchanged by this task).

**RED (i)** -- `injected_inputs` removed from the record's `output`, `output_sha256` recomputed:
`test_the_replay_record_names_both_injected_inputs_and_the_ruled_identity_rule` fails.
- `E       assert False` / `E        +  where False = isinstance(None, dict)`
- Summary: `1 failed in 0.40s`. Record restore sha256 equal to the backup.

**RED (ii)** -- `const: true` deleted from `package_bytes_equal` in the schema file:
`test_the_replay_record_states_strict_identity_only_when_every_comparison_is_equal` fails.
- `E           AssertionError: package bytes unequal` / `E           assert [] != []`
- Summary: `1 failed in 0.30s`. Schema restore sha256 equal to the backup.

**RED (iii)** -- `governed_paths_changed` made to ignore `src/`:
`test_no_source_or_schema_changed_between_the_sealed_commit_and_the_measured_commit` fails on its
control.
- `E       AssertionError: assert ['schemas/y.j...emo1b/z.json'] == ['schemas/y.j...emo1b/z.json']` /
  `E         Right contains one more item: 'tests/fixtures/demo1b/z.json'`
- Summary: `1 failed in 0.68s`. Restore sha256 equal to the backup.

**RED (iv)** -- `record_string_problems`' free-text rule disarmed (admissibility returns True):
`test_the_replay_record_is_digest_only` fails on its planted leaf.
- `E           AssertionError: free-text summary line` / `E           assert [] != []`
- Summary: `1 failed in 0.62s`. Restore sha256 equal to the backup.

**GREEN:** `tests/test_demo1b_live_package_replay.py` `25 passed in 80.37s (0:01:20)`, 0 skipped.
Replay file sha256 `854b351f5d294c995ae5dcc74841352d9c1c39ae3f821fbd611f312aab413482`.

**P32-S1** (governance, consumption record, line length): `42 passed in 23.69s`.

**P32-S2 plan sampling** (two files were added by this plan; sequential):
1. profile boundaries, run-record sink, credential sweep, DEMO-1A certification: `92 passed in 9.33s`.
2. all `tests/test_demo0_*.py`: `1119 passed in 3391.71s (0:56:31)`.

## Orchestrator re-run after 32-02 (2026-10-02)

The orchestrator ran `CERTIFYING_COMMAND` itself at HEAD `ad9e9ae7af`, under the 32-02 objective's
orthestrator step. Summary line: `1 passed in 7.94s`, exit 0, one BEGIN and one END marker. The
text between the markers, CRLF normalised to LF with each line LF-terminated, hashes to
`ca8e761febd7ee64921f0a6baab1e424dd884ea9aa48f625a2e4b8671d1c106c`, equal to the committed record's
`output_sha256`. Porcelain 265 after the run; 0 `demo1b-replay-*` directories left in `$TEMP`.

## 32-03 Task 1 -- comparison core

**P32-H0.** `git status --porcelain | wc -l` at the start of plan 32-03: `N0 = 265` (required 265).

Builder under mutation: `tests/demo1b_acceptance_builder.py`, sha256
`c96b2d150f74c69867d96b67a5e3646ab95324825077b561e016f26609a643bc` (pre-mutation backup).

**RED (i)** -- a `summary` key added to `comparison_rows`' return value:
`test_the_comparison_covers_every_registered_field_and_has_no_summary` fails.
- `E       AssertionError: assert {'falsifiers_...s', 'summary'} == {'falsifiers_...n_level_rows'}` /
  `E         Extra items in the left set: 'summary'`
- Summary: `1 failed in 0.14s`. Restore sha256 equal to the backup.

**RED (ii)** -- ordered condition-code comparison made order-insensitive (sorted):
`test_a_planted_divergence_is_reported_as_different` fails.
- `E       AssertionError: assert [] == [('EMS-CTRL-0...ition_codes')]` /
  `E         Right contains one more item: ('EMS-CTRL-009', 'predicted_condition_codes')`
- Summary: `1 failed in 0.23s`. Restore sha256 equal to the backup.

**RED (iii)** -- not-carried rows made carried, `row_state`'s not-compared guard dropped, and
`run.exit_code` read from a hand-added same-named package key:
`test_a_field_the_package_does_not_carry_is_never_equal_or_different` fails.
- `E               AssertionError: assert 'DIFFERENT' == 'NOT_CARRIED_BY_THE_PACKAGE'`
- Summary: `1 failed in 0.18s`. Restore sha256 equal to the backup.

**RED (iv)** -- one `assert` planted in `canonical_text`:
`test_the_builder_is_leak_scope_clean` fails.
- `E       AssertionError: assert ['L1 line 111...overned code'] == []` /
  `E         Left contains one more item: 'L1 line 111: assert statement in governed code'`
- Summary: `1 failed in 0.19s`. Restore sha256 equal to the backup.

**GREEN:** `tests/test_demo1b_acceptance_packet.py` (4 tests), governance, consumption record and
line length together: `46 passed in 32.25s`. Builder sha256 equal to the backup after the REDs;
packet test file sha256 `be81bf60edfe17c10961b6fabbace9330695a218be2573c7b2ac1c9053f4e50e`.
Governance helper-import pin has 22 entries.

## 32-03 Task 2 -- comparison sources

**P32-H0.** `git status --porcelain | wc -l` before this task: `N0 = 265`.

**Reach-sweep finding (not a RED).** A first draft of the packet test imported the run entry
module for the ruled-path equality. `tests/test_demo1b_consumption_record.py::
test_the_binding_reach_sweep_fires_on_planted_sources` then failed (`1 failed, 49 passed`) because
`_RUN_BINDING_TEST_MODULES` pins the set of test files that bind that module and the packet test
was extra. Per the plan's stated fallback the import was dropped; the equality is now checked by
reading the run entry's `REPOSITORY_ACQUISITION_PATHS` literal by AST, with the file name built
from fragments (P32-H14). No existing file was edited to make the sweep pass.

Builder under mutation: `tests/demo1b_acceptance_builder.py`, sha256
`8e6a8398afe4504dea968eea11d62e672bff17aec2b098f800a3aeec57684f66` (pre-mutation backup).

**RED (i)** -- condition codes read from `unresolved_conditions` instead of the rationale:
`test_the_actual_condition_codes_are_read_from_the_control_rationale` fails.
- `E       AssertionError: assert 'DIFFERENT' == 'EQUAL'`
- Summary: `1 failed in 0.19s`. Restore sha256 equal to the backup.

**RED (ii)** -- the refusal-code row labelled `EQUALS` instead of `IS_MEMBER_OF`:
`test_a_mapped_row_names_its_rule_and_its_package_source` fails.
- `E       AssertionError: assert {'predicted_a...t.repository'} == {'predicted_a...t.repository'}` /
  `E         Extra items in the right set: 'predicted_refusal_code'`
- Summary: `1 failed in 0.16s`. Restore sha256 equal to the backup.

**RED (iii)** -- `uncovered_prediction_keys` made to return an empty list:
`test_every_prediction_key_is_compared_or_listed_as_metadata` fails on its planted keys.
- `E       AssertionError: assert 'unregistered_top_level' in []`
- Summary: `1 failed in 0.19s`. Restore sha256 equal to the backup.

**RED (iv)** -- `CODEOWNERS` dropped from `RULED_ACQUISITION_PATHS`:
`test_the_ruled_paths_are_the_run_entrys_acquisition_paths` fails.
- `E       At index 2 diff: '.github/workflows/ci.yml' != 'CODEOWNERS'` /
  `E         Right contains one more item: '.github/workflows/ci.yml'`
- Summary: `1 failed in 0.12s`. Restore sha256 equal to the backup.

**GREEN:** packet (8 tests), governance, consumption record and line length together:
`50 passed in 24.54s`. Builder sha256 equal to the backup after the REDs; packet test file sha256
`23bb9bbe5a6c589b3e23bc563e1d503187431e5957329a1ce276133752d79604`.

## 32-03 Task 3 -- observations

**P32-H0.** `git status --porcelain | wc -l` before this task: `N0 = 265`.

Builder under mutation: `tests/demo1b_acceptance_builder.py`, sha256
`375a170e9cb75ea7658bd0831f1aa3eed0da4215e4ee58338eaddfcc78a065df` (pre-mutation backup). Packet
test file sha256 `1d411ede8ec67a580652546b81af94a80dca9b36ad0ec577e8e2ad32363711ef`.

**RED (i)** -- the stage boundary moved one read past the second `REPOSITORY` read:
`test_the_request_ledger_groups_requests_by_stage` fails.
- `E       AssertionError: assert [('TARGET_RES...PROVIDER', 4)] == [('TARGET_RES...PROVIDER', 5)]` /
  `E         At index 1 diff: ('REPOSITORY_PROVIDER', 5) != ('REPOSITORY_PROVIDER', 4)`
- Summary: `1 failed in 0.22s`. Restore sha256 equal to the backup.

**RED (ii)** -- a non-200 status accepted (`status is not None`):
`test_the_request_ledger_refuses_an_unrecognised_order` fails.
- `E       AssertionError: assert False` (the `refuses(not_ok)` call, a status-404 synthetic record)
- Summary: `1 failed in 0.20s`. Restore sha256 equal to the backup.

**RED (iii)** -- the sorted listing paths added to `ruled_path_listing`'s output:
`test_the_ruled_path_listing_emits_only_booleans_counts_and_ruled_paths` fails.
- `E       AssertionError: assert {'entry_count..., 'truncated'} == {'entry_count..., 'truncated'}` /
  `E         Extra items in the left set: 'listed_paths'`
- Summary: `1 failed in 0.16s`. Restore sha256 equal to the backup.

**RED (iv)** -- `recorded_at_utc` added to the evidence list keys:
`test_the_evidence_record_list_carries_identifiers_and_digests_only` fails.
- `E           AssertionError: assert {'acquisition...tc', 'source'} == {'acquisition...ss', 'source'}` /
  `E             Extra items in the left set: 'recorded_at_utc'`
- Summary: `1 failed in 0.16s`. Restore sha256 equal to the backup.

**GREEN:** packet (12 tests), governance, consumption record and line length together (P32-S1):
`54 passed in 23.72s`. Builder sha256 equal to the backup after the REDs.

**P32-S2 plan sampling, invocation 1** (profile boundaries, run-record sink, credential sweep,
DEMO-1A certification): `92 passed in 67.65s (0:01:07)`. Invocation 2 (`tests/test_demo0_*.py`)
is recorded in the entry below.

**P32-S2 invocation 2** (all `tests/test_demo0_*.py`, run after the Task 3 commit `b3e70159f0`):
`1119 passed in 3405.86s (0:56:45)`. Porcelain 265 after the run.

## 32-04 Task 1 -- disclosures and not-predicted

**P32-H0.** `git status --porcelain | wc -l` before this task: `N0 = 265`.

Files under mutation: `tests/demo1b_acceptance_builder.py` sha256
`79a6f8ac10fbe95380676c6bec538757986106b0f01b5324a733258ab03e5ce3` and
`docs/demo1b/DEMO_1_ACCEPTANCE_DISCLOSURES.json` sha256
`ea0d2575a3a750d7602c236bfbbcd913d9bbfa4f4db5fb17413d246e305bf942` (pre-mutation backups). Each
mutation was made by a scratchpad script that writes the mutant, runs the one named test, restores
in a `finally` block and compares sha256.

**RED (i)** -- a `status` key added to every ruled-path entry in `not_predicted_section`:
`test_the_not_predicted_section_is_never_a_comparison_row` fails.
- `E           AssertionError: status` /
  `E           assert 'status' not in ['statement', 'request_ledger', 'derivation_rule', ...]`
- Summary: `1 failed in 0.18s`. Restore sha256 equal to the backup.

**RED (ii)** -- the `WORKFLOW_FILE_WORDING` entry deleted from the disclosure file:
`test_every_required_disclosure_is_present_and_cited` fails.
- `E         At index 7 diff: 'ONE_COPY' != 'WORKFLOW_FILE_WORDING'` /
  `E         Right contains one more item: 'REPLAY_AND_EXIT_ARE_NOT_ACCEPTANCE'`
- Summary: `1 failed in 0.18s`. Restore sha256 equal to the backup.

**RED (iii)** -- one character of the `W2` source quote altered in the file:
`test_every_disclosure_quote_is_verbatim_in_its_cited_source` fails.
- `E       AssertionError: assert ['W2: a quote...he statement'] == []` /
  `E         Left contains 2 more items, first extra item: 'W2: a quote is not verbatim in
  .planning/v4.0-MILESTONE-AUDIT.md'`
- Summary: `1 failed in 0.19s`. Restore sha256 equal to the backup.

**RED (iv)** -- `discovery_token_problems`' `$id` token tuple emptied:
`test_no_new_schema_id_or_record_kind_carries_a_discovery_token` fails on its planted schema.
- `E       AssertionError: assert [] != []` /
  `E        +  where [] = <function discovery_token_problems ...>({'planted.schema.json': {'$id':
  'https://x.invalid/a/result.schema.json'}}, {})`
- Summary: `1 failed in 0.26s`. Restore sha256 equal to the backup.

**GREEN:** `tests/test_demo1b_acceptance_packet.py` alone: `16 passed in 0.37s`. Task verify (packet,
governance, consumption record, line length, one invocation): `58 passed in 27.49s`. Ruff on the two
edited `.py` files: clean. The disclosure file holds no CR byte; `grep -c` for the 1e53 commit prints
`1` and for the 6f4c commit `2`; the declared-vocabulary grep prints `0`.

The P32-H9 commands for this commit are run after the commit and are recorded in 32-04-SUMMARY.md.

## 32-04 Task 2 -- schema and assembly

**P32-H0.** `git status --porcelain | wc -l` before this task: `N0 = 265`. P32-H9 for the Task 1
commit `5483025ff5`, measured after it: porcelain `265`, `evidence` untracked count `0`, protected-path
diff `EXIT=0`; the ledger shows `44 0` (added, removed) for that commit.

Files under mutation: `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.schema.json` sha256
`48c3dad2752f33c0d81dd3c20868efe5542c593c38f3434d33f4dd33e66c0dba` and
`tests/test_demo1b_acceptance_packet.py` sha256
`9a416fdd9dd4cc18f545a802328a02377033da737503d11afd221c358d0db6c7` (pre-mutation backups).

**RED (i)** -- `additionalProperties` removed from the `replay_record` object of the schema file:
`test_every_object_schema_declares_additional_properties_false` fails.
- `E         Left contains one more item: "object node without additionalProperties:false:
  ['properties', 'required', 'type']"`
- Summary: `1 failed in 0.23s`. Restore sha256 equal to the backup.

**RED (ii)** -- the test's node walker made to skip list items:
`test_every_object_level_rejects_an_undeclared_key` fails on its node-count check.
- `E       AssertionError: (11, 95)` / `E       assert 11 == 95`
- Summary: `1 failed in 0.41s`. Restore sha256 equal to the backup.

**RED (iii)** -- the `acquisition_method` node capped at 31 characters by a pattern in place of its
enum: `test_the_packet_validates_against_its_closed_schema` fails on the 36-character value.
- `E         Left contains 3 more items, first extra item: "'LIVE_GITHUB_REPOSITORY_METADATA_READ'
  does not match '^[A-Z_]{1,31}$'"`
- Summary: `1 failed in 0.64s`. Restore sha256 equal to the backup.

**GREEN:** `tests/test_demo1b_acceptance_packet.py` alone: `19 passed in 1.01s`. Task verify (packet,
governance, consumption record, line length, one invocation): `61 passed in 26.09s`. Ruff on the two
edited `.py` files: clean. Builder spellings confirmed against tracked source before pinning:
`LIVE_GITHUB_COMMIT_TREE_BLOB_READ`, `LIVE_GITHUB_REPOSITORY_METADATA_READ`,
`LIVE_GITHUB_WORKFLOW_BLOB_READ`, `LIVE_PACKAGE_NOT_PROMOTED`, `PLATFORM_ALERT_FLAG_MAY_BE_ABSENT`,
`DEMO1B_LIVE_ASSESSMENT_PACKAGE`, `TARGET-riskmvp-live`, `EMS_REPOSITORY_EVIDENCE`,
`EMS_PLATFORM_EVIDENCE`; none differed from the plan.

Two points where the plan's wording and the tree differ, recorded and not silently corrected:
- The `target.repository` row's `observed_source` descriptor, as 32-03 emits and pins it
  (`target_binding.target_contract.repository.{repository_host,repository_owner,repository_name}`),
  contains braces and no `://`. The plan's sentence that it contains `://` is not true of the pinned
  string, and 32-03's assertions pin that string, so it is unchanged.
- That descriptor's braces are inside a string, so the node-count check in
  `test_every_object_level_rejects_an_undeclared_key` counts structural braces (the canonical text's
  `{` count minus the `{` characters inside string values).

## 32-04 Task 3 -- schema pins

**P32-H0.** `git status --porcelain | wc -l` before this task: `N0 = 265`. P32-H9 for the Task 2
commit `b41f6ea23c`, measured after it: porcelain `265`, `evidence` untracked count `0`, protected-path
diff `EXIT=0`; the ledger shows `45 0` for that commit.

File under mutation: `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.schema.json` sha256
`48c3dad2752f33c0d81dd3c20868efe5542c593c38f3434d33f4dd33e66c0dba` (pre-mutation backup; the schema
needed no correction in this task and is not in this task's commit).

**RED (i)** -- one `predicted` pattern replaced by `.*`:
`test_every_packet_string_is_tightly_constrained` fails.
- `E           AssertionError: /properties/comparison/properties/per_control_rows/items/properties/predicted`
  / `E           assert '.*' == '^(?:null|[0-...wg/RiskMVP")$'`
- Summary: `1 failed in 0.40s`. Restore sha256 equal to the backup.

**RED (ii)** -- `LIVE_GITHUB_OTHER_READ` added to the `acquisition_method` enum:
`test_every_code_bearing_field_is_an_exact_enumeration_of_this_runs_values` fails.
- `E           AssertionError: /properties/not_predicted/properties/evidence_records/items/properties/acquisition_method`
  / `E         Left contains one more item: 'LIVE_GITHUB_OTHER_READ'`
- Summary: `1 failed in 0.59s`. Restore sha256 equal to the backup.

**RED (iii)** -- one property renamed `summary_score`:
`test_no_schema_property_name_is_score_grade_percentage_or_compliance_shaped` fails.
- `E       AssertionError: assert ['summary_score'] == []`
- Summary: `1 failed in 0.34s`. Restore sha256 equal to the backup.

**RED (iv)** -- an integer property added outside the pinned pointers:
`test_the_schema_admits_integers_only_at_the_pinned_pointers` fails.
- `E         Extra items in the left set:` / `E         '/extra_count'`
- Summary: `1 failed in 0.21s`. Restore sha256 equal to the backup.

**GREEN:** `tests/test_demo1b_acceptance_packet.py` alone: `23 passed in 1.17s`. P32-S1 (packet,
governance, consumption record, line length): `65 passed in 25.91s`. Ruff on the two edited `.py`
files: clean. The plan's pattern check prints `True True True False False False`.

One departure from the plan's test wording, recorded: the plan asks the test to pin that exactly one
`observed_source` member contains `://`. The `target.repository` descriptor as 32-03 emits and pins
it carries braces and no `://`, so the test pins what is true of it: no member other than the composed
descriptor may contain `://`, and the composed descriptor is the only member containing braces.

**P32-H9 for the Task 3 commit `87a0c8016e`, measured after it:** porcelain `265`, `evidence` untracked
count `0`, protected-path diff `EXIT=0`; the ledger shows `41 0` for that commit.

**P32-S2 plan sampling (32-04), run after the Task 3 commit, two invocations, one at a time:**
- Invocation 1 (profile boundaries, run-record sink, credential sweep, DEMO-1A certification):
  `92 passed in 11.65s`.
- Invocation 2 (all `tests/test_demo0_*.py`, with both new JSON files on disk):
  `1119 passed in 3388.00s (0:56:27)`. Porcelain 265 after the run.

## 32-11 Task 1 -- renderer

**P32-H0.** `git status --porcelain | wc -l` before this task: `N0 = 265`.

File under mutation: `tests/demo1b_acceptance_builder.py` (with the renderer in place) sha256
`cb339cb48b58fe7d5ae7b284e56686fb605176021b84aacbc92f9c92def87507`. Each mutation was made by a
scratchpad script that writes the mutant, runs the one named test, restores from a backup in a
`finally` block and compares sha256.

**RED (i)** -- the renderer's disclosures loop made empty:
`test_the_markdown_view_is_generated_from_the_packet` fails.
- `E       AssertionError: assert (('### ' + 'SEAMLESS_CLASSES') + ' -- ') in '# DEMO-1 Acceptance Packet ...`
- Summary: `1 failed in 0.35s`. Restore sha256 equal to the backup.

**RED (ii)** -- `markdown_problems` compares only the first line:
`test_the_markdown_problems_helper_fires_on_an_edit_anywhere` fails.
- `E       assert ([] != [])`
- Summary: `1 failed in 0.25s`. Restore sha256 equal to the backup.

**RED (iii)** -- the not-acceptance sentence dropped from the renderer's opening:
`test_the_packet_states_that_exit_zero_a_replay_and_a_seal_are_not_acceptance` fails.
- `E       AssertionError: assert 'Exit code 0, a byte-identical replay and a sealed package are not acceptance.' in '# DEMO-1 Acceptance Packet ...`
- Summary: `1 failed in 0.22s`. Restore sha256 equal to the backup.

**GREEN:** `tests/test_demo1b_acceptance_packet.py` alone: `26 passed in 1.77s`. Verify command
(packet, governance, consumption record, line length): `68 passed in 27.75s`.
`tests/test_demo1a_profile_boundaries.py` alone (SEC-23-01): `23 passed in 2.16s`. Ruff on the two
edited `.py` files: clean.

## 32-05 Task 1 -- the committed packet

**P32-H0.** `git status --porcelain | wc -l` before this task: `N0 = 265`.

**Ground-truth comparison (in-memory build from the sealed package, before anything was written).**
The packet was built by `build_packet_from_run_directory` and validated against the closed schema
(0 errors). Measured beside the orchestrator's ground truth:

| Figure | Ground truth | Measured |
| ------ | ------------ | -------- |
| per-control rows | 126: 84 EQUAL / 42 NOT_CARRIED_BY_THE_PACKAGE / 0 DIFFERENT | 126: 84 / 42 / 0 |
| run-level rows | 8: 7 EQUAL / 1 NOT_CARRIED_BY_THE_PACKAGE / 0 DIFFERENT | 8: 7 / 1 / 0 |
| per-state counts | UNSUPPORTED 21, all others 0; control_count 21 | same |
| run_status | NO_CONTROL_RESOLVED | NO_CONTROL_RESOLVED |
| request ledger | 3 + 4 + 5 = 12, kinds R C T / C T B B / R C T B B | same |
| distinct body digests | 6 | 6 |
| evidence records | EV-0001, EV-0002, EV-1001, EV-1002, EV-1003 | same, count 5 |
| ruled paths | README.md EV-0002; ci.yml EV-0001+EV-1002; SECURITY.md and CODEOWNERS absent | same |
| retained tree | RESP-0003 (also RESP-0005, RESP-0010 share the digest), 488 entries, not truncated | same |
| known limitation codes | LIVE_PACKAGE_NOT_PROMOTED, PLATFORM_ALERT_FLAG_MAY_BE_ABSENT | same |
| integer leaves | 13 | 13 |

No DIFFERENT row; no schema error; no departure from ground truth. D32-11 does not trip.

The first rendering of the view was taken from the in-memory packet (insertion key order) and the
view test failed on line 10 (key order); the view was regenerated by the renderer from the parsed
committed JSON (sorted key order), which is the D32-06 contract (renderer output for the committed
JSON). No hand edit. Digests: packet `e35c66c50603dfc8084840b4d64bd93527f508f9a0c05134c68b933035944518`,
view `11e2dfcda52d2428dd8d67cfa83120b1fbe94d767c6eba5eb080084abd4f35c5`.

Each mutation was made by a scratchpad script that backs up the file, writes the mutant, runs the
one named test in a subprocess, and restores in a `finally` block, comparing sha256.

**RED (i)** -- one condition code of one control changed in the JSON, kept canonical:
`test_the_committed_packet_equals_a_rebuild_from_the_sealed_package` fails.
- `E       AssertionError: assert 'e35c66c50603...b933035944518' == '04eec9be58a6...5f0c6529b947c'`
- Summary: `1 failed in 0.44s`. Restore sha256 equal (`e35c66c50603dfc8`).

**RED (ii)** -- two top-level keys of the JSON reordered by hand:
`test_the_committed_packet_and_view_are_pinned_by_digest` fails.
- `E       AssertionError: assert '56d9e1ed7ed9...943feaeeac04d' == 'e35c66c50603...b933035944518'`
- Summary: `1 failed in 0.78s`. Restore sha256 equal (`e35c66c50603dfc8`).

**RED (iii)** -- a space appended to one `.md` line:
`test_the_committed_view_is_the_renderers_output` fails.
- `E       assert ["line 3: exp...epository. '"] == []`
- Summary: `1 failed in 0.30s`. Restore sha256 equal (`11e2dfcda52d2428`).

**RED (iv)** -- the rebuild test's guard predicate replaced by a constant:
`test_every_skip_in_this_file_is_guarded_by_the_absence_predicate` fails.
- `E       AssertionError: assert ['line 1421: skip form .skip'] == []`
- Summary: `1 failed in 0.33s`. Restore sha256 equal (`0d58d108e98e4296`).

## 32-05 Task 2 -- what the packet holds

N0 = 265 before Task 1 and 265 after its commit. The `_CONSUMPTION_RELATIVE` constant was added by the
orchestrator after the developer's selection "Approve the fragment constant"; the executor's own attempt
at that edit was denied by the permission classifier. Each mutation: backup, mutate, run the one named
test in a subprocess, restore in a `finally`, compare sha256 (packet restores equal `e35c66c50603dfc8`).

**RED (i)** -- one per-control row's status changed to `DIFFERENT`, kept canonical:
`test_the_committed_packet_has_no_different_row` fails.
- `E       assert [{'control_id...utcome', ...}] == []`
- Summary: `1 failed in 0.49s`. Restore sha256 equal.

**RED (ii)** -- the first stage `request_count` changed from 3 to 4:
`test_the_three_run_observations_are_rederived_from_the_package` fails.
- `E       assert [4, 4, 5] == [3, 4, 5]`
- Summary: `1 failed in 0.85s`. Restore sha256 equal.

**RED (iii)** -- first hex character of `subject.replay_record.sha256` changed:
`test_the_packet_binds_the_package_prediction_consumption_and_replay_digests` fails.
- `E       AssertionError: assert '01d73e2c4fe1...96edc6ac78082' == '71d73e2c4fe1...96edc6ac78082'`
- Summary: `1 failed in 0.33s`. Restore sha256 equal.

**RED (iv)** -- the builder's boolean exclusion in `integer_leaf_pointers` dropped:
`test_the_packet_carries_integers_only_at_the_pinned_pointers` fails.
- `E       AssertionError: assert 19 == 13`
- Summary: `1 failed in 0.23s`. Builder restore sha256 equal (`6a00875193df33f0`).

**GREEN:** verify command (packet, governance, consumption record, line length): `77 passed in 44.35s`;
the packet file collects 35. Ruff on the two edited `.py` files: clean.

## 32-05 Task 3 -- sweeps

N0 = 265 before this task. Real sweep over the committed packet and view, measured before the tests:
`body_text_count` 7724, 0 body-sweep problems; 8 vocabulary hits, exactly the pinned list (JSON:
`/what_this_packet_is_not/0` compliance; `/what_this_packet_is_not/1` score, grade, percent; view: the
same four on the two rendered lines, located by line sha256). No added vocabulary exception and no
mask widening. No RED copies retained content into any file.

**RED (i)** -- `sealed_body_sweep_problems` made to sweep an empty body list without raising:
`test_the_packet_carries_no_retained_body_bytes` fails.
- `E       assert 0 >= 12`
- Summary: `1 failed in 0.92s`. Builder restore sha256 equal (`f393d765dd984e61`).

**RED (ii)** -- the base64-decoded form of the body corpus disarmed:
`test_the_body_sweep_fires_on_a_planted_slice` fails.
- `E       AssertionError: assert [] != []`
- Summary: `1 failed in 0.78s`. Builder restore sha256 equal.

**RED (iii)** -- the word `certified` added to one line of the committed `.md`:
`test_no_packet_text_carries_the_pinned_vocabulary_beyond_the_counted_exceptions` fails.
- `E       At index 7 diff: ('md', 'e18d65ad...', 'certified') != ('md', '92c5b5d1...', 'compliance')`
- Summary: `1 failed in 0.43s`. View restore sha256 equal (`11e2dfcda52d2428`).

**RED (iv)** -- `grade` removed from the vocabulary pattern: the first run of
`test_the_vocabulary_sweep_fires_on_a_planted_term` PASSED (exit 0, `1 passed in 0.28s`), because
the unused-exception problem for the real `grade` hit kept the problem list non-empty. That is a
test weakness, not an accepted result: the test was tightened to require an `unexpected` problem for
each planted term (helper `_unexpected`), and the RED was rerun.
- Rerun: `E       AssertionError: grade` / `assert [] != []`
- Summary: `1 failed in 0.30s`. Builder restore sha256 equal.

**GREEN:** `tests/test_demo1b_acceptance_packet.py` alone: `39 passed in 2.00s`. P32-S1:
`42 passed in 24.82s`. `grep -c "%"` prints `0` for both packet files.

**P32-S2 plan sampling (32-05), after the Task 3 commit `9549e8f431`:**
- Invocation 1 (profile boundaries, run-record sink, credential sweep, DEMO-1A certification):
  `92 passed in 67.34s (0:01:07)`.
- Invocation 2 (all `tests/test_demo0_*.py`): `1119 passed in 4090.41s (1:08:10)`.

## 32-06 Task 1 -- gate record

N0 (`git status --porcelain | wc -l`) before the task: `265`.

**RED (i)** -- `_record_shape_problems` made to skip `_ruling_body_problems`:
`test_checkpoint_every_ruling_section_is_unruled_or_carries_verbatim_provenance` fails on its
in-memory no-provenance variant.
- `E       AssertionError: []` / `E       assert False`
- Summary: `1 failed in 0.50s`. Test-file restore sha256 equal (`cbce8d17011af6e9`).

**RED (ii)** -- the single-item-ruled expectation hard-coded to all three items:
`test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled` fails.
- `E           AssertionError: ACCOUNTED`
- Summary: `1 failed in 0.85s`. Restore sha256 equal.

**RED (iii)** -- `_record_shape_problems` made to reject a body naming `Not ruling now`:
`test_checkpoint_record_shape_holds_for_unruled_and_ruled_variants` fails.
- `E                   AssertionError: ('Not ruling now', ('ACCOUNTED',))`
- Summary: `1 failed in 0.43s`. Restore sha256 equal.

**RED (iv)** -- the sentence carrying `halts and returns` removed from the record:
`test_checkpoint_record_states_it_is_never_auto_approvable` fails.
- `E           AssertionError: halts and returns`
- Summary: `1 failed in 0.37s`. Record restore sha256 equal (`ff499b3882b77bea`).

**GREEN:** `tests/test_demo1b_acceptance_gate_record.py` collects 7. Verify run (gate file,
governance, consumption record, line-length gate): `49 passed in 27.91s`.

## 32-06 Task 2 -- asked items

**RED (i)** -- `_asked_item_problems` made to ignore the recorded options line:
`test_checkpoint_every_asked_item_records_its_pinned_question_and_options` fails on its in-memory
reordered variant.
- `E         Right contains one more item: 'ACCOUNTED: recorded options do not match OFFERED_OPTIONS'`
- Summary: `1 failed in 0.54s`. Test-file restore sha256 equal (`90efbdf5dcc59912`).

**RED (ii)** -- `_asked_item_problems` made to skip the question comparison:
`test_checkpoint_asked_item_check_fires_on_an_altered_question_or_label` fails.
- `E             Right contains one more item: 'ACCOUNTED: recorded question does not match QUESTIONS'`
- Summary: `1 failed in 0.64s`. Restore sha256 equal.

**RED (iii)** -- `_asked_item_problems` made to accept `Other` without notes:
`test_checkpoint_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other` fails.
- `E           assert 0 == 3` (`AssertionError: ('none', [])`)
- Summary: `1 failed in 0.35s`. Restore sha256 equal.

**RED (iv)** -- the word `Recommended` placed in one description in the constants
(ACCEPTANCE / Meets): `test_checkpoint_no_label_description_or_question_carries_a_recommendation`
fails.
- `E               AssertionError: ('ACCEPTANCE', 'Meets')`
- Summary: `1 failed in 0.30s`. Restore sha256 equal.

**GREEN:** `tests/test_demo1b_acceptance_gate_record.py` alone: `12 passed in 0.28s`.

**P32-S1 (after Task 2 commit `4373d11e9b`):** gate file, governance, consumption record, line-length gate: `54 passed in 26.10s`.

**P32-S2 plan sampling (32-06), after the Task 2 commit `4373d11e9b`:**
- Invocation 1 (profile boundaries, run-record sink, credential sweep, DEMO-1A certification): `92 passed in 9.06s`.
- Invocation 2 (all `tests/test_demo0_*.py`): `1119 passed in 3373.60s (0:56:13)`.

## 32-10 Task 1 -- figure functions

**P32-H0.** `git status --porcelain | wc -l` before this task: `N0 = 265`.

**RED (i)** -- `expected_review_figure_lines` made to omit the per-control status lines (the control
loop iterates an empty list): `test_the_expected_review_figure_lines_are_derived_from_the_two_records`
fails.
- `E       AssertionError: assert ['- run-level...PACKAGE: `1`'] == ['- EMS-CTRL-...THE_PACKAGE`']`
- Summary: `1 failed in 0.31s`. Restore sha256 equal (`b73b682c6e97633d`).

**RED (ii)** -- `review_packet_figure_problems`' token rule disarmed (the token loop iterates an
empty list): `test_the_review_packet_figure_check_fires_on_a_planted_mismatch` fails.
- `E           AssertionError: loose token` / `E           assert [] != []`
- Summary: `1 failed in 0.33s`. Restore sha256 equal (`b73b682c6e97633d`).

**GREEN:** `tests/test_demo1b_acceptance_gate_record.py` collects 14, all pass. Verify run (gate file,
governance, consumption record, line-length gate): `56 passed in 35.90s`.

`test -e .planning/phases/32-demo-1-acceptance-certification/32-ACCEPTANCE-REVIEW-PACKET.md` is false:
the packet does not exist, and no test of this task reads it.

## 32-10 Task 2 -- review packet

**P32-H0.** `git status --porcelain | wc -l` before this task: `N0 = 265`. The packet was generated by
a scratchpad script (outside the repository) that calls `expected_review_figure_lines` over the two
committed documents and copies the disclosure titles and statements, the pinned gate constants and
the charter sentence from their committed sources; no figure was typed by hand.

**RED (i)** -- by edit-and-restore of the packet, `per-control rows EQUAL` changed from 84 to 85:
`test_every_figure_the_review_packet_states_equals_the_committed_packet_and_replay_record` fails.
- `E       AssertionError: assert ['## Comparis... EQUAL: `85`'] == []`
- Summary: `1 failed in 0.28s`. Packet restore sha256 equal (`1ba12694c81e5a1a`).

**RED (ii)** -- by edit-and-restore of the packet, the sentence `A count is not a verdict.` deleted:
`test_checkpoint_packet_carries_every_required_statement` fails.
- `E       Left contains one more item: "missing statement 'A count is not a verdict.'"`
- Summary: `1 failed in 0.27s`. Packet restore sha256 equal (`1ba12694c81e5a1a`).

**RED (iii)** -- `_packet_statement_problems` made to skip the last five statements:
`test_checkpoint_packet_required_statement_check_fires_on_a_dropped_statement` fails.
- `E           assert "missing statement 'ACCEPTED'" in []`
- Summary: `1 failed in 0.40s`. Test-file restore sha256 equal (`208bb5ee2dd57910`).

**GREEN:** `tests/test_demo1b_acceptance_gate_record.py` collects 18, all pass. Verify run (gate file,
governance, consumption record, line-length gate): `60 passed in 25.91s`. The packet holds no CR
byte, 12 level-two headings, `NOT YET RUN BY THE ORCHESTRATOR` on 2 lines, 21 control status lines.

## 32-10 Task 3 -- fidelity and conclusions

**P32-H0.** `git status --porcelain | wc -l` before this task: `N0 = 265`. The Task 2 packet needed no
correction: both pinned patterns and the exemption rules, run over it before the Task 2 commit and
again after this task's code landed, reported nothing, and every `(Recommended)` outside the
Questions section sits inside an exempt span (a recorded developer selection, or a verbatim
substring of a pinned source).

**RED (i)** -- by edit-and-restore of the packet, the option label `Not ruling now` changed to
`Not ruling today` in the ACCOUNTED block of the Questions section:
`test_checkpoint_packet_presents_every_item_verbatim` fails.
- `E       Left contains one more item: 'ACCOUNTED: option lines missing, altered or out of order'`
- Summary: `1 failed in 0.28s`. Packet restore sha256 equal (`1ba12694c81e5a1a`).

**RED (ii)** -- `_gate_packet_fidelity_problems` made to compare option labels only, skipping
descriptions: `test_checkpoint_packet_fidelity_check_fires_on_a_dropped_or_altered_row` fails.
- `E               AssertionError: ('ACCOUNTED', 'altered description', [])`
- Summary: `1 failed in 0.38s`. Test-file restore sha256 equal (`6831a76a0188945c`).

**RED (iii)** -- by edit-and-restore of the packet, the double-quoted sentence
`"Every control is accounted for."` added under `## ACCOUNTED`:
`test_the_review_packet_carries_no_agent_conclusion_on_any_item` fails.
- `E       Left contains one more item: 'line 277: "Every control is accounted for."'`
- Summary: `1 failed in 0.34s`. Packet restore sha256 equal (`1ba12694c81e5a1a`).

**RED (iv)** -- `_span_is_exempt` made to exempt every quoted span whatever its source:
`test_the_agent_conclusion_check_fires_on_planted_text` fails on its first quoted-conclusion control.
- `E           AssertionError: "Every control is accounted for."`
- Summary: `1 failed in 0.83s`. Test-file restore sha256 equal (`6831a76a0188945c`).

**GREEN:** `tests/test_demo1b_acceptance_gate_record.py` alone: `22 passed in 0.68s`. Verify run (gate
file, governance, consumption record, line-length gate): `64 passed in 25.09s`. The acceptance
one-liner printed `[] True True []`.

**P32-S1 (after Task 3 commit `af03f36585`):** the Task 3 verify run (gate file, governance,
consumption record, line-length gate): `64 passed in 25.09s`.

**P32-S2 plan sampling (32-10), after the Task 3 commit `af03f36585`:**
- Invocation 1 (profile boundaries, run-record sink, credential sweep, DEMO-1A certification): `92 passed in 62.31s (0:01:02)`.
- Invocation 2 (all `tests/test_demo0_*.py`): `1119 passed in 3392.38s (0:56:32)`.

## 32-07 Task 1 -- acceptance record schema

**P32-H0.** `git status --porcelain | wc -l` before this task: `N0 = 265`.

**RED (i)** -- by edit-and-restore of the schema, `additionalProperties` deleted from the item
definition: `test_the_acceptance_record_schema_is_closed_at_every_level` fails.
- `E       assert ["object node...th': 1}}}}]}"] == []` with `Left contains one more item: "object node without additionalProperties:false: {'type': 'object', 'required': ['item_id', 'asked', ...`
- Summary: `1 failed, 25 passed in 0.67s`. Schema restore sha256 equal (`0f9534d3494ef838`).

**RED (ii)** -- by edit-and-restore of the schema, the top-level `oneOf` key renamed so that it is
no longer a keyword: `test_an_accepted_record_without_the_verbatim_ruling_is_refused` fails (and
the two tests that exercise the same pairing, as expected).
- `E           AssertionError: unruled ACCEPTANCE item (Not ruling now) with ACCEPTED claimed` / `E           assert [] != []`
- Summary: `3 failed, 23 passed in 1.14s`. Schema restore sha256 equal (`0f9534d3494ef838`).

**RED (iii)** -- by edit-and-restore of the schema, a second, redundant copy of the provenance
`pattern` added as a ninth `allOf` entry of the item definition:
`test_every_acceptance_constraint_is_load_bearing` fails.
- `E           AssertionError: a non-null option requires the provenance pattern`
- Summary: `1 failed, 25 passed in 0.73s`. Schema restore sha256 equal (`0f9534d3494ef838`).

**RED (iv)** -- `committed_acceptance_record_problems` made to look only at the one pinned file
name: `test_every_committed_acceptance_record_validates_against_the_closed_schema` fails on its
other-file-name control.
- `E       assert [] != []` / `where [] = committed_acceptance_record_problems(WindowsPath('.../other'))`
- Summary: `1 failed, 25 passed in 0.67s`. Test-file restore sha256 equal (`f209155ce4694294`).

**GREEN:** `tests/test_demo1b_acceptance_gate_record.py` alone: `26 passed`.
`test -e docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json; echo EXIT=$?` printed `EXIT=1`.

**P32-S1 (Task 1 verify run: gate file, governance, consumption record, line-length gate):**
`68 passed in 30.68s`. After the Task 1 commit: N0 `265`, evidence `0`, `EXIT=0` (see the Task 2
section for the post-commit baseline lines).

## 32-07 Task 2 -- derivation

Performed by the orchestrator in the main session, not by the executor. The executor's first disarm
Edit was denied by the permission system ("Security Test Removal") and it stopped without retrying.
Developer ruling at the orchestrator's own AskUserQuestion, selection verbatim: "I run them, you see
each prompt". Each disarm and each restore was a separate Edit in the main session. Pre-mutation
sha256 of `tests/test_demo1b_acceptance_gate_record.py` (Task 2 code written, uncommitted):
`a6a02e654b04a25deae03648823572fcb86875f338188a6ab5af63c023510bdc`.

**RED (i)** -- `build_acceptance_record` derives `acceptance_state` through an inline helper that
returns `ACCEPTED` when ACCOUNTED and TRACEABLE are both `Meets`:
`test_the_acceptance_state_is_a_function_of_the_acceptance_item_alone` fails.
- `E           AssertionError: {'ACCEPTANCE': 'Does not meet', 'ACCOUNTED': 'Meets', 'TRACEABLE': 'Meets'}` /
  `E           assert 'ACCEPTED' == 'NOT_ACCEPTED'`
- Summary: `1 failed in 0.93s`. Restore sha256 equal to the pre-mutation digest.

**RED (ii)** -- `build_acceptance_record` records `Not ruling now` as `null`
(`None if selected == "Not ruling now" else selected`):
`test_not_accepted_not_ruled_and_other_are_recorded_as_faithfully_as_accepted` fails.
- `E       AssertionError: assert None == 'Not ruling now'`
- Summary: `1 failed in 0.42s`. Restore sha256 equal to the pre-mutation digest.

**RED (iii)** -- `build_acceptance_record` lower-cases the selected label:
`test_the_built_record_transcribes_the_checkpoint_verbatim` fails.
- `E               AssertionError: ACCOUNTED` / `E               assert 'meets' == 'Meets'`
- Summary: `1 failed in 0.38s`. Restore sha256 equal to the pre-mutation digest.

**RED (iv)** -- `phase_may_close` returns True for `NOT_RULED`:
`test_the_phase_close_condition_follows_the_acceptance_item` fails.
- `E         {'NOT_RULED': True} != {'NOT_RULED': False}`
- Summary: `1 failed in 0.97s`. Restore sha256 equal to the pre-mutation digest.

**GREEN:** `tests/test_demo1b_acceptance_gate_record.py` `30 passed in 0.81s`.

**P32-S1 (Task 2 verify run, after commit `ffd7a86aac`: gate file, governance, consumption record,
line-length gate):** `72 passed in 26.52s`. Baseline after the commit: N0 `265`, evidence `0`,
`EXIT=0`; `test -e docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json` printed `EXIT=1`; the acceptance
one-liner printed `['ACCEPTED', 'NOT_ACCEPTED', 'NOT_RULED', 'OTHER_UNRESOLVED', 'NOT_RULED'] [True, True, False, False]`.

## 32-07 Task 3 -- phase-end regression

Run at HEAD `ffd7a86aac`, one process at a time, each backgrounded to a scratchpad log.

| Run | Files | Final summary line | Pre-registered |
|-----|-------|--------------------|----------------|
| 1 | `tests/test_demo0_*.py` | `1119 passed in 3459.73s (0:57:39)` | 0 failed (1119 at 32-10) |
| 2 | `tests/test_demo1a_certification.py` | `17 passed in 5.73s` | 0 failed |
| 3 | DEMO-1A phase governance, adoption manifest, profile boundaries | `66 passed in 52.90s` | 0 failed |
| 4 | aa4 offline, lint, credential sweep, run-record sink | `92 passed in 3.72s` | 0 failed |
| 5 | `tests/test_demo1b_*.py` | `589 passed in 735.64s (0:12:15)` | `589 passed` |
| 6 | live package replay, acceptance packet, gate record | `94 passed in 85.61s (0:01:25)` | `94 passed`, 0 skipped |
| 7 | `tests/test_lint_line_length_regression.py` | `8 passed in 2.38s` | 0 failed |

**Step 8:** `git status --porcelain | wc -l` `265`; evidence `0`; `EXIT=0`;
`ls src/hayes_verify/demo1b_*.py | wc -l` `9`; `ls tests/test_demo1b_*.py tests/demo1b_*.py | wc -l`
`23`; `ls "$TEMP" | grep -c "demo1b-replay-"` `0`.

## 32-REVIEW fixes

### CR-01 -- acceptance-record sweep fail-opens and the ruling-follow test

**RED:** with the two new tests added and `acceptance_record_ruling_problems` a stub returning `[]`,
the sweep unchanged: `-k "sweep_reports_unparseable or follows_the_committed_checkpoint"` gave
`2 failed, 30 deselected in 0.69s`. Real assertion failures, e.g.
`AssertionError: assert [] != []` at `acceptance_record_ruling_problems(unruled, _valid_record("Meets")) != []`.

**GREEN:** sweep reports unparseable and acceptance-like other-kind records; helper implemented.
`tests/test_demo1b_acceptance_gate_record.py` `32 passed in 0.98s` (30 before; +2). The existing
`{"record_kind": "SOMETHING_ELSE"} == []` assertion is unchanged and green.

### WR-01 -- `skip_site_problems` skip routes and early return

**RED:** with seven planted sources added to `_PLANTED_SKIP_SOURCES` (raise `unittest.SkipTest`,
raise `Skipped`, raise a name ending `Skip`, `getattr(pytest, 'sk' + 'ip')`, `getattr(pytest, name)`,
early `return` on a missing directory, early `return` after the absence predicate) and the check
unchanged: `-k skip_site_check_fires` gave `1 failed, 24 deselected in 0.34s`, real assertion
failure `assert [] != []` for `skip_site_problems("import unittest ... raise unittest.SkipTest('r')")`.

**GREEN:** check extended (banned `SkipTest`/`Skipped`/`skip_test`, raise of a `*Skip*` name,
`getattr(pytest, ...)` other than a harmless literal, non-final `return` in a function touching the
sealed package). `tests/test_demo1b_live_package_replay.py` + `tests/test_demo1b_acceptance_packet.py`
`65 passed in 85.43s`; the live-replay file gained one test
(`test_the_skip_site_check_admits_a_final_return_after_the_sanctioned_guard`, a clean control) and
the three source files scanned by `skip_site_problems` still read `[]`.

### WR-02 -- `run_entry_reference_problems` alias, dotted and importlib routes

**RED:** with seven planted sources added to `_PLANTED_RUN_ENTRY_SOURCES` (aliased import then
`main`, dotted import then `main`, dotted attribute without an import, `importlib.import_module`,
`from importlib import`, bare `import_module`, `__import__`) and the check unchanged:
`-k "run_entry or never_references"` gave `1 failed, 1 passed, 24 deselected in 0.41s`; real
assertion failure `AssertionError: aliased import then main` / `assert [] != []`.

**GREEN:** check reports an aliased import of the run entry, an `ast.Import` ending in it, a dotted
attribute chain through it, and any `importlib` / `import_module` / `__import__` use.
`tests/test_demo1b_live_package_replay.py` `26 passed in 81.77s` (the file itself still reads `[]`).

### WR-07 -- builder comment on `RULED_ACQUISITION_PATHS`

Comment-only correction in `tests/demo1b_acceptance_builder.py`; there is no behaviour to put under
a RED test. It now says the tuple is pinned to four literals by
`test_the_ruled_paths_are_the_run_entrys_acquisition_paths` (32-03's stated fallback) and that no
test compares it with the run entry's tuple. Verified by the P32-S1 run that follows this fix set.

## 32-REVIEW-2 fixes

Ruling: "Fix R2-CR-01 + R2-WR-04, round 3". The other R2 findings are carried as debt.

### R2-CR-01 -- acceptance-kind record under a non-canonical name

**RED:** `acceptance_records_follow_ruling_problems` first written with the round-2 behaviour (the
ruling check applied only to a file named `DEMO_1_ACCEPTANCE_RECORD.json`), plus the new test
`test_every_acceptance_record_follows_the_ruling_and_sits_at_the_canonical_path`:
`-k canonical_path` gave `1 failed, 32 deselected in 0.42s`; real assertion failure
`assert acceptance_records_follow_ruling_problems(renamed, unruled) != []` / `AssertionError:
assert [] != []`, for a fabricated ACCEPTED record at `DEMO_1_ACCEPTANCE_RECORD_FINAL.json`.

**GREEN:** every acceptance-kind record found is reported unless it sits at
`ACCEPTANCE_RECORD_PATH.name`, and `acceptance_record_ruling_problems` is applied to every one.
`tests/test_demo1b_acceptance_gate_record.py` `33 passed in 0.88s` (32 before, plus the new test).

### R2-WR-04 -- ruling check reads HEAD and compares whole items

**RED:** `head_checkpoint_bytes` (reads the blob through `hayes_verify.demo1a_git_reader`; it ran
without error), `committed_records_follow_head_ruling_problems` first judging the working-tree
text, `acceptance_record_ruling_problems` unchanged, plus two new tests: `-k "head or
every_item_field"` gave `2 failed, 1 passed, 32 deselected in 0.81s`; real assertion failures
`assert [] != []` for `committed_records_follow_head_ruling_problems(pairing, unruled, ruled)`
(a record faithful to an uncommitted ruling while HEAD is unruled) and for
`acceptance_record_ruling_problems(ruled_text, altered_provenance)`.

**GREEN:** `acceptance_record_ruling_problems` also compares every field of every item with
`build_acceptance_record(...)["items"]`; the HEAD function judges against the HEAD blob and
reports a working-tree checkpoint that is not byte-equal to it when a record exists.
`tests/test_demo1b_acceptance_gate_record.py` `35 passed in 1.01s` (33 plus the two new tests).

## 32-REVIEW-3 fixes

Rulings: "Fix it, then round 4" (R3-CR-01, which also covers R3-WR-01) and "Allow faithful
NOT_RULED" (R3-WR-02). The other R3 findings are carried as debt.

### R3-CR-01 + R3-WR-01 -- acceptance-kind record off the canonical path, and HEAD bytes

**RED:** the new helpers first written with the round-3 behaviour (the canonical check compared
only the file name, `_acceptance_kind_records` and the directory scan did not recurse, and the
HEAD side of `acceptance_records_at_head_and_working_tree_problems` was not judged), plus three new
tests. `-k "anywhere_but_the_canonical or directory_scan_recurses or off_the_canonical_path_at_head"`
gave `2 failed, 1 passed, 35 deselected in 10.65s`; real assertion failures
`assert [] != []` for `acceptance_kind_record_problems([("docs/demo1b/final/
DEMO_1_ACCEPTANCE_RECORD.json", faithful)], ruled_text)` and for
`acceptance_records_follow_ruling_problems(<tmp>, ruled_text)` with the record one directory down.
The real-tree test passed on the weak code, as it must also on the fixed code.

**GREEN:** the canonical check compares the full repository path, the directory scan recurses, and
records at HEAD are judged by their HEAD bytes against the HEAD checkpoint.
`tests/test_demo1b_acceptance_gate_record.py` `38 passed in 9.43s` (35 plus the three new tests).

### R3-WR-02 -- a faithful NOT_RULED record for an unasked or unruled ACCEPTANCE item

**RED:** `acceptance_record_ruling_problems` unchanged (it reported "the checkpoint's ACCEPTANCE
item is not ruled" whenever the selection was `None`), plus the new test
`test_a_faithful_not_ruled_record_is_admitted_for_an_unasked_acceptance_item`: `-k faithful_not_ruled`
gave `1 failed, 38 deselected in 0.41s`; real assertion failure
`assert acceptance_record_ruling_problems(unasked, faithful) == []` /
`Left contains one more item: "the checkpoint's ACCEPTANCE item is not ruled"`.

**GREEN:** only that unconditional problem is dropped. The state mismatch and the whole-item
comparison against the rebuild remain, so an ACCEPTED record against the unasked checkpoint is
still refused, and so is `_valid_record("Meets")` against the unruled one. No existing assertion
text changed. `tests/test_demo1b_acceptance_gate_record.py` `39 passed in 9.65s`.

## 32-08 Task 1 -- the gate is reached and not performed

N0 = `git status --porcelain | wc -l` printed `265` (as required) before anything else.

**K** (review-packet-only commit) = `f1f80e9f772c48cfd78be3d21208c4ea4ec1c2d4`.
K's first parent = `eede204b9c22a7e4538f62ae6de1863e17aa6f12`; the orchestrator's two runs (the
certifying command, `1 passed in 7.53s`, report sha256
`ca8e761febd7ee64921f0a6baab1e424dd884ea9aa48f625a2e4b8671d1c106c`, and the packet file,
`39 passed in 2.30s`) ran at that first parent.
**T** = `28669940c08111d171fd8d0cbfe025c8974bc362` (last commit touching STATE.md, ROADMAP.md,
REQUIREMENTS.md). `git rev-list --count "$K..$T"` printed `0`.

`git show --name-status --format= K` listed exactly
`M	.planning/phases/32-demo-1-acceptance-certification/32-ACCEPTANCE-REVIEW-PACKET.md`;
`grep -c "NOT YET RUN BY THE ORCHESTRATOR"` over the packet printed `0`.

Pytest (no other pytest process running before each; one at a time, backgrounded):

| File | Summary line | Pre-registered |
|------|--------------|----------------|
| tests/test_demo1b_acceptance_gate_record.py | `39 passed in 9.22s` | 39 |
| tests/test_demo1b_acceptance_packet.py | `39 passed in 1.87s` | 39 |
| tests/test_demo1b_live_package_replay.py | `26 passed in 81.95s (0:01:21)` | 26 |
| tests/test_aa4_run_record_sink.py | `23 passed in 0.43s` | 0 failed |
| tests/test_demo1b_consumption_record.py | `25 passed in 22.56s` | 25 |
| tests/test_lint_line_length_regression.py | `8 passed in 1.78s` | 0 failed |

Unruled-state command output (exit 0):
`(['RULING_SECTION_NOT_YET_RULED: 1', 'RULING_SECTION_NOT_YET_RULED: 2', 'RULING_SECTION_NOT_YET_RULED: 3'], [('ACCEPTANCE', None), ('ACCOUNTED', None), ('TRACEABLE', None)], [None, None, None], False)`

Step 4: `git diff --quiet "$K" HEAD -- src tests schemas docs <review packet> <record>` -> `EXIT=0`.
Step 5: `test -e docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json` -> `EXIT=1`.
P32-H9: (a) `265`; (b) `0`; (c) `EXIT=0`.

Items, in order: ACCOUNTED, TRACEABLE, ACCEPTANCE. All unasked and unruled. No ruling is recorded
by this section.

## 32-09 Task 1 -- acceptance record

N0 (`git status --porcelain | wc -l` before any edit): `265`.

Preconditions (R = `fc2ac0c8889a691b575644f48e557d4777b4b6fe`, the orchestrator's ruling-record commit):
- `git show --name-status --format= fc2ac0c888` printed exactly
  `M	.planning/phases/32-demo-1-acceptance-certification/32-CHECKPOINT-ACCEPTANCE-GATE.md`.
- `git diff --quiet fc2ac0c888 HEAD -- <checkpoint> docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.md docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json; echo EXIT=$?` printed `EXIT=0`.
- `test -e docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json; echo EXIT=$?` printed `EXIT=1` (before the build).

Build: a scratchpad script read the checkpoint blob at R through `blob_at_commit` and
`demo1a_git_reader.read_blob_bytes`, took the sha256 of the committed packet, its view and the
replay record, and called `build_acceptance_record`; `acceptance_record_problems(record) == []`.
It wrote the record as `_canonical_text(record) + "\n"` (LF). It printed
`ACCEPTED True` and the item states `ACCOUNTED MEETS`, `TRACEABLE MEETS`, `ACCEPTANCE MEETS`.
Record sha256: `3cc8419da8a24f683d30351374b2b624f23911d0fabd23c8ee73e39aed67ec29`.

Binding test added: `test_the_acceptance_record_binds_to_the_ruling_commit_the_packet_and_the_replay_record`.
Gate file with the record present: `40 passed in 10.93s`.

RED (edit-and-restore of the committed record; backup sha256 equal to the restored record after
each; each failure is the test's own assertion, none an import or missing-file error):
- (i) `acceptance_state` ACCEPTED -> NOT_ACCEPTED: `assert [...] == []` at the schema-problems
  assertion (`acceptance_record_problems`), "is not valid under any of the given schemas". Restored sha256 equal: True.
- (ii) one hex character of `packet.sha256` changed: `assert b'{...' == b'{...'` at the rebuild
  bytes equality, "At index 1545 diff: b'0' != b'e'". Restored sha256 equal: True.
- (iii) `checkpoint.ruling_commit` -> R's parent (`fc2ac0c888^`): `assert ['...32-RED-OBSERVATIONS.md'] == ['...32-CHECKPOINT-ACCEPTANCE-GATE.md']`
  at the ruling-commit change-set assertion. Restored sha256 equal: True.
- (iv) last character of the ACCEPTANCE item's `option_selected_verbatim` changed (`MeetX`):
  `assert [...] == []` at the schema-problems assertion, "items/0/option_selected_verbatim: 'MeetX' is not one of [...]". Restored sha256 equal: True.

GREEN, verify command (gate file, phase30 governance, consumption record, line-length regression):
`82 passed in 37.72s`. Record sha256 `3cc8419da8a24f683d30351374b2b624f23911d0fabd23c8ee73e39aed67ec29`;
`acceptance_state` `ACCEPTED`; `phase_may_close` `True`.

## 32-09 Task 2 -- post-gate sampling

Pytest, one at a time, no other pytest process running before each:

| Run | Summary line |
|-----|--------------|
| Run 1: tests/test_demo1b_live_package_replay.py, tests/test_demo1b_acceptance_packet.py, tests/test_demo1b_acceptance_gate_record.py | `105 passed in 92.73s (0:01:32)` |
| P32-S2 (1): tests/test_demo1a_profile_boundaries.py, tests/test_aa4_run_record_sink.py, tests/test_aa4_suite_credential_sweep.py, tests/test_demo1a_certification.py | `92 passed in 8.98s` |
| P32-S2 (2): tests/test_demo0_*.py | `1119 passed in 3412.72s (0:56:52)` |

A first launch of the DEMO-0 run was stopped by the harness at its default background limit
before finishing (no summary line, no failure seen); it was relaunched once with a 7200000 ms
timeout and the line above is that complete run.

P32-H9 after the Task 1 commit: (a) `265`; (b) `0`; (c) `EXIT=0`.

Close-condition command over the committed record printed `ACCEPTED True`.

Close condition (D32-16): ACCEPTED, phase_may_close True
