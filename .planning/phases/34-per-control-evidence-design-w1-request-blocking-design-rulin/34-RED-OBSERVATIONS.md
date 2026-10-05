# Phase 34 RED observations

Append-only, LF only. Each RED and its GREEN are recorded as observed. No value from any source,
no credential-shaped text and no developer ruling is held here.

## 34-01 Task 2

N0 (`git status --porcelain | wc -l` at the start of the plan): 265. HEAD at start:
b55ca307f00e96432d2b7f62983cc07390e1c58c.

S2: `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printed
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` (under this repository).

Sealed package present: `package_is_absent(SEALED_RUN_DIRECTORY)` printed `False`.

Each RED selects one node id of `tests/test_demo3_field_measurement.py`. Disarm uses a backup in the
session scratchpad; sha256 is recorded before and compared after restore.

### RED 1: test_committed_measurement_equals_rebuild_from_committed_sources

Disarm: one `"count": 1,` in `docs/demo3/FIELD_LENGTH_MEASUREMENT.json` changed to `"count": 2,`.
sha256 before `10263d20470bb605ff02afb7d3bd43efbb6d6e0ee907222ebcdb4ed8df36b9fd`, mutated
`89073f1e88f05237586bd2f91bd82bc404a5823738e5d07bffc0484074158ff6`.

    tests\test_demo3_field_measurement.py:89: AssertionError
    FAILED tests/test_demo3_field_measurement.py::test_committed_measurement_equals_rebuild_from_committed_sources
    1 failed in 2.45s

Failure reason: the committed bytes differ from the rebuild at the changed count (`At index 2090
diff: b'2' != b'1'`). Restored: sha256 after equals the backup's
(`10263d20470bb605ff02afb7d3bd43efbb6d6e0ee907222ebcdb4ed8df36b9fd`).

### RED 2: test_no_real_exemplar_list_is_exactly_the_pinned_set

Disarm: the fourth `no_real_exemplar` entry removed from the committed JSON (canonical rewrite).
Mutated sha256 `52a4f5b240424aaa9c01f7954826f499cbbc1bc0788d5632cb31b607a0b6b390`.

    tests\test_demo3_field_measurement.py:149: AssertionError
    FAILED tests/test_demo3_field_measurement.py::test_no_real_exemplar_list_is_exactly_the_pinned_set
    1 failed in 0.34s

Failure reason: the list differs from the pinned order at index 3
(`'UNSUPPORTED_REASON_NOTE_PROSE' != 'OBSERVATION_STATEMENT_PROSE'`). Restored: sha256 after equals
`10263d20470bb605ff02afb7d3bd43efbb6d6e0ee907222ebcdb4ed8df36b9fd`.

### RED 3: test_the_cap_check_fires_on_a_planted_31_character_cap

Disarm: the `maxLength` comparison in `cap_problems` (`tests/demo3_schema_checks.py`) replaced by
`False and ...`. sha256 before `485ecb5ba250c1b15b6519937dd6b371c231fc61c386897bd58dee8fbf9ca2d1`,
mutated `7fbe1b5b72509f13a66e95d3f65aa58b6f4c91f067768cb644e3622336b18d4f`.

    tests\test_demo3_field_measurement.py:169: AssertionError
    FAILED tests/test_demo3_field_measurement.py::test_the_cap_check_fires_on_a_planted_31_character_cap
    1 failed in 0.19s

Failure reason: with the comparison disarmed, the planted 31-character cap over a field measured
longer is no longer reported (`assert False where False = any(...)`). Restored: sha256 after equals
`485ecb5ba250c1b15b6519937dd6b371c231fc61c386897bd58dee8fbf9ca2d1`.

### RED 4: test_measurement_script_is_leak_scope_clean

Disarm: `print(document)` inserted as the first statement of `build_sealed_source_measurement` in
`tests/demo3_field_measurement.py`. sha256 before
`e5606185b3c7701e883498a4c2c853b699bd73bef0abd387370c019aa9d9a9c6`, mutated
`ea3bb9cb4c55e6bec8a15433cb4d83fab6647bc080836d569eba082067ada95e`.

    tests\test_demo3_field_measurement.py:108: AssertionError
    FAILED tests/test_demo3_field_measurement.py::test_measurement_script_is_leak_scope_clean
    1 failed in 0.21s

