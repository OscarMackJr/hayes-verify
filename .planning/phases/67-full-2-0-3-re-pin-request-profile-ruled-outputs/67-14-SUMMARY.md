---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 14
subsystem: ems-v2-pin-split-retirement
tags: [gap-closure, WR67-03, X67-23, X67-24, X67-25, DPIN-02]
requires: [67-13]
provides:
  - "dangling-enforcer disclosure in docs/ems_v2/ems_v2_pin_split_retired_record.md § Superseded prose"
  - "dangling_enforcer_problems and test_the_dangling_enforced_by_line_is_disclosed / test_the_dangling_enforced_by_check_is_load_bearing"
affects: [67 verification, 69]
tech-stack:
  added: []
  patterns: ["plan-extracted append by script with before/after digests", "in-memory planted variants"]
key-files:
  created:
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-14-SUMMARY.md
  modified:
    - docs/ems_v2/ems_v2_pin_split_retired_record.md
    - tests/test_v67_repin.py
    - tests/suite_shards.json
decisions:
  - "Ruled: X67-24 -- disclose in the retirement record (the route)"
  - "Agent pick (not a ruling), from § Dispatch W5 under X67-25: no STATE.md / ROADMAP.md tracking commit in the PLANS_COMMIT..67-14-close window"
metrics:
  completed: 2026-12-01
  duration: "about 25 min (11:20 to 11:45 PST)"
  tasks: 2
  files: 3
---

# Phase 67 Plan 14: Dangling enforced_by line disclosed and checked (WR67-03)

The retirement record now says, in an appended paragraph, that the history record's
`enforced_by: tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place` line names a test
that 67-07 deleted. `tests/test_v67_repin.py` now asserts three things. First, no top-level `tests/*.py` file and no
tracked `tests/**/*.py` file defines that test. Second, the history record still carries the line once. Third, the
disclosure names the line, the superseding test and its own check. A load-bearing test covers the check with five
in-memory variants. Neither protected file changed.

Dispatch rule: `.planning/v6.6-DISPATCH-RULE.md`.

## Fixed values

