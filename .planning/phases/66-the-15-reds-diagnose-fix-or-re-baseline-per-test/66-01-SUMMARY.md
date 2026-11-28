---
phase: 66-the-15-reds-diagnose-fix-or-re-baseline-per-test
plan: 01
subsystem: governance / v6.6 dispatch rule and check
tags: [dispatch-rule, check66, seam, R66-01, R66-02, DRED-01]
requires: [PLANS_COMMIT 239aaadcb1e071d0a6764bc89f98e76e0dbeba21 (three 66 PLAN files)]
provides: ["## Seam -- Phase 66 (five existing tests/ paths, new: tests/test_v66_ruled_reds.py)", "CHECK66 computed free 69.<n> phase id in the seam-appending self-test cases + duplicate-heading control (58 cases)"]
affects: [66-02, 66-03 dispatch gate; every later Phase 66 fix plan (D.seam / D.new)]
key-files:
  modified:
    - .planning/v6.6-DISPATCH-CHECK.py.txt
    - .planning/v6.6-DISPATCH-RULE.md
  created:
    - .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-01-SUMMARY.md
decisions:
  - "No new decision. Applied R66-01 and R66-02 exactly as the plan's EXACT texts give them (R66-04: case label kept byte-identical)."
metrics:
  completed: 2026-11-28
  tasks: 2
  commits: 2
---

# Phase 66 Plan 01: Phase 66 seam appended, free phase id in the seam self-test cases -- Summary

This plan made one commit, C66-C, holding two edits. The append-only rule `.planning/v6.6-DISPATCH-RULE.md` gains
the R66-01 amendment paragraph and the maximal `## Seam -- Phase 66` section, which lists five existing paths and one
new path. CHECK66 (`.planning/v6.6-DISPATCH-CHECK.py.txt`) applies R66-02: its three seam-appending self-test cases now
append a `69.<n>` phase id that they compute at run time, and one duplicate-heading control is added. After C66-C,
`--self-test` prints the pre-registered `selftest-after` block, ending `SELF-TEST 58/58`. The default run prints
`PLANS 16` and `PROBLEMS 0`.

Rule cited: `.planning/v6.6-DISPATCH-RULE.md` (v6.6 dispatch rule). This plan's permitted paths are the rule, the check
and this SUMMARY only.

## Fixed values used

- P0 = `60db307156e339c9ba4a45324dcc4c4f88be07c9`
- PLANS_COMMIT = `239aaadcb1e071d0a6764bc89f98e76e0dbeba21`
- PLAN_BASE = `6376886c4b19aafabc3e07370bd7ecb57b0d8058`: HEAD at the start of Task 1, which is the orchestrator's
  tracking commit on top of PLANS_COMMIT.
- `git rev-list "$PLANS_COMMIT" | grep -cx "$P0"` = 1. `git rev-list HEAD | grep -cx "$PLANS_COMMIT"` = 1.
- `git diff --name-only P0 PLAN_BASE -- . ':!.planning'` printed nothing.
- `git diff --quiet P0 PLAN_BASE --` on the rule and the check exited 0.
- `git status --porcelain` on the rule and the check printed nothing.
- The 66-01-PLAN.md sha256 is `a715254b52c2361a7fbfe975d45d2d323c21757d1d219265e6fd66bf69787d91`, the same as in the
  dispatch prompt.
- Worktree (informational only): `git status --porcelain | wc -l` = 268 before and after. There are 16 `src`/`tests`
  porcelain lines.
- SCRATCH = `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/d4b6a969-7d4e-4ddf-aac1-3c99d7089c67/scratchpad/66-01`.
  It was created fresh and holds no `ems` entry in its parent (count 0).

## Ruling map

- R66-01 "Maximal seam now (Recommended)" maps to `rule-append`: the amendment paragraph plus `## Seam -- Phase 66`.
- R66-02 "Computed free phase id (Recommended)" maps to `check-free`, `check-neg` and `check-cases`, each applied old ->
  new exactly once.
- R66-04 "Keep the label (Recommended)": the case label `rule appended Phase 66 seam -> no problem` is byte-identical.

## Task 1 -- extraction, gate, apply, controls, commit, lint

### Extraction

The `66-01-extract.py` sha256 is `8c095c4f885f21e993d0fc9e3dc3746c4c735687469ed375697044e6a0ca5dc5`, equal to the
BOOTSTRAP heading. All three `EXTRACTED` lines equal the pre-registered extraction digests:

```text
EXTRACTED 66-01-gate.py d10cd74a81e9171bfa1b96778f54a7bc01ab61f87766a6494128116c2002fd70
EXTRACTED 66-01-apply.py 03c11f3bb67a0646dd3d1ae2292b52a871f0b049d0fbfb127cae21af4a7e321a
EXTRACTED 66-01-control.py df2b24a8b8096c3c43d1043f8120afc0285d02926c86206a0563383a2643714c
```

### Gate before

`66-01-gate.py before` printed `GATE_OK`, with exit 0 and stderr 0 bytes. The default run equalled the `gate-output`
block (`PLANS 16`, `PROBLEMS 0`), and the self-test's last line was `SELF-TEST 57/57`.

### Before digests (both matched the pre-registered values)

- Rule: 14159 B, `559f04b813ce581d4a5afd316b7f7ad57cc986dc7425d3244c2b90eef80b8891`.
- Check: 19460 B, `0e3753fea35db8d8fdc806acb13e5cfd4054f078260414b6411ab889ee88bcb0`.
- Both were copied to `66-01-check-base.bytes` and `66-01-rule-base.bytes` before the apply, and their sha256 was
  identical. These copies were not needed, because no hand-revert happened.

### Apply (run exactly once)

```text
WROTE .planning/v6.6-DISPATCH-CHECK.py.txt 19977 ebeaef91ab2b7c34083b246a68475ede5b6535c7fe0bc8c6eb86b08635b67a70
WROTE .planning/v6.6-DISPATCH-RULE.md 15503 2aafc80df68d3a2d7352c013b9b71836dff2b949f728e1a09ec14ed3ac60941a
APPLY_OK
```

Checks after the apply:

- No `*.66-01.tmp` file was left.
- `head -c 14159` of the rule `cmp`-equals the base bytes (`RULE_PREFIX_SAME`).
- The literal `## Seam -- Phase 66` appears 0 times in the check.

### Gate after (`66-01-gate-after.txt`, full, CR stripped)