Failure reason: leak rule L1 reports `L1 line 216: print call in governed code`. Restored: sha256
after equals `e5606185b3c7701e883498a4c2c853b699bd73bef0abd387370c019aa9d9a9c6`. The same test also
carries its own planted `print(document)` control over a copy of the source, asserted non-empty.

### GREEN

After all four restores, `git diff --quiet -- tests/demo3_schema_checks.py
tests/demo3_field_measurement.py` exits 0 and the full new file reads:

    11 passed in 6.17s

Gates, run after the new file (each one process at a time):

    tests/test_suite_shard_partition.py: 11 passed in 0.98s
    tests/test_aa4_suite_credential_sweep.py: 29 passed in 12.29s
    tests/test_aa4_run_record_sink.py: 23 passed in 1.21s

## 34-02 Task 3

Each RED selects one node id of `tests/test_demo3_design_record.py`. Backups in the session
scratchpad; sha256 recorded before and compared after each restore.

### RED 1: test_the_committed_record_equals_the_builder_output

Disarm: in `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` the disclosure note text `disagree was not
reproduced at the pin` edited to `disagree was reproduced at the pin`. sha256 before
`275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60`.

    E       assert b'{\n  "defin... value."\n}\n' == b'{\n  "defin... value."\n}\n'
    E         At index 32299 diff: b'r' != b'n'
    1 failed in 3.60s

Failure reason: the committed bytes differ from the builder output. Restored: sha256 after equals
`275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60`; `git diff --quiet` exits 0.

### RED 2: test_fork_tags_follow_the_tagging_rule

Planted control (in the test): a row copy with `SEAM` removed is reported by `_tag_problems` as
exactly that control id; the assertion sits in the test and passes only while the helper fires.

Disarm: in `tests/demo3_design_builder.py` `required_fork_tags`, `wanted.add("PRESENCE_ONLY")`
changed to `wanted.discard("PRESENCE_ONLY")`. sha256 before
`80d8ecee796aca6757ff8fdf0240ba413180352ef7c966c400a7e79a9fb2cdeb`.

    E       AssertionError: assert ['EMS-CTRL-01...TRL-042', ...] == []
    E         Left contains 7 more items, first extra item: 'EMS-CTRL-011'
    1 failed in 0.27s

Failure reason: the seven presence-comparison rows no longer match their committed tags. Restored:
sha256 after equals `80d8ecee796aca6757ff8fdf0240ba413180352ef7c966c400a7e79a9fb2cdeb`.

### RED 3: test_ctrl_052_evidence_authority_is_recorded_as_found_at_the_pin

Disarm: the 052 row `ems_facts.evidence_authority_agreement` flipped from `AGREE` to `DISAGREE` in
the committed JSON. sha256 while disarmed
`ef98e4599e6e64f1fda41115f980e1aabc616ad62b70ce04bec804350ab915f0`.

    E       AssertionError: assert 'DISAGREE' == 'AGREE'
    1 failed in 3.29s

Failure reason: the recorded agreement differs from the equality computed from the registries read
at the pin. Restored: sha256 after equals
`275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60`.

### RED 4: test_the_design_schema_caps_are_pinned_by_measured_values

Disarm: `maxLength: 5` added to the `control_id` node of the committed schema (the committed file
rather than a scratch copy; the test also carries the same cap on an in-memory copy as its own
control). sha256 before `4fe8e213b828523c6b54af349ec1d9b74e30b60e0fcd5f54ae79ec41621f076a`,
disarmed `1df902d7c3731debae51c3f77293f841530c7c0f9b79aa861077804e0b636100`.

    E       Left contains one more item: '/properties/rows/items/properties/control_id: maxLength is
            below the measured maximum length'
    1 failed in 0.59s

Failure reason: `cap_problems` reports a cap below the measured length 12. Restored: sha256 after
equals `4fe8e213b828523c6b54af349ec1d9b74e30b60e0fcd5f54ae79ec41621f076a`.

