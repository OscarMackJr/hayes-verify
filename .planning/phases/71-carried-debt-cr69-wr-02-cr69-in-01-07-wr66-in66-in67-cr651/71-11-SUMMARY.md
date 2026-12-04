---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
plan: 11
subsystem: run-service-entry, gate-record-rehearsals
tags: [gap-closure, R71-E4, CR71-WR-01, CR71-WR-02, CR71-WR-06]
requires: [71-10]
provides:
  - "path_key reduces a \\\\.\\UNC\\host\\share root to the \\\\host\\share drive"
  - "v67 R1-R3 and v6.6 O3 treat every selection but the exact No-go as a Go"
  - "the CR651R2-I1 leg prints its observed state, not a constant RED line"
affects: [72, 73, 74]
key-files:
  modified:
    - src/hayes_verify/run_service_entry.py
    - tests/test_v67_run_package.py
    - tests/test_v67_gate_records.py
    - tests/test_v66_gate_records.py
    - tests/test_run_service_applicability_pin.py
    - tests/suite_shards.json
decisions:
  - "agent pick (not a ruling): the \\\\.\\UNC reduction is an elif branch in path_key taking host and share from the parsed parts"
  - "agent pick (not a ruling): v6.6 O3 is evaluated only for two distinct texts, so one text stays O2 alone (keeps the existing owner==gonogo rehearsal outcome)"
  - "agent pick (not a ruling): free-text label 'Go, proceed with the one run' with note 'Free text.'"
  - "agent pick (not a ruling): WR-06 prints the observed state (DISARMED liar_seam_stamp SEALED), no pytest.raises"
metrics:
  completed: 2026-12-04
  tasks: 4
  commits: 4
---

# Phase 71 Plan 11: CR71 gap fixes (WR-01, WR-02, WR-06) Summary

The store/retained overlap refusal now catches a `\\.\UNC\host\share` store root; the v67 R1-R3 and v6.6 O3
Go-ordering rules fail closed on a free-text Go; and the liar-stamp leg prints what it observed instead of a
constant RED line. All per R71-E4, "Gap-fix WR-01/02/06, carry rest".

## Commits

| Task | Commit | Message | Files (name-status) |
|------|--------|---------|---------------------|
| 1 (C71-WR01) | 3fd5c668af | fix(71-11): the store/retained overlap check reduces a \.\UNC root (CR71-WR-01, R71-E4) | M run_service_entry.py, M test_v67_run_package.py |
| 2 (C71-WR02) | 04eefcb789 | test(71-11): a free-text Go meets the Go ordering rules (CR71-WR-02, R71-E4) | M test_v66_gate_records.py, M test_v67_gate_records.py |
| 3 (C71-WR06) | 2980be5079 | test(71-11): the liar-stamp leg prints what it observed (CR71-WR-06, R71-E4) | M test_run_service_applicability_pin.py |
| 4 | 3032786186 | chore(71-11): re-record shard-6 after the CR71 gap fixes | M tests/suite_shards.json |

Porcelain after every commit: 266 (= PORC0). With this uncommitted SUMMARY: 267.

## Pre-registered facts

All held at d6d0710d37: `_EXTENDED_PREFIXES` :210, `def path_key` :971, prefix branch :982, `paths_overlap` :998,
`_store_retained_overlap` :1008; OVERLAP_TABLE :578, len 20 at :631, test :629; `_is_go` :131, RGATE-03 options :43,
`_ORDER_NAMES` :248; v66 O3 :181-184, GONOGO_OPTIONS :82, load-bearing test :327; liar-stamp test :1457, print :1477;
29 run_service_entry readers. Probe before the fix: `\\.\UNC` False, `\\?\UNC` True, `\\host` True.

## Task 1 -- CR71-WR-01

- Fix: in `path_key`, after the 4-char prefix strip, an `elif drive.upper() == "UNC" and len(rest) >= 2` branch makes
  the drive `\\` + host + `\` + share and drops those two parts. The docstring's claim is now exact and is unchanged.
- OVERLAP_TABLE gains `("//./UNC/host/share/r", "//host/share/r/retained", True)` and the backslash spelling; the
  len assertion moves 20 -> 22. Every existing row keeps its value.
- RED (`71-11-red1.txt`): `AssertionError: ('//./UNC/host/share/r', '//host/share/r/retained')`, `1 failed`.
- `path_key` of `\\.\UNC\host\share\r`, `//./UNC/...`, `\\?\UNC\...` and `\\host\share\r` are all
  `('\\\\host\\share', 'r')`; a different share stays disjoint.
- Probe after the fix (`orch-wr01-probe.py`): `\\.\UNC\host\share\r` True; `\\?\UNC\host\share\r` True;
  `\\host\share\r` True.
- Runs: `tests/test_v67_run_package.py` 30 passed; the 28 other readers in one selection `2 failed, 1237 passed`
  (see below); `tests/test_ems_v2_output_regen.py` 52 passed; line-length 8 passed.
- The two failures of the 28-reader run:
  - `test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`: the known R71-E1
    swap red.
  - `test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob`:
    `AssertionError: ['src/hayes_verify/run_service_entry.py']`. Its docstring names this hazard ("fails if a tracked
    src file differs from HEAD (an uncommitted TDD GREEN step ...); commit src before running the crash matrix").
    Re-run alone after commit 3fd5c668af: `1 passed` (`71-11-t1c.txt`).

## Task 2 -- CR71-WR-02

- v67: `_is_go` is `gonogo is not None and _selected(gonogo) != "No-go"`. `_ORDER_NAMES` gains
  `free_go_without_owner` (R1), `free_go_owner_not_approving` (R2) and `free_go_without_adoption` (R3). A
  `_FREE_GO_CASES` map puts each plant in its rule's `test_each_rgate_rule_is_load_bearing` leg (armed green,
  disarmed AssertionError under `pytest.raises`, restored green, for both the original and the free-text case).
