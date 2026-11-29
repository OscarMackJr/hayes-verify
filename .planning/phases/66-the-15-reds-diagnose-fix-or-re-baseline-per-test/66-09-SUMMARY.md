---
phase: 66-the-15-reds-diagnose-fix-or-re-baseline-per-test
plan: 09
subsystem: tests (ruled-reds gate, suite manifest)
tags: [gap-closure, CR66-01, R66-E7, DRED-01]
requires: [66-07, 66-08]
provides:
  - "ruling_problems reports a missing R66-D13 section as its own problem (no default tuple)"
  - "planted control test_a_missing_r66_d13_section_is_reported"
  - "tests/suite_shards.json shard-6 3419, unsharded_collected 9441"
affects: [tests/test_v66_ruled_reds.py, tests/suite_shards.json]
key-files:
  modified: [tests/test_v66_ruled_reds.py, tests/suite_shards.json]
  created: [.planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-09-SUMMARY.md]
decisions:
  - "R66-E7 applied as ruled (fix + one plant + the two count lines); R66-E8 items untouched"
metrics:
  completed: 2026-11-28
  tasks: 3
  commits: 2
requirements: [DRED-01]
---

# Phase 66 Plan 09: CR66-01 gap closure (R66-E7) Summary

In `tests/test_v66_ruled_reds.py`, `ruling_problems` no longer uses the fail-open
`sections.get("R66-D13", ("", None))` default. A missing R66-D13 section is now reported as
`the rulings record has no section R66-D13`. One planted control proves it: RED against the unfixed
predicate (`1 failed, 14 passed`), GREEN after the fix (`15 passed`). The manifest carries the
measured counts (shard-6 3419, 9441). The fix, the control and the counts land in one commit (C66-H).

Cited rule: `.planning/v6.6-DISPATCH-RULE.md`. It was not edited, and neither were CHECK66 and the
ruled-reds record.

## Fixed values

| Name | Value |
|------|-------|
| P1 | `1902c6b3f0afb89b4bbc872d00c638f04144cbf7` |
| PLANS2 | `e88d3c17efd0f795183d2478fc2bb2483b4e2bf9` |
| P2 | `6db9f71d651dc51dac393db1406794ac0f8b1934` |
| PLANS3 | `0d0bd0d5301def23fea2d1b793a71f08bf0e4d03` |
| P3 | `d797d8a3598ffad5e3db2fa8aa481a726fffa198` |
| PLANS4 | `c8c657831f2f2afa5971f4863a800ccbcfac3649` |
| PLAN_BASE | `c8c657831f2f2afa5971f4863a800ccbcfac3649` (= PLANS4) |
| 66-09-PLAN.md sha256 | `c9acbba450e83a79e52bef16b00db9526e345ccfe766af44107dd1608a850571` (57892 bytes) |
| C66-H | `bc3079a9a2dfa8d9d6acf951bbae82a1252711bb` |

## Preconditions (Task 1 a)

- `git rev-list "$PLANS4" | grep -cx "$P3"` gave 1, and `git rev-list HEAD | grep -cx "$PLANS4"` gave 1.
- `git log --format=%s "$PLANS2..HEAD" -- . ':!.planning'` gave four lines: `fix(66-08):`, `feat(66-06):`,
  `fix(66-05):`, `fix(66-04):`.
- Porcelain count was 268.
- Tree and HEAD sha256 of the test file: `9e9d9e13...7b7c`. Tree and HEAD sha256 of the manifest:
  `053e0e5b...0c16`.
- Ruled-reds record `b4012ba0...ffc1`, rule `69785899...ef52f`, CHECK66 `ebeaef91...7a70`. All matched
  the pre-registered values.

## Extract output

```text
EXTRACTED 66-09-gate.py 1dea12a141174f633a12b1aaadc6e02ee91872300ac51d67d0da64471fe6c3a9
EXTRACTED 66-09-apply.py a98702075ffd4352386a73c3b495dd6e73871a73e4c5010a02569cd0878e8322
EXTRACTED 66-09-count-want.txt 7990783974edfad5680fbceac73ae99f31cfe043e3d6ca060cd773439e241877
EXTRACTED 66-04-judge.py 21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84
EXTRACTED 66-02-shardcount.py cc0e7a9b7b7b40c39dabdef1b53828b5d943927ae3665108a0d243edc4ea6053
EXTRACTED 66-06-set-pre.txt f4f0ff2823021eed60f15dfe400390c591756503ef045500ef0a0861ef08f90c
EXTRACTED 66-06-set-post.txt e3b37bd8c324b3a90aaaa695c57a061b23bd069220a53d783c31db9d6c17a8c2
```