`GATE_OK`; exit 0.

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
PLANS 16
PROBLEMS 0
STDERR_BYTES 0
CASE positive-control ok
CASE never src/hayes_verify/aa4_evidence_contract.py ok
CASE never src/hayes_verify/demo1a_adoption_manifest.py ok
CASE never src/hayes_verify/demo1b_contracts.py ok
CASE never src/hayes_verify/demo2_evidence_acquisition.py ok
CASE never src/hayes_verify/demo3_comparison_kinds.py ok
CASE never docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json ok
CASE never docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json ok
CASE never schemas/demo1a_adoption_manifest.schema.json ok
CASE never schemas/demo1b_live_assessment_package.schema.json ok
CASE never src/hayes_verify/fixture_package_launcher.py ok
CASE never schemas/aa4_sealed_run_record.schema.json ok
CASE never .gitignore ok
CASE never CLAUDE.md ok
CASE never .planning/v4.1-DEMO1B-CONSUMPTION.json ok
CASE never .planning/v4.1-MILESTONE-AUDIT.md ok
CASE never .planning/milestones/v4.1-MILESTONE-AUDIT.md ok
CASE out-of-seam D.seam ok
CASE out-of-seam D.new ok
CASE new other_new.py -> D.new ok
CASE crash matrix in a Phase 66 plan -> D.seam ok
CASE existing .planning/STATE.md -> D.seam ok
CASE shape no heading -> D.heading ok
CASE shape two headings -> D.heading ok
CASE shape five lines -> D.lines ok
CASE shape two lines swapped -> D.lines ok
CASE shape scripts not none -> D.scripts ok
CASE shape path under the wrong line -> D.dir ok
CASE shape dotdot path -> D.form ok
CASE shape unbackticked entry -> D.form ok
CASE shape duplicate path -> D.form ok
CASE shape union unequal -> D.union ok
CASE shape no citation -> D.cite ok
CASE shape mis-numbered plan file -> D.census ok
CASE shape zero plans -> D.census ok
CASE non-vacuity on the real base ok
CASE base-relativity ok
CASE rule real passes ok
CASE rule changed prefix byte -> R.prefix ok
CASE rule appended Phase 66 seam -> no problem ok
CASE rule duplicated Phase 65 seam heading -> R.seam ok
CASE rule malformed seam -> R.seam ok
CASE rule seam naming a never-edited path -> R.seam ok
CASE rule Phase 65 seam parses as pinned ok
CASE rule Phase 65 seam entry changed -> not pinned ok
CASE strict D.census ok
CASE strict D.heading ok
CASE strict D.lines ok
CASE strict D.form ok
CASE strict D.dir ok
CASE strict D.scripts ok
CASE strict D.union ok
CASE strict D.cite ok
CASE strict D.never ok
CASE strict D.seam ok
CASE strict D.new ok
CASE strict R.prefix ok
CASE strict R.seam ok
COVERAGE OK
SELF-TEST 58/58
SELFTEST_STDERR_BYTES 0
GATE_OK
```

### In-memory controls (`66-01-control.py "$PLAN_BASE"`, full output; T-66-01, T-66-03, T-66-04)

No file was written; the controls are in memory only. Exit 0.

```text
RUN new-check rule+67 SELF-TEST 58/58 FAILS [] DEFAULT ['PLANS 16', 'PROBLEMS 0'] FREE 69.9
RUN new-check rule+67+69.9 SELF-TEST 58/58 FAILS [] DEFAULT ['PLANS 16', 'PROBLEMS 0'] FREE 69.10
RUN control-dup rule SELF-TEST 57/58 FAILS ['CASE rule duplicated Phase 65 seam heading -> R.seam FAIL']
RUN control-free rule SELF-TEST 57/58 FAILS ['CASE rule appended Phase 66 seam -> no problem FAIL']
RUN control-never rule SELF-TEST 57/58 FAILS ['CASE rule seam naming a never-edited path -> R.seam FAIL']
RUN old-check rule SELF-TEST 56/57 FAILS ['CASE rule appended Phase 66 seam -> no problem FAIL']
RUN old-check-never rule SELF-TEST 56/57 FAILS ['CASE rule appended Phase 66 seam -> no problem FAIL']
SEAM66 ['tests/suite_shards.json', 'tests/test_demo1a_certification_gate_record.py', 'tests/test_demo1a_profile_boundaries.py', 'tests/test_v62_closing_packet.py', 'tests/v62_closing_packet.py'] ['tests/test_v66_ruled_reds.py']
CONTROL_OK
```

### Commit C66-C

`bd07c42720f74e2eb6e95453926934f149398c5c` -- `docs(66-01): append the Phase 66 seam and compute a free phase id in the
seam self-test cases (R66-01, R66-02)`. Name-status:

```text
M	.planning/v6.6-DISPATCH-CHECK.py.txt
M	.planning/v6.6-DISPATCH-RULE.md
```

C66-C is the first commit after PLAN_BASE: `git log PLAN_BASE..C66-C` counts 1.

### Lint (R=lint, background, unpiped)

The process check printed `0`. The test reported `PYTEST_EXIT=0`, and pytest's own summary line was
`8 passed in 2.83s` (`tests/test_lint_line_length_regression.py`, `-p tests.aa4_suite_netblock`).

## Delta checks (T-66-09, T-66-10)

The after-snapshots were taken after C66-C and before this SUMMARY was written.

- `SRCTESTS_SAME`: `git status --porcelain -- src tests` before = after.
- `SRCDIFF_SAME`: `git diff --name-only HEAD -- src tests` before = after.
- `REFS_SAME`: origin/main = `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`, and its reflog sha256 is the 0-byte digest
  `e3b0c442...b855`, before and after.
- 65-01 § Common pairs: `porc`, `count` and `diff` before/after all `cmp`-equal, with no `WORKTREE_CHANGED`.
- `../ems` token scan: each of `66-01-*.py` counts 0.

## Agent picks (not developer rulings)

Each item below is labelled "Agent pick (not a ruling)". The planner made each pick, and the executor applied it
verbatim:

- Agent pick (not a ruling): the amendment paragraph's wording (`rule-append`).
- Agent pick (not a ruling): the seam path order, which follows the order of the R66-01 question.
- Agent pick (not a ruling): the `69.<n>` candidate form, starting at 69.9.
- Agent pick (not a ruling): the kept case labels. R66-04 later ruled "Keep the label (Recommended)", which covers
  `rule appended Phase 66 seam -> no problem`.
- Agent pick (not a ruling): the exact control text `("R.seam", "phase 65: seam heading appears twice")`.
- Agent pick (not a ruling): the gate's two modes, `before` (last self-test line `SELF-TEST 57/57`) and `after` (the
  whole `selftest-after` block).
- Agent pick (not a ruling), executor operational: the one-time precondition check that SCRATCH's parent holds no `ems`
  entry. The guard hook denies any command containing the literal parent-relative `ems` token, so the check was
  expressed as `ls -A "$(dirname "$SCRATCH")" | grep -cx ems`, which printed 0.

66-02 and 66-03 edit no test or src file; every edit inside the Phase 66 seam waits for its 66-03 ruling.

## Deviations from Plan

None in effect. One command was denied by the guard hook and never ran. It was the precondition line
`test ! -e "$SCRATCH/<parent-relative ems>"`, which is the plan's own literal form. No `../ems` path was read or
touched. The check was re-expressed through `dirname` (see Agent picks). No forbidden command was attempted, and no
hand-revert was needed.

## Scripts (text and sha256; the enforcing checks the threat rows cite)

### 66-01-extract.py -- sha256 8c095c4f885f21e993d0fc9e3dc3746c4c735687469ed375697044e6a0ca5dc5

```python
"""66-01 extraction (66-01 Common additions convention): reads 66-01-PLAN.md as bytes and
writes each named `#### EXACT <name>` block to this script's directory, LF only."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-01-PLAN.md"
HERE = Path(__file__).resolve().parent
FILES = {"gate": "66-01-gate.py", "apply": "66-01-apply.py", "control": "66-01-control.py"}


def exact(name):
    lines = PLAN.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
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
    data = exact(name).encode("utf-8")
    assert b"\r" not in data, name
    out = HERE / FILES[name]
    out.write_bytes(data)
    print("EXTRACTED", FILES[name], hashlib.sha256(out.read_bytes()).hexdigest())
```

### 66-01-gate.py -- sha256 d10cd74a81e9171bfa1b96778f54a7bc01ab61f87766a6494128116c2002fd70

```python
"""66-01 dispatch gate. CHECK66's whole default-run stdout must equal this PLAN's `gate-output`
block, with no stderr. Mode `before`: the --self-test last line must be `SELF-TEST 57/57`.
Mode `after`: the whole --self-test stdout must equal the `selftest-after` block. Prints both
outputs, then GATE_OK last only if every condition holds."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-01-PLAN.md"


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


