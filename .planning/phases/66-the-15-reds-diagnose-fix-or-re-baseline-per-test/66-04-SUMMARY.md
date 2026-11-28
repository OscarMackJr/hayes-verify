---
phase: 66-the-15-reds-diagnose-fix-or-re-baseline-per-test
plan: 04
subsystem: governance
tags: [fix, DRED-01, F7a, F8a]
requirements: [DRED-01]
key-files:
  modified:
    - tests/test_demo1a_profile_boundaries.py
  created:
    - .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-04-SUMMARY.md
metrics:
  completed: 2026-11-28
  tasks: 2
---

# 66-04 SUMMARY -- F7a + F8a applied to tests/test_demo1a_profile_boundaries.py (C66-F)

The ruled F7a and F8a texts were applied byte for byte from the 66-DIAGNOSIS.md EXACT pairs. #7 and #8 now pass in
the real tree, and no other node in the file's eight reader files changed its outcome. The commit C66-F contains only
the one test file.

## Identity

- **Cited rule:** `.planning/v6.6-DISPATCH-RULE.md`.
- **P1:** `1902c6b3f0afb89b4bbc872d00c638f04144cbf7`.
- **PLANS2:** `e88d3c17efd0f795183d2478fc2bb2483b4e2bf9`. The dispatch prompt did not state the full hash. The
  executor resolved it with `git rev-parse e88d3c17ef`, the commit whose subject reads "docs(66): post-checkpoint plans
  66-04..07 (PLANS2) ...". This is an agent reading, not a ruling.
- **PLAN_BASE:** `e88d3c17efd0f795183d2478fc2bb2483b4e2bf9` (equal to PLANS2; HEAD at the start of Task 1).
- **66-04-PLAN.md sha256:** `423ec01571c3a97f5553a4e7333415cc8956e2274847e946ac2b8ec10fa47823`.
- **Ancestry:** `git rev-list "$PLANS2" | grep -cx "$P1"` printed 1. `git rev-list HEAD | grep -cx "$PLANS2"` printed 1.
  `git log --format=%s "$PLANS2..HEAD" -- . ':!.planning'` printed nothing.
- **C66-F:** `3d28ed1a43272fa93c92910838545603e48fb1e2`. The subject is `fix(66-04): F7a + F8a in
  test_demo1a_profile_boundaries (DRED-01, R66-C07, R66-C08, R66-P02)`.

## Ruling map (verbatim from 66-RULINGS-CHECKPOINT.md, C66-R `6c05dee9f0187bb039280de67b20c77cc0637ef5`)

- **R66-C07 -> F7a** (`test_the_module_scope_figures_are_the_measured_set`). Selected (verbatim): "Fix F7a (Recommended)".
- **R66-C08 -> F8a** (`test_the_outside_glob_routing_exemptions_are_the_measured_set`). Selected (verbatim): "Fix F8a
  (Recommended)".
- **R66-P02 -> `tests/test_demo1a_profile_boundaries.py`.** Selected (verbatim): "Permit (Recommended)".
- F4a was not applied, and `tests/test_demo1a_certification_gate_record.py` was not edited. No other file was edited.

## Task 1

### Extraction

The BOOTSTRAP block was copied with the Write tool. Its sha256 is
`f83f804a4d17d5c2980d6d0c06efe0cf33e83d739e20415c5005cfb6991ddb6a`, which equals the heading. All four
`EXTRACTED` lines equal the pre-registered digests:

```text
EXTRACTED 66-04-gate.py 82f8f65e8d37d9b72e3adcad7902b05727519cbc39633d71ee87dce9e1d520fb
EXTRACTED 66-04-judge.py 21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84
EXTRACTED 66-04-apply.py 9573974b347579211e6afb826ed778e3b31333fc17e0a5cfba9ffd0122ef5630
EXTRACTED 66-04-set-p.txt d305f84a88e042cfcfc1a3f5bdf96a2e649f6633135930fd0c04c29ca5550683
```

### Gate output

```text
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-01-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-02-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-03-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-04-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-05-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-01-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-02-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-03-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-04-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-05-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-06-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-07-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-08-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-01-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-02-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-03-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-04-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-05-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-06-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-07-PLAN.md OK
PLANS 20
PROBLEMS 0
STDERR_BYTES 0
SELFTEST_LAST SELF-TEST 58/58
SELFTEST_SHA 7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091
SELFTEST_STDERR_BYTES 0
GATE_OK
```

### Before facts (all equal to the pre-registered P1 values)

- sha256 `8722b76c4c9c211ca13511aea5e5a16d446a3e1140cc46d918c85b17f21748d4`, 62912 bytes.
- No CR bytes, 10 lines holding `subprocess`, and 0 lines over 100 columns.

### Apply output

```text
SINGLE F7a tests/test_demo1a_profile_boundaries.py 69141d4f7de7f3aa0448b7ef47fbf962cb0c8e720468ec37a4e4dddc25f796f1
SINGLE F8a tests/test_demo1a_profile_boundaries.py 76db92c65791ef759c0ba3a896e2af9424a4e461fb513b3c48a1b7c47736da55
APPLIED F7a+F8a tests/test_demo1a_profile_boundaries.py c6650bc76aa8e70cbac6f02cc96703fa2a3b668feeb48ff0981b88efaf9ca4cf
APPLY_OK
```