All seven equal the pre-registered digests.

## Gate outputs (Task 1 c, Task 3 a)

The before and after outputs are byte-identical (both files sha256
`22bc38c8b6948756fd628d25eaeffb79ee6c2da4a9a8a216c6f9fe4abf387b07`), so `GATE_SAME` holds. In each,
the first 22 lines are the `gate-output` block's `PLAN ... OK` lines, the last of them
`.../66-09-PLAN.md OK`. Then:

```text
PLANS 22
PROBLEMS 0
STDERR_BYTES 0
SELFTEST_LAST SELF-TEST 58/58
SELFTEST_SHA 7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091
SELFTEST_STDERR_BYTES 0
GATE_OK
```

## Apply outputs

```text
plant:    APPLIED tests/test_v66_ruled_reds.py 0ab9ac72118e6af7baf157668d7c1f883cb2452e3149588909ddbe021cdcf442
          APPLY_OK
fix:      APPLIED tests/test_v66_ruled_reds.py eef16309214d80ab56d9959e831ef10e7ddc37b1dcd8a3d8cd20a936ea19bbff
          APPLY_OK
manifest: APPLIED tests/suite_shards.json 5e6211b025a8be7914ccb1bcc65afefbc5d66e16cc9b2f844da5f7f665731d9d
          APPLY_OK
```

## RED (plant applied, fix not), real tree

- Processes before the run: 0. Exit file: `PYTEST_EXIT=1`.
- 1 `FAILED` line, 14 `PASSED` lines, 0 `ERROR` lines, and 0 lines matching `ImportError|ModuleNotFoundError`.

```text
1 failed, 14 passed in 0.37s
FAILED tests/test_v66_ruled_reds.py::test_a_missing_r66_d13_section_is_reported
E       AssertionError: assert [] == ['the rulings...tion R66-D13']
E         
E         Right contains one more item: 'the rulings record has no section R66-D13'
E         Use -v to get more diff
```

## Lint and length (Task 1 g)

- `ruff check tests/test_v66_ruled_reds.py` (this one file, no `--fix`) printed `All checks passed!` and
  returned `RUFF_EXIT=0`.
- `awk 'length > 100'` found 0 lines.
- 0 occurrences of the default tuple `sections.get("R66-D13", ("", None))` remain.

## Diff since PLAN_BASE (`git diff -U0 PLAN_BASE HEAD`)

```diff
diff --git a/tests/suite_shards.json b/tests/suite_shards.json
index 30170c4882..f490d5380a 100644
--- a/tests/suite_shards.json
+++ b/tests/suite_shards.json
@@ -4 +4 @@
-  "unsharded_collected": 9440,
+  "unsharded_collected": 9441,
@@ -348 +348 @@
-      "collected": 3418,
+      "collected": 3419,
diff --git a/tests/test_v66_ruled_reds.py b/tests/test_v66_ruled_reds.py
index 05fe97fb7e..d95d975702 100644
--- a/tests/test_v66_ruled_reds.py
+++ b/tests/test_v66_ruled_reds.py
@@ -230 +230,4 @@ def ruling_problems(record: dict, rulings_text: str, questions_text: str) -> lis
-        if sections.get("R66-D13", ("", None))[1] != rule["selected_label"]:
+        d13 = sections.get("R66-D13")
+        if d13 is None:
+            problems.append("the rulings record has no section R66-D13")
+        elif d13[1] != rule["selected_label"]:
@@ -433,0 +437,14 @@ def test_the_record_check_is_load_bearing(plant: str) -> None:
+
+
+def test_a_missing_r66_d13_section_is_reported() -> None:
+    """CR66-01 (R66-E7): no R66-D13 section and a null label is a problem, not None == None."""
+    raw = _record_bytes()
+    assert all_problems(raw) == []
+    planted = json.loads(raw.decode("utf-8"))
+    planted["standing_rules"][0]["selected_label"] = None
+    rulings = _text(RULINGS)
+    assert rulings.count("\n## R66-D13 -- ") == 1
+    unruled = rulings.replace("\n## R66-D13 -- ", "\n## X66-D13 -- ")
+    assert "R66-D13" not in ruling_sections(unruled)
+    got = ruling_problems(planted, unruled, _text(QUESTIONS))
+    assert got == ["the rulings record has no section R66-D13"]
```