### GREEN

After all restores `git diff --quiet` over the record, schema and builder exits 0.

    tests/test_demo3_design_record.py: 18 passed in 3.35s
    tests/test_suite_shard_partition.py: 11 passed in 1.14s
    tests/test_aa4_suite_credential_sweep.py: 29 passed in 1.27s

## 34-03 Task 1

N0 (`git status --porcelain | wc -l` at the start of the plan): 265. HEAD at start:
6cbe0f0e830ea380650263cda8670a939b6154f5.

S2: `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printed
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` (under this repository).

### RED: test_the_module_scope_figures_are_the_measured_set (the SEC-23-01 tripwire)

With the new module `src/hayes_verify/demo3_support_derivation.py` on disk and the boundaries file
not yet edited, the one node id was run.

    >       assert len(outside) == 44
    E       AssertionError: assert 45 == 44
    FAILED tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set
    1 failed in 0.22s

Failure reason: the outside-glob count is 45 against the pinned 44, and no other assertion failed.

### GREEN after the D34-13 pre-registration

`demo3_support_derivation.py` added to `new_since_phase_23`, `== 44` changed to `== 45`, one
docstring paragraph appended. `git diff --numstat` on the boundaries file before commit: 7 added,
2 removed (the `== 44` line and the docstring closing line).

    ::test_the_module_scope_figures_are_the_measured_set and
    ::test_the_outside_glob_routing_exemptions_are_the_measured_set: 2 passed in 0.56s
    tests/test_demo1a_profile_boundaries.py (whole file, background): 23 passed in 3.31s

### Phase 15 token check after the module landed (D34-13, T-34-11)

`./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo0_*.py`,
background, output to the scratchpad. A first attempt was cut off at 77 percent by the 30 minute
default background limit and is not a result. The re-run with the 7200000 ms limit:

    1119 passed in 3591.27s (0:59:51)

No failed node id, so none is outside STATE.md's known nine (none of the nine is a `test_demo0_*`
node). The module introduces no DEMO-0 discovery collision.

