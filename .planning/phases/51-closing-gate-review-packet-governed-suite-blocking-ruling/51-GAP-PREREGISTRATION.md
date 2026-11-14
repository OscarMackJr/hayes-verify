# Phase 51 gap set after R51-94..98 -- pre-registered ground truth

Status: measured by the orchestrator on 2026-11-10, before any gap planner or executor was
dispatched, read-only. It rules on nothing. Under R51-97 the developer, not this file, rules
whether M19-34 is a defect or a stall. Figures an executor derives later are compared with these;
they are not evidence for themselves.

## G1. The EMS FIG source cites a full blob id; the checker compares short ids

- `tests/v61_closing_packet.py:612` (`_ems_figs`): `source = f"{g.EMS_RECORD_RELATIVE_PATH}@{packet46.blob_id(ems_record)}"`, a 40-character id.
- `tests/v61_closing_packet.py:534` (`_measured_figs`, the MEASURED state): `source = f"{g.MEASURE_RELATIVE_PATH}@{packet46.blob_id(record_json.encode('utf-8'))}"`, also a 40-character id.
- `tests/test_v61_closing_packet.py:855-860` (`fig_source_problems`): the cited id must be in a list of `packet46.short(...)` values, and `tests/v6_closing_packet.py:142-143` defines `short` as `commit[:10]`.
- Prediction: `test_every_figure_traces_to_its_source` fails on every FIG line rendered by `_ems_figs` (COMPARED state) and by `_measured_figs` (MEASURED state). On the equal path, the 51-10 records commit would therefore have been blocked the same way the mismatch path was.
- Measured at old F (pre-commit run of 51-10 Task 2, R51-94): `2 failed, 75 passed in 175.40s`; the EMS line read `ems_verdict: 1c27d8c006b0adc67a394b2289b645848b77990a is not the blob of .../51-EMS-RECORD.md`.

## G2. The second R51-94 failure: the quoted mismatch blob is absent before its commit

- `test_the_committed_packet_passes_every_sweep` read `blocks: quote SUITE-MISMATCH: git cat-file exited 128`.
- `git hash-object` of the on-disk `51-SUITE-MISMATCH.md` gives `17bb4e550a7051d1fc9de432ce207d16b3a715e8`; the packet cites `17bb4e550a`. The blob was not in the object store because the file was uncommitted.
- Not verified: that this clears once the record is committed with the packet. A rehearsal must show it before the new F.

## G3. M19-34 at old F: the failing call and the machine's power state

The shard-1 output (`$SP/pass-1/shard-1.txt`, scratchpad of the session that ran it) reads
`1 failed, 45 passed in 10815.00s (3:00:14)`, `8065.77s call ...[M19-34]`, and
`subprocess.TimeoutExpired: Command '[... 'cat-file', 'commit', '42374c381fea4e51e9a962c89b46f9832bc4a472']' timed out after -1805.0940000000046 seconds`.
The file's modification time is 2026-11-10 18:56:59.6 (local time).

Call path, from the shard-1 traceback: `_kill_m19_34` (`tests/test_demo0_summary_mutation_kills.py:564-568`)
-> `test_a_required_field_that_is_null_is_refused_unless_null_is_permitted` (`tests/test_demo0_terminal_refusals.py:477`)
-> `run_summary` (`:276`) -> `demo0_summary.main` (`:2583`) -> `build_summary` (`:2197`) -> `measure_counters` (`:1386`)
-> `walk_milestone_commits` (`:1236`) -> `_read_commit_parents` (`:1179`)
-> `stream_git_object_provider._run_git` (`:203`, `timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS`, which is `30` at `:140`).
In CPython 3.12 on Windows, `Popen._wait` raises `TimeoutExpired(self.args, timeout)` with the remaining time
it was given, so a negative figure means the 30 s budget had already been overrun by 1805 s when the wait ran.

Windows System log, `Microsoft-Windows-Kernel-Power` 506 (entering Modern Standby) and 507 (exiting), from
2026-11-10 15:50 local time, read with `Get-WinEvent`:

```
2026-11-10 16:06:45 506
2026-11-10 16:10:48 507
2026-11-10 16:14:45 506
2026-11-10 16:15:08 507
2026-11-10 16:39:40 506
2026-11-10 16:40:49 507
2026-11-10 16:43:18 506
2026-11-10 18:26:12 507
2026-11-10 18:26:12 506
2026-11-10 18:56:57 507
2026-11-10 18:57:45 506
2026-11-10 19:10:56 507
2026-11-10 19:35:52 506
2026-11-10 19:37:24 507
2026-11-10 19:52:32 506
2026-11-10 20:38:42 507
2026-11-10 20:54:23 506
2026-11-10 20:58:11 507
2026-11-10 21:13:18 506
2026-11-10 21:40:34 507
2026-11-10 21:55:52 506
2026-11-10 21:57:35 507
2026-11-10 22:13:05 506
2026-11-10 22:27:28 507
2026-11-10 22:42:39 506
2026-11-10 22:43:48 507
2026-11-10 22:59:00 506
2026-11-10 23:08:58 507
```

Observations, not conclusions:

- The standby interval 18:26:12 -> 18:56:57 is 1845 s. 30 s + 1805 s = 1835 s. Shard 1's output was last written at 18:56:59, two seconds after that exit.
- The connectivity events read `Disconnected, Reason: Adaptive Connected Standby` at 16:43:25 and `Disconnected, Reason: Policy Setting` at 18:26:29.
- Standby intervals sum to roughly 8,400 s inside shard 1's run (about 15:56 to 18:57), against a reported 10,815 s.
- Shards 2-6 also overlap standby intervals (for example 19:52:32 -> 20:38:42 during shard 3), yet their seconds (1216, 1528, 1061, 832, 1683) are within the Phase 45 shape. So standby did not freeze every run equally; the evidence does not by itself say why.
- The other mutation killers that walk the milestone (M19-19..M19-26, M19-33) took 352-466 s each in the same shard. Prediction for a targeted run of M19-34 alone at the current HEAD, with the machine kept awake: it passes in roughly 350-470 s.

## G4. Record locations that bind the pass-1 aside (R51-96)

- `tests/v61_closing_gate.py:1618-1620`: `MEASURE_RELATIVE_PATH` `.planning/suite-runtime/SUITE-MEASURE-PHASE-51.json`; `MISMATCH_RELATIVE_PATH` `$PH/51-SUITE-MISMATCH.md`; `EMS_RECORD_RELATIVE_PATH` `$PH/51-EMS-RECORD.md`.
- `freeze_commit()` (`:1674-1679`) reads F from the measurement record committed at HEAD, else from the mismatch record's single `**Run commit F:**` line, never from HEAD itself. So a pass-1 mismatch record committed at the canonical path would name the old F.
- `tests/v61_closing_packet.py:1742-1750` (`suite_inputs`) reads both records from the working tree, so an uncommitted `51-SUITE-MISMATCH.md` on disk puts the packet into the MISMATCH state.

## G5. State at the time of measurement

- HEAD `a7a53eb4dd` (R51-96..98). Old F `bd406f0e9961b162d44e5929153ab072d73c1c4e`; EMS Record 2 `a01c5f0331`; R51-94 `b6b349a63a`; R51-95 `3c2e35c2b8`.
- Porcelain 270: N0 (268) plus ` M` on `51-REVIEW-PACKET.md` (re-rendered by 51-10 Task 2) and `??` on `51-SUITE-MISMATCH.md` (51-09 Task 3). This file makes it 271 until it is committed.
- Whole-tree collection at old F: 8895; per shard `[46, 1506, 1190, 1497, 1305, 3351]`. Any test the gap set adds changes the count, so the new F needs a new pre-registered count.

## G6. Pins on the R51-106 fix surface (measured 2026-11-11 before the fix planner was dispatched)

Appended after R51-106; G1-G5 above are unchanged.