numstat: `18	1	tests/test_v66_ruled_reds.py` and `2	2	tests/suite_shards.json`.

## File alone, GREEN (Task 1 h)

- Processes before the run: 0. Exit file: `PYTEST_EXIT=0`. Summary line: `15 passed in 0.32s`.
- `PASSED tests/test_v66_ruled_reds.py::test_a_missing_r66_d13_section_is_reported` appears, with 0
  `FAILED`/`ERROR` lines.
- Tree sha256: `eef16309214d80ab56d9959e831ef10e7ddc37b1dcd8a3d8cd20a936ea19bbff`.

## The one whole-tree collect (Task 2 b)

- Processes before the run: 0. Exit file: `PYTEST_EXIT=0`. Summary line: `9441 tests collected in 10.16s`.
- `git status --porcelain -uall --ignored` was equal before and after the collect (`RC_WROTE_NOTHING`).
- 15 `tests/test_v66_ruled_reds.py::` ids. The shardcount output with CR stripped `cmp`-equals
  `66-09-count-want.txt` (`COUNT_REPRODUCED`):

```text
SHARD shard-1 57 recorded 57
SHARD shard-2 1534 recorded 1534
SHARD shard-3 1628 recorded 1628
SHARD shard-4 1498 recorded 1498
SHARD shard-5 1305 recorded 1305
SHARD shard-6 3419 recorded 3419
TOTAL 9441 recorded 9441
COLLECTED_LINE 9441
SHARDCOUNT_OK
```

## set-pre (before C66-H) and set-post (after C66-H)

- **set-pre:** 0 processes before the run, `PYTEST_EXIT=0`, `542 passed in 661.24s (0:11:01)`, 0
  `FAILED`/`ERROR` lines.
- **set-post:** 0 processes before the run, `PYTEST_EXIT=0`, `189 passed in 86.44s (0:01:26)`, 0
  `FAILED`/`ERROR` lines. One line reads
  `PASSED tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned`.
- The new control PASSED in both runs.

The pre-run judge used `--flip` on #13, #14 and #15 plus `--new-file tests/test_v66_ruled_reds.py`. It
printed 0 `DIFF` lines:

```text
SUMMARY 542 passed in 661.24s (0:11:01)
NODES BASE65 527 RUN 542 NEW 15 FLIPS 3 DESELECTED 0
REAL_OK
```

The post-run judge used `--flip` on #13 plus `--new-file tests/test_v66_ruled_reds.py`. It printed 0
`DIFF` lines:

```text
SUMMARY 189 passed in 86.44s (0:01:26)
NODES BASE65 174 RUN 189 NEW 15 FLIPS 1 DESELECTED 0
REAL_OK
```

## Commits

- **C66-H** `bc3079a9a2dfa8d9d6acf951bbae82a1252711bb`: `fix(66-09): report a missing R66-D13 section,
  plant its control, shard-6 3419 / 9441 (DRED-01, R66-E7, CR66-01)`.
  - name-status: `M	tests/suite_shards.json` and `M	tests/test_v66_ruled_reds.py`.
  - HEAD blobs: test `eef16309...bbff`, manifest `5e6211b0...1d9d`.
- **SUMMARY commit**: `docs(66-09): summary` (this file alone).

## Snapshots (Task 3 a)

- All six pairs `cmp` equal (porc, count, diff, srctests, srcdiff, refs), so `SRCTESTS_SAME`,
  `SRCDIFF_SAME` and `REFS_SAME` hold, with no `WORKTREE_CHANGED`. The porcelain count is 268 at start
  and end.
