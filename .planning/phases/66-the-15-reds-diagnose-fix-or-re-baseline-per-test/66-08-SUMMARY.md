---
phase: 66-the-15-reds-diagnose-fix-or-re-baseline-per-test
plan: 08
subsystem: governance
tags: [gap-closure, DRED-01, R66-E6, R66-08, R66-10, WGATE-01, D63-05]
requirements: [DRED-01]
key-files:
  created:
    - .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-08-SUMMARY.md
  modified:
    - .planning/v6.6-DISPATCH-RULE.md
    - tests/test_ems_v2_decision_reader_purity.py
metrics:
  completed: 2026-11-28
  tasks: 3
---

# 66-08 SUMMARY -- reader-namer gate admits the boundaries file (C66-A8, C66-N)

This plan closes the 66-07 STOP that R66-E6 ruled on. It made two commits, in order.

- **C66-A8** (the rule, alone). Under R66-10, `.planning/v6.6-DISPATCH-RULE.md` now names
  `tests/test_ems_v2_decision_reader_purity.py` at the end of the Phase 66 `- existing:` line, edited in place. A dated
  amendment paragraph was added at the end of the file.
- **C66-N** (one path). Under R66-E6, `tests/test_demo1a_profile_boundaries.py` was added first in
  `READER_NAMERS_TESTS`. Under R66-08, the three scanned-count literals went from 6/5/5 to 7/6/6.

The R66-E6 node was RED at HEAD on the pre-registered AssertionError before the edit. After the edit, all 107 set-08
nodes PASSED in the real tree, and the judge read `NODES BASE65 107 RUN 107 NEW 0 FLIPS 2 DESELECTED 0` / `REAL_OK`.
Every pre-registered value matched. No STOP fired.

## Identity

- **Cited rule:** `.planning/v6.6-DISPATCH-RULE.md`.
- **P1:** `1902c6b3f0afb89b4bbc872d00c638f04144cbf7`.
- **PLANS2:** `e88d3c17efd0f795183d2478fc2bb2483b4e2bf9`.
- **P2:** `6db9f71d651dc51dac393db1406794ac0f8b1934`.
- **PLANS3:** `0d0bd0d5301def23fea2d1b793a71f08bf0e4d03`. This is the commit `docs(66): gap plan 66-08 (R66-E6/R66-08)
  and 66-07 amended in place (R66-09)`. Its name-status is `M 66-07-PLAN.md`, `A 66-08-PLAN.md`. See Deviations: the
  dispatch prompt did not state this hash.
- **PLAN_BASE:** `0d0bd0d5301def23fea2d1b793a71f08bf0e4d03` (HEAD at the start of Task 0, equal to PLANS3).
- **66-08-PLAN.md sha256:** `e3478c48cfd1724cdb480d36ffa7985e99cd160a1fe46eddb643b4e38add82d9`.
- **SCRATCH:** `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/80fbdb5a-1b5a-406b-b3e2-dc0c17dd12c2/scratchpad`.
  It is outside the repository, and its parent holds only `scratchpad`, `started` and `tasks`. There is no `ems`
  entry.

### Preconditions (Task 0 (a))

- `git rev-list "$PLANS3" | grep -cx "$P2"` printed 1.
- `git rev-list HEAD | grep -cx "$PLANS3"` printed 1.
- `git rev-list "$PLANS2" | grep -cx "$P1"` printed 1.
- `git rev-list HEAD | grep -cx "$PLANS2"` printed 1.
- `git log --format=%s "$PLANS2..HEAD" -- . ':!.planning'` printed exactly three lines, `feat(66-06):`, `fix(66-05):`
  and `fix(66-04):`.
- The porcelain count was 268.
- **Purity file.** Tree and HEAD sha256 `837c0bb4c9d65506ef571dd421d4bc175288d41d0c582932efca06246a95f8b0`. 19682
  bytes, 466 lines, 0 CR, 0 lines over 100 columns.
