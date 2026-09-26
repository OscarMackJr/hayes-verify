---
phase: 27-certification-the-closing-review-gate
reviewed: 2026-09-26T22:58:08Z
depth: deep
diff_base: 7aa40d4cbf
head: a3deb8bb5c
files_reviewed: 7
files_reviewed_list:
  - tests/test_demo1a_certification_gate_record.py
  - tests/test_demo1a_certification_replay.py
  - tests/test_demo1a_certification.py
  - tests/test_demo1a_phase27_governance.py
  - docs/demo1a/DEMO_1A_CERTIFICATION.json
  - docs/demo1a/DEMO_1A_CERTIFICATION.md
  - docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json
findings:
  critical: 1
  warning: 2
  info: 8
  total: 11
status: issues_found
---

# Phase 27: Gap-Closure Confirmation Review

**Reviewed:** 2026-09-26T22:58:08Z
**Depth:** deep
**Files Reviewed:** 7 (diff `7aa40d4cbf..a3deb8bb5c`)
**Status:** issues_found

This is a new file. `27-REVIEW.md` has not been modified, and its finding ids (CR-/WR-/IN-) keep their
meaning. Every finding here uses the GC- prefix.

## Summary

This review re-checks every round-1 finding from scratch against HEAD `a3deb8bb5c`, without relying on
the gap-closure SUMMARYs, and then looks for fail-opens the fixes may have introduced. Everything was
run in memory by scratch scripts outside the repository (session scratchpad: `gc_repro.py`,
`gc_repro2.py`). Nothing in the repository was written, and `evidence/` is still absent. The four
test files each pass when run on their own through
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`:

| File | Result |
|------|--------|
| governance | 11 passed |
| certification | 17 passed |
| gate record | 48 passed |
| replay | 11 passed |

**Round-1 outcome.** All five Criticals are closed. The round-1 repro legs for CR-01, CR-02, CR-03
(`_replay_output_problems` tested directly), CR-04 and CR-05 now each produce a named problem. Two
warnings are only partially closed:
- **WR-08:** the old ambient `git diff` test is still stat-cache dependent. This was reproduced.
- **WR-09:** the clean-run half is carried by design.

**One new Critical.** Nothing in the measurement checks ties the certifying run to a tree that
contains the R27-01 fix. The replay record from the superseded, pre-fix f8d913d32d measurement can
be dropped into the committed re-certifying measurement with `run_head` set to f8d913d32d, and both
`_measurement_problems` and `_recertification_measurement_problems` still return `[]`. R27-01's
"The certifying run is repeated at the resulting HEAD" has no enforcing check. The committed record
itself is honest:
- `run_head` 7d4bd9dbba descends from the certifying commit 11fbac04aa.
- `git diff --name-status 11fbac04aa 7d4bd9dbba -- tests src schemas` is empty.

The defect is that nothing would notice if it were not.

**The R27-03 (1) MEASUREMENT-RECORD-PENDING branch holds as ruled.** Each attempt to widen it failed
with a named problem:
- another node id classified PENDING;
- the window node id listed twice;
- a wrong `certifying_commit`;
- a one-character change to the E line;
- a missing E line.

Condition (b) is checked against a fresh `git log -1` of the certification. Condition (c) is checked
against a line computed mechanically from two blobs that are pinned elsewhere:
- the window test pins `certification_record_blob` to git;
- `test_the_certification_supersedes_the_accepted_package_by_record` pins `supersedes.record_blob`.

The branch can absorb only the one pinned window failure. The concerns about ruled items are
recorded as observations (GC-IN-03, GC-IN-07), not as fixes.

**Rulings respected.** Nothing below recommends reverting anything R27-01..R27-04 or the CERT
checkpoint allowed. This review does not re-rule, question or edit any recorded ruling, including
27-09's.

## Round-1 dispositions (27-REVIEW.md)

| Id | Disposition | Re-attack evidence |
|----|-------------|--------------------|
| CR-01 | CLOSED | `gate_record.py:981-985` requires `len(failed_node_ids) == failed` and no duplicates. The negative control `test_the_measurement_check_fires_on_an_omitted_certifying_failure` covers both omission and duplication. Repro C2 (window id duplicated) is reported. |
| CR-02 | CLOSED | `:1008-1032` binds `v3_0_failed_node_ids` and `v3_0_passed` to `certification.suite_bar`, and recomputes `failures_outside_the_d2_residuals` in order. `test_demo1a_certification.py:736-741` binds `suite_bar` to `19-CLOSE-MEASUREMENTS.md`. The widened, zeroed and cleared legs each fire. |
| CR-03 | CLOSED | Driver: `all_reproduce = bool(scenarios) and all(...)`. `main()` refuses first on `_hayes_verify_origin_in_repository()` (exit 2), then requires origin, a non-empty scenario list, every scenario reproducing and sealed, and `all_reproduce`. A real shadow subprocess test exists. Record half: `_replay_output_problems` (`:1666-1727`), tested directly, reports origin False, empty scenarios, `reproduces` False, `sealed` False, altered stripped digests and a dropped pointer. Residuals: GC-IN-01, GC-IN-02, and the distinct provenance gap GC-CR-01. |
| CR-04 | CLOSED | `_unrecorded_ruling_problems` pins selection, notes, the whole ruling body, the question and the options line against `RULING_RECORD_COMMIT` e92a5c7ad6. Its non-vacuity check requires the pin commit to carry at least one ruled item. The repro3 unrecording of CERT is reported. Residual: GC-IN-05. |
| CR-05 | CLOSED | `_offered_and_selected_problems` and `_derivation_table_problems` are applied to the committed record. `_OPTIONS_OFFERED_RE` is now used. Each repro2 edit, and a dropped table row, is reported. Residual: GC-IN-04. |
| WR-01 | CLOSED | `test_an_unplanted_fake_replay_reproduces_every_golden` shows the stripped fake reproduces. `test_a_planted_marker_alone_makes_the_stripped_fake_not_reproduce` shows the marker alone flips it. The old duplicating test is unchanged, but it is no longer the only control. |
| WR-02 | CLOSED | `_markdown_problems` is used on the real view. It fires on an appended edit and on a one-character edit in the middle, and `zip_longest` over `split("\n")` cannot report `[]` for unequal text. |
| WR-03 | CLOSED | `_debt_register_coverage_problems` requires the key union to equal the register and checks the closed vocabulary. A planted DI-26-11 / `ANYTHING` is reported. |
| WR-04 | CLOSED | `_ledger_disposition_problems` rejects a duplicate failure id or node id. It is asserted on the real ledger and has a planted-duplicate control. |
| WR-05 | CLOSED | `_cert_bar_problems` binds the exact rendered comparison line, as a whole line, inside the CERT section, against the gate-time measurement (R27-03 (2)). The altered-token and removed-line controls fire. |
| WR-06 | CLOSED | `test_the_committed_packet_passes_the_fidelity_helper` applies the helper to the committed packet, and three inline tests also call it. The inline copies remain, but each is now cross-checked by the helper on the real packet. |
| WR-07 | CLOSED | Every `main()` test patches through `main.__globals__` without `raising=False` and redirects `RUN_OUTPUT_ROOT`. |
| WR-08 | PARTIALLY CLOSED | The fail-open half is closed: a pinned `-c core.autocrlf=true` re-hash of every v3.0 path, a load-bearing control, and an untracked-file listing without `--exclude-standard`. The fragility half is **still open**. `test_no_demo0_artifact_has_changed_since_v3_0` (`governance.py:285-288`) still uses the ambient `_git_diff_quiet`. Reproduced with a scratch index outside the repo (`GIT_INDEX_FILE=<scratch>/gc_idx git read-tree HEAD`, then `GIT_CONFIG_NOSYSTEM=1 git diff --quiet c197a6f3f2 -- generated/demo docs/demo`): exit **1**, with `demo_0_external_target_criteria.json` showing 137+/137-. Any index refresh turns this test red and recreates DI-25-01. Fix: pass `-c core.autocrlf=true` to this one call. Deleting the test would trip the no-test-deleted gate. |
| WR-09 | PARTIALLY CLOSED | The clause half is closed: `_summary_line_problems` flags error, xfailed, xpassed and deselected, and it is called from `_measurement_problems`. The clean-run half is CARRIED by design: `_SUMMARY_LINE_RE` still requires `N failed`. |
| IN-01 | CARRIED | By design. `tests/test_demo1a_reconciliation.py` is unchanged since the base. |
| IN-02 | CARRIED | By design. Both files are unchanged since the base. |
| IN-03 | CARRIED | By design. `blob_by_path` is still record-derived. |
| IN-04 | CARRIED | By design. `_defined_test_names` still walks every `def`. |
| IN-05 | CARRIED | By design. The notes regex is unchanged (`gate_record.py:158-160`). |
| IN-06 | CLOSED | The re-measurement exists: DI-25-03b's node passes, and the resolution is recorded beside an unchanged disposition. 074858bff6 is carried as the pre-fix reference, and the old record is superseded by record, not overwritten. |
| IN-07 | CARRIED | By design. `governance.py:172` still keys on `path::name`. |

## Narrative Findings (AI reviewer)

## Critical Issues

### GC-CR-01: Nothing binds the certifying run (suite or replay) to a tree containing the R27-01 fix; a pre-fix run passes every measurement check

**File:** `tests/test_demo1a_certification_gate_record.py:1121-1132` (`_recertification_measurement_problems`, the `run_head` check); `:1666-1727` (`_replay_output_problems`); `:1431-1478` (the window test, which binds only `certifying_commit`)

**Issue:** R27-01 says: "The certifying run is repeated at the resulting HEAD and the certification
package digests the fixed file." The certification side does digest the fixed file:
`measured_at_commit` d82dc71cb8, with the group blobs checked. The measurement side never checks
where the run happened. Specifically:
- `run_head` is checked only for containing `preconditions.prediction_commit`. Nothing requires
  `certifying_commit` to be in `git rev-list <run_head>`, `run_head` to be in `git rev-list HEAD`,
  or the digested paths to be unchanged between `certifying_commit` and `run_head`.
- `measured_at_head` is not read by any test.
- The replay record carries no commit of its own.
- The pre-fix driver already emitted `hayes_verify_origin_in_repository`, so a pre-fix replay
  record has exactly the shape `_replay_output_problems` accepts.

**Reproduced (`gc_repro2.py`, in memory):**
1. Load the superseded measurement at `92176e20b2` with `git show` and read its `replay` record
   (the unfixed f8d913d32d driver). `_replay_output_problems(old["replay"])` returns `[]`.
2. Deep-copy the committed measurement, replace `replay` with that record, and set `run_head`,
   `measured_at_head` and `preconditions.prediction_commit` to `f8d913d32d`. Both
   `_measurement_problems` and `_recertification_measurement_problems` return `[]`.
3. Setting only `run_head` and `prediction_commit` to the pre-fix head `074858bff6` also gives
   `[]` from both.

Failure scenario: a re-certification records a suite run and a replay made before the R27-01 fix,
which is exactly the run R27-01 says is only a pre-fix reference, and every gate stays green.

**Fix** (enforces what R27-01 already rules; reverts nothing):
```python
run_head = measurement.get("run_head")
if run_head:
    if measurement.get("certifying_commit") not in _git_rev_list(run_head):
        problems.append(f"certifying_commit is not an ancestor of run_head {run_head!r}")
    if run_head not in _git_rev_list("HEAD"):
        problems.append(f"run_head {run_head!r} is not reachable from HEAD")
    digested = [p for paths in EXPECTED_GROUP_PATHS.values() for p in paths]
    if _git_diff_quiet_between(measurement["certifying_commit"], run_head, digested) != 0:
        problems.append("a digested path changed between certifying_commit and run_head")