### After facts

- The file is 64289 bytes.
- `ruff check tests/test_demo1a_profile_boundaries.py` printed "All checks passed!" with `RUFF_EXIT=0`.
- 10 lines hold `subprocess` and 0 lines exceed 100 columns.

### Real-tree run R=p (set-p, 8 files)

- **Process check:** 0 (`66-04-p-procs.txt`).
- **Command:** `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <set-p files>`, run in the
  background and unpiped.
- **Exit:** `PYTEST_EXIT=0`.
- **Last line:** `158 passed in 183.97s (0:03:03)`.
- **`FAILED`/`ERROR` lines:** 0.
- **The two nodes:**
  - `PASSED tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`
  - `PASSED tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set`

### Judge output (full, CR stripped)

```text
SUMMARY 158 passed in 183.97s (0:03:03)
NODES BASE65 158 RUN 158 NEW 0 FLIPS 2 DESELECTED 0
REAL_OK
```

### C66-F

- `git show --name-status --format= HEAD` printed exactly `M	tests/test_demo1a_profile_boundaries.py`.
- `git show HEAD:tests/test_demo1a_profile_boundaries.py | sha256sum` gave
  `c6650bc76aa8e70cbac6f02cc96703fa2a3b668feeb48ff0981b88efaf9ca4cf`. The tree file gives the same value (COMBINED).
- Since PLAN_BASE there is exactly 1 `fix(66-04):` commit.

## Task 2: snapshots and delta checks

- **Snapshot pairs (`-before` / `-after`):** all six `cmp` equal (porc, count, diff, srctests, srcdiff, refs).
  - That gives `SRCTESTS_SAME`, `SRCDIFF_SAME` and `REFS_SAME`, with no `WORKTREE_CHANGED`.
  - Porcelain count: 268 before and 268 after. There are 16 src/tests lines, and 292 lines with `-uall`.
- **`NO_EMS_TOKEN`:** `grep -c '\.\./ems'` printed 0 for every `66-04-*.py` in SCRATCH: extract, gate, judge, apply and
  append.
- **Paths changed outside `.planning/`:** `git diff --name-only "$PLAN_BASE" HEAD -- . ':!.planning'` printed only
  `tests/test_demo1a_profile_boundaries.py`.
- **Tracking files:** `.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` were not touched. No
  `state.*`, `roadmap.*`, `requirements.*` or `phase.*` helper was called.

## Agent picks (not rulings)

- Agent pick (not a ruling): the apply and judge scripts are used exactly as the plan's EXACT blocks give them.
- Agent pick (not a ruling): set-p is the plan's 8-file composition. It is the 66-02 set P, every reader of the file,
  plus the lint gate.
- Agent pick (not a ruling): the sibling-clone reading of 66-04 § Common additions. Existing tests in set-p (for
  example `tests/test_demo3_fixture_run_launcher.py`) read the sibling clone read-only, as every suite run does. No
  command named it or ran in it.
- Agent pick (not a ruling): the PLANS2 full hash was resolved from the abbreviated id `e88d3c17ef`.
- Agent pick (not a ruling): the helper scripts `66-04-env.sh` and `66-04-snap.sh` set the variables and take the
  snapshots. `66-04-append.py` appended the script texts below from their own bytes. All three are in SCRATCH, outside
  the repository.

## Deviations from Plan

None. Every pre-registered figure, digest and output matched, so no STOP was raised and nothing was reverted.

## Scripts (appended from their own bytes)

### 66-04-extract.py

sha256 `f83f804a4d17d5c2980d6d0c06efe0cf33e83d739e20415c5005cfb6991ddb6a`, 1332 bytes.

````python
"""66-04 extraction (66-01 Common additions convention): reads the named Phase 66 PLAN files as
bytes and writes each named `#### EXACT <name>` block to this script's directory, LF only."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH66 = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test"
HERE = Path(__file__).resolve().parent
FILES = {
    "gate": ("66-04", "66-04-gate.py"),
    "judge": ("66-04", "66-04-judge.py"),
    "apply": ("66-04", "66-04-apply.py"),
    "set-p": ("66-04", "66-04-set-p.txt"),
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
````

### 66-04-gate.py

sha256 `82f8f65e8d37d9b72e3adcad7902b05727519cbc39633d71ee87dce9e1d520fb`, 1630 bytes.

````python
"""66-04 dispatch gate: CHECK66's whole default-run stdout must equal this PLAN's `gate-output`
block and its whole --self-test stdout must have the 66-01 `selftest-after` sha256; no stderr.
Prints both outputs, then GATE_OK last only if both hold."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-04-PLAN.md"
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
````

### 66-04-judge.py

sha256 `21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84`, 3672 bytes.

````python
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
````

### 66-04-apply.py

sha256 `9573974b347579211e6afb826ed778e3b31333fc17e0a5cfba9ffd0122ef5630`, 5006 bytes.