Baseline checks after the module commit: porcelain count 265 (N0 265); S5 pinned-file
`git diff --quiet` EXIT=0; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore`
EXIT=0; `ls conftest.py tests/conftest.py tests/__init__.py | grep -vc "No such file"` 0.

## 34-03 Task 2

Each RED selects one node id of `tests/test_demo3_support_derivation.py`. Disarms of
`src/hayes_verify/demo3_support_derivation.py` use a backup in the scratchpad; sha256 before
`65e807d9aa34cc571679fd66022b9511c7756ac6855e2db6bba036f6541c2bad`, and after each restore the
sha256 is identical and `git diff --quiet` on the module exits 0.

First GREEN of the whole file before any disarm: `12 passed in 2.20s`.

### RED 1: test_not_ruled_resolves_conservatively, planted mutant

`conservatism_problems` over the planted mutant (NOT_RULED treated as ADMIT_TEST_ONLY_SEAM):
`problems 1962 ['SEAM:fixture_evaluable']`; over `d.derive`: `[]`.

### RED 2: test_not_ruled_resolves_conservatively, module disarm

Disarm: in `_blocking_reason`, a NOT_RULED SEAM is skipped (`continue`) instead of blocking.

    E         Left contains 1962 more items, first extra item: 'SEAM:fixture_evaluable'
    FAILED tests/test_demo3_support_derivation.py::test_not_ruled_resolves_conservatively
    1 failed in 0.81s

### RED 3: test_live_reachable_moves_with_the_applicability_input, constant False

Disarm: `live = _state(False, live_block or LIVE_REACHABLE_REASON)`.

    E       assert 0 == 1
    FAILED tests/test_demo3_support_derivation.py::test_live_reachable_moves_with_the_applicability_input
    1 failed in 0.37s

### RED 4: test_demo3_derivation_imports_only_allowlist

Disarm: one extra `import socket` line in the module.

    E       AssertionError: assert ['socket'] == []
    FAILED tests/test_demo3_support_derivation.py::test_demo3_derivation_imports_only_allowlist
    1 failed in 0.22s

Planted sources, reported by the same helpers: `import socket` -> `['socket']`, `from pathlib import
Path` -> `['pathlib']`, `import subprocess` -> `['subprocess']`, `import importlib` ->
`['importlib']`, `from hayes_verify import demo1a_git_reader` -> `['hayes_verify']`;
`open("x")` -> `['open']`; a profile path constant is reported; a `"PASS"` constant is reported
as `['PASS']`.

### RED 5: test_fork_consequences_are_computed_by_derive

Disarm: `_figures` adds 1 to `live_reachable_count`.

    E                     {'live_reachable_count': 1} != {'live_reachable_count': 0}
    AssertionError: the figures differ from the independent recomputation through derive
    (the final summary line was filtered out of the capture; the node failed)

### Token check

The two discovery tokens are held in the test as split literals ("applicability" + "_state",
"live_" + "evaluat"), the precedent at `tests/test_demo1b_contracts.py` line 75, because the
write-time sweep hook bans whole tokens in any Python file. The test asserts a joined planted
string does contain the token, so the check is not vacuous.

### GREEN after all restores

    tests/test_demo3_support_derivation.py + tests/test_suite_shard_partition.py +
    tests/test_demo1a_profile_boundaries.py: 46 passed in 5.90s

## 34-04 Task 1

### RED 1: test_request_is_not_transmitted_and_states_no_answer, committed status disarmed

Disarm: in docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json, `"transmission_status":
"NOT_TRANSMITTED"` changed to `"TRANSMITTED"`. Backup sha256 before and after restore:
3791ab5820bfe833dd25b01fbc91d0f421142370ef11281b112ec2f09262810e (equal).

    E       AssertionError: assert 'TRANSMITTED' == 'NOT_TRANSMITTED'
    FAILED tests/test_demo3_w1_request.py::test_request_is_not_transmitted_and_states_no_answer
    1 failed in 0.26s

### RED 2: test_request_digests_equal_committed_files, one cited digest disarmed

Disarm: the W1 prediction digest in the request changed from 33228caa... to 43228caa... (first
character only); restored, sha256 equal to the backup.

    E           AssertionError: docs/demo1b/DEMO_1B_W1_PREDICTION.json
    E           assert '43228caa4162...f771bfa293704' == '33228caa4162...f771bfa293704'
    FAILED tests/test_demo3_w1_request.py::test_request_digests_equal_committed_files

### RED 3: planted answer and EMS-value terms

`answer_text_problems("plain <term> text")` over each of the 13 terms reports exactly
`['term present: <term>']` for that term (HAYES_HYPOTHETICAL, CLASSIFICATION_MATCH, KNOWN_TRUE,
KNOWN_FALSE, EMS answered, EMS has answered, EMS replied, the answer is, the rule is, has been
transmitted, transmitted on, "TRANSMITTED", resolves as APPLICABLE); over the committed view
`[]`. The same planted-term loop runs inside the named test.

### GREEN

    tests/test_demo3_w1_request.py: 13 passed in 1.71s

## 34-04 Task 2

### RED 1: test_the_live_path_sweep_fires_on_planted_files, first run (genuine defect)

The first run of the test, against the Task 1 pattern `"not_applicable_rule"\s*:\s*(?!null)`:

    E       AssertionError: g.json
    E       assert ['C:/temp/sta...\\s*(?!null)'] == []
    1 failed, 4 passed in 69.50s (0:01:09)

The plain `: null` control file was reported, because the greedy `\s*` backtracks to zero spaces
and the lookahead then sees a space, not `null`. Fixed by possessive `\s*+` in both patterns of
`HAYES_EMS_VALUE_PATTERNS` (tests/demo3_w1_builder.py); the planted `null` control then reads `[]`.

### RED 2: test_the_live_path_sweep_fires_on_planted_files, hayes_ems_value_problems disarmed

Disarm: `return problems` (an empty list) added before the loop of `hayes_ems_value_problems`.
Backup sha256 3f316be872efa503aafda6174ea9d1a7a969751f5df6307ed680d514cf521825; after restore the
file is byte-equal to the backup (cmp, sha256 equal).

    E           AssertionError: a.txt
    E           assert [] == ['C:/temp/sta...YPOTHETICAL_']
    FAILED tests/test_demo3_w1_reach.py::test_the_live_path_sweep_fires_on_planted_files

### RED 3: test_no_hayes_ems_value_on_the_live_path, LIVE_PATH_GLOBS disarmed to an empty tuple

Disarm: `LIVE_PATH_GLOBS = ()`, restored byte-equal to the backup.

    E       assert []
    FAILED tests/test_demo3_w1_reach.py::test_no_hayes_ems_value_on_the_live_path
    1 failed in 0.23s

### GREEN

    tests/test_demo3_w1_reach.py + tests/test_demo3_w1_request.py +
    tests/test_suite_shard_partition.py + tests/test_aa4_suite_credential_sweep.py +
    tests/test_demo1a_w1_diagnosis.py: 71 passed in 224.53s (0:03:44)

## 34-05 Task 2

Each RED disarms one predicate of tests/demo3_design_gate.py (backup in the scratchpad, sha256
recorded before, compared after restore) and runs one test by node id. The driver is a
scratchpad script; nothing in the repository carries it. Every restore compared byte-equal.

First full run of the gate file: 14 passed, 1 failed (a defect in the new test itself: its
count-wording check flagged the digits of `Phase 36` and then of `EMS-CTRL-033`). Repaired in
tests/test_demo3_design_gate.py to flag bare numbers only; no helper or record changed.

    helper sha256 before: 4511b4d8ff538223b67651d6d5792a1c8475fdbce0c2ad0b783a622a04146a3e

### RED-1 packet_problems disarmed (returns [] before any comparison)

    node: tests/test_demo3_design_gate.py::test_review_packet_figures_are_computed_by_derive
    E       assert 0 == 1
    E        +  where 0 = len([])
    FAILED tests/test_demo3_design_gate.py::test_review_packet_figures_are_computed_by_derive
    1 failed in 59.95s
    restored sha256 equals backup: True

### RED-2 moves_no_count disarmed (always True)

    node: tests/test_demo3_design_gate.py::test_forks_that_move_no_count_show_equal_figures
    E           AssertionError: SEAM
    E           assert False == True
    E            +  where True = <function moves_no_count at 0x000002006DD17420>({'fork_id': 'SEAM', 'rows_depending': ['EMS-CTRL-009', 'EMS-CTRL-010', 'EMS-CTRL...
    E            +    where <function moves_no_count at 0x000002006DD17420> = g.moves_no_count
    FAILED tests/test_demo3_design_gate.py::test_forks_that_move_no_count_show_equal_figures
    1 failed in 58.05s
    restored sha256 equals backup: True

### RED-3a AGENT_CONCLUSION_PATTERN disarmed (never matches)

    node: tests/test_demo3_design_gate.py::test_review_packet_carries_no_agent_conclusion
    E       AssertionError: assert None
    E        +  where None = <built-in method search of re.Pattern object at 0x000001C095930930>('# Phase 34 -- DESIGN-03 Blocking Gate Checkpoint Record\n\nWe c...
    E        +    where <built-in method search of re.Pattern object at 0x000001C095930930> = re.compile('(?!x)x').search
    E        +      where re.compile('(?!x)x') = g.AGENT_CONCLUSION_PATTERN
    E        +    and   '# Phase 34 -- DESIGN-03 Blocking Gate Checkpoint Record\n\nWe conclude the seam should be admitted.\n\n**What this re...S_ACQUISITION\n#...
    E        +      where <function agent_authored_checkpoint_text at 0x000001C095967BA0> = g.agent_authored_checkpoint_text
    1 failed in 0.22s
    restored sha256 equals backup: True

### RED-3b agent_authored_checkpoint_text keeps ruling sections (exclusion disarmed)

    node: tests/test_demo3_design_gate.py::test_review_packet_carries_no_agent_conclusion
    E       assert 'We conclude...be admitted.' not in '# Phase 34 ... YET RULED\n'
    E         
    E         'We conclude the seam should be admitted.' is contained here:
    E           atim):** "We conclude the seam should be admitted."
    E           **Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on 2026-01-01; not relayed through any subagent.
    E           
    1 failed in 0.24s
    restored sha256 equals backup: True

### RED-4 FROZEN_DESIGN_RECORD_SHA256 last hex digit changed

    node: tests/test_demo3_design_gate.py::test_design_record_digest_is_pinned
    E       AssertionError: assert '275c8f5c6bc4...f76928d8d8d60' == '275c8f5c6bc4...f76928d8d8d61'
    E         
    E         Skipping 53 identical leading characters in diff, use -v to show
    E         - 6928d8d8d61
    E         ?           ^
    E         + 6928d8d8d60
    1 failed in 0.22s
    restored sha256 equals backup: True

### RED-5a asked-question comparison disarmed

    node: tests/test_demo3_design_gate.py::test_asked_item_check_fires_on_an_altered_question_or_label
    E       AssertionError: assert [] == ['SEAM: recor...ch QUESTIONS']
    E         
    E         Right contains one more item: 'SEAM: recorded question does not match QUESTIONS'
    E         Use -v to get more diff
    FAILED tests/test_demo3_design_gate.py::test_asked_item_check_fires_on_an_altered_question_or_label
    1 failed in 0.60s
    restored sha256 equals backup: True

### RED-5b unoffered-selection check disarmed

    node: tests/test_demo3_design_gate.py::test_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other
    E       assert [] == ['SEAM: selec...red or Other']
    E         
    E         Right contains one more item: "SEAM: selection 'Maybe' is not offered or Other"
    E         Use -v to get more diff
    FAILED tests/test_demo3_design_gate.py::test_asked_item_check_fires_on_an_unoffered_selection_or_a_bare_other
    1 failed in 0.43s
    restored sha256 equals backup: True

### GREEN full file after all restores

    15 passed in 57.71s
    final helper sha256: 4511b4d8ff538223b67651d6d5792a1c8475fdbce0c2ad0b783a622a04146a3e

### Pre-gate regression sample (34-05 Task 2, run one at a time, in the background)

Sample 1, the six demo3 files (field measurement, design record, support derivation, w1 request,
w1 reach, design gate); the registered figure is 74 passed (11 + 18 + 12 + 13 + 5 + 15):

    74 passed in 137.50s (0:02:17)

Sample 2, the governance files (profile boundaries, shard partition, line-length regression,
credential sweep, run-record sink, reconciliation); failed ids compared by id to the known nine
of 32-VERIFICATION.md:

    FAILED tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
    1 failed, 227 passed in 211.66s (0:03:31)

The one failed id is a member of the known nine (32-VERIFICATION.md line 86).

## 34-06 Task 1 -- the gate is reached and not performed

N0 (porcelain count before this task): 265. HEAD before this task: 8b56f7df6079d22a33e56b2047fbff4128443989.
S2: `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printed
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