# and record/check the replay's own head the same way, e.g. measurement["replay"]["run_head"]
```
Add negative-control legs with `run_head` set to `certification["supersedes"]["certifying_commit"]`
and to `PRE_FIX_REFERENCE_HEAD`, and one with the superseded record's `replay` transplanted in.

## Warnings

### GC-WR-01: A failure's classification label is never bound to the certification's failure id for that node

**File:** `tests/test_demo1a_certification_gate_record.py:918-975`

**Issue:** Outside the two special codes, the branch only checks that the node id is some non-fixed
`close_run_failure`. The code itself is never compared with that failure's `failure_id`. The code
then feeds `v3_0_bar.failures_outside_the_d2_residuals` and the packet's rendered line.

**Reproduced (`gc_repro.py` [B], [B2]):**
- Swapping the DI-26-01 and DI-26-02 labels gives `[]` from both checks.
- Relabelling DI-26-01 as `"ANYTHING"` also gives `[]`.

This gap predates round 1. CR-01's "every certifying-suite failure attributed" is still enforced
as presence only.

**Fix:**
```python
failure_by_node = {f["node_id"]: f for f in close_run_failures}
...
elif node_id not in non_fixed_node_ids:
    problems.append(...)
elif code != failure_by_node[node_id]["failure_id"]:
    problems.append(f"{node_id}: classified {code!r}, certification names {failure_by_node[node_id]['failure_id']!r}")