````python
"""66-04 fix apply (bytes I/O; R66-P01..P04 permit exactly these texts). The old/new pairs are the
`#### EXACT <key>-old` / `-new` blocks of 66-DIAGNOSIS.md (read as bytes, never retyped) and the
digests its `## Machine-read values` block holds (FIXDIGEST, COMBINED). Modes:
  apply <ids joined by +> <path> <backup>   check the file's sha256 is the FIXDIGEST before value,
      copy its bytes to <backup>, check each id alone gives its FIXDIGEST after value (in memory,
      SINGLE lines), apply the ids' pairs in order (each old exactly once), write, re-read and
      check the after value (FIXDIGEST after; COMBINED for F7a+F8a); APPLY_OK
  restore <backup> <path>                   the hand-revert path: write <backup>'s bytes back and
      check they equal the FIXDIGEST before value; RESTORED_OK
Prints APPLIED <ids> <path> <sha256> or RESTORED <path> <sha256>, then the *_OK line last."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
DIAG = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-DIAGNOSIS.md"
KEYS = {
    ("F7a", "tests/test_demo1a_profile_boundaries.py"): ("F7a-P1", "F7a-P2"),
    ("F8a", "tests/test_demo1a_profile_boundaries.py"): ("F8a-P1", "F8a-P2", "F8a-P3"),
    ("F13a", "tests/suite_shards.json"): tuple(f"F13a-S{k}" for k in range(1, 8)),
    ("F14a", "tests/test_v62_closing_packet.py"): ("F14a-T1",),
    ("F14a", "tests/v62_closing_packet.py"): ("F14a-M1",),
}
LINES = DIAG.read_bytes().decode("utf-8").split("\n")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def exact(name):
    assert LINES.count("#### EXACT " + name) == 1, name
    i = LINES.index("#### EXACT " + name)
    assert LINES[i + 1].startswith("```"), LINES[i + 1]
    j = LINES.index("```", i + 2)
    return ("\n".join(LINES[i + 2:j]) + "\n").encode("utf-8")


def pairs(data, keys):
    """`data` with each key's old text replaced by its new text, or None if an old text is not
    found exactly once."""
    for key in keys:
        old, new = exact(key + "-old"), exact(key + "-new")
        if data.count(old) != 1:
            return None
        data = data.replace(old, new, 1)
    return data


def machine():
    i = LINES.index("## Machine-read values")
    j = LINES.index("```", i + 3)
    digests, combined = {}, {}
    for line in LINES[i + 3:j]:
        parts = line.split(" ")
        if parts[0] == "FIXDIGEST":
            digests[(parts[1], parts[2])] = (parts[3], parts[4])
        elif parts[0] == "COMBINED":
            combined[(parts[1], parts[2])] = parts[3]
    return digests, combined


def main(argv):
    digests, combined = machine()
    if len(argv) == 4 and argv[0] == "apply":
        ids, rel, backup = argv[1].split("+"), argv[2], Path(argv[3])
        if any((fid, rel) not in KEYS for fid in ids):
            print("APPLY_REFUSED unknown fix id or path", argv[1], rel)
            return 1
        before = {digests[(fid, rel)][0] for fid in ids}
        want = digests[(ids[0], rel)][1] if len(ids) == 1 else combined.get(("+".join(ids), rel))
        path = ROOT / rel
        data = path.read_bytes()
        if len(before) != 1 or sha(data) not in before or want is None:
            print("APPLY_REFUSED before", sha(data), sorted(before), want)
            return 1
        backup.write_bytes(data)
        if backup.read_bytes() != data:
            print("APPLY_REFUSED backup")
            return 1
        for fid in ids:
            single = pairs(data, KEYS[(fid, rel)])
            if single is None or sha(single) != digests[(fid, rel)][1]:
                print("APPLY_REFUSED single", fid, None if single is None else sha(single))
                return 1
            print("SINGLE", fid, rel, sha(single))
        for fid in ids:
            data = pairs(data, KEYS[(fid, rel)])
            if data is None:
                print("APPLY_REFUSED old count", fid)
                return 1
        if sha(data) != want or b"\r" in data:
            print("APPLY_REFUSED after", sha(data), want)
            return 1
        path.write_bytes(data)
        got = sha(path.read_bytes())
        print("APPLIED", "+".join(ids), rel, got)
        print("APPLY_OK" if got == want else "APPLY_REFUSED reread")
        return 0 if got == want else 1
    if len(argv) == 3 and argv[0] == "restore":
        data, rel = Path(argv[1]).read_bytes(), argv[2]
        befores = {b for (fid, p), (b, a) in digests.items() if p == rel}
        if sha(data) not in befores:
            print("RESTORE_REFUSED backup is not the before bytes", sha(data))
            return 1
        (ROOT / rel).write_bytes(data)
        got = sha((ROOT / rel).read_bytes())
        print("RESTORED", rel, got)
        print("RESTORED_OK" if got in befores else "RESTORE_REFUSED reread")
        return 0 if got in befores else 1
    print("USAGE: apply <ids> <path> <backup> | restore <backup> <path>")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````