- **Rule.** sha256 `2aafc80df68d3a2d7352c013b9b71836dff2b949f728e1a09ec14ed3ac60941a`, 15503 bytes, 0 CR.
- **CHECK66.** sha256 `ebeaef91ab2b7c34083b246a68475ede5b6535c7fe0bc8c6eb86b08635b67a70`.
- **Unchanged by this plan, before and after:**
  - `.planning/v6.6-RULED-REDS.json`: `b4012ba0e3de83a16fed17aeffd8063ba529443dff63fbbd2b52eae4f945ffc1`.
  - `tests/test_demo1a_profile_boundaries.py` (C66-F): `c6650bc76aa8e70cbac6f02cc96703fa2a3b668feeb48ff0981b88efaf9ca4cf`.

## Extract (Task 0 (b))

`66-08-extract.py` sha256 was `c38695e42284afe7cfb06652ecf5d4ef96b2435247ba84f88b597e07c30683b5`, equal to the
BOOTSTRAP heading.

```text
EXTRACTED 66-08-gate.py 51a23bd6f3fd219f49b9dae89d30ea1005e167ca55e84bab02f3b0d0ee579204
EXTRACTED 66-08-apply.py 094ac2623f3d91cf349e47f1ae1905853e0fd5b8107925d222139293673dfa6e
EXTRACTED 66-08-set-08.txt d24b5ed12126f6282705da8d33c6dc22aec4d36bf9547054196dffa512401549
EXTRACTED 66-04-judge.py 21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84
```

All four lines equal the pre-registered digests.

## Gate before (Task 0 (c))

The output has 20 `PLAN ... OK` lines, for 65-01..05, 65.1-01..08 and 66-01..07, equal to the `gate-output-before`
block. They are followed by:

```text
PROBLEM D.seam .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-08-PLAN.md existing tests/test_ems_v2_decision_reader_purity.py is not in the Phase 66 seam
PLANS 21
PROBLEMS 1
STDERR_BYTES 0
SELFTEST_LAST SELF-TEST 58/58
SELFTEST_SHA 7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091
SELFTEST_STDERR_BYTES 0
GATE_OK
```

## Rule apply and C66-A8 (Task 0 (d), (f))

```text
APPLIED .planning/v6.6-DISPATCH-RULE.md 697858992e8a5641765268c58560f6291dede67ceea183a8c2d1a222993ef52f
APPLY_OK
```

- The result is 16404 bytes with 0 CR.
- `cmp -n 15464` against the backup `66-08-rule-before.bytes` found no difference (`PREFIX15464_SAME`).
- No `.66-08.tmp` file was left behind.
- **C66-A8:** `6299ff0662eec263438a48e10e28e0a4ac441cdd`. Its subject is `docs(66-08): Phase 66 seam line names
  tests/test_ems_v2_decision_reader_purity.py in place, with amendment (R66-E6, R66-10)`.

```text
M	.planning/v6.6-DISPATCH-RULE.md
```

The HEAD blob of the rule hashes to `697858992e8a5641765268c58560f6291dede67ceea183a8c2d1a222993ef52f`. CHECK66 is
still `ebeaef91ab2b7c34083b246a68475ede5b6535c7fe0bc8c6eb86b08635b67a70`.

## Gate after (Task 0 (e))

The output has 21 `PLAN ... OK` lines, for 65-01..05, 65.1-01..08 and 66-01..08, equal to the `gate-output-after`
block. They are followed by:

```text
PLANS 21
PROBLEMS 0
STDERR_BYTES 0
SELFTEST_LAST SELF-TEST 58/58
SELFTEST_SHA 7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091
SELFTEST_STDERR_BYTES 0
GATE_OK
```

The gate-after was run before the C66-A8 commit, on the applied tree bytes. Those bytes are what was committed.

## RED at HEAD (Task 1 (a))

- The process check printed `0`.
- The command was `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock
  tests/test_ems_v2_decision_reader_purity.py::test_no_other_test_module_names_the_decision_reader`. It ran unpiped,
  in the foreground, and took seconds.