```
Also add a planted label-swap leg.

### GC-WR-02: The "pre-registered prediction" is bound only by commit reachability, not by content

**File:** `tests/test_demo1a_certification_gate_record.py:1121-1132`; `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` (`preconditions.prediction`, `preconditions.predicted_window_assertion_line`)

**Issue:** `prediction_commit` 4e5478e136 added the prediction to `27-RED-OBSERVATIONS.md`. The
measurement's `preconditions.prediction` block (`expected_failed_node_ids`,
`predicted_summary_line`) and `predicted_window_assertion_line` are never compared with that text.
The only check is that `prediction_commit` is reachable from `run_head`.

**Reproduced (`gc_repro.py` [D]):** set `predicted_summary_line` to `"0 failed, 1 passed"` and
`expected_failed_node_ids` to `[]`. Both checks return `[]`.

R27-03 (1)(c) is **not** affected. The window line is checked against
`_predicted_window_assertion_line`, which is computed mechanically from pinned blobs. The gap is
that the record's other "pre-registered" fields read as proven when they are not.

**Fix:** read `27-RED-OBSERVATIONS.md` at `prediction_commit` with `_git_show_text`, and assert that
each of the following appears there verbatim:
- `predicted_window_assertion_line`;
- `predicted_summary_line`;
- every `expected_failed_node_ids` entry.

Add a planted-rewrite control.

## Info

### GC-IN-01: `main()` exits 0 on any non-empty subset of the scenarios

**File:** `tests/test_demo1a_certification_replay.py:226-232`
**Issue:** `bool(record["scenarios"])` accepts one scenario out of three. Round-1's suggested
`len(scenarios) == len(CERTIFICATION_REPLAY_SCENARIOS)` was not taken. This is mitigated, because
`test_the_scenarios_are_exactly_the_three_phase_twenty_six_goldens` pins the constant and
`_replay_output_problems` checks the exact path tuple. It remains a weaker exit contract than the
record check.
**Fix:** require `tuple(s["golden_path"] for s in record["scenarios"]) == tuple(p for p, _ in CERTIFICATION_REPLAY_SCENARIOS)` in `main`.

### GC-IN-02: Neither `replay.exit_line` nor `full_suite.exit_line` is read by any check

**File:** `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` (`replay.exit_line`, `full_suite.exit_line`); `tests/test_demo1a_certification_gate_record.py:1529-1550`
**Issue:** After R27-01, `main()`'s exit code is the command's own refusal signal, but the recorded
`EXIT=0` is never asserted. The same holds for `full_suite.exit_line` against `failed > 0`. The
output-field checks cover the same conditions today, so this is not a fail-open.
**Fix:** assert `replay["exit_line"] == "EXIT=0"` and `full_suite["exit_line"] == ("EXIT=1" if failed else "EXIT=0")`.

### GC-IN-03 (observation for the developer; ruled item R27-04 (A)): `failure_assertion_lines` accepts extra entries

**File:** `tests/test_demo1a_certification_gate_record.py:953-971`
**Issue:** The R27-04 (A) question described narrowing `failure_assertion_lines` "to hold only the
window test's own line". The committed data does that. No check enforces it, though:
- An extra entry is accepted (`gc_repro.py` [C3]: `[]`).
- The restored green-scan catches only an entry that happens to contain "green".

This is recorded as an observation, not a fix request. Whether to pin it is the developer's call.

### GC-IN-04: `_offered_and_selected_problems` skips an item whose options line is missing

**File:** `tests/test_demo1a_certification_gate_record.py:2866-2872`
**Issue:** `options_line is None` is treated like `NOT YET ASKED`, so deleting a line gives no
problem from this helper (`gc_repro.py` [G]). The deletion is caught only by the e92a5c7ad6 pin, and
only for items that were ruled at that commit. All items are ruled at that commit today, so nothing
is exposed now.
**Fix:** report `None` as a problem for every item that has a section.

### GC-IN-05: The ruling pin covers the parsed ruling body, not text appended under another sub-heading

**File:** `tests/test_demo1a_certification_gate_record.py:2818-2854`
**Issue:** The following leaves the pin, shape, offered/selected and derivation checks all at `[]`
(`gc_repro.py` [F]): inserting `#### Developer ruling, corrected` plus
`**Option selected:** Reject` after CERT's body. The mechanical reading does not change, so this is
not an un-recording. A human reader could still be misled.
**Fix:** also compare each ruled item's whole `## <id> — …` section, or require its line count to
equal the count at the pin.

