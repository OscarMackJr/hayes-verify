---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 12
subsystem: phase-end targeted compare (SC5, D66-06)
tags: [compare, BASE65, SC5, D66-06, DPIN-01, DPIN-02, DOUT-01, X67-02, X67-08, X67-09, X67-15, X67-20, X67-21, X67-22]
requires: ["C67-A 3f6ced1ebf (the applied outputs)", "67-EXECUTE-RULINGS.md X67-20..22 (d8df04eed0)"]
provides: ["67-COMPARE.md (C67-C 02df8ccf5e): REAL_OK against BASE65, 0 DIFF lines"]
affects: [phase 67 verification]
tech-stack:
  added: []
  patterns: ["serial X67-08 groups merged for a single-output judge", "launch provenance per run", "judge options built only from committed records"]
key-files:
  created:
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-COMPARE.md
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-12-SUMMARY.md
  modified: []
decisions:
  - "No ruling was made by the executor. X67-20, X67-21 and X67-22 are the developer's, recorded verbatim by the orchestrator in 67-EXECUTE-RULINGS.md (d8df04eed0)."
requirements-completed: []
metrics:
  tasks: 2
  files: 2
  completed: 2026-12-01
---

# Phase 67 Plan 12: phase-end targeted compare against BASE65 Summary

Every file of `67-FILESET.txt` (86 files, 3098 nodes) ran at the Phase 67 head and was judged node
by node against BASE65 by the 66-04 judge (sha256
`21a96e1e1880c6fa911f7a9c50a4e6284cbe5e6d2879ca36d9562e4d2c290b84`). The judge printed `REAL_OK`
with 0 `DIFF` lines: `NODES BASE65 3044 RUN 3098 NEW 55 FLIPS 3 DESELECTED 1`. The only red
nodes are the 3 X67-09 environmental demo0 reds, which are FAILED in BASE65 with the same cause.
The protected files are unchanged. The dispatch rule is `.planning/v6.6-DISPATCH-RULE.md`.

The full six-shard suite was not run; it is Phase 69's (D66-06). Requirement boxes for DPIN-01,
DPIN-02 and DOUT-01 are not ticked here. The orchestrator ticks them by hand after verification.

## Commits

| Commit | Kind | Name-status |
|--------|------|-------------|
| `02df8ccf5ea19de1b0b51703bdb6a65c872b70c0` C67-C | executor | `A .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-COMPARE.md` |
| this SUMMARY | executor | `A .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-12-SUMMARY.md` |

Between the dispatch HEAD `d5070d000f` and C67-C, the orchestrator committed one `.planning`-only
record alone: `d8df04eed0644fa695fa8dbd5563d8359674bcaf` (X67-20..22).

## Phase 67 commit map

| Label | Full hash | What |
|-------|-----------|------|
| C67-S | `fad346c69f5b9b9dcf8ef542f69fba9ef8454dfd` | the Phase 67 seam (R67-01, R67-02) |
| C67-PR | `6546d86c1c46f58fdf3b492091d339025b97da0a` | 67-PREREG.md |
| C67-P1 | `fcea6c63c1a0a3e4b00905a68fef79669246de20` | checkpoint 1 packet |
| C67-R1 | `d3d1d04f9a26791035933cd97188b5481006edef` | checkpoint 1 ruling (new profile file) |
| C67-P2 | `6dcb5f39407e0e774b6ef37df6d88e23573c92e4` | checkpoint 2 packet |
| C67-R2 | `e02f8faa8d1616d067b4b0473095ef56eed930fc` | checkpoint 2 ruling (digest) |
| C67-PR2 | `00a70c6c8b37ce4c6fd5b1d84d7262d9d354ae51` | 67-PREREG-2.md |
| C67-U | `7004aa3f614bbba945cb5b05fca7a6fdf2fa3708` | 67-UNCHANGED-RECORD.md (R67-08) |
| C67-P | `321e9d0a4f41c13f6c511d1816d547e8911dfdf1` | the 2.0.3 pin, SVC_EMS_PIN_SUPERSEDED, 2.0.3 profile |
| C67-T | `2df4ee02fc04ecf97077fd3e32cb17fee1e8fe35` | WSPLIT-01 retired, SC3 test |
| C67-G1 | `e677df2293c94e3994b658967c1d1f5d183dade8` | harness generation 2 framework |
| C67-G2 | `5eeb4bdc97671ebb4dfa792db8793cef50841512` | harness generation 2 producers |
| C67-G2b | `17984620d323b8627262bcfa9914049e59733714` | CLEAN_MANIFEST_LENGTH site (X67-11) |
| C67-G2c | `9f90d65d7fd1e684b9e0848ccd3531c5507f6b7b` | ledger :489 site, X13 re-ask binding (X67-17, X67-18) |
| C67-E | `31b95fe8cb31d05b98862a9dd56f8f5b8c2240a0` | edits table and output packet |
| C67-RW | `1a9d415527c6bc4a0aefaa6536a62b26bce2dcf8`, `60875ea618188e4ae033844319de0fe0881fd582`, `39715f21ae23b4a895f99dd799235cae176193c4`, `97d6b90fc74c33be32edf2fcfa466e3ba6daf779` | output rulings, batches 1-4 |
| X13 re-ask record | `91aae00e73af3198803b46c335f00365989ad69c` | 67-WOUT-RULINGS-X13R.md |
| C67-A | `3f6ced1ebf6c2c4a108c3f55741e3b6c43adce53` | the 13 admitted outputs applied by `--apply67` |
| C67-C | `02df8ccf5ea19de1b0b51703bdb6a65c872b70c0` | 67-COMPARE.md |