- It printed `PYTEST_EXIT=1`, with last line `1 failed in 0.43s`. The `ImportError`/`ModuleNotFoundError` count was 0.
- One `E` line holds `extra: tests/test_demo1a_profile_boundaries.py`.

```text
E       AssertionError: ['tests/test_demo1a_profile_boundaries.py', 'tests/test_ems_v2_decision_reader.py', 'tests/test_ems_v2_decision_reader...', 'tests/test_ems_v2_decision_view.py', 'tests/test_ems_v2_run_records.py', 'tests/test_ems_v2_run_records_purity.py']
E       assert ['extra: test...oundaries.py'] == []
E         
E         Left contains one more item: 'extra: tests/test_demo1a_profile_boundaries.py'
E         Use -v to get more diff

tests\test_ems_v2_decision_reader_purity.py:281: AssertionError
FAILED tests/test_ems_v2_decision_reader_purity.py::test_no_other_test_module_names_the_decision_reader
1 failed in 0.43s
```

The planner measured `1 failed in 0.45s`. The plan pins only the prefix `1 failed in `, so the difference in seconds
is not a divergence.

## Purity apply, ruff, length, diff (Task 1 (b))

```text
APPLIED tests/test_ems_v2_decision_reader_purity.py 03b8dff57b4ec5704474447fc24159ae00f1cfa7f90c7942aac59147614a0edc
APPLY_OK
```

- `ruff check tests/test_ems_v2_decision_reader_purity.py` (this one file, no `--fix`) printed `All checks passed!`,
  then `RUFF_EXIT=0`.
- `awk 'length > 100'` printed 0 lines.
- The result is 19729 bytes and 467 lines.
- `git diff -U0 | grep -c '^[-+] '` printed `7`.

```diff
diff --git a/tests/test_ems_v2_decision_reader_purity.py b/tests/test_ems_v2_decision_reader_purity.py
index ba970f0e5e..ed09696940 100644
--- a/tests/test_ems_v2_decision_reader_purity.py
+++ b/tests/test_ems_v2_decision_reader_purity.py
@@ -261,0 +262 @@ READER_NAMERS_TESTS: Final[tuple[str, ...]] = (
+    "tests/test_demo1a_profile_boundaries.py",
@@ -296 +297 @@ def test_the_test_side_not_wired_walk_is_load_bearing(tmp_path: Path) -> None:
-    assert scanned == 6, scanned
+    assert scanned == 7, scanned
@@ -300 +301 @@ def test_the_test_side_not_wired_walk_is_load_bearing(tmp_path: Path) -> None:
-    assert scanned == 5, scanned
+    assert scanned == 6, scanned
@@ -305 +306 @@ def test_the_test_side_not_wired_walk_is_load_bearing(tmp_path: Path) -> None:
-    assert scanned == 5, scanned
+    assert scanned == 6, scanned
```

The diff shows one line inserted (new line 262) and three lines changed (297, 301, 306), as pre-registered.
`dropped = READER_NAMERS_TESTS[2]` and the line-260 comment are unchanged.

## GREEN (Task 1 (c))

- The process check printed `0`.
- set-08 was run in the background, unpiped, with `run_in_background`, over these four files:
  - `tests/test_demo1a_profile_boundaries.py`
  - `tests/test_ems_v2_decision_reader_purity.py`
  - `tests/test_ems_v2_run_records_purity.py`
  - `tests/test_lint_line_length_regression.py`
- It printed `PYTEST_EXIT=0`, with last line `107 passed in 24.47s`.
- There were 0 `FAILED`/`ERROR` lines.
- Both named lines were present (count 2):
  - `PASSED tests/test_ems_v2_decision_reader_purity.py::test_no_other_test_module_names_the_decision_reader`
  - `PASSED tests/test_ems_v2_decision_reader_purity.py::test_the_test_side_not_wired_walk_is_load_bearing`

## Judge (Task 1 (d))