### GC-IN-06: The DI-25-03b resolution citation is read from the record under test

**File:** `tests/test_demo1a_certification_gate_record.py:1932-1955`
**Issue:** `resolution.ruling.ruling_commit` and `path` come from the certification itself. Any
non-None selection is accepted, and only 10-character commit prefixes are matched against the notes.
By contrast, `supersedes.cert_ruling` is pinned exactly in `test_demo1a_certification.py`. The
committed values are correct: e92a5c7ad6 and the checkpoint record.
**Fix:** assert `ruling == {"path": _GATE_RECORD_REL_PATH, "item": "UNFIXED-DI-25-03b", "ruling_commit": GATE_RULING_COMMIT}`, and match the full SHAs listed in `DEVELOPER_RESOLUTION_COMMITS`.

### GC-IN-07 (observations for the developer; ruled items R27-03 (1), R27-04): scope notes, no fix requested

**File:** `tests/test_demo1a_certification_gate_record.py:933-971`, `:1602-1638`
**Issue:** Three observations:
1. **The PENDING branch has no end date.** R27-03 (1)'s question said the class is "closed when
   27-16 commits the new measurement". In code, the branch stays live for any future measurement
   whose `certifying_commit` is the certification's last-changed commit. It admits only the pinned
   window id with the mechanically predicted line, so today it is inert. It is still a standing
   admission path.