- `tests/test_demo0_summary.py:54-56`: `SANCTIONED_SUBPROCESS_READERS = frozenset({"hayes_verify.demo0_git_reader", "hayes_verify.stream_git_object_provider"})`; `assert_reach_only_sanctioned_subprocess_readers` (`:739`) fails any reached first-party module other than those two that imports `subprocess` directly. So `demo0_summary.py` must not `import subprocess`.
- `src/hayes_verify/demo0_summary.py` is 2600 lines; the walk symbols are `_read_commit_parents` (`:1174`), `_is_ancestor_of` (`:1196`), `walk_milestone_commits` (`:1214`) and `_default_walk` (`:1268`, called at `:1301`, `:1335`, `:1386`). It has no `functools` or `lru_cache` use today.
- `tests/test_run_service_crash_matrix.py:5840` and `:6326` name `("hayes_verify/demo0_summary.py", "resolve_provenance_value", "globals", "globals()")`; the crash matrix scans `src/` modules, so a new module-level cache or global in `demo0_summary.py` may meet its rules.
- `tests/test_demo1a_checkpoint_ancestry.py:386` lists `("src/hayes_verify/demo0_summary.py", False)`.
- `tests/test_demo0_summary_mutation_kills.py:79` and `:903` bind the harness to `19-MUTATION-LEDGER.md`.
- `tests/test_suite_shard_signed_list.py:381` records that `tests/test_demo0_summary_mutation_kills.py` (2862.69 s alone) cannot be split.
- `tests/test_suite_shard_six_measurement.py:53-54` names the two `test_demo0_summary.py` provenance ids among the expected failures.
- The stream provider `src/hayes_verify/stream_git_object_provider.py` is excluded from change by R51-106 (TARGET-02 pin b2abf6084a, override 9).

## G7. Pins on the CR5129 fix surface (measured 2026-11-11 before the CR5129 gap planner was dispatched)

Appended after R51-122..128 (51dcc1dbef); G1-G6 above are unchanged. Measured by the orchestrator.

- HEAD `51dcc1dbef`; `git status --porcelain | wc -l` prints `268`; no venv python process running.
- `--collect-only -q` per file: `tests/test_demo0_summary.py` 61, `tests/test_demo0_summary_mutation_kills.py`
  56 (117 together). After R51-122 (+2), R51-124 (+2) and R51-125 (+1) they must read 65 and 57 (122).
  `tests/suite_estimates.json` contains no `demo0_summary` string.
- `src/hayes_verify/demo0_summary.py` is 2673 lines: `_WALK_COMMIT_SHA_RE` `:1165`, `_require_walk_sha`
  `:1168`, `WALK_GIT_TIMEOUT_ATTEMPTS` `:1175`, `_WALK_GIT_TIMEOUT_ERRORS` `:1176`, `_run_walk_git` `:1181`,
  `_WALK_MEMO` `:1306`, `_copy_walk` `:1309`, `_walk_memo_key` `:1315` (tuple of 9 at `:1318-1328`),
  `_default_walk` `:1331`.
- `src/hayes_verify/stream_git_object_provider.py`: `ALLOWED_GIT_VERBS` `:96` (frozenset),
  `GIT_CONFIG_OVERRIDES` `:130` (tuple), `GIT_SUBPROCESS_TIMEOUT_SECONDS` `:140` (int), `_git_env` `:185`
  (returns a dict filtered from `os.environ`), `_run_git` `:194`. Not to be modified (R51-106, R51-122).
- `tests/test_demo0_summary.py` (1419 lines) memo tests `:1213-1405`; `tests/test_demo0_summary_mutation_kills.py`
  (1326 lines) `_WALK_PATH_SYMBOLS` `:1038`, `_is_environmental_timeout` `:1146-1152`, killer-leg
  load-bearing tests `:1279`, `:1292`, `:1306`.
- `51-28-REHEARSAL.py.txt` (1125 lines): `N0 = 268` at `:79`, checked at `:776-777`; `--self-test` prints
  `SELF-TEST 50/50`.
- `51-31-BUILD-CHECK.py.txt` (224 lines): modes `mode_build` `:114`, `mode_double` `:123`, `mode_compare`
  `:135`, `mode_self_test` `:162`; `committed_summary` `:102-112` runs `git diff` with the inherited
  environment; `--self-test` prints `SELF-TEST 5 passed`. No 51-09/51-10/51-11/51-28/51-29/51-30 line
  invokes it.
- Plan files, all LF only: 51-09 229 lines, 51-10 230, 51-28 285, 51-29 200 (`:92` globs
  `51-3[1-9]-PLAN.md`), 51-30 260 (`:5` wave 30, `:6` depends_on `["51-29"]`, `:72` targeted
  `4 failed, 2853 passed`).

## G8. Pins on the CR5129R2 fix surface (measured 2026-11-12 before the CR5129R2 gap planner was dispatched)