Step 1, the gate-readiness test run, no python process alive beforehand:

    68 passed in 75.51s (0:01:15)

It covered tests/test_demo3_design_gate.py, tests/test_demo3_design_record.py,
tests/test_demo3_support_derivation.py and tests/test_aa4_run_record_sink.py under
`-p tests.aa4_suite_netblock`. 0 failed. The `-rA` output lists these as PASSED:
test_checkpoint_record_states_it_is_never_auto_approvable,
test_checkpoint_record_shape_unruled_and_ruled,
test_checkpoint_state_is_not_performed_until_a_ruling_exists, test_design_record_digest_is_pinned.

Step 2, the task verify command, printed
`(7, 'NOT_PERFORMED', [None, None, None, None, None, None, None], [None, None, None, None, None, None, None], False)`
and exited 0.

Step 3, K = 6e7974d7f93c974bd10740fcc8a56af32984f4d6 (34-05's last commit, per 34-05-SUMMARY.md):

- DISCLOSED SUBSTITUTION. The plan's `git merge-base --is-ancestor "$K" HEAD` was DENIED by the
  guard hook (`DENIED: Banned git verb (T-1-11). Hand-revert instead.`; the guard regex is
  `git\s+(clean|reset|stash|push|merge)\b`, which matches `merge-base`). Per rule 13 the executor stopped
  and reported. The developer ruled in the main session at the orchestrator's own AskUserQuestion
  (question: how to do the K-is-ancestor-of-HEAD check after the guard denied `git merge-base`;
  option selected: "Use rev-list"). That ruling covers only this operational check and is not a
  DESIGN-03 ruling. The check was therefore done as
  `git rev-list HEAD | grep -cx 6e7974d7f93c974bd10740fcc8a56af32984f4d6`, which printed `1`
  (K is in HEAD's history). `git merge-base` was not run again.
- T = `git log -1 --format=%H -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md` =
  b55ca307f00e96432d2b7f62983cc07390e1c58c.
- `git rev-list --count "$K..$T"` printed `0`.

Step 4: `git diff --quiet "$K" HEAD -- src tests docs/demo3 <34-REVIEW-PACKET.md> <34-CHECKPOINT-DESIGN-GATE.md>; echo EXIT=$?`
printed `EXIT=0`. S5 printed `EXIT=0`.

Step 5: `test -e docs/demo3/DESIGN_RULING_RECORD.json` printed `EXIT=1`;
`test -e docs/demo3/EXPECTED_COUNTS.json` printed `EXIT=1`.

Step 6: the ask calls from tests/demo3_design_gate.py `ASK_CALLS` are call 1 = SEAM, CRITERIA_SOURCE,
NO_CRITERION_OUTCOME; call 2 = VOCABULARY, PRESENCE_ONLY, EMS_ACQUISITION, CTRL_033.

The checkpoint record reads NOT_PERFORMED with all seven items unasked and unruled. Task 2 (the
blocking human checkpoint) has NOT been performed.

## 34-07 Task 2

Baseline: HEAD b2ccd78c09 at start; N0 = 265. Task 1 commit 43e4dd28703c87d3417a44e5361eece21188b950
built the ruling record by code from the checkpoint blob at R
(01bd6f1720c168d2c11f70d1167d8592062ff710); pre-flight printed PERFORMED, R matched
34-06-SUMMARY.md, `git show --name-status --format= R` listed only the checkpoint record, and
`git diff --quiet R HEAD -- <checkpoint path>` printed EXIT=0.

DISCLOSED SUBSTITUTION. The plan's `git merge-base --is-ancestor "$K" "$R"` matches the guard
hook's banned-verb regex. As ruled by the developer on 2026-10-04 at the orchestrator's own
AskUserQuestion ("Use rev-list"; an operational ruling, not a DESIGN-03 ruling), the check was
`git rev-list R | grep -cx 6e7974d7f93c974bd10740fcc8a56af32984f4d6`, which printed 1.
`git merge-base` was not run from Bash. (The test module's `is_ancestor` calls run inside Python
through the pure-Python git reader, as the existing demo1b binding tests do.)

GREEN first run: `12 passed in 1.75s`
(tests/test_demo3_design_ruling_record.py, -p tests.aa4_suite_netblock).

REDs (S8; one node id each; backup in the scratchpad, sha256 compared after restore; script
`reds.py`, scratchpad):

1. Disarm of the record's `sha256_at_ruling_commit` (first hex digit flipped; file sha256 before and
   after `b18c3250c5ed63e061e198d4914c62478d94b2f667302e2227e99bf5f1ca54e9`).
   `test_ruling_record_binds_to_the_ruling_commit` -> `1 failed in 0.62s`, reason
   `AssertionError: assert '864d4a2ba965...86948f3b4bedd' == '064d4a2ba965...86948f3b4bedd'`.
   Restored: `1 passed in 0.83s`.
2. Disarm of the builder's label map (an `Other` selection mapped to an admitted value; file sha256
   before and after `ff80566e16d3d99421a80cdc50584a1fe3d9b489c43a4b2afbb303d22090abcc`).
   `test_ruling_input_follows_the_label_map_and_never_maps_free_text` -> `1 failed in 0.22s`, reason
   `AssertionError: assert 'DEVELOPER_RULED_CRITERIA' == 'NOT_RULED'`. Restored: `1 passed in 0.20s`.