The judge was run as `66-04-judge.py real 66-08-set-08.txt 66-08-p-out.txt`, with
`--flip tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` and
`--flip tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set`.
It exited 0 with no `DIFF` line. Full output, CR stripped:

```text
SUMMARY 107 passed in 24.47s
NODES BASE65 107 RUN 107 NEW 0 FLIPS 2 DESELECTED 0
REAL_OK
```

## C66-N (Task 1 (f))

- **C66-N:** `09c5232e910e890a1b604b24401f281692201d4d`. Its subject is `fix(66-08): admit
  test_demo1a_profile_boundaries to READER_NAMERS_TESTS, scanned pins 7/6/6 (DRED-01, R66-E6, R66-08)`.

```text
M	tests/test_ems_v2_decision_reader_purity.py
```

- The tree and HEAD blobs both hash to `03b8dff57b4ec5704474447fc24159ae00f1cfa7f90c7942aac59147614a0edc`.
- Since PLAN_BASE there is exactly one `fix(66-08):` commit. `git diff --name-only "$PLAN_BASE" HEAD` lists the rule
  and the purity file only.
- Since PLANS2, outside `.planning/`, there are four commits: `fix(66-08):`, `feat(66-06):`, `fix(66-05):`,
  `fix(66-04):`.

## Snapshots (Task 2 (a))

The six `-after` snapshots were taken after C66-N and before this SUMMARY existed. Each `cmp` against its `-before`
pair was equal:

```text
SAME porc
SAME count
SAME diff
SAME srctests
SAME srcdiff
SAME refs
```

- That gives `SRCTESTS_SAME`, `SRCDIFF_SAME` and `REFS_SAME`, with no `WORKTREE_CHANGED`.
- The porcelain count was 268 before and after.
- `grep -c '\.\./ems'` over every `$SCRATCH/66-08-*.py` and `66-04-judge.py` printed only `0` (`NO_EMS_TOKEN`).

## Ruling map (verbatim selections; 66-RULINGS-EXECUTE.md and 66-PLAN-RULINGS.md)

- **R66-E6** "Gap plan: admit the file (Recommended)". It maps to the `READER_NAMERS_TESTS` entry
  `    "tests/test_demo1a_profile_boundaries.py",`, placed first (sorted, new line 262). C66-F and its FIXDIGESTs are
  unchanged. The ruled-reds record is unchanged.
- **R66-08** "Bump literals 7/6/6 (Recommended)". It maps to the three literals at new lines 297, 301 and 306:
  `scanned == 7`, `== 6`, `== 6`. `dropped = READER_NAMERS_TESTS[2]` is unchanged. It now names
  `tests/test_ems_v2_decision_reader_purity.py`, which is still admitted and still planted.
- **R66-10** "In-place line + amendment (Recommended)". It maps to the Phase 66 `- existing:` line gaining
  `` `tests/test_ems_v2_decision_reader_purity.py` `` in place, plus the `## Amendment -- Phase 66 seam line,
  reader-namer gate (developer rulings, 2026-11-28)` paragraph. That change was committed alone (C66-A8), before the
  purity edit.
- R66-09 "Amend in place (Recommended)" and R66-11 "Add line, drop blank 596 (Recommended)" govern the amended
  66-07-PLAN.md, which landed in PLANS3. This plan did not touch them.

**Next.** 66-07 is re-run next, with its compare pre-registration unchanged (R66-E6, R66-09, R66-11).

## Agent picks (not rulings)

- **Agent pick (not a ruling):** set-08's composition. It holds the purity file, its importer
  `test_ems_v2_run_records_purity.py`, the newly admitted boundaries file and the lint gate
  `test_lint_line_length_regression.py`. The planner chose it.
- **Agent pick (not a ruling):** the four-pair split of the purity edit (purity-P1..P4). Each uses two-line contexts so
  that each old text occurs exactly once.