- `grep -c '\.\./ems'` over every `66-09-*.py`, `66-04-judge.py` and `66-02-shardcount.py` in SCRATCH
  prints only `0` (`NO_EMS_TOKEN`).
- 0 leftover `*.66-09.tmp` files.
- The ruled-reds record is still `b4012ba0e3de83a16fed17aeffd8063ba529443dff63fbbd2b52eae4f945ffc1`.
- Observation, not a deviation: the refs snapshot's second line is
  `e3b0c442...b855`, the sha256 of empty input. That is the reflog of `refs/remotes/origin/main` as it
  is on disk, and it is equal before and after.

## Ruling map

- **R66-E7**, Selected: "Gap plan: fix + plant (Recommended)". It was applied as three things:
  - the predicate fix (a missing section is its own problem, no default tuple);
  - the one planted control `test_a_missing_r66_d13_section_is_reported`, shown RED first;
  - the two count lines in `tests/suite_shards.json` (shard-6 3418 -> 3419, `unsharded_collected` 9440 -> 9441).

  The affected targeted set was then re-run. The ruled-reds record was not edited.
- **R66-E8**, Selected: "Carry to Phase 69 (Recommended)". Nothing was touched: no edit for WR66-01..11
  or IN66-01..03. The review's extra CR66-01 suggestions were not applied either: the `isinstance`
  label check, a second `d13_label_differs` plant, and a D13 subject check.
- **R66-D13** (standing rule), followed in form: the count edit is in the same commit as the new node.

## Disclosures

- **66-DIAGNOSIS.md digest is now history.** Its `FIXDIGEST F13a` line keeps the F13a after-digest
  `053e0e5b...0c16`, while the manifest now hashes `5e6211b025a8be7914ccb1bcc65afefbc5d66e16cc9b2f844da5f7f665731d9d`.
  No test reads that digest value (`diagnosis_problems` reads only the fix id), and 66-DIAGNOSIS.md
  was not edited.
- **Git Bash start-up crashes.** Twice, the background launch of the whole-tree collect died at Git
  Bash start-up (exit 5, `add_item ... failed`).
  - Both times the output and exit files were absent and 0 venv python processes were running, so
    nothing ran.
  - The identical command was then launched a third time, and that launch is the one collect
    reported above. This was a relaunch after a no-op crash under the 66-04 § Common additions
    Git Bash rule. It was not a re-run for a different result.
- **Helper scripts not in the plan.** `66-09-wait.py` polls for an exit file, so the executor does not
  sit silent while a background run finishes. `66-09-append.py` appends the script texts below.
  Neither is a test, and neither touches the repository. Both texts are in the appendix.

## Agent picks (each is "Agent pick (not a ruling)")

- **Agent pick (not a ruling):** the control is its own test function rather than a `_PLANTS` entry.
  The `_plant` helper plants record bytes only, and its test checks `all_problems` against the
  committed rulings text, which this branch cannot use.
- **Agent pick (not a ruling):** the heading rename `## X66-D13 -- ` is the way the section is removed.
- **Agent pick (not a ruling):** the problem wording `the rulings record has no section R66-D13`, which
  is the form the row check already uses.
- **Agent pick (not a ruling):** 66-06's set-pre/set-post are reused byte for byte as the affected
  targeted set.
- **Agent pick (not a ruling):** the one read-only whole-tree collect (R66-E2 form) measures the count
  that R66-E7 moves.
- **Agent pick (not a ruling):** the apply and gate scripts are the mechanism (bytes I/O,
  digest-guarded, the fix refused unless the PLANTED digest holds).

## Deviations from Plan

None. The plan was executed exactly as written. The only operational note is the two no-op Git Bash
start-up crashes described under Disclosures. No STOP condition was hit.

## Self-Check: PASSED

- `tests/test_v66_ruled_reds.py` and `tests/suite_shards.json` are at the FIXED and AFTER digests in HEAD.
- C66-H `bc3079a9a2` is in the log.
- 15 nodes collected for the file, and the whole tree collects 9441.

## Appendix: script texts and sha256 (appended from scratch bytes)

### 66-09-extract.py

sha256 `e44a6406f726e2ce1b62ac67b0111aaa327f4d9e179967fb1e1d37a361e385af` (1490 bytes)