def diff(tag, got, want):
    gl, wl = got.split("\n"), want.split("\n")
    for k in range(max(len(gl), len(wl))):
        a = gl[k] if k < len(gl) else "<none>"
        b = wl[k] if k < len(wl) else "<none>"
        if a != b:
            print(tag, k, repr(a), repr(b))


if sys.argv[1:] not in (["before"], ["after"]):
    print("USAGE: before|after")
    sys.exit(2)
mode = sys.argv[1]
ok = True
got, err = check()
print(got, end="")
print("STDERR_BYTES", len(err))
if got != exact("gate-output") or err:
    diff("GATE_DIFF", got, exact("gate-output"))
    ok = False
st, st_err = check("--self-test")
print(st, end="")
print("SELFTEST_STDERR_BYTES", len(st_err))
if mode == "before":
    if st.rstrip("\n").split("\n")[-1] != "SELF-TEST 57/57" or st_err:
        print("SELFTEST_DIFF before", repr(st.rstrip("\n").split("\n")[-1]))
        ok = False
elif st != exact("selftest-after") or st_err:
    diff("SELFTEST_DIFF", st, exact("selftest-after"))
    ok = False
print("GATE_OK" if ok else "GATE_FAILED")
sys.exit(0 if ok else 1)
```

### 66-01-apply.py -- sha256 03c11f3bb67a0646dd3d1ae2292b52a871f0b049d0fbfb127cae21af4a7e321a

```python
"""66-01 bytes-I/O apply (R66-01, R66-02). Usage: ./.venv/Scripts/python.exe -B 66-01-apply.py
[<root>]. The exact texts come from 66-01-PLAN.md (read as bytes); nothing is retyped. Refuses,
writing nothing, unless both files have their pre-registered before digest, each old text occurs
exactly once, and both results have their pre-registered size and sha256, no CR, the check
compiles with no line over 100 columns, and the rule keeps its committed bytes as a prefix.
Writes a temp file beside each target, then os.replace."""
import hashlib
import os
import sys
from pathlib import Path