- **Agent pick (not a ruling):** the amendment wording (`rule-amendment` block).
- **Agent pick (not a ruling):** the apply and gate scripts (`66-08-apply.py`, `66-08-gate.py`).

## Deviations from Plan

1. **PLANS3 was not stated in the dispatch prompt.** The plan says its full hash "is stated in the dispatch prompt",
   but the prompt did not state it. The executor took PLANS3 = HEAD at dispatch, `0d0bd0d5301def23fea2d1b793a71f08bf0e4d03`:
   - its subject is `docs(66): gap plan 66-08 ... and 66-07 amended in place`;
   - its name-status is exactly `M 66-07-PLAN.md`, `A 66-08-PLAN.md`;
   - its parent is P2, and `git rev-list "$PLANS3" | grep -cx "$P2"` printed 1.

   Likewise, the PLAN file's sha256 was measured (above), not compared against a dispatch-stated value. The
   orchestrator should confirm both.
2. **Git Bash start-up crashes.** Git Bash crashed at start-up (exit 5, `add_item ... failed`) on four calls in total.
   Nothing ran on any of them. One of them was the gate-before call: `66-08-gate-before.txt` was confirmed absent
   before the identical command was re-run. No PowerShell fallback was needed.
3. **Variables.** They were set by sourcing a scratch file, `$SCRATCH/66-08-vars.sh`, written with the Write tool. It
   is outside the repository.

No STOP fired. No hand-revert was needed, and none was run. No git undo verb was used. STATE.md, ROADMAP.md and
REQUIREMENTS.md were not touched, and no gsd-sdk tracking helper was called.

## Script texts and sha256 (appended from the scratch files' own bytes)

### `66-08-extract.py` sha256 `c38695e42284afe7cfb06652ecf5d4ef96b2435247ba84f88b597e07c30683b5`