## Requirement-to-evidence map

| Requirement | Evidence |
|-------------|----------|
| DPIN-01 | the SC1 tests and C67-P `321e9d0a4f`; in the compare, the `[SVC_EMS_PIN_SUPERSEDED]` node and `tests/test_v67_repin.py` (11 nodes) all PASSED |
| DPIN-02 | C67-R1 `d3d1d04f9a`, C67-R2 `e02f8faa8d`, the profile ties, the SC3 test and C67-T `2df4ee02fc`; GONE `test_each_pin_is_checked_in_its_own_place` absent (deselected) |
| DOUT-01 | harness generation 2 (C67-G1, C67-G2, C67-G2b, C67-G2c), C67-E `31b95fe8cb`, C67-RW (4 batches plus the X13 re-ask record), C67-A `3f6ced1ebf`; in the compare, the 12 harness nodes added in Phase 67 all PASSED, and every applied output file kept its BASE65 outcome except as an option names it |

All three close here only as far as fixture tests can show (CLAUDE.md § Scope: no run).

## Compare result

See `67-COMPARE.md` for the full options table (49 options, each with its source), the 35-run table
and the protected checks. In brief:
- **Options**:
  - 1 `--deselect` (the GONE node);
  - 1 `--new-file` (`tests/test_v67_repin.py`);
  - 44 `--new-node`:
    - 1 SUPERSEDED;
    - 6 from 67-08;
    - 1 from 67-09;
    - 5 X67-18 names (from C67-G2c, X67-22);
    - 31 PREREG controls (X67-21);
  - 3 `--flip` (R66-C13..C15, X67-21).
- **Runs**: launch 1 is 26 kept runs; launch 2 is 9 re-runs (X67-20). They were merged into one
  output: 3 failed, 3095 passed, `MERGE_OK`.
- **Judge**: `REAL_OK`; `DIFF` count 0.
- **Protected checks**:
  - `UNCHANGED_SAME`: 8 pairs, at HEAD and in the working tree;
  - `PROTECTED_SAME`;
  - `X67-15_SCRIPTS_SAME`.

## Deviations from Plan (each ruled by the developer; the executor did not rule)

1. **X67-08: serial groups instead of one background pytest.**
   - The plan's single background run, with its 1800 s STOP, was replaced by 35 serial runs in the
     67-11 grouping: a byte copy of `67-11-x08-spec.txt`, `SPEC_EQUALS_FILESET`.
   - Caps were 900 s per group, and 3,600 s for terminal_determinism and the 6 mutation_kills files.
   - The judge reads one output, so the group outputs were merged by `67-12-merge.py` (method
     below), not concatenated.
2. **Merge method.**
   - CLASS65 `parse_output` reads only the outcome lines after the last
     `short test summary info` header, and only the last summary line. A plain concatenation
     therefore shows the judge the last group alone.
   - The merge parses each group alone with CLASS65 and refuses unless it has a summary,
     `counts_agree` holds and there is no TimeoutExpired. It refuses any node appearing in two
     groups.
   - It writes one header, every group's outcome lines verbatim, and one summed summary line.
   - It re-parses the result, and refuses unless the node map equals the disjoint union.
   - The raw byte concatenation is kept as `67-12-run.txt.cat`.