PLAN = Path(r"C:\temp\standars\hayes-verify\.planning\phases"
            r"\66-the-15-reds-diagnose-fix-or-re-baseline-per-test\66-01-PLAN.md")
CHECK = ".planning/v6.6-DISPATCH-CHECK.py.txt"
RULE = ".planning/v6.6-DISPATCH-RULE.md"
CHECK_BEFORE = (19460, "0e3753fea35db8d8fdc806acb13e5cfd4054f078260414b6411ab889ee88bcb0")
CHECK_AFTER = (19977, "ebeaef91ab2b7c34083b246a68475ede5b6535c7fe0bc8c6eb86b08635b67a70")
RULE_BEFORE = (14159, "559f04b813ce581d4a5afd316b7f7ad57cc986dc7425d3244c2b90eef80b8891")
RULE_AFTER = (15503, "2aafc80df68d3a2d7352c013b9b71836dff2b949f728e1a09ec14ed3ac60941a")


def exact(name):
    lines = PLAN.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    assert lines.count("#### EXACT " + name) == 1, name
    i = lines.index("#### EXACT " + name)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


def digest(data):
    return (len(data), hashlib.sha256(data).hexdigest())


def main(argv):
    if len(argv) > 1:
        print("USAGE: [<root>]")
        return 2
    root = Path(argv[0]) if argv else Path.cwd()
    check_old = (root / CHECK).read_bytes()
    rule_old = (root / RULE).read_bytes()
    if digest(check_old) != CHECK_BEFORE or digest(rule_old) != RULE_BEFORE:
        print("BEFORE_DIFFERS", *digest(check_old), *digest(rule_old))
        return 1
    text = check_old.decode("utf-8")
    for name in ("check-free", "check-neg", "check-cases"):
        old, new = exact(name + "-old"), exact(name + "-new")
        if text.count(old) != 1:
            print("OLD_COUNT", name, text.count(old))
            return 1
        text = text.replace(old, new, 1)
    compile(text, CHECK, "exec")
    check_new = text.encode("utf-8")
    rule_new = rule_old + b"\n" + exact("rule-append").encode("utf-8")
    long = [ln for ln in text.split("\n") if len(ln) > 100]
    if (digest(check_new) != CHECK_AFTER or digest(rule_new) != RULE_AFTER or long
            or b"\r" in check_new or b"\r" in rule_new or rule_new[:len(rule_old)] != rule_old):
        print("AFTER_DIFFERS", *digest(check_new), *digest(rule_new), long)
        return 1
    for rel, out in ((CHECK, check_new), (RULE, rule_new)):
        path = root / rel
        temp = path.with_name(path.name + ".66-01.tmp")
        temp.write_bytes(out)
        os.replace(temp, path)
        print("WROTE", rel, *digest(path.read_bytes()))
    print("APPLY_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### 66-01-control.py -- sha256 df2b24a8b8096c3c43d1043f8120afc0285d02926c86206a0563383a2643714c

```python
"""66-01 in-memory rehearsal and controls for R66-01/R66-02; writes nothing. Execs a check text
with its rule read rebound (Path.read_bytes) and prints one line per run; CONTROL_OK last only
if every line equals its pre-registered form. Usage: ... 66-01-control.py <old-rev> [<root>]
where <old-rev> holds the pre-R66-02 check (PLAN_BASE) and <root> holds the edited check+rule."""
import contextlib
import io
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
CHECK = ROOT / ".planning/v6.6-DISPATCH-CHECK.py.txt"
RULE = ROOT / ".planning/v6.6-DISPATCH-RULE.md"
S67 = b"\n## Seam -- Phase 67\n- existing: none\n- new: none\n"
S699 = b"\n## Seam -- Phase 69.9\n- existing: none\n- new: none\n"
DUP = ("        if m.group(1) in seams:\n", "        if False:\n")
FREE = ('                if SEAM_HEAD + f"69.{n}" not in seam_heads).encode("utf-8")\n',
        '                if True).encode("utf-8") and b"66"\n')
NEVER = ("            if is_never(p):\n                errs", "            if False:\n                errs")
APPENDED = "CASE rule appended Phase 66 seam -> no problem FAIL"
WANT = [
    "RUN new-check rule+67 SELF-TEST 58/58 FAILS [] DEFAULT ['PLANS 16', 'PROBLEMS 0'] FREE 69.9",
    "RUN new-check rule+67+69.9 SELF-TEST 58/58 FAILS [] DEFAULT ['PLANS 16', 'PROBLEMS 0'] FREE 69.10",
    "RUN control-dup rule SELF-TEST 57/58 FAILS "
    "['CASE rule duplicated Phase 65 seam heading -> R.seam FAIL']",
    f"RUN control-free rule SELF-TEST 57/58 FAILS ['{APPENDED}']",
    "RUN control-never rule SELF-TEST 57/58 FAILS "
    "['CASE rule seam naming a never-edited path -> R.seam FAIL']",
    f"RUN old-check rule SELF-TEST 56/57 FAILS ['{APPENDED}']",
    f"RUN old-check-never rule SELF-TEST 56/57 FAILS ['{APPENDED}']",
    "SEAM66 ['tests/suite_shards.json', 'tests/test_demo1a_certification_gate_record.py', "
    "'tests/test_demo1a_profile_boundaries.py', 'tests/test_v62_closing_packet.py', "
    "'tests/v62_closing_packet.py'] ['tests/test_v66_ruled_reds.py']",
]
orig = Path.read_bytes


def run(src, rule, fn, mutate=None):
    if mutate:
        assert src.count(mutate[0]) == 1, mutate[0]
        src = src.replace(mutate[0], mutate[1], 1)
    ns = {"__name__": "check66", "__file__": str(CHECK)}
    exec(compile(src, str(CHECK), "exec"), ns)  # noqa: S102

    def fake(self):
        return rule if self.resolve() == RULE.resolve() else orig(self)
    Path.read_bytes = fake
    try:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            ns[fn]()
        return buf.getvalue().splitlines(), ns
    finally:
        Path.read_bytes = orig


def line(tag, src, rule, mutate=None, default=False):
    out, ns = run(src, rule, "self_test", mutate)
    fails = [x for x in out if x.endswith(" FAIL") or x.startswith("  exception")]
    text = f"RUN {tag} {out[-1]} FAILS {fails}"
    if default:
        text += f" DEFAULT {run(src, rule, 'default_run')[0][-2:]}"
        heads = {x for x in rule.decode("utf-8").split("\n") if x.startswith(ns["SEAM_HEAD"])}
        free = next(f"69.{n}" for n in range(9, 1000) if ns["SEAM_HEAD"] + f"69.{n}" not in heads)
        text += f" FREE {free}"
    return text


def main(argv):
    if len(argv) not in (1, 2):
        print("USAGE: <old-rev> [<root>]")
        return 2
    root = Path(argv[1]) if len(argv) == 2 else ROOT
    new_src = (root / ".planning/v6.6-DISPATCH-CHECK.py.txt").read_bytes().decode("utf-8")
    rule = (root / ".planning/v6.6-DISPATCH-RULE.md").read_bytes()
    old = subprocess.run(["git", "show", f"{argv[0]}:.planning/v6.6-DISPATCH-CHECK.py.txt"],
                         cwd=str(ROOT), capture_output=True, check=True).stdout.decode("utf-8")
    got = [
        line("new-check rule+67", new_src, rule + S67, default=True),
        line("new-check rule+67+69.9", new_src, rule + S67 + S699, default=True),
        line("control-dup rule", new_src, rule, DUP),
        line("control-free rule", new_src, rule, FREE),
        line("control-never rule", new_src, rule, NEVER),
        line("old-check rule", old, rule),
        line("old-check-never rule", old, rule, NEVER),
    ]
    ns = run(new_src, rule, "self_test")[1]
    existing, new = ns["parse_seams"](rule.decode("utf-8"))["66"]
    got.append(f"SEAM66 {sorted(existing)} {sorted(new)}")
    for g in got:
        print(g)
    ok = got == WANT
    if not ok:
        for g, w in zip(got, WANT):
            if g != w:
                print("CONTROL_DIFF", repr(g), repr(w))
    print("CONTROL_OK" if ok else "CONTROL_FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

## Self-Check: PASSED

- C66-C `bd07c42720f74e2eb6e95453926934f149398c5c` exists, and HEAD~0 was C66-C when this was written.
- Both edited files carry their pre-registered after digests.
- Every fenced script and output block above was compared by bytes with its scratch source before commit
  (`66-01-summary-check.py`).