3. Disarm of the builder's NOT_PERFORMED refusal (same builder sha256 before and after).
   `test_the_ruling_builder_refuses_an_unperformed_checkpoint` -> `1 failed in 0.51s`, reason
   `Failed: DID NOT RAISE <class 'demo3_ruling_builder.CheckpointNotPerformedError'>`.
   Restored: `1 passed in 0.33s`.

After the REDs `git diff --quiet HEAD -- tests/demo3_ruling_builder.py
docs/demo3/DESIGN_RULING_RECORD.json; echo EXIT=$?` printed EXIT=0.

## 34-08 Task 2

Commits: 6b50204ff37b0c47c40f3851b61ef6ca123b00e1 (builder, counts JSON, schema, view);
fbb62d04d0f1b41c344e4563a1cadeefa94d6f34 (test module, shard row).

GREEN: tests/test_demo3_expected_counts.py `14 passed in 265.50s (0:04:25)`. A first run read
`1 failed, 13 passed in 260.41s`: the failure was this plan's own over-assertion that a planted
all-open record validates against a schema enumerated from the real record; the assertion was
corrected before the test was committed.

REDs (S8; one node id each; backup in the scratchpad; sha256 compared after restore; script
`reds.py`, scratchpad). The committed record has no open forks, so RED 3 disarms the builder's
blocked_work emission; the test's planted all-open ruling makes it a real RED.