Appended after R51-133..R51-150 (db7c7bab1c); G1-G7 above are unchanged. Measured by the orchestrator.

- HEAD `db7c7bab1c`; `git status --porcelain | wc -l` prints `268`; no venv python process running.
- Plan files, all LF with 0 CR: 51-10 230 lines, 51-29 200, 51-30 260, 51-40 232.
  - 51-30 `:134` "By the orchestrator. Record P0 and N0 (268). ..."; `:136-137` precondition (b) "For the
    newest `51-29-REVIEW*.md` file, `grep -c '^  critical: '` prints `1` and `grep -cx '  critical: 0'`
    prints `1`"; `:167` and `:208` "... porcelain 268; S7 holds."
  - 51-29 `:95` "... plus the `files_modified` of any fix plan `51-31..51-39` less ..."
  - 51-10 `:129` (as amended by 51-38) "... run `tests/test_v61_closing_packet.py::test_the_selfkey_outcome_also_needs_the_round_two_plants`
    alone and report its result by that id ..." with no command or interpreter.
- `src/hayes_verify/demo0_summary.py` is 2693 lines: `_WALK_MEMO` `:1306`, `_copy_walk` `:1309`,
  `_walk_memo_key` `:1315`, `_default_walk` `:1351`. R51-144 and R51-145 change docstrings only.
- `51-28-REHEARSAL.py.txt` is 1216 lines: `RULES_ARMED` `:121`, `count_porcelain` `:259`,
  `porcelain_problem` `:264`, `_ITEM_ID_RE` `:458`, `_mark_explained` `:461`, `section_explained` `:471`,
  `porcelain_now` `:555`, `refusal` `:795`, `main` `:813`, `_cr5129_cases` `:1088`, `self_test` `:1131`;
  `--self-test` prints `SELF-TEST 59/59`.
- `51-31-BUILD-CHECK.py.txt` is 426 lines: `build_once` `:90`, `_git_env` `:120`, `committed_summary`
  `:125`, `mode_double` `:147`, `child_build_argv` `:163`, `mode_independent` `:168`, `mode_compare`
  `:201`, `mode_self_test` `:228`, `MODES` `:404`; `--self-test` prints `SELF-TEST 14 passed`.
- `51-38-AMEND-CHECK.py.txt --self-test` prints `SELF-TEST 6/6`; its `EDITS` hold only the 51-38 edits.
- `tests/v61_closing_gate.py:93` defines `ITEM_IDS` (25 ids per the R2 review).
- No pytest test is added by the CR5129R2 fixes (R51-144, R51-145, R51-150): collected counts stay
  65 and 57, and 51-30 `:72` (targeted `4 failed, 2858 passed`) is unchanged.

## G9. Pins on the CR5129R3 fix surface (measured 2026-11-12 before the CR5129R3 gap planner was dispatched)

Appended after R51-155..R51-170 (f15a5121bd, 27cea3bc0a); G1-G8 above are unchanged. Measured by the
orchestrator.

- HEAD `27cea3bc0a`; `git status --porcelain | wc -l` prints `268`; no venv python process running.
- Review rounds: `51-29-REVIEW.md`, `51-29-REVIEW-R2.md`, `51-29-REVIEW-R3.md` (bf0554bcf9); each holds
  exactly one `  critical: ` line, and it reads `  critical: 0`. 25 finding ids across the three rounds,
  every one named in `51-RULINGS-EXECUTE.md` (`UNRULED []`).
- Plan files, all LF with 0 CR: 51-10 230 lines, 51-29 200, 51-30 260, 51-40 232.
  - 51-30 `:135` "(a) ... on `Defect` for each of 51-31..51-34 (and, whatever the ruling, for each of
    51-36..51-38) the fix plan's"; `:136` "SUMMARY is committed. (b) For every `51-29-REVIEW*.md` file
    (every round; none is selected as newest, R51-143), `grep -c '^  critical: '`"; `:137` "prints `1` and
    `grep -cx '  critical: 0'` prints `1` in each such file; 51-29 Task 2's inline id script prints".
  - 51-40 `:62` "## Pre-registered predictions (from the 51-35 re-run at 92dde0e143, and 51-37)"; `:64`
    "- `--self-test` prints `SELF-TEST 72/72` (51-42, R51-151)."; `:105` "5. No recorded `Fix before F` of
    round R2 is open. ..."; `:107` names driver commit `8d8c7e9992dbe5c060e24ca7b6b06f790796521c`; `:109`
    and `:120` name `SELF-TEST 72/72`.