~~~~~python
"""66-09 extraction (66-01 Common additions convention): reads the named Phase 66 PLAN files as
bytes and writes each named `#### EXACT <name>` block to this script's directory, LF only."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH66 = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test"
HERE = Path(__file__).resolve().parent
FILES = {
    "gate": ("66-09", "66-09-gate.py"),
    "apply": ("66-09", "66-09-apply.py"),
    "count-want": ("66-09", "66-09-count-want.txt"),
    "judge": ("66-04", "66-04-judge.py"),
    "shardcount": ("66-02", "66-02-shardcount.py"),
    "set-pre": ("66-06", "66-06-set-pre.txt"),
    "set-post": ("66-06", "66-06-set-post.txt"),
}


def exact(plan, name):
    lines = (PH66 / f"{plan}-PLAN.md").read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    assert lines.count("#### EXACT " + name) == 1, name
    i = lines.index("#### EXACT " + name)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


names = sys.argv[1:]
if not names or any(n not in FILES for n in names):
    print("USAGE:", " ".join(FILES))
    sys.exit(2)
for name in names:
    plan, fname = FILES[name]
    data = exact(plan, name).encode("utf-8")
    assert b"\r" not in data, name
    out = HERE / fname
    out.write_bytes(data)
    print("EXTRACTED", fname, hashlib.sha256(out.read_bytes()).hexdigest())
~~~~~

### 66-09-gate.py

sha256 `1dea12a141174f633a12b1aaadc6e02ee91872300ac51d67d0da64471fe6c3a9` (1630 bytes)

~~~~~python
"""66-09 dispatch gate: CHECK66's whole default-run stdout must equal this PLAN's `gate-output`
block and its whole --self-test stdout must have the 66-01 `selftest-after` sha256; no stderr.
Prints both outputs, then GATE_OK last only if both hold."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-09-PLAN.md"
SELFTEST_SHA = "7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091"


def exact(name):
    lines = PLAN.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    assert lines.count("#### EXACT " + name) == 1, name
    i = lines.index("#### EXACT " + name)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


def check(*extra):
    proc = subprocess.run(
        [str(ROOT / ".venv/Scripts/python.exe"), "-B", ".planning/v6.6-DISPATCH-CHECK.py.txt", *extra],
        cwd=str(ROOT), capture_output=True,
    )
    return proc.stdout.decode("utf-8").replace("\r", ""), proc.stderr


got, err = check()
st, st_err = check("--self-test")
print(got, end="")
print("STDERR_BYTES", len(err))
print("SELFTEST_LAST", st.rstrip("\n").split("\n")[-1])
print("SELFTEST_SHA", hashlib.sha256(st.encode("utf-8")).hexdigest())
print("SELFTEST_STDERR_BYTES", len(st_err))
ok = got == exact("gate-output") and not err and not st_err
ok = ok and hashlib.sha256(st.encode("utf-8")).hexdigest() == SELFTEST_SHA
print("GATE_OK" if ok else "GATE_FAILED")
sys.exit(0 if ok else 1)
~~~~~

### 66-09-apply.py

sha256 `a98702075ffd4352386a73c3b495dd6e73871a73e4c5010a02569cd0878e8322` (4526 bytes)