2. **Post-run test changes are not listed in the measurement.** The certifying suite ran at
   `run_head` 7d4bd9dbba. Three later commits changed only `tests/test_demo1a_certification_gate_record.py`:
   c9a2b1c2b2, 1be633926d, and cbe8695fe2 (the R27-04 (A) restoration). Because
   `tests_modified_since_phase_start` stops at `certifying_commit`, these post-run edits do not appear
   in the measurement. They are ruled under R27-04, and the file passes 48/48 at HEAD.
3. **The R27-04 (B) victim lookup can raise.** The generalised lookup uses `next(...)` with no
   default. It would raise `StopIteration` on a future record whose only failures are the two D2
   residuals.

### GC-IN-08: Duplicate `passed_not_smaller` checks, and a stale docstring

**File:** `tests/test_demo1a_certification_gate_record.py:994-1000`, `:1020-1026`, `:892-899`
**Issue:** `passed_not_smaller` is checked twice: once against the literal `2481` and once against
`suite_bar.v3_0_passed`, which `test_demo1a_certification.py:740` pins equal. A mismatch therefore
produces two problems. The `_measurement_problems` docstring still lists only the round-0 checks. It
does not mention the node-count, suite-bar, outside-list, summary-clause or PENDING checks.
**Fix:** drop the literal leg, and update the docstring.

---

_Reviewed: 2026-09-26T22:58:08Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