3. **X67-20: the killed launch and the re-run.**
   - In launch 1 (`67-12-x08.sh`), terminal_determinism gave 5 failed / 9 passed. Each failure was a
     child-process start failure: rc 3221225794 = 0xC0000142, or `COMMIT_RESOLUTION_FAILED`.
   - Claude Code then reported the background command stopped for critically low system memory.
   - Under X67-20 the following launch-1 runs are kept. All are green apart from the X67-09 reds,
     and all ran with PROCS 0 and power on:
     - A, B and D;
     - the 23 C files;
     - terminal_gate_no_ruling.
   - Launch 2 (`67-12-x20.sh`) re-ran terminal_determinism alone first (14 passed, 1524 s of
     3,600 s), then terminal_refusals, the 6 M files and the crash matrix. All passed.
   - Before each launch-2 run, FreePhysicalMemory was required to be >= 4 GB; the recorded values
     were 6.7-7.5 GB. The 5 nodes are judged only from launch 2.
4. **The orphaned launch-1 runner and its stop.**
   - The harness reported the launch-1 command as killed. In fact its bash runner kept running after
     my STOP report, finishing terminal_gate_no_ruling (8 passed, PROCS 0, power True, 20:17:51) and
     starting terminal_refusals at 20:17:58.
   - The orchestrator force-stopped the runner and that pytest. Its partial terminal_refusals output
     and power file were moved aside to `.discarded` names and are not used.
   - The launch-1 terminal_gate_no_ruling result is kept under X67-20.
   - Before launch 2, a Windows process query showed no runner bash process (only the query's own
     shell). Launch 2 recorded its own pids (`67-12-x20-pid.txt`: bash 1463, Windows 192924).
     After it finished, `Get-Process -Id 192924` found nothing (`RUNNER2_EXITED`) and no
     `67-12-x*.sh` bash process remained.
5. **X67-21: the judge options.**
   - As planned, the options did not cover two groups of nodes:
     - the 31 `NEW_SINCE_BASE65 CONTROL=PASSED` nodes of 67-PREREG.md § Controls versus BASE65;
     - the 3 BASE65 reds Phase 66 fixed (R66-C13..C15).
   - A read-only rehearsal on 67-11's outputs printed `REAL_DIFFERS` with 34 DIFF lines.
   - Under X67-21, `67-12-options.py` adds:
     - the 31 as `--new-node`, asserting the count is 31 and none is in BASE65;
     - the 3 as `--flip`, taking each node id from its `## R66-C1N -- <node>` heading in
       66-RULINGS-CHECKPOINT.md.
   - For each flip it asserts:
     - the `#1N` citation in the question;
     - a "Fix F..a (Recommended)" selection;
     - the 66-09-SUMMARY.md line "--flip` on #13, #14 and #15";
     - BASE65 FAILED.
6. **X67-22: the source of the 5 X67-18 names.** The names do not appear in the committed
   67-11-SUMMARY.md, which the dispatch had named. They are taken from the `+def` lines that C67-G2c
   `9f90d65d7f` adds to the harness, asserted equal to the 5 dispatched names; the commit removes no
   `def`.
7. **X67-09.** The 3 demo0 reds are FAILED in BASE65 and FAILED here, with the same E lines as 67-11:
   - source_classifier `:1309` `'UNRESOLVED' == 'CANDIDATE'`;
   - summary `:404` and `:409` `['ems_commit'...] == []`.
8. **X67-02.** `git diff --name-only HEAD -- src tests schemas docs` prints only the pre-existing
   ` M tests/demo3_run_request_draft.py`, whose porcelain line is unchanged (PORC_SAME).
9. **X67-15.** The 3 pre-existing modified `scripts/` paths keep their start sha256: `e1e108e6…`,
   `073dcb9f…` and `9702c88f…`.

## Delta checks