1. Value flip, first `"value": false` -> `"value": true` in docs/demo3/EXPECTED_COUNTS.json
   (sha256 before and after `ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e`).
   `test_the_committed_counts_equal_derive_over_the_frozen_record_and_the_ruling` ->
   `1 failed in 65.90s` (bytes inequality). Restored: `1 passed in 65.43s`.
2. ruling_commit first digit 0 -> 1 in the same file (same sha256 before and after).
   `test_counts_record_binds_to_the_ruling_commit` -> `1 failed in 0.58s`, reason
   `AssertionError: assert '11bd6f1720c1...d8592062ff710' == '01bd6f1720c1...d8592062ff710'`.
   Restored: `1 passed in 1.50s`.
3. Builder blocked_work emission -> `BLOCKED_DOWNSTREAM["SEAM"]` (tests/demo3_counts_builder.py
   sha256 before and after `fcf564b2ea956854da5218cf12b2f9d4eeb5ec72e8ba7a823463f0a40d95844e`).
   `test_open_forks_and_blocked_downstream_follow_the_ruling` -> `1 failed in 64.66s`
   (blocked_work text mismatch). Restored: `1 passed in 67.56s`.

Regression sample (one background run at a time):
- all eight tests/test_demo3_*.py: `100 passed in 395.74s (0:06:35)`.
- governance sample (profile_boundaries, suite_shard_partition, lint_line_length_regression,
  aa4_suite_credential_sweep, aa4_run_record_sink, demo1a_w1_diagnosis):
  `107 passed in 153.57s (0:02:33)`.
- tests/test_demo0_*.py: `2 failed, 1117 passed in 3571.51s (0:59:31)`. Failed ids:
  `tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
  and
  `tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`.
  Reason for both: `subprocess.TimeoutExpired` on `hayes_verify.demo0_summary --output ...`
  `timed out after 180 seconds`. Neither id is among the known nine, so the run was a rule-14 stop.

Orchestrator's isolated re-run (scratchpad det-alone.txt; tests/test_demo0_terminal_determinism.py
alone, `-rA --durations=0`): every test PASSED. Durations:
`346.85s call ...::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist`
and `174.80s call ...::test_a_non_volatile_or_sibling_difference_between_builds_is_detected`.
Each summary build is about 170-175 s against `_SUMMARY_BUILD_TIMEOUT = 180`.

Developer ruling on the stop (given at the orchestrator's own AskUserQuestion), option selected,
verbatim: "Record and continue (Recommended)". That option: record the full-run failure and the
isolated pass verbatim in the ledger and SUMMARY, carry the 180 s margin as disclosed debt for a
later phase, finish Phase 34, and edit no test.