| Name | Value |
|------|-------|
| P0 | `0015b48a90156ced3603670e90f7bba521d63658` |
| PLANS_COMMIT | `30a5ee342ec16d054b071f719e69885a1e6c4734` |
| C67-G3 | `ab47771abd2ed5bf70f4cd77f6c97afecd4c5b8b` (67-13's SUMMARY commit `3490e16fbcc51560b6cba50d4acc4ad6d955dbd0`) |
| PLAN_BASE (`git rev-parse HEAD` at Task 1) | `3490e16fbcc51560b6cba50d4acc4ad6d955dbd0` |
| 67-14-PLAN.md sha256 | `4e9a5cb69f4297e0906f2295112defe53c136d73d13e1d7ccf8fc247eae33ec8` (equals the prompt's value) |
| C67-W3 | `af2d16af38a7d10c4212795b80a1c9a955e444de` |

C67-W3 name-status:

```
M	docs/ems_v2/ems_v2_pin_split_retired_record.md
M	tests/suite_shards.json
M	tests/test_v67_repin.py
```

After C67-W3: the retirement record is 4748 B, sha256 `a583192d4c344a5051435d179db0019de3649a69121de952a67575bdbf98324e`.
`tests/test_v67_repin.py` is 699 lines, sha256 `ddf44c913324d4ea5e836724a3adb48daeeef5ccc91f03b90f9669f8aa00f415`.
`tests/suite_shards.json` sha256 is `ff41e29f703154d74baeef1c9dfeca70cda1746ae2507c2133e3ae9911126b49`.

## Ruling map

- X67-23, selected: "Gap-close all 4 now (Recommended)" -- "Plan and execute a Phase 67 gap plan (plan-phase --gaps)
  for CR67-01 and WR67-01..03 before closing. For CR67-01, each admitted id's after-bytes must equal the sha in its
  ruled question, with a load-bearing leg. Additive harness changes, re-verified afterwards, and the phase closes only
  once they land. The 5 Info items go to Phase 69 like WR66/IN66."
  - WR67-03 -> Task 1 (the disclosure, `dangling_enforcer_problems`, the two tests). "Re-verified afterwards" ->
    Task 2 (harness alone, touched files, group D, sweep node).
- X67-24, selected: "Disclose in retirement record (Recommended)" -- "As drafted. Append a disclosure to the unpinned
  retirement record. A new test in tests/test_v67_repin.py fails unless that disclosure names the dangling enforced_by
  line, with a load-bearing leg. Nothing protected or byte-pinned changes. The old entry_sources assertion stays green
  and is explained by the disclosure." -> the route (below).
- X67-25, selected: "Revise all, widen check (Recommended)" -- "gsd-planner fixes B1, B2 and W2-W5. For W1 it widens
  the check to tracked tests/**/*.py so it matches your ruled text, which stays unchanged. Then the plan-checker runs
  again, and I report back before committing." -> the widened `_test_sources()` (top level plus every
  `git ls-files -- "tests/*.py"` path) and the nested-key assert. B2 -> the fifth variant (backticked phrase).
  W5 -> the no-tracking-commit form below.
- D67-08 and R67-08 apply unchanged. The history record, the 3 phase26 goldens, `scripts/preflight.ps1` and the demo3
  design record are untouched.

## The route

**Ruled: X67-24.** The disclosure is appended to the unpinned retirement record, and the new check lives in
`tests/test_v67_repin.py`. The two other routes were not taken because each one changes a protected file:

- Editing `docs/ems_v2/ems_v2_pin_split_record.md` is forbidden by D67-08, by the R67-08 unchanged record and by
  67-12's PROTECTED list.
- Editing `tests/test_run_service_entry_sources.py` would touch a candidate path that the regen harness byte-pins.
  That would need a new ruled ADMISSION_CHAIN row.

`test_the_pin_split_record_states_the_ruled_split` is unchanged and still green (12/12 entry_sources nodes passed).
The disclosure explains why it still requires the line.

**Agent pick (not a ruling), W5 under X67-25:** I made no STATE.md or ROADMAP.md tracking commit and ran no gsd-sdk
`state.*`, `roadmap.*`, `requirements.*` or `phase.*` helper. `git log --format=%H "$PLANS_COMMIT..HEAD"` was exactly
`3490e16fbc...` and `ab47771abd...` at start. It is 4 at this plan's close, once this SUMMARY is committed.

## Pre-registered facts (all held at start; no STOP)

- Ancestry `git rev-list HEAD | grep -cx` printed `1` for PLANS_COMMIT and `1` for P0.
- Retirement record: 3784 B, `fad824b8...e398c1f`, no CR, ends in LF, last commit `2df4ee02fc`.
- `tests/test_v67_repin.py`: 570 lines, `242a81ad...49f153248`.
- `tests/test_run_service_entry_sources.py` `85cdad00...203d9de3a`. `git diff --quiet "$P0"` over it and the
  history record passed. Line 19 of the history record is the `enforced_by` line.
- `suite_shards.json`: `9469 [57, 1534, 1645, 1498, 1305, 3430]`, with `tests/test_v67_repin.py` in shard-6.
- Porcelain 268; origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`.
- Hand-revert sources taken from `git show "$PLAN_BASE:<path>"` before the first write:
  `67-14-retired.before.bytes`, `67-14-repin.before.bytes` and `67-14-shards.before.bytes`. Each was `cmp`-equal to
  its working file. No revert was needed, and no `.67-14.tmp` was left.

## Apply script (`$SCRATCH/67-14-apply.py`, sha256 `d94655b0daf5ac1f10990c85f138c11dea79464b7d12739e39cd4f642b91059d`)

```python
"""67-14 Task 1 (WR67-03, X67-23, X67-24): append the dangling-enforcer disclosure.

Usage: 67-14-apply.py dry|write   (run from the repository root)

Reads 67-14-PLAN.md as bytes, extracts the lines between the fence after the
`#### EXACT retired-append` heading and the next bare fence (the 67-01 block() method), and refuses
(BEFORE_DIFFERS / AFTER_DIFFERS, writing nothing) unless the record has the pre-registered before
digest and old + LF + (LF-joined lines + LF) has the pre-registered after digest, no CR and old as
its prefix. `write` writes a temp file beside the record, then os.replace. Prints LINES <n>,
WROTE <n> <sha256> (write only) and APPLY_OK. Writes nothing else in the repository.
"""

import hashlib
import os
import sys
from pathlib import Path

PLAN = Path(
    ".planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-14-PLAN.md"
)
RECORD = Path("docs/ems_v2/ems_v2_pin_split_retired_record.md")
TMP = Path("docs/ems_v2/ems_v2_pin_split_retired_record.md.67-14.tmp")
HEADING = "#### EXACT retired-append"
BEFORE_LEN = 3784
BEFORE_SHA = "fad824b850ba8c6929347eb5bd751b6ac18af201e1a5271e0c3086a03e398c1f"
AFTER_LEN = 4748
AFTER_SHA = "a583192d4c344a5051435d179db0019de3649a69121de952a67575bdbf98324e"


def block(text, heading):
    lines = text.split("\n")
    assert lines.count(heading) == 1, heading
    i = lines.index(heading) + 1
    while not lines[i].startswith("```"):
        assert lines[i].strip() == "", lines[i]
        i += 1
    assert lines[i].startswith("```"), lines[i]
    out = []
    i += 1
    while lines[i] != "```":
        out.append(lines[i])
        i += 1
    return out


def main(argv):
    (mode,) = argv
    assert mode in ("dry", "write"), mode
    plan = PLAN.read_bytes().decode("utf-8").replace("\r\n", "\n")
    lines = block(plan, HEADING)
    print(f"LINES {len(lines)}")
    old = RECORD.read_bytes()
    if len(old) != BEFORE_LEN or hashlib.sha256(old).hexdigest() != BEFORE_SHA:
        print("BEFORE_DIFFERS")
        return 1
    new = old + b"\n" + ("\n".join(lines) + "\n").encode("utf-8")
    if (
        len(new) != AFTER_LEN
        or hashlib.sha256(new).hexdigest() != AFTER_SHA
        or b"\r" in new
        or not new.startswith(old)
    ):
        print("AFTER_DIFFERS")
        return 1
    if mode == "write":
        TMP.write_bytes(new)
        os.replace(TMP, RECORD)
        back = RECORD.read_bytes()
        assert back == new
        print(f"WROTE {len(back)} {hashlib.sha256(back).hexdigest()}")
    print("APPLY_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

`67-14-dry.txt`: `LINES 11`, `APPLY_OK`. `67-14-write.txt`: `LINES 11`,
`WROTE 4748 a583192d4c344a5051435d179db0019de3649a69121de952a67575bdbf98324e`, `APPLY_OK`. The digest re-extracts as
ruled: 11 lines, 4748 B, `a583192d...324e`. The longest appended line is 98 columns. `RECORD_PREFIX_SAME`.

## § Design names as implemented (tests/test_v67_repin.py, appended after the last test)

- `import re` added to the import block. `re` was not imported before, so this is the one CHANGED key that
  § Design allows, and it is disclosed here.
- Constants: `DELETED_TEST`, `ENFORCED_BY_LINE`, `SUPERSEDING_TEST`, `DISCLOSURE_TEST`, `DANGLING_MARK` with the
  § Design values. Two helper constants were added as well: `REPIN_SOURCE_KEY = "tests/test_v67_repin.py"` and
  `PLANTED_SOURCE_KEY = "tests/fixtures/planted/test_planted.py"`. The messages they build are character-identical
  to the § Design forms.
- `_defines`, `dangling_enforcer_problems`, `_test_sources` (top-level glob plus `git ls-files -z -- "tests/*.py"`,
  with no rglob or os.walk and no new import beyond `re`), and `_dangling_inputs` (the three real inputs).
- `test_the_dangling_enforced_by_line_is_disclosed` and `test_the_dangling_enforced_by_check_is_load_bearing`.

## 67-14-additive.txt (in full)

```
CHANGED <imports>
ADDED DANGLING_MARK
ADDED DELETED_TEST
ADDED DISCLOSURE_TEST
ADDED ENFORCED_BY_LINE
ADDED PLANTED_SOURCE_KEY
ADDED REPIN_SOURCE_KEY
ADDED SUPERSEDING_TEST
ADDED _dangling_inputs
ADDED _defines
ADDED _test_sources
ADDED dangling_enforcer_problems
ADDED test_the_dangling_enforced_by_check_is_load_bearing
ADDED test_the_dangling_enforced_by_line_is_disclosed
IMPORTS_ADDED ['import re']
IMPORTS_REMOVED []
ADDITIVE_OK
```

`67-14-additive.py` (sha256 `f18839133387182432d6a49f3e8e484dd28df001f30b6d44c5e54c4396eda526`) uses the 67-13
method. It allows `<imports>` as the only CHANGED key, and only when the import difference is exactly `import re`
added with nothing removed.

## Load-bearing evidence (RED)

The committed load-bearing test asserts that each of the five planted variants returns exactly one problem. Each
expected list is built from the constants, never from the function under test.

I also ran a separate check, `$SCRATCH/67-14-disarm.py` (sha256
`d1a096136bd404041b3115b8898387269b25365976af4cc471c32c628ea7a070`). It disarms one rule at a time in memory: it
takes the function source with `ast`, replaces one substring (asserted to occur once), and execs the result into the
imported module's namespace only. It then runs the load-bearing test and restores the function. Porcelain
`-uall --ignored` was identical before and after the run (nothing written). `67-14-disarm.txt`:

```
BASELINE PASSED
DISARM 1 defines (nested planted source): AssertionError at line 668: assert dangling_enforcer_problems(planted, history, retired) == [
RESTORED 1 defines (nested planted source): PASSED
DISARM 2 DANGLING_MARK phrase: AssertionError at line 674: assert dangling_enforcer_problems(sources, history, unmarked) == [
RESTORED 2 DANGLING_MARK phrase: PASSED
DISARM 3 history enforced_by line once: AssertionError at line 680: assert dangling_enforcer_problems(sources, no_line, retired) == [
RESTORED 3 history enforced_by line once: PASSED
DISARM 4 superseding test defined: AssertionError at line 690: assert dangling_enforcer_problems(renamed, history, retired) == [
RESTORED 4 superseding test defined: PASSED
DISARM 5 backticked enforced_by phrase: AssertionError at line 697: assert dangling_enforcer_problems(sources, history, unnamed) == [
RESTORED 5 backticked enforced_by phrase: PASSED
DISARM_OK
```

Each disarm fails with a plain AssertionError at its own variant's assert and nowhere else. The ImportError,
NameError and collection-error count is `0` in every pytest output of this plan.

## 67-14-shards-out.txt (in full)

```
SHARD shard-1 57 57
SHARD shard-2 1534 1534
SHARD shard-3 1645 1645
SHARD shard-4 1498 1498
SHARD shard-5 1305 1305
SHARD shard-6 3430 3432
TOTAL 9469 9471
SHARDS_OK
```

`67-14-shards.py` (sha256 `3873c6ca02bbc393671ddf0a903c14f52dc3d5d5c3f45b620c52a617ba4cb822`) is `67-13-shards.py`
with `TARGET = "shard-6"` and its docstring adjusted. The `dry` run (`67-14-shards-dry.txt`) printed the same lines,
ending `SHARDS_DRY_OK`. The file now reads `9471 [57, 1534, 1645, 1498, 1305, 3432]`. Only those two lines changed.

## Run summaries

Every pytest run used `./.venv/Scripts/python.exe` with `run_in_background`, unpiped output and its own exit file.
The process check printed `0` before each one, and only one pytest ran at a time.

| Run | Output | Exit | Summary line |
|-----|--------|------|--------------|
| Touched files, Task 1 | 67-14-touched.txt | `PYTEST_EXIT=0` | `25 passed in 13.83s` (13 repin + 12 entry_sources), FAILED/ERROR 0 |
| Whole-tree collect (R66-E2) | 67-14-collect.txt | `PYTEST_EXIT=0` | `9471 tests collected in 20.85s`; RC_WROTE_NOTHING |
| Harness alone | 67-14-regen.txt | `PYTEST_EXIT=0` | `35 passed in 356.47s (0:05:56)`; `test_the_ruled_bytes_binding_is_load_bearing` PASSED line count `1` |
| Touched files again | 67-14-touched2.txt | `PYTEST_EXIT=0` | `25 passed in 12.25s` |
| Group D (13 files) | 67-14-groupd.txt | `PYTEST_EXIT=0` | `349 passed in 609.06s (0:10:09)`; 67-14-groupd-seconds.txt `610` (under 900) |
| Consumption sweep node | 67-14-sweep.txt | `PYTEST_EXIT=0` | `1 passed in 30.36s` |
| Lint regression | 67-14-lint.txt | `PYTEST_EXIT=0` | `8 passed in 4.87s` |

Group D took 610 s. At 67-12 it took 440 s; the difference is the 67-13 harness tests (the harness alone now takes
about 356 s).

## Lint

`./.venv/Scripts/python.exe -m ruff check tests/test_v67_repin.py` printed `All checks passed!` (exit 0). The
lint regression test gave 8 passed. Lines over 100 columns: `0`. The `monkeypatch` / `inspect` rebinding grep: `0`.
`ruff format --diff` shows 3 hunks, all in pre-existing code at lines 124, 142 and 430. None is in the appended
region, and no formatter was run.

## Delta checks

- `git diff --quiet "$P0"` over the history record, `EMS_2_0_3_PIN_RECORD.md`, the run-service golden, `docs/demo1a`,
  `docs/demo1b`, `docs/demo3`, `tests/fixtures`, `tests/test_run_service_entry_sources.py` and the five 67-WOUT
  records: `PROTECTED_SAME`.
- X67-02: `git diff --name-only HEAD -- src tests schemas docs` prints only `tests/demo3_run_request_draft.py`. That
  is the pre-existing developer path; its porcelain line is unchanged and its sha256 is `124adcc7...2b05`.
- X67-15: I recorded the 3 pre-existing modified `scripts/` paths at start (`67-14-scripts-before.txt`) and again at
  the end (`67-14-scripts-after.txt`). `cmp` gave SCRIPTS_SAME, and the porcelain lines are unchanged:
  - Build-Wave2DPriority2RemainingBacklog.ps1: `e1e108e6267ed69205501a259de4a2e3851c4f146db7ceddd80cf3a208cd4ff4` before and after
  - Protect-HayesVerifyDefaultBranch.ps1: `073dcb9f6988e6d61bde8b516363e213061c7429511d77ec20ca189295ac02e4` before and after
  - build_priority2_remaining_backlog.py: `9702c88fb20cfff0a7d2f564ea5d2dc701859b8452af947c16127ac6495a942a` before and after
- `git status --porcelain` before and after C67-W3: `PORC_SAME` (268 lines). origin/main: `REFS_SAME`
  (`ee9aa255451591e1e64c611b2ffbcb6e60e43ede`, taken with `git rev-parse refs/remotes/origin/main` as § Common
  defines it).
- CHECK66: `PLANS 36` / `PROBLEMS 0`; `--self-test`: `SELF-TEST 58/58`.
- `../ems` count over `67-14-*.py`: `0`.

## Deviations from Plan

None that change scope. Three notes:

1. **Extra helper names.** I added `REPIN_SOURCE_KEY`, `PLANTED_SOURCE_KEY` and `_dangling_inputs` to the § Design
   names. They are additive, and the messages they produce are character-identical to the § Design forms.
2. **Extra RED evidence.** `67-14-disarm.py` is a SCRATCH script that writes nothing in the repository. It is in
   addition to the committed load-bearing test, so the RED evidence covers each rule separately.
3. **Line-length wrap.** `ENFORCED_BY_LINE` is wrapped in parentheses so that its line stays within 100 columns.

## Disclosures

- `test_the_pin_split_record_states_the_ruled_split` still requires the dangling line as written. That is unchanged
  by X67-24, and the record now discloses it. Changing that requirement would be a separate ruling.
- IN67-01..IN67-05 are carried to Phase 69 under X67-23.
- X67-09 did not arise. No demo0 file ran.
- This plan ticked no requirement (DPIN-02 is left to the orchestrator) and wrote no STATE.md or ROADMAP.md.

## Threat Flags

None. The plan adds no new endpoint, auth path, network use or trust-boundary surface. `_test_sources` runs one local
read-only `git ls-files`.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: docs/ems_v2/ems_v2_pin_split_retired_record.md, tests/test_v67_repin.py and tests/suite_shards.json, all in
  C67-W3 `af2d16af38`.
- FOUND: C67-W3 `af2d16af38a7d10c4212795b80a1c9a955e444de` on HEAD.