| Check | Result |
|-------|--------|
| PORC_SAME | porcelain 268, byte-equal to the 67-12 start snapshot (after C67-C) |
| REFS_SAME | origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` |
| CHECK66 | `PLANS 34` / `PROBLEMS 0` |
| `git diff --name-only HEAD -- src tests schemas docs` | only `tests/demo3_run_request_draft.py` (X67-02) |
| REQUIREMENTS_UNTOUCHED | `git diff --quiet HEAD -- .planning/REQUIREMENTS.md` exits 0 |
| `../ems` scan of the 67-12 scripts | 0 |
| venv python processes | 0 |

No file was written outside `.planning/` and SCRATCH. No git undo verb, ruff, gsd-sdk state, roadmap
or requirements helper, or STATE.md / ROADMAP.md / REQUIREMENTS.md edit was used.

## Scripts (in SCRATCH, prefix `67-12-`; sha256)

| Script | sha256 |
|--------|--------|
| `67-12-extract.py` | `693168e8aad0edc9c7dbf9191a220507219d4f822624fd8e559684bcf6f576e7` |
| `67-12-options.py` | `1cce0f05826139f118d98ec32d57e4295056c30d390314277bfb046b31ffc9e5` |
| `67-12-merge.py` | `a15493a683e2aa101a9bcd3a7e6c37bb375dec3ce9d576de64a45126b2ab7de7` |
| `67-12-x08.sh` | `9e17467ad1dff919a8634bb065d5ad0e01ab0498e4c460dfaf8fbe19fad4aefa` |
| `67-12-x20.sh` | `ce5005bda1832f44dec4d1921fb4ed9df355264e315111c01adade8cd2e9368e` |
| `67-12-final.sh` | `d3c3cd1b74536310354f1eca2b9efae405546db96f6234b509bc16be2410ad0e` |
| `67-12-protect.py` | `3e622f43dc456bcc46cd6f045dfbcee2916854b32620928b8a50f301c869a972` |
| `67-12-specfiles.py` | `f015a8f3e9679bdee6d011567618b5510303b49ca324feaf3e67bd2d224ae94d` |
| `67-12-judgeall.sh` (rehearsal only) | `8d265253b00d4278d6497ddc6281ec7ab09720621e2d56228b4ebc8408e0bded` |
| `67-12-comparecheck.py` | `4359f881c291cb276def686dc33578f83d78349d9b54a210cfa117e5a05bffb4` |

The judge's text is the `#### EXACT judge` block of 66-04-PLAN.md and is not repeated here. The text
of the scripts that determine the result follows.

### 67-12-options.py

```python
"""67-12 judge options, built only from committed records read at HEAD by `git show` (never the
working tree, never a run). Writes $SCRATCH/67-12-options.txt (one token per line) and
$SCRATCH/67-12-options-sources.txt (each option with its source). Run from the repository root.

Sources:
  --deselect   67-PREREG.md `## Expected GONE and NEW`, the GONE bullet
  --new-file   67-PREREG.md `## Expected GONE and NEW`, the NEW bullet (tests/test_v67_repin.py)
  --new-node   67-PREREG.md NEW bullet (the [SVC_EMS_PIN_SUPERSEDED] node);
               67-08-SUMMARY.md `## Disarm legs` table, first column (6 harness nodes);
               67-09-SUMMARY.md `**New node `...`.**` (1 harness node);
               X67-18: the `+def test_...` lines that C67-G2c 9f90d65d7f adds to the harness (5 nodes),
               asserted equal to the five names the dispatch states (source accepted by X67-22);
               X67-21: the 31 NEW_SINCE_BASE65 CONTROL=PASSED nodes of 67-PREREG.md § Controls
  --flip       (X67-21) R66-C13..C15 from 66-RULINGS-CHECKPOINT.md + 66-09-SUMMARY.md, each BASE65 FAILED;
  --flip       each node of 67-PREREG.md `## Controls versus BASE65` with CONTROL=PASSED that BASE65
               (CLASS65 parse_baseline) records FAILED