```python
"""66-08 extraction (66-01 Common additions convention): reads the named Phase 66 PLAN files as
bytes and writes each named `#### EXACT <name>` block to this script's directory, LF only."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH66 = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test"
HERE = Path(__file__).resolve().parent
FILES = {
    "gate": ("66-08", "66-08-gate.py"),
    "apply": ("66-08", "66-08-apply.py"),
    "set-08": ("66-08", "66-08-set-08.txt"),
    "judge": ("66-04", "66-04-judge.py"),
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
```

### `66-08-gate.py` sha256 `51a23bd6f3fd219f49b9dae89d30ea1005e167ca55e84bab02f3b0d0ee579204`

```python
"""66-08 dispatch gate. Mode before|after: CHECK66's whole default-run stdout must equal this
PLAN's `gate-output-before` or `gate-output-after` block, and its whole --self-test stdout must
have the 66-01 `selftest-after` sha256; no stderr. Prints both, then GATE_OK last only if both hold."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-08-PLAN.md"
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


if sys.argv[1:] not in (["before"], ["after"]):
    print("USAGE: before | after")
    sys.exit(2)
got, err = check()
st, st_err = check("--self-test")
print(got, end="")
print("STDERR_BYTES", len(err))
print("SELFTEST_LAST", st.rstrip("\n").split("\n")[-1])
print("SELFTEST_SHA", hashlib.sha256(st.encode("utf-8")).hexdigest())
print("SELFTEST_STDERR_BYTES", len(st_err))
ok = got == exact("gate-output-" + sys.argv[1]) and not err and not st_err
ok = ok and hashlib.sha256(st.encode("utf-8")).hexdigest() == SELFTEST_SHA
print("GATE_OK" if ok else "GATE_FAILED")
sys.exit(0 if ok else 1)
```

### `66-08-apply.py` sha256 `094ac2623f3d91cf349e47f1ae1905853e0fd5b8107925d222139293673dfa6e`

```python
"""66-08 apply (bytes I/O; R66-10 for the rule, R66-E6 and R66-08 for the purity file). The texts
are this PLAN's `#### EXACT <key>` blocks, read as bytes, never retyped. Modes:
  rule <backup>     the rule must have its BEFORE digest; `seam-line-old` + LF, found exactly once,
      becomes `seam-line-new` + LF, then LF + `rule-amendment` is appended; the bytes before the old
      line's LF must be unchanged and the result must have the AFTER digest
  purity <backup>   the purity file must have its BEFORE digest; purity-P1..P4 are applied in order,
      each old text found exactly once; the result must have the AFTER digest
  restore rule|purity <backup>   the hand-revert path: write <backup> back, check the BEFORE digest
Every write goes to a temp file beside the target, then os.replace, only after every check holds.
Prints APPLIED|RESTORED <path> <sha256>, then APPLY_OK|RESTORED_OK last; else *_REFUSED, exit 1."""
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-08-PLAN.md"
TARGETS = {
    "rule": (".planning/v6.6-DISPATCH-RULE.md",
             "2aafc80df68d3a2d7352c013b9b71836dff2b949f728e1a09ec14ed3ac60941a",
             "697858992e8a5641765268c58560f6291dede67ceea183a8c2d1a222993ef52f"),
    "purity": ("tests/test_ems_v2_decision_reader_purity.py",
               "837c0bb4c9d65506ef571dd421d4bc175288d41d0c582932efca06246a95f8b0",
               "03b8dff57b4ec5704474447fc24159ae00f1cfa7f90c7942aac59147614a0edc"),
}
PREFIX = 11308
LINES = PLAN.read_bytes().decode("utf-8").split("\n")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def exact(name):
    assert LINES.count("#### EXACT " + name) == 1, name
    i = LINES.index("#### EXACT " + name)
    assert LINES[i + 1].startswith("```"), LINES[i + 1]
    j = LINES.index("```", i + 2)
    return ("\n".join(LINES[i + 2:j]) + "\n").encode("utf-8")


def build(kind, data):
    if kind == "rule":
        old, new = exact("seam-line-old"), exact("seam-line-new")
        if data.count(old) != 1:
            return None
        keep = data.index(old) + len(old) - 1
        out = data.replace(old, new, 1) + b"\n" + exact("rule-amendment")
        if out[:keep] != data[:keep] or out[:PREFIX] != data[:PREFIX]:
            return None
        return out
    for k in range(1, 5):
        old, new = exact(f"purity-P{k}-old"), exact(f"purity-P{k}-new")
        if data.count(old) != 1:
            return None
        data = data.replace(old, new, 1)
    return data


def write(path, data):
    tmp = path.with_name(path.name + ".66-08.tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)
    return sha(path.read_bytes())


def main(argv):
    if len(argv) == 2 and argv[0] in TARGETS:
        rel, before, after = TARGETS[argv[0]]
        path, backup = ROOT / rel, Path(argv[1])
        data = path.read_bytes()
        if sha(data) != before or b"\r" in data:
            print("APPLY_REFUSED before", sha(data))
            return 1
        backup.write_bytes(data)
        if backup.read_bytes() != data:
            print("APPLY_REFUSED backup")
            return 1
        out = build(argv[0], data)
        if out is None or b"\r" in out or sha(out) != after:
            print("APPLY_REFUSED after", None if out is None else sha(out))
            return 1
        got = write(path, out)
        print("APPLIED", rel, got)
        print("APPLY_OK" if got == after else "APPLY_REFUSED reread")
        return 0 if got == after else 1
    if len(argv) == 3 and argv[0] == "restore" and argv[1] in TARGETS:
        rel, before, _ = TARGETS[argv[1]]
        data = Path(argv[2]).read_bytes()
        if sha(data) != before:
            print("RESTORE_REFUSED backup is not the before bytes", sha(data))
            return 1
        got = write(ROOT / rel, data)
        print("RESTORED", rel, got)
        print("RESTORED_OK" if got == before else "RESTORE_REFUSED reread")
        return 0 if got == before else 1
    print("USAGE: rule <backup> | purity <backup> | restore rule|purity <backup>")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### `66-04-judge.py` sha256 `21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84`

```python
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
```