~~~~~python
"""66-09 apply (bytes I/O; R66-E7). The texts are this PLAN's `#### EXACT <key>` blocks, read as
bytes, never retyped. Modes:
  plant <backup>   the test file must have its HEAD digest; `plant-old` (its last line, found
      exactly once) becomes `plant-new`; the result must have the PLANTED digest (the RED state)
  fix              the test file must have the PLANTED digest, so the fix lands only after the
      plant; `fix-old`, found exactly once, becomes `fix-new`; the result must have the FIXED digest
  manifest <backup>   the manifest must have its HEAD digest; manifest-P1 then manifest-P2, each
      old text found exactly once; the result must have the AFTER digest
  restore test|manifest <backup>   the hand-revert path: write <backup> back, check the HEAD digest
Every write goes to a temp file beside the target, then os.replace, only after every check holds.
Prints APPLIED|RESTORED <path> <sha256>, then APPLY_OK|RESTORED_OK last; else *_REFUSED, exit 1."""
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-09-PLAN.md"
TEST = "tests/test_v66_ruled_reds.py"
MANIFEST = "tests/suite_shards.json"
HEAD_TEST = "9e9d9e135d615a89371c653f7733550ea6dfaa29dbf2f25db1cf7e3ca8e87b7c"
PLANTED = "0ab9ac72118e6af7baf157668d7c1f883cb2452e3149588909ddbe021cdcf442"
FIXED = "eef16309214d80ab56d9959e831ef10e7ddc37b1dcd8a3d8cd20a936ea19bbff"
HEAD_MANIFEST = "053e0e5b1b077822a632b566e7f5b246fbeecec5bc6113a5d1412cb2ce2d0c16"
AFTER_MANIFEST = "5e6211b025a8be7914ccb1bcc65afefbc5d66e16cc9b2f844da5f7f665731d9d"
LINES = PLAN.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def exact(name):
    assert LINES.count("#### EXACT " + name) == 1, name
    i = LINES.index("#### EXACT " + name)
    assert LINES[i + 1].startswith("```"), LINES[i + 1]
    j = LINES.index("```", i + 2)
    return ("\n".join(LINES[i + 2:j]) + "\n").encode("utf-8")


def swap(data, key):
    old, new = exact(key + "-old"), exact(key + "-new")
    if data is None or data.count(old) != 1:
        return None
    return data.replace(old, new, 1)