"""
import re
import subprocess
import sys
from pathlib import Path

SCRATCH = Path(sys.argv[1])
PH67 = ".planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs"
PH65 = ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
HARNESS = "tests/test_ems_v2_output_regen.py"
C67_G2C = "9f90d65d7f1"  # prefix; resolved below
X67_18 = [
    "test_the_reask_record_rules_the_reask_ids",
    "test_the_reask_record_is_refused_unless_well_formed",
    "test_apply67_plans_a_reask_id_only_under_its_reask_record",
    "test_apply67_refuses_a_halting_or_unbound_reask_record",
    "test_the_reask_binding_is_load_bearing",
]


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout.decode("utf-8").replace("\r", "")


def section(text, heading):
    lines = text.split("\n")
    i = lines.index(heading)
    out = []
    for x in lines[i + 1:]:
        if x.startswith("## "):
            break
        out.append(x)
    return "\n".join(out)


opts = []  # (flag, value, source)
prereg = git("show", f"HEAD:{PH67}/67-PREREG.md")
gn = section(prereg, "## Expected GONE and NEW")
gone = re.findall(r"^- GONE: `([^`]+)`", gn, re.M)
assert len(gone) == 1, gone
opts.append(("--deselect", gone[0], "67-PREREG.md ## Expected GONE and NEW (GONE)"))
newb = re.search(r"^- NEW: (.+?)(?=^- |\Z)", gn, re.M | re.S).group(1)
newticks = re.findall(r"`([^`]+)`", newb)
assert newticks == ["tests/test_run_service_request.py::test_each_request_check_is_load_bearing[SVC_EMS_PIN_SUPERSEDED]",
                    "tests/test_v67_repin.py"], newticks
opts.append(("--new-file", newticks[1], "67-PREREG.md ## Expected GONE and NEW (NEW, every node of the file; R67-09)"))
opts.append(("--new-node", newticks[0], "67-PREREG.md ## Expected GONE and NEW (NEW)"))

s08 = section(git("show", f"HEAD:{PH67}/67-08-SUMMARY.md"),
              "## Disarm legs (`67-08-disarm.py`, sha256 `a2f1f5b9319606eca75277efe4597404d40c39990dafc44150c221a98bd2b5c1`)")
n08 = re.findall(r"^\| `(test_[A-Za-z0-9_]+)` \|", s08, re.M)
assert len(n08) == 6, n08
for n in n08:
    opts.append(("--new-node", f"{HARNESS}::{n}", "67-08-SUMMARY.md ## Disarm legs table (6 new harness nodes)"))

n09 = re.findall(r"^- \*\*New node `(test_[A-Za-z0-9_]+)`\.\*\*", git("show", f"HEAD:{PH67}/67-09-SUMMARY.md"), re.M)
assert len(n09) == 1, n09
opts.append(("--new-node", f"{HARNESS}::{n09[0]}", "67-09-SUMMARY.md (1 new node)"))

full = git("rev-parse", "9f90d65d7f").strip()
diff = git("show", "--format=", full, "--", HARNESS)
added = re.findall(r"^\+def (test_[A-Za-z0-9_]+)\(", diff, re.M)
removed = re.findall(r"^-def (test_[A-Za-z0-9_]+)\(", diff, re.M)
assert removed == [], removed
assert sorted(added) == sorted(X67_18), added
for n in added:
    opts.append(("--new-node", f"{HARNESS}::{n}", f"X67-18: +def in C67-G2c {full} (harness)"))

ns = {"__name__": "class65"}
exec(compile(git("show", f"HEAD:{PH65}/65-WREG-CLASSIFY.py.txt"), "class65", "exec"), ns)  # noqa: S102
base = ns["parse_baseline"](git("show", f"HEAD:{PH65}/65-WREG-BASELINE.txt"))
assert not base["problems"], base["problems"][:3]
ctl = section(prereg, "## Controls versus BASE65")
ctl_passed = re.findall(r"CONTROL=PASSED (\S+)", ctl)
flips = [n for n in ctl_passed if base["nodes"].get(n) == "FAILED"]
for n in flips:
    opts.append(("--flip", n, "67-PREREG.md ## Controls versus BASE65 (CONTROL=PASSED, BASE65 FAILED)"))
print("CONTROL_PASSED_LINES", len(ctl_passed), "BASE65_FAILED_AMONG_THEM", len(flips),
      "IN_BASE65_AMONG_THEM", sum(1 for n in ctl_passed if n in base["nodes"]))

# X67-21 (developer ruling, 67-EXECUTE-RULINGS.md, committed d8df04eed0): the 31 NEW_SINCE_BASE65
# CONTROL=PASSED nodes become --new-node, sourced from 67-PREREG.md § Controls versus BASE65.
ctl_new = re.findall(r"^G\d NEW_SINCE_BASE65 CONTROL=PASSED (\S+) -- ", ctl, re.M)
assert len(ctl_new) == 31 == len(ctl_passed) and sorted(ctl_new) == sorted(ctl_passed), (len(ctl_new), len(ctl_passed))
assert not any(n in base["nodes"] for n in ctl_new)
for n in ctl_new:
    opts.append(("--new-node", n, "X67-21: 67-PREREG.md ## Controls versus BASE65 (NEW_SINCE_BASE65 CONTROL=PASSED)"))

# X67-21: the 3 R66-C13..C15 nodes become --flip, sourced from 66-RULINGS-CHECKPOINT.md (heading node
# id, its #NN, Selected "Fix ...") and 66-09-SUMMARY.md ("--flip` on #13, #14 and #15"); each must be
# FAILED in BASE65.
PH66 = ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test"
rc = git("show", f"HEAD:{PH66}/66-RULINGS-CHECKPOINT.md")
s09 = git("show", f"HEAD:{PH66}/66-09-SUMMARY.md")
assert "used `--flip` on #13, #14 and #15" in " ".join(s09.split()), "66-09 flip line"
for num in (13, 14, 15):
    sec = section(rc, next(x for x in rc.split("\n") if x.startswith(f"## R66-C{num} -- ")))
    head = next(x for x in rc.split("\n") if x.startswith(f"## R66-C{num} -- "))
    node = head[len(f"## R66-C{num} -- "):].strip()
    assert f"(66-DIAGNOSIS.md #{num}," in sec, num
    assert re.search(r'^\*\*Selected \(verbatim\):\*\* "Fix F\d+a \(Recommended\)"', sec, re.M), num
    assert base["nodes"].get(node) == "FAILED", (node, base["nodes"].get(node))
    opts.append(("--flip", node, f"X67-21: 66-RULINGS-CHECKPOINT.md ## R66-C{num} (Fix, #{num}) + 66-09-SUMMARY.md "
                                 f"(--flip on #13, #14 and #15); BASE65 FAILED"))

seen = set()
for f, v, _ in opts:
    assert (f, v) not in seen, (f, v)
    seen.add((f, v))
(SCRATCH / "67-12-options.txt").write_bytes("".join(f"{f}\n{v}\n" for f, v, _ in opts).encode("utf-8"))
(SCRATCH / "67-12-options-sources.txt").write_bytes(
    "".join(f"{f} {v} <- {s}\n" for f, v, s in opts).encode("utf-8"))
for f, v, s in opts:
    print(f, v, "<-", s)
print("OPTIONS", len(opts))
```

### 67-12-merge.py

```python
"""67-12 merge (X67-08): the judge reads one pytest output, and CLASS65 parse_output takes only the
outcome lines after the LAST `short test summary info` header and only the LAST summary line, so a
plain concatenation would show the judge the last group alone. This script:
  1. parses each group output alone with CLASS65 parse_output (exec'd, never re-implemented) and
     refuses unless it has a summary, counts_agree holds and no TimeoutExpired;
  2. writes <out>.cat (the raw byte concatenation of the group outputs, in spec order) for the record;
  3. writes <out>: one header, every group's outcome lines after its last header (verbatim, in spec
     order), then one summary line whose counts are the sums of the group summary counts and whose
     seconds are the sum of the group seconds;
  4. re-parses <out> and refuses unless its node map equals the disjoint union of the group node maps
     and counts_agree holds.