- `51-28-REHEARSAL.py.txt` is 1375 lines, LF, 0 CR: `RULES_ARMED` `:127`, `N0_LITERAL_RE` `:163`
  (`(?m)^N0\b.*=\s*\d+`), `porcelain_lines` `:282`, `porcelain_lines_problem` `:287`, `git` `:592`,
  `porcelain_snapshot` `:607`, `main` `:865` (`n0 = len(start)` at `:884`), `_cr5129r2_cases` `:1186`,
  `self_test` `:1289`; `--self-test` prints `SELF-TEST 72/72`. Last commit to touch it: `8d8c7e9992`.
- `51-31-BUILD-CHECK.py.txt` is 616 lines: `distinct_problem` `:99`, `missing_outputs` `:113`,
  `import_root_problem` `:118`, `build_once` `:127`, `compare_records` `:143` (imports
  `strip_volatile_fields` at `:144` with no import-root check), `mode_independent` `:209` (prints only each
  child's last stdout line at `:232-233`), `mode_compare` `:249`, `mode_self_test` `:280`, `MODES` `:594`,
  `main` `:603`; `--self-test` prints `SELF-TEST 23 passed`.
- `51-44-AMEND-CHECK.py.txt` is 266 lines: `DRIVER_COMMIT` `:43` = `8d8c7e9992...`, `DRIVER_TOTAL` `:44` =
  `SELF-TEST 72/72`, `driver_pin_problems` `:79` (shape check only, `:89-90`), `run_base` `:160`;
  `--self-test` prints `SELF-TEST 10/10`. Not edited under R51-167; its driver pins go stale once the R3
  driver commits.
- All-files porcelain (R51-165), measured with every `GIT_*` variable removed:
  `git status --porcelain --untracked-files=all` prints 292 lines (codes: ` M` 9, `??` 283; no renames);
  290 of the listed paths are files (4,249,528 bytes), 2 are not. Two lines are C-quoted by git
  (`?? "DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md"` and
  `?? "LLM Prompt \342\200\224 Execute EMS-Hayes DEMO-0 from hayes-verify.md"`), so a path parsed from
  plain porcelain text must be unquoted, or `-z` used. Status took 0.06 s; sha256 of all 290 files took
  3.98 s.
- No pytest test is added by the R3 fixes (R51-170): collected counts stay 65 and 57, and 51-30 `:72`
  (targeted `4 failed, 2858 passed`) is unchanged.

## G10. Pins on the CR5129R4 fix surface (measured 2026-11-12 before the CR5129R4 gap planner was dispatched)

Appended after R51-175..R51-190 (b024f0c050, 91ec065ee8); G1-G9 above are unchanged. Measured by the
orchestrator.

- HEAD `91ec065ee8`; `git status --porcelain | wc -l` prints `268`; no venv python process running.
- Review rounds: `51-29-REVIEW.md`, `-R2.md`, `-R3.md`, `-R4.md` (f5ce4c9ed0); each holds exactly one
  `  critical: ` line, reading `  critical: 0`, and no `### CR5129...-C<n>` heading. No other
  `51-29-REVIEW*.md` file exists.
- `51-RULINGS-EXECUTE.md` is 4489 lines. It holds 32 headings of the form
  `## R51-<nnn>, CR5129<...> disposition (...)` (for example `## R51-114, CR5129-W1 disposition
  (developer ruling, 51-29 Task 2)`), and 32 lines that read exactly
  `**Option selected (verbatim):** "Fix before F (gap plan)"`. Each disposition section has one
  `**Option selected (verbatim):** "<label>"` line. No Critical id has ever been ruled, so the real
  file exercises none of the R51-183 rule; only synthetic cases can.
- Plan files, all LF with 0 CR: 51-30 260 lines, 51-39 244, 51-40 232.
  - 51-30 `:135` (a) names SUMMARYs for 51-31..51-34 on Defect, and always for 51-36..51-38, 51-41..51-44
    and 51-45..51-47. It names nothing from 51-48 on.
  - 51-30 `:137` holds the (b) command; `B_CODE` is the text between `-B -c "` and `" $PH`, 957 bytes,
    sha256 `ad8f4402...8a81c` as pinned by `51-47-AMEND-CHECK.py.txt` `:51` and
    `51-47-PRECONDITION-B-CHECK.py.txt` `:33`. Its count match is
    `all(len(ids[k]) == int(v[k][0]) for k in range(len(ids)))` with `ids` over `t[:-1]` (W1). Its
    ruled test is `re.search(re.escape(i) + r'\b', r)` over the whole rulings file (I1). Its
    critical count is `re.findall(r'(?m)^  critical: ', x)` over the whole file, and `num` calls
    `.group(1)` on a `re.fullmatch` that is None for a non-round name (I3).
  - 51-40 `:62` "(from the 51-35 re-run at 92dde0e143, and the 51-46 driver)"; `:64`, `:109`, `:120`
    `SELF-TEST 87/87`; `:105` check 5 (every round, R51-161); `:107` driver commit
    `59e1c67ca55453c97e608095c2daa1a60dde118e`. Task 2 is `:126-191`; its run line is `:136`, and
    `:137` says it runs in the background (timeout 3600000 ms) and not to end the turn.
- Driver `51-28-REHEARSAL.py.txt`: `--self-test` prints `SELF-TEST 87/87`; last commit `59e1c67ca5`.
  Under R51-184 it is not changed, so the 51-40 driver pins stay valid.
- `51-31-BUILD-CHECK.py.txt` is 836 lines; `existing_outputs` `:125-127`, docstring `:126` "...that
  already exist, or are symlinks (R51-163)", body `:127` `... .exists() or Path(out).is_symlink()`;
  `--self-test` prints `SELF-TEST 31 passed`.
- `51-47-AMEND-CHECK.py.txt` is 406 lines: `DRIVER_COMMIT` `:48`, `DRIVER_TOTAL` `:49`, `B_CODE` `:51`,
  `B_COMMAND` `:63`; `--self-test` prints `SELF-TEST 15/15`. Not edited under R51-188; its B_CODE and
  line pins go stale once the R4 (b) edit lands.
- `51-47-PRECONDITION-B-CHECK.py.txt` is 160 lines: `B_LEN = 957` `:33`, `COMMAND_RE` `:34`, disarm
  pairs `:39-41`, `bash_safe` `:59` (byte inspection), `run_code` `:65` (`sys.executable -B -c`, no
  bash), live-phase case and bash case in `main` `:117` (`:126-129`). It prints
  `ROUNDS [1, 2, 3, 4] ... UNRULED []` and `PRECONDITION B CHECK 11/11`, exit 0.
- Bash executables: `C:\Program Files\Git\bin\bash.exe` and `C:\Program Files\Git\usr\bin\bash.exe`
  exist; `C:\Windows\System32\bash.exe` (WSL) and a WindowsApps `bash.exe` also exist. `where bash`
  lists usr\bin first, then System32, WindowsApps, then Git\bin. A bare `bash` is therefore
  environment-dependent; R51-186 requires a named Git Bash path.
- No pytest test is added by the R4 fixes (R51-190): collected counts stay 65 and 57, and 51-30 `:72`
  (targeted `4 failed, 2858 passed`) is unchanged.

## G11. Pins on the CR5129R5 fix surface (measured 2026-11-14 before the CR5129R5 gap planner was dispatched)

Appended after R51-194..R51-205 (5ab19e9bc2, 25b5dd857e); G1-G10 above are unchanged. Measured by the
orchestrator.

- HEAD `25b5dd857e`; `git status --porcelain | wc -l` prints `268`; no venv python process running.
- Review rounds: `51-29-REVIEW.md`, `-R2.md`, `-R3.md`, `-R4.md`, `-R5.md` (7843414cfb); each holds
  exactly one `  critical: ` line, reading `  critical: 0`, and no `### CR5129...-C<n>` heading. No
  other `51-29-REVIEW*.md` file exists.
- `51-RULINGS-EXECUTE.md` is 4825 lines, LF, 0 CR; its last heading is `## R51-205,`. It holds 38
  headings of the form `## R51-<nnn>, CR5129<...> disposition (`. 37 lines read exactly
  `**Option selected (verbatim):** "Fix before F (gap plan)"`: 36 in disposition sections and one
  quoted in the R51-193 section (`:4549`). Two read `"Accept, recorded"` (R51-196, R51-197). No
  Critical id has ever been ruled.
- Plan files, all LF with 0 CR:
  - 51-30 260 lines, sha256 `e4bd82315c7714314c5bd5c1f6437f63095dcbe67ddafb92f3a5a511fa31a0cc`
    (51-50's result). `:135` (a) names 51-31..51-34 on Defect and, whatever the ruling, 51-36..51-38,
    51-41..51-44, 51-45..51-47 and 51-48..51-50; nothing from 51-51 on (I4).
  - 51-30 `:137` holds the (b) command; `B_CODE` (between `-B -c "` and `" $PH`) is 1393 bytes,
    sha256 `8308e2840d02573ba3cb847b7975875c114e32b6d906f4503999d4500b5470d9`, as pinned by
    `51-49-PRECONDITION-B-CHECK.py.txt` `:45-46` and `51-50-AMEND-CHECK.py.txt` `:58`. Its id term is
    `ids = [re.findall(r'(?m)^### (CR5129(?:R[0-9]+)?-C[0-9]+)\b', x) for x in t]`, any prefix in
    any round, no uniqueness (W1). Its record test is one `any(<heading> and <option> for p in q)`
    over the `## ` sections (the shape W2's mutant splits). Its `ok` is
    `not s and len(set(n)) == len(n) and c == [1] * len(t) and h == ['0'] and all(len(ids[k]) == int(v[k][0]) for k in range(len(t))) and not u`.
  - 51-39 244 lines, sha256 `bf9c36541e696a37deb19cc9f5394250d0badd3c675c8312ef5c3b56bdc8a738`.
  - 51-40 232 lines, sha256 `a60c7341ed4dd3e4893027189bb76dcb66ba8cc5489196fde94efd075e4686d3`.
    Pin lines `:62` (89 bytes), `:64` (58), `:107` (115), `:109` (59), `:120` (54) unchanged since
    51-48's P0; `:105` check 5; `:136` the run command (160 bytes); `:137` background line (100);
    `:138` the R51-184 warning (536 bytes, sha256 prefix `c9f08cc74191`), addressed to the developer
    only (I3).
- Driver `51-28-REHEARSAL.py.txt` (1604 lines): `--self-test` prints `SELF-TEST 87/87`; last commit
  `59e1c67ca5` `fix(51-46): ...`. No R5 route changes it, so 51-40's driver pins stay valid.
- `51-31-BUILD-CHECK.py.txt` (861 lines): `--self-test` prints `SELF-TEST 33 passed`. Not on the R5
  fix surface.
- `51-49-PRECONDITION-B-CHECK.py.txt` (283 lines): `B_SHA256` `:45`, `B_LEN` `:46`, Git Bash path
  `:47`, `COMMAND_RE` `:48`, `DISARM` `:50`, `make_phase` `:161`, `main` `:200`. Prints
  `LIVE ROUNDS [1, 2, 3, 4, 5] ...`, `LIVE PRECONDITION B True (exit 0)` and
  `PRECONDITION B CHECK 23/23`, exit 0. Not edited under R51-201; it goes stale once the R5 (b) edit
  lands.
- `51-50-AMEND-CHECK.py.txt` (564 lines): `DRIVER_COMMIT` `:54`, `DRIVER_TOTAL` `:55`, `B_CODE` `:58`,
  `PIN_LINES` `:24`, `pin_line_problems` `:267`. `--self-test` prints `SELF-TEST 21/21`; `--base
  e59b42f2b0` prints `AMEND CHECK True [('51-30-PLAN.md', 260, [135, 137]), ('51-40-PLAN.md', 232,
  [138])]`, exit 0. Not edited under R51-203; it goes stale once the R5 edits land.
- Reviewer probe (`v51-r5-probe.py`, scratchpad, re-run by the orchestrator): P3, P3b, P3c (W1)
  print `PRECONDITION B True`; P6 cross-section mutant killed by none of 51-49's 11 phases, and on
  the own-section-Not-ruling / other-section-Fix phase the real code prints False, the mutant True
  (W2).
- No pytest test is added by the R5 fixes (R51-205): collected counts and 51-30 `:72` are unchanged.