def write(path, data):
    tmp = path.with_name(path.name + ".66-09.tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)
    return sha(path.read_bytes())


def take(rel, before, backup):
    data = (ROOT / rel).read_bytes()
    if sha(data) != before or b"\r" in data:
        print("APPLY_REFUSED before", sha(data))
        return None
    if backup is not None:
        Path(backup).write_bytes(data)
        if Path(backup).read_bytes() != data:
            print("APPLY_REFUSED backup")
            return None
    return data


def finish(rel, out, want):
    if out is None or b"\r" in out or sha(out) != want:
        print("APPLY_REFUSED after", None if out is None else sha(out))
        return 1
    got = write(ROOT / rel, out)
    print("APPLIED", rel, got)
    print("APPLY_OK" if got == want else "APPLY_REFUSED reread")
    return 0 if got == want else 1


def main(argv):
    if len(argv) == 2 and argv[0] == "plant":
        data = take(TEST, HEAD_TEST, argv[1])
        if data is None:
            return 1
        out = swap(data, "plant") if data.endswith(exact("plant-old")) else None
        return finish(TEST, out, PLANTED)
    if argv == ["fix"]:
        data = take(TEST, PLANTED, None)
        if data is None:
            return 1
        return finish(TEST, swap(data, "fix"), FIXED)
    if len(argv) == 2 and argv[0] == "manifest":
        data = take(MANIFEST, HEAD_MANIFEST, argv[1])
        if data is None:
            return 1
        return finish(MANIFEST, swap(swap(data, "manifest-P1"), "manifest-P2"), AFTER_MANIFEST)
    if len(argv) == 3 and argv[0] == "restore" and argv[1] in ("test", "manifest"):
        rel, before = (TEST, HEAD_TEST) if argv[1] == "test" else (MANIFEST, HEAD_MANIFEST)
        data = Path(argv[2]).read_bytes()
        if sha(data) != before:
            print("RESTORE_REFUSED backup is not the before bytes", sha(data))
            return 1
        got = write(ROOT / rel, data)
        print("RESTORED", rel, got)
        print("RESTORED_OK" if got == before else "RESTORE_REFUSED reread")
        return 0 if got == before else 1
    print("USAGE: plant <backup> | fix | manifest <backup> | restore test|manifest <backup>")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
~~~~~

### 66-04-judge.py

sha256 `21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84` (3672 bytes)

~~~~~python
"""66-04 real-tree judge (CLASS65 parse_output / parse_baseline / file_of via exec, never
re-implemented). Compares one real-tree pytest output with BASE65 restricted to the run's files:
  real <files.txt> <run-out> [--flip N]... [--new-node N]... [--new-file F]... [--deselect N]...
Every --flip node is FAILED in BASE65 and PASSED in the run; every run node absent from BASE65 is
a --new-node or lies in a --new-file, and is PASSED; every --deselect node is in BASE65 and absent
from the run; every other BASE65 node of the files has its BASE65 outcome. Prints SUMMARY, one DIFF
line per breach, NODES, then REAL_OK or REAL_DIFFERS last. It rules on nothing."""
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH65 = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
ns = {"__name__": "class65"}
exec(compile((PH65 / "65-WREG-CLASSIFY.py.txt").read_bytes().decode("utf-8"), "class65", "exec"), ns)  # noqa: S102


def main(argv):
    if len(argv) < 3 or argv[0] != "real":
        print("USAGE: real <files.txt> <run-out> [--flip N]... [--new-node N]... [--new-file F]... "
              "[--deselect N]...")
        return 2
    files = {x for x in Path(argv[1]).read_bytes().decode("utf-8").split("\n") if x}
    opts = {"--flip": [], "--new-node": [], "--new-file": [], "--deselect": []}
    rest = argv[3:]
    while rest:
        if rest[0] not in opts or len(rest) < 2:
            print("USAGE: bad option", rest[0])
            return 2
        opts[rest[0]].append(rest[1])
        rest = rest[2:]
    base_all = ns["parse_baseline"]((PH65 / "65-WREG-BASELINE.txt").read_bytes().decode("utf-8"))
    if base_all["problems"]:
        print("BASE65_PROBLEMS", base_all["problems"][:3])
        return 1
    base = {k: str(v) for k, v in base_all["nodes"].items() if ns["file_of"](k) in files}
    p = ns["parse_output"](Path(argv[2]).read_bytes().decode("utf-8", "replace"))
    print("SUMMARY", p["summary"])
    if p["summary"] is None or not ns["counts_agree"](p) or p["timeout"]:
        print("RUN_UNREADABLE")
        return 1
    run = p["nodes"]
    diffs = []
    outside = sorted(k for k in run if ns["file_of"](k) not in files and ns["file_of"](k) not in opts["--new-file"])
    for k in outside:
        diffs.append(f"DIFF outside {k} {run[k]}")
    flips, deselect = set(opts["--flip"]), set(opts["--deselect"])
    for k in sorted(flips):
        if base.get(k) != "FAILED" or run.get(k) != "PASSED":
            diffs.append(f"DIFF flip {k} BASE65 {base.get(k)} RUN {run.get(k)}")
    for k in sorted(deselect):
        if k not in base or k in run:
            diffs.append(f"DIFF deselect {k} BASE65 {base.get(k)} RUN {run.get(k)}")
    new = sorted(k for k in run if k not in base)
    for k in new:
        allowed = k in opts["--new-node"] or ns["file_of"](k) in opts["--new-file"]
        if not allowed or run[k] != "PASSED":
            diffs.append(f"DIFF new {k} {run[k]}")
    for k in sorted(opts["--new-node"]):
        if k not in run:
            diffs.append(f"DIFF new-node-missing {k}")
    for k in sorted(base):
        if k in flips or k in deselect:
            continue
        if k not in run:
            diffs.append(f"DIFF gone {k} {base[k]}")
        elif run[k] != base[k]:
            diffs.append(f"DIFF changed {k} {base[k]} -> {run[k]}")
    for d in diffs:
        print(d)
    print(f"NODES BASE65 {len(base)} RUN {len(run)} NEW {len(new)} FLIPS {len(flips)} DESELECTED {len(deselect)}")
    print("REAL_OK" if not diffs else "REAL_DIFFERS")
    return 0 if not diffs else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
~~~~~

### 66-02-shardcount.py

sha256 `cc0e7a9b7b7b40c39dabdef1b53828b5d943927ae3665108a0d243edc4ea6053` (2103 bytes)

~~~~~python
"""66-02 shard counts from one `pytest --collect-only -q` output and a shard manifest (CLASS65
file_of via exec). Prints SHARD <name> <collected>, TOTAL <n>, UNASSIGNED <file> lines and
SHARDCOUNT_OK last only if every collected node's file is in exactly one shard and pytest's own
`<n> tests collected` line equals the number of node-id lines (R66-E2: a doubled -q or an interrupted
collection prints no node ids and is refused).
Usage: ... 66-02-shardcount.py <collect-out> <suite_shards.json>"""
import json
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH65 = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
ns = {"__name__": "class65"}
exec(compile((PH65 / "65-WREG-CLASSIFY.py.txt").read_bytes().decode("utf-8"), "class65", "exec"), ns)  # noqa: S102
if len(sys.argv) != 3:
    print("USAGE: <collect-out> <suite_shards.json>")
    sys.exit(2)
nodes = [x.strip() for x in Path(sys.argv[1]).read_bytes().decode("utf-8", "replace").replace("\r", "").split("\n")
         if "::" in x and not x.startswith(" ")]
man = json.loads(Path(sys.argv[2]).read_bytes().decode("utf-8"))
owner = {}
for s in man["shards"]:
    for f in s["files"]:
        owner.setdefault(f, []).append(s["name"])
counts = {s["name"]: 0 for s in man["shards"]}
bad = set()
for n in nodes:
    f = ns["file_of"](n)
    if len(owner.get(f, [])) != 1:
        bad.add(f)
        continue
    counts[owner[f][0]] += 1
for s in man["shards"]:
    print("SHARD", s["name"], counts[s["name"]], "recorded", s["collected"])
print("TOTAL", len(nodes), "recorded", man["unsharded_collected"])
for f in sorted(bad):
    print("UNASSIGNED", f)
import re  # noqa: E402
said = re.findall(r"^(\d+) tests? collected", Path(sys.argv[1]).read_bytes().decode("utf-8", "replace")
                  .replace("\r", ""), re.M)
print("COLLECTED_LINE", said[-1] if said else "none")
ok = not bad and bool(said) and int(said[-1]) == len(nodes) and nodes
print("SHARDCOUNT_OK" if ok else ("SHARDCOUNT_UNASSIGNED" if bad else "SHARDCOUNT_NO_COLLECT"))
sys.exit(0 if ok else 1)
~~~~~

### 66-09-wait.py

sha256 `6b407176b6a308be46db831225600f45295d019b598a5facb0b69a6f4108b572` (406 bytes)

~~~~~python
"""Wait (up to argv[2] seconds) for the file argv[1] to exist and be non-empty."""
import sys
import time
from pathlib import Path

p = Path(sys.argv[1])
limit = float(sys.argv[2])
t0 = time.time()
while time.time() - t0 < limit:
    if p.exists() and p.stat().st_size > 0:
        print("READY", p.read_bytes().decode("utf-8").strip())
        sys.exit(0)
    time.sleep(5)
print("NOT_READY")
sys.exit(1)
~~~~~

### 66-09-append.py

sha256 `8e62f0a55634cf1598f9a54892d50d819bafe885d4019ae468ac76ac2e7c200c` (1225 bytes)

~~~~~python
"""66-09 SUMMARY appendix: appends each named scratch script's own bytes and sha256 to the SUMMARY.
Encodes first, writes to a temp file beside the target, then os.replace."""
import hashlib
import os
import sys
from pathlib import Path

SCRATCH = Path(sys.argv[1])
SUMMARY = Path(sys.argv[2])
NAMES = ["66-09-extract.py", "66-09-gate.py", "66-09-apply.py", "66-04-judge.py",
         "66-02-shardcount.py", "66-09-wait.py", "66-09-append.py"]

base = SUMMARY.read_bytes()
assert b"\r" not in base
parts = [base.rstrip(b"\n") + b"\n\n## Appendix: script texts and sha256 (appended from scratch bytes)\n"]
for name in NAMES:
    data = (SCRATCH / name).read_bytes()
    fence = "~" * 5
    assert b"\r" not in data and fence.encode() not in data, name
    digest = hashlib.sha256(data).hexdigest()
    parts.append(f"\n### {name}\n\nsha256 `{digest}` ({len(data)} bytes)\n\n{fence}python\n".encode())
    parts.append(data if data.endswith(b"\n") else data + b"\n")
    parts.append(f"{fence}\n".encode())
    print("APPENDED", name, digest)
out = b"".join(parts)
tmp = SUMMARY.with_name(SUMMARY.name + ".tmp")
tmp.write_bytes(out)
os.replace(tmp, SUMMARY)
print("APPEND_OK", hashlib.sha256(SUMMARY.read_bytes()).hexdigest())
~~~~~