- v6.6: O3 fires when `go_selected != '... "No-go"'`, evaluated only when `owner != gonogo`.
  `test_the_go_needs_the_approving_owner_selection_is_load_bearing` adds `decline + free Go -> [O3]` and
  `approve + free Go -> []`.
- Measured before choosing the v6.6 form: a naive mirror changes the existing rehearsal
  `gate_order_problems(owner, owner) == ["O2 ..."]` (test_the_gate_records_are_separate_and_in_order :366) to
  `[O2, O3]`. That would be a STOP. The `owner != gonogo` guard keeps it O2 alone, as v67's R6 returns alone, and
  one text is already refused by O2.
- RED (`71-11-red2.txt`): `7 failed, 51 passed`, every failure an AssertionError on a free-text plant, e.g.
  `AssertionError: ('RGATE-03:free_go_owner_not_approving', [], ['R2'])` and
  `assert [] == ["O3 'Go' wit...run package'"]`.
- In-memory rehearsal (`71-11-rehearse.py`), before the commit: `REHEARSAL 23 rows, 0 bad`. Exact Go + approve +
  adopt -> []; exact No-go with each of the 9 owner/amendment combinations -> []; free Go + decline -> R2; + not
  adopted -> R3; + no owner -> R1; the four labelled forms and the free-text Go form are well formed; v6.6 approve+Go,
  decline+No-go, approve+No-go -> []; decline + free Go -> O3; the real v6.6 records -> [].
- Runs: `tests/test_v67_gate_records.py` 48 passed; `tests/test_v66_gate_records.py` 10 passed.

## Task 3 -- CR71-WR-06

- The disarmed leg keeps `assert envelope["terminal_state"] == "SEALED"` and prints
  `DISARMED liar_seam_stamp SEALED` from the observed envelope; the constant RED line is gone.
- Run with `-s` (`71-11-t3.txt`): 50 passed; `RED test_a_test_only_seam_liar_stamp...` printed 0 times;
  `DISARMED liar_seam_stamp SEALED` printed once.

## Task 4 -- shard count and checks

| File | collect-only before (d6d0710d37) | after |
|------|-----------------------------------|-------|
| tests/test_v67_run_package.py | 30 | 30 |
| tests/test_v67_gate_records.py | 45 | 48 |
| tests/test_v66_gate_records.py | 10 | 10 |
| tests/test_run_service_applicability_pin.py | 50 | 50 |

- shard-6 measured fresh: 3610 (manifest 3607, delta +3 = the per-file delta). Edited shard-6 `collected`
  3607 -> 3610 and `unsharded_collected` 9669 -> 9672 (16560 bytes before and after, LF only, 358 lines).
- Partition and completeness: 15 passed. Gate selection 6: 62 passed. Line-length: 8 passed.
- Dispatch check: `PLANS 15`, `PROBLEMS 0`; `--self-test`: `SELF-TEST 70/70`.

## RED lines printed (after the fix)

v67 file: `RED P0`, `RED V1`, `RED A1`, `RED A2`, `RED A3`, `RED R1` .. `RED R6`, each `AssertionError` (11). v6.6
file: `RED missing_record AssertionError`, `RED O3 AssertionError`. All are printed after a `pytest.raises`.

## Deviations from Plan

1. **Ordering of edits (process).** I edited the Task 2 and Task 3 test files while Task 1's 28-reader run was
   in progress, so at the Task 1 commit porcelain read 269 (266 + those three uncommitted plan files), not 266.
   After commits 04eefcb789 and 2980be5079 it was 266, and it stayed 266 after every later commit. No path outside
   the plan's list was involved. Also, the Task 1 reader run had those test edits on disk mid-run. Pytest had
   already collected the files, and their committed forms were re-run on their own afterwards.
2. **Task 1 commit subject.** The subject reads `\.\UNC` (one leading backslash, not two): a quoted Git Bash heredoc
   lost one. Cosmetic. Amend is forbidden, so it stands.
3. **Before-bytes.** My first OVERLAP_TABLE edit came before the backup. I reversed it with the Edit tool, confirmed
   the file had no porcelain entry (identical to HEAD), and only then saved `71-11-*.before.bytes`. No hand-revert
   was used after that.
4. **v6.6 O3 guard `owner != gonogo`.** This is the agent pick above. It was needed so the WR-02 change would not alter
   the existing :366 rehearsal.

## Observations (not acted on)

- `path_key(r"\\.\UNC")` with nothing after it gives `('unc', '\\\\.\\unc')`, because a rootless path's parts include
  the drive. This was already true before this plan, it is not a share, and it was left alone.
- `ruff format --check` reports format drift in three touched files, all on lines this plan did not write. Format is
  not the lint contract (`ruff check` passed), so nothing was changed.
- CR71-WR-03/04/05/07 and CR71-IN-01..08 were not touched (carried to Phase 72).

## Known Stubs

None.

## Self-Check: PASSED

Commits 3fd5c668af, 04eefcb789, 2980be5079 and 3032786186 are on HEAD, and `git diff --name-only d6d0710d37 HEAD`
lists exactly the six permitted non-.planning paths.