Usage: merge.py <out> <group-output>...   Reads CLASS65 from the repository; writes only <out>, <out>.cat.
"""
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH65 = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
ns = {"__name__": "class65"}
exec(compile((PH65 / "65-WREG-CLASSIFY.py.txt").read_bytes().decode("utf-8"), "class65", "exec"), ns)  # noqa: S102

out = Path(sys.argv[1])
inputs = [Path(x) for x in sys.argv[2:]]
assert inputs
union: dict[str, str] = {}
totals: dict[str, int] = {}
secs = 0.0
body_lines: list[str] = []
raw = b""
order = ["failed", "passed", "skipped", "xfailed", "xpassed", "error"]
for f in inputs:
    data = f.read_bytes()
    raw += data
    text = data.decode("utf-8", "replace")
    p = ns["parse_output"](text)
    if p["summary"] is None or not ns["counts_agree"](p) or p["timeout"]:
        print("GROUP_UNREADABLE", f.name, p["summary"])
        sys.exit(1)
    overlap = set(p["nodes"]) & set(union)
    if overlap:
        print("GROUP_OVERLAP", f.name, sorted(overlap)[:3])
        sys.exit(1)
    union.update(p["nodes"])
    for k, v in p["summary_counts"].items():
        totals[k] = totals.get(k, 0) + v
    secs += float(ns["SUMMARY_RE"].match(p["summary"]).group("sec"))
    lines = ns["norm"](text).split("\n")
    start = max(i for i, x in enumerate(lines) if ns["HEADER_RE"].match(x.strip())) + 1
    for x in lines[start:]:
        word, _, rest = x.partition(" ")
        if word in ns["OUTCOMES"] and rest:
            body_lines.append(x)
    print("GROUP", f.name, p["summary"], "NODES", len(p["nodes"]))
items = []
for word in order:
    key = {"failed": "FAILED", "passed": "PASSED", "skipped": "SKIPPED", "xfailed": "XFAIL", "xpassed": "XPASS",
           "error": "ERROR"}[word]
    if totals.get(key):
        items.append(f"{totals[key]} {'errors' if word == 'error' and totals[key] != 1 else word}")
summary = ", ".join(items) + f" in {secs:.2f}s"
merged = "===== short test summary info =====\n" + "\n".join(body_lines) + "\n" + summary + "\n"
out.write_bytes(merged.encode("utf-8"))
Path(str(out) + ".cat").write_bytes(raw)
q = ns["parse_output"](merged)
if q["nodes"] != union or not ns["counts_agree"](q) or q["summary"] != summary or q["timeout"]:
    print("MERGE_MISMATCH", q["summary"], len(q["nodes"]), len(union))
    sys.exit(1)
print("MERGED", len(inputs), "groups", "NODES", len(union), "SUMMARY", summary)
print("MERGE_OK")
```

### 67-12-final.sh

```bash
#!/usr/bin/env bash
# 67-12 final merge + judge (X67-08, X67-20, X67-21, X67-22). For each run of 67-12-x08-spec.txt in
# spec order: launch 2 (67-12-run2-<NAME>.txt, 67-12-x20.sh) if the run is in 67-12-x20-spec.txt,
# else launch 1 (67-12-run-<NAME>.txt, 67-12-x08.sh, kept by X67-20). The launch-1
# terminal_determinism output (5 reds) and the discarded terminal_refusals partial are NOT inputs.
# Writes 67-12-provenance.txt, 67-12-run.txt (merged; raw concatenation in 67-12-run.txt.cat),
# 67-12-judge-out.txt. Reads only the repository.
cd /c/temp/standars/hayes-verify || exit 9
S=C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/e7e42d13-c828-455c-87fc-77b371d941de/scratchpad/ph67
INS=()
: > "$S/67-12-provenance.txt"
while IFS='|' read -r NAME CAP FILES; do
  [ -z "$NAME" ] && continue
  if grep -q "^$NAME|" "$S/67-12-x20-spec.txt"; then F="$S/67-12-run2-$NAME.txt"; L=2; else F="$S/67-12-run-$NAME.txt"; L=1; fi
  [ -f "$F" ] || { echo "MISSING $F" >> "$S/67-12-provenance.txt"; exit 3; }
  echo "launch$L $NAME $(tr -d '\r' < "${F%.txt}-exit.txt" | tr '\n' ' ')$(tail -n 1 "$F" | tr -d '\r')" >> "$S/67-12-provenance.txt"
  INS+=("$F")
done < "$S/67-12-x08-spec.txt"
./.venv/Scripts/python.exe -B "$S/67-12-merge.py" "$S/67-12-run.txt" "${INS[@]}" > "$S/67-12-merge-log.txt" 2>&1
echo "MERGE_EXIT=$?" >> "$S/67-12-merge-log.txt"
mapfile -t OPTS < <(tr -d '\r' < "$S/67-12-options.txt")
./.venv/Scripts/python.exe -B "$S/67-12-judge.py" real "$S/67-12-files.txt" "$S/67-12-run.txt" "${OPTS[@]}" > "$S/67-12-judge-out.txt" 2>&1
echo "JUDGE_EXIT=$?" > "$S/67-12-judge-exit.txt"
```

### 67-12-x20.sh (launch 2)

```bash
#!/usr/bin/env bash
# 67-12 launch 2 under X67-20: re-run terminal_determinism alone (cap 3,600 s), then terminal_refusals,
# the 6 M files and the crash matrix (67-12-x20-spec.txt, lines copied from 67-12-x08-spec.txt with
# their X67-08 caps), serial, one pytest process at a time. Outputs 67-12-run2-<NAME>*.txt.
# Before every run: waits (polling 60 s, logged) until the venv python process count is 0,
# PowerOnline is True and FreePhysicalMemory >= 4 GB (4194304 KB); never starts a run otherwise.
# Writes its own bash pid and Windows pid to 67-12-x20-pid.txt and each pytest's pids to the run's
# -pid.txt, so liveness can be checked from outside. A run over its cap is killed and the runner
# stops (CAP_EXCEEDED). A red run is logged and the runner continues. Reads only the repository.
cd /c/temp/standars/hayes-verify || exit 9
S=C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/e7e42d13-c828-455c-87fc-77b371d941de/scratchpad/ph67
SPEC="$S/67-12-x20-spec.txt"
LOG="$S/67-12-run-log.txt"
echo "BASH_PID=$$ WINPID=$(cat /proc/$$/winpid 2>/dev/null) START=$(date -Is)" > "$S/67-12-x20-pid.txt"
rm -f "$S/67-12-run2-done.txt"
echo "RUNNER2_START $(date -Is) HEAD=$(git rev-parse HEAD) bash_pid=$$ (X67-20 launch 2)" >> "$LOG"
while IFS='|' read -r NAME CAP FILES; do
  [ -z "$NAME" ] && continue
  OUT="$S/67-12-run2-$NAME"
  while :; do
    N=$(ps -W | grep -i venv | grep -ic "pytho[n]")
    P=$(powershell -NoProfile -Command "(Get-CimInstance -Namespace root/wmi -ClassName BatteryStatus | Select-Object -First 1).PowerOnline; (Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory; Get-Date -Format o" | tr -d '\r' | tr '\n' ' ')
    read -r PWR FREEKB _ <<< "$P"
    if [ "$N" = "0" ] && [ "$PWR" = "True" ] && [ "${FREEKB:-0}" -ge 4194304 ]; then break; fi
    echo "$NAME WAIT procs=$N power/freekb/time=$P" >> "$LOG"
    sleep 60
  done
  echo "PROCS_BEFORE=$N POWER=$PWR FREE_PHYSICAL_KB=$FREEKB CAP=$CAP CHECKED=$P" > "$OUT-power.txt"
  T0=$(date +%s)
  ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock $FILES > "$OUT.txt" 2>&1 &
  PID=$!
  WINPID=$(cat /proc/$PID/winpid 2>/dev/null)
  echo "PID=$PID WINPID=$WINPID" > "$OUT-pid.txt"
  KILLED=0
  while kill -0 $PID 2>/dev/null; do
    if [ $(( $(date +%s) - T0 )) -gt "$CAP" ]; then
      taskkill //PID "$WINPID" //T //F > "$OUT-kill.txt" 2>&1
      KILLED=1
      break
    fi
    sleep 5
  done
  wait $PID
  RC=$?
  SECS=$(( $(date +%s) - T0 ))
  echo "PYTEST_EXIT=$RC" > "$OUT-exit.txt"
  echo "SECONDS=$SECS" >> "$OUT-exit.txt"
  echo "run2 $NAME exit=$RC seconds=$SECS cap=$CAP killed=$KILLED freekb=$FREEKB $(tail -n 1 "$OUT.txt" | tr -d '\r')" >> "$LOG"
  if [ "$KILLED" = 1 ]; then echo "CAP_EXCEEDED $NAME" >> "$OUT-exit.txt"; echo STOPPED > "$S/67-12-run2-done.txt"; exit 6; fi
done < "$SPEC"
echo "RUNNER2_DONE $(date -Is)" >> "$LOG"
echo DONE > "$S/67-12-run2-done.txt"
```

Launch 1 (`67-12-x08.sh`) is the same loop over the full `67-12-x08-spec.txt`, writing
`67-12-run-<NAME>*.txt`. It has no memory gate and no pid file: before each run it waits for
PROCS 0 and PowerOnline True only. The extraction (`67-12-extract.py`) is the 66-01 `exact()`
method verbatim. The protected checks (`67-12-protect.py`) are described in 67-COMPARE.md
§ Protected checks.

## Known Stubs

None.

## Self-Check: PASSED

- `67-COMPARE.md` exists, and C67-C `02df8ccf5e` exists in `git log`, adding only that file.
- The judge's sha256 equals the dispatched value. `67-12-judge-out.txt` ends with `REAL_OK` and has
  0 `DIFF` lines.
- `67-12-comparecheck.py` printed `COMPARE_OK`:
  - the 49 option rows equal `67-12-options.txt` in order;
  - the judge output is fenced verbatim;
  - the 35 run rows match the provenance file.
