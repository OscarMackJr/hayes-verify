---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 09
subsystem: governance (WREG-01 full governed suite run and per-test rulings)
tags: [full-suite, WREG-01, D64-11, D64-13, D64-14, checkpoint]
requires: [64-08]
provides: [64-WREG-EXPECTED.txt, 64-WREG-CLASSIFY.py.txt, 64-RUN-RECORD.md, 64-WREG-RESULT.md, 64-WREG-RULINGS.md]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-EXPECTED.txt
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-CLASSIFY.py.txt
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-RUN-RECORD.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-RESULT.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-RULINGS.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-09-SUMMARY.md
  modified: []
requirements: [WREG-01]
completed: 2026-11-25
---

# Phase 64 Plan 09: full governed suite, classification, per-test rulings -- Summary

The full governed suite ran once, at frozen commit F `2fa5dfca9df35b5c127096916c26a86df8adbafd`: six shards, plus clean
D64-13 re-runs of shards 1 and 3. The pre-registered classifier read FINDINGS 11. The developer ruled all 11 nodes per
test, "Accept the new outcome" for each. `SETS_EQUAL`, with 0 `Not ruled.`.

## Dispatch, delegation and session rulings

- Orchestrator plan, governed by `.planning/v6.5-DISPATCH-RULE.md`.
- PLAN_BASE: `1cb66aedb3a080931ca9c1d016c0dc3d9cffdfb2`
- P0: `065d493be482a22c505c8203153b5ad3bcedc119`
- **Task 1 was delegated** to a gsd-executor by developer ruling, asked through the orchestrator's own AskUserQuestion
  on 2026-11-24.
  - Question as asked: "Plan 64-09 is an orchestrator plan. Its Task 1 writes 64-WREG-EXPECTED.txt and the classifier
    64-WREG-CLASSIFY.py.txt: about 11 sub-rules, each with a strict in-memory mutant, plus control-crlf and a
    self-test, then commits both alone (EV64-K) before shard 1. Should Task 1 be delegated to an executor? Either
    way the six shards, the Kernel-Power reads, the records (Tasks 2-3) and every per-test question (Task 4) stay
    with me in this session."
  - Option selected (verbatim): "Delegate Task 1 (Recommended)"
  - The orchestrator re-ran the self-test itself before shard 1: `SELF-TEST 24/24`, CSELF_EXIT 0.
- During Task 2 prep the developer wrote "continue unattended". The run proceeded without pausing between steps. Every
  Task 4 question was still asked; nothing was auto-approved.

## Task 1 -- EV64-K `2fa5dfca9df35b5c127096916c26a86df8adbafd` (the two files alone)

- Expected-set counts: CARRIED 0, KEEPOLD 2, ACCEPTED 92, NAMED 37, PRIOR 4, ASK_IF_RED 4, P55_FAILED 9, P55_FILE 279.
- The classifier has 17 sub-rules. The real baseline parses to 98 files and 3373 nodes (A 1797, B 425, C 1151).
- The executor's deviations, disclosed and fail-closed:
  - Phase 63's 18 NAMED lines were added to NAMED.
  - P55 data lines were added.
  - `CLASS.absent` and `CLASS.summary_count` were added.
  - `prior_green`: a PRIOR node that is green is a finding.
  - `no_baseline_other`: a SKIPPED, XFAIL or XPASS node with no baseline is a finding.

## Task 2 -- the run (`64-RUN-RECORD.md`)

| Shard | Summary line | Kernel-Power 506/507 | Re-run (D64-13) |
|---|---|---|---|
| 1 | 57 passed in 498.66s | 1 (507) | 57 passed in 453.54s, clean |
| 2 | 2 failed, 1532 passed in 1636.72s | 0 | -- |
| 3 | 7 failed, 1615 passed in 2797.00s | 5 | 7 failed, 1615 passed in 2826.95s, clean, same reds |
| 4 | 1498 passed in 1444.37s | 0 | -- |
| 5 | 3 failed, 1302 passed in 1055.23s | 0 | -- |
| 6 | 3 failed, 3367 passed, 1 skipped in 2314.96s | 0 | -- |

- Collection check at F: `whole 9387 shards [57, 1534, 1622, 1498, 1305, 3371]`, `PROBLEMS 0`.
- Re-run check: `RERUN SELF-TEST 3/3`, `RERUN_OK`, `SHARD3_SECONDS 2826.95`.
- `FROZEN_HEAD_OK`, and porcelain stayed at 268 before every launch.

## Task 3 -- EV64-E `3905c43e15e747a7bdb744b73ed48fd138e9a919` (the two records alone)

- Classes: `CARRIED=0 KEEPOLD=2 ACCEPTED=92 NAMED=37 PRIOR=4 ASK_IF_RED=4 BASELINED=3267 NO_BASELINE_PASS=5973
  NO_BASELINE_RED=7 NO_BASELINE_OTHER=1`; `FINDINGS 11`.
- D64-11:
  - F3/F4 (`tests/test_demo0_terminal_determinism.py`, 2 nodes) are PASSED, so they are info only.
  - The demo1a profile-boundaries pair is still red: two findings, carrying their history.
- WREG-PIN: commit form exit 0; worktree form exit 0.
- `tests/test_run_service_pins.py`: 9 PASSED.
- CHECK64 `--end HEAD`: PROBLEMS 0.

## Task 4 -- checkpoint:human-verify (blocking), ruled by the developer, 2026-11-25

Rulings commits (EV64-Q), each listing only `64-WREG-RULINGS.md`:
- `150eec8b07`: batch 1, F01-F04.
- `901b09c6ef`: batch 2, F05-F08.
- `2a9ca29744`: batch 3, F09-F11, the re-asked nodes.

In batch 1 the multi-select questions F02, F03 and F04 came back with only one node's pair answered. As R64-07
requires, the other node of each got no ruling line and was asked again, single-select, in batch 3. No answer was
mapped.

| Node | Outcome | Ruling (verbatim) | Question |
|---|---|---|---|
| tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest | FAILED | "Accept the new outcome" | F01 |
| tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces | FAILED | "Accept: test_each_golden_replays" | F02 |
| tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify | FAILED | "Accept the new outcome" | F09 |
| tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set | FAILED | "Accept: module_scope_figures" | F03 |
| tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set | FAILED | "Accept the new outcome" | F10 |
| tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record | FAILED | "Accept: no_reflog_identity" | F04 |
| tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim | FAILED | "Accept the new outcome" | F11 |
| tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch | FAILED | "Accept the new outcome" | F05 |
| tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build | FAILED | "Accept the new outcome" | F06 |
| tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed | SKIPPED | "Accept the new outcome" | F07 |
| tests/test_run_service_entry_sources.py::test_the_pin_split_record_names_both_pin_checks | PASSED | "Accept the new outcome" | F08 |

- Task 4 verify: `FINDING_NODES 11 RULED_NODES 11 NONODE 0`, `SETS_EQUAL [] []`, 0 `Not ruled.`.
- Every rulings commit lists one path.

## Not ruled here (carried by name to the milestone audit, no agent decision)

- N07's miscite-sealing question (64-06 SUMMARY).
- The accepted demo1a reds have environmental causes in this tree, recorded as facts, not ruled as causes: the
  gitignored `evidence/demo1a_runs`, the origin/main reflog, and the untracked Wave 2D files. Accepting their
  outcomes does not rule on those conditions.

## Enforcing scratch scripts (64-01 § Common)

`$SCRATCH/64-09-rerun-check.py`, sha256 `c44cc74badb24f547de9d6520047d7b940abe4be3681c649bbdac5749dc3953d`:

```python
"""Scratch (64-09 Task 2, orchestrator): D64-13 re-run completeness check over the six shard outputs.

For n = 1..6 it reads 64-09-kp-<n>.txt (an event = an `Id : 506` or `Id : 507` line), 64-09-shard-<n>.txt (CR
stripped; `TimeoutExpired` anywhere; pytest's final summary line) and, when present, 64-09-shard-<n>-rerun.txt and
64-09-kp-<n>-rerun.txt. Prints NEEDS_RERUN / RERUN_MISSING / RERUN_UNCLEAN lines, SHARD3_SECONDS, and last RERUN_OK
only if no needed re-run is missing (an UNCLEAN re-run is not missing).

Usage: ./.venv/Scripts/python.exe -B <this> <scratch dir>     |     ./.venv/Scripts/python.exe -B <this> --self-test
"""

import re
import sys
import tempfile
from pathlib import Path

SUMMARY_RE = re.compile(r"^=* ?(\d+ (passed|failed|error|errors|skipped|deselected|xfailed|xpassed|warnings?)"
                        r"(, )?)+.* in ([0-9.]+)s( \(\d+:\d\d:\d\d\))? ?=*$")
EVENT_RE = re.compile(r"^Id\s*:\s*(506|507)\s*$", re.M)


def read(p: Path) -> str | None:
    return p.read_bytes().decode("utf-8", errors="replace").replace("\r", "") if p.exists() else None


def summary_seconds(text: str | None) -> float | None:
    if text is None:
        return None
    lines = [x.strip() for x in text.split("\n") if x.strip()]
    if not lines:
        return None
    m = SUMMARY_RE.match(lines[-1])
    return float(m.group(4)) if m else None


def reasons_of(out: str | None, kp: str | None) -> list[str]:
    r = []
    if kp is not None and EVENT_RE.search(kp):
        r.append("kernel-power-506/507")
    if kp is None:
        r.append("no-kernel-power-read")
    if out is None:
        r.append("no-output")
    else:
        if "TimeoutExpired" in out:
            r.append("TimeoutExpired")
        if summary_seconds(out) is None:
            r.append("no-summary-line")
    return r


def check(d: Path) -> list[str]:
    lines = []
    missing = False
    for n in range(1, 7):
        out = read(d / f"64-09-shard-{n}.txt")
        kp = read(d / f"64-09-kp-{n}.txt")
        need = reasons_of(out, kp)
        if not need:
            continue
        lines.append(f"NEEDS_RERUN shard-{n} {' '.join(need)}")
        rout = read(d / f"64-09-shard-{n}-rerun.txt")
        rkp = read(d / f"64-09-kp-{n}-rerun.txt")
        if rout is None or summary_seconds(rout) is None:
            lines.append(f"RERUN_MISSING shard-{n}")
            missing = True
            continue
        unclean = [x for x in reasons_of(rout, rkp) if x != "no-summary-line"]
        if unclean:
            lines.append(f"RERUN_UNCLEAN shard-{n} {' '.join(unclean)}")
    s3 = read(d / "64-09-shard-3-rerun.txt")
    s3s = summary_seconds(s3) if s3 is not None else None
    if s3s is None:
        s3s = summary_seconds(read(d / "64-09-shard-3.txt"))
    lines.append(f"SHARD3_SECONDS {s3s}")
    lines.append("RERUN_MISSING_PRESENT" if missing else "RERUN_OK")
    return lines


def self_test() -> int:
    ok = 0
    good = "PASSED tests/test_x.py::test_a\n= 1 passed in 12.50s =\n"
    kp_clean = ""
    kp_event = "TimeCreated : 11/24/2026 10:00:00 PM\nId          : 507\nMessage     : leaving standby\n"
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        for n in range(1, 7):
            (d / f"64-09-shard-{n}.txt").write_bytes(good.replace("\n", "\r\n").encode())
            (d / f"64-09-kp-{n}.txt").write_bytes(kp_clean.encode())
        (d / "64-09-kp-2.txt").write_bytes(kp_event.encode())
        r = check(d)
        if "RERUN_MISSING shard-2" in r and r[-1] == "RERUN_MISSING_PRESENT":
            ok += 1
        print("case event-no-rerun:", r)
        (d / "64-09-shard-2-rerun.txt").write_bytes(good.encode())
        (d / "64-09-kp-2-rerun.txt").write_bytes(kp_clean.encode())
        r = check(d)
        if r[-1] == "RERUN_OK" and not any(x.startswith("RERUN_UNCLEAN") for x in r):
            ok += 1
        print("case event-clean-rerun:", r)
        (d / "64-09-kp-2-rerun.txt").write_bytes(kp_event.replace("507", "506").encode())
        r = check(d)
        if "RERUN_UNCLEAN shard-2 kernel-power-506/507" in r and r[-1] == "RERUN_OK":
            ok += 1
        print("case event-unclean-rerun:", r)
    print(f"RERUN SELF-TEST {ok}/3")
    return 0 if ok == 3 else 1


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        sys.exit(self_test())
    res = check(Path(sys.argv[1]))
    print("\n".join(res))
    sys.exit(0 if res[-1] == "RERUN_OK" else 1)
```

`$SCRATCH/64-09-records.py`, sha256 `e2f7e8b900f6d1f90229bb1bb7d4742e9d89354ac2f309f86d089b8f3bb94413`:

```python
"""Scratch (64-09 Task 3, orchestrator): write 64-RUN-RECORD.md and 64-WREG-RESULT.md from the run's own files
(nothing retyped), and the Task 4 question payloads into $SCRATCH/64-09-questions.json.

Run from the repository root: ./.venv/Scripts/python.exe -B <this file>
"""

import json
import re
import subprocess
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
S = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
PH64 = ROOT / ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"


def rd(p: Path) -> str:
    return p.read_bytes().decode("utf-8", "replace").replace("\r", "")


def last_line(t: str) -> str:
    return [x.strip() for x in t.split("\n") if x.strip()][-1]


def seconds(t: str) -> str:
    m = re.search(r" in ([0-9.]+)s", last_line(t))
    return m.group(1) if m else "none"


def kp_events(t: str) -> list[str]:
    ids = re.findall(r"^Id\s*:\s*(\d+)", t, re.M)
    times = re.findall(r"^TimeCreated\s*:\s*(.+)$", t, re.M)
    return [f"{i} at {tm.strip()} (local)" for i, tm in zip(ids, times)]


win = rd(S / "64-09-windows.txt").strip().split("\n")
F = [x for x in win if x.startswith("F ")][0].split()[1]
windows = {}
for x in win:
    m = re.match(r"^(shard-\d(?:-rerun)?) (\S+) (\S+) exit=(\d+)$", x)
    if m:
        windows[m.group(1)] = (m.group(2), m.group(3), m.group(4))
rerun_check = rd(S / "64-09-rerun-check-out.txt").strip()
cls = rd(S / "64-09-class.txt")
cls_lines = [x for x in cls.split("\n") if x]
findings = [x for x in cls_lines if x.startswith("FINDING ")]
counts = [x for x in cls_lines if x.startswith("COUNTS ")][0]
findings_line = cls_lines[-1]
assert findings_line.startswith("FINDINGS ") and int(findings_line.split()[1]) == len(findings)
infos = [x for x in cls_lines if x.startswith("INFO ASK_IF_RED")]
collect = rd(S / "64-09-collectcheck.txt").strip().split("\n")
check64 = rd(S / "64-09-check64.txt").strip()
head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, check=True, cwd=ROOT).stdout.decode().strip()
assert head == F, "HEAD moved since the run's frozen commit"

# ---------------------------------------------------------------- 64-RUN-RECORD.md
R = []
a = R.append
a("# Phase 64 -- full governed suite run record (WREG-01, SC4)")
a("")
a("Written by the orchestrator from the run's own output files (scratch script `64-09-records.py`); nothing is retyped.")
a("The six shards ran one at a time in the main session (D40-16), in the background, per")
a("`.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` § The six shards, with no edit and no commit between the first")
a("launch and the last re-run. The run is in the real working tree: the developer's untracked Wave 2D paths are present,")
a("so disk-walking tests see them (the demo1a module-scope figure counts 62 here), and the gitignored `evidence/`")
a("directory (present since 2026-10-01) exists. Neither was touched.")
a("")
a(f"**Run commit F:** `{F}` (EV64-K, the pre-registered classifier commit)")
a("")
a("Pre-shard checks before every launch: pytest process count 0; porcelain count 268; `git diff --quiet -- pyproject.toml")
a("src schemas contracts .gitignore` exit 0; no conftest. Collection check at F (`scripts/suite_shard_tools.py")
a(f"collect-check`, read-only): `{collect[-2]}`; `{collect[-1]}`.")
a("")
for n in range(1, 7):
    t = rd(S / f"64-09-shard-{n}.txt")
    st, en, rc = windows[f"shard-{n}"]
    kp = kp_events(rd(S / f"64-09-kp-{n}.txt"))
    a(f"## shard-{n}")
    a("")
    a(f"- Started {st}, ended {en} (UTC); pytest exit {rc}.")
    a(f"- Summary line: `{last_line(t)}`; pytest seconds {seconds(t)}.")
    if n == 3:
        a("- Shard-3 seconds against the 7200 s run timeout and the 3487 s Phase 55 figure (W1): first run "
          f"{seconds(t)} s; see the re-run below.")
    a(f"- Kernel-Power 506/507 events in the window: {len(kp)}" + (f" ({'; '.join(kp)})" if kp else "") + ".")
    a(f"- TimeoutExpired in the output: {'yes' if 'TimeoutExpired' in t else 'no'}.")
    rp = S / f"64-09-shard-{n}-rerun.txt"
    if rp.exists():
        rt = rd(rp)
        rst, ren, rrc = windows[f"shard-{n}-rerun"]
        rkp = kp_events(rd(S / f"64-09-kp-{n}-rerun.txt"))
        clean = not rkp and "TimeoutExpired" not in rt
        a(f"- D64-13 re-run (alone, same command): started {rst}, ended {ren}; exit {rrc}; summary `{last_line(rt)}`;"
          f" seconds {seconds(rt)}; Kernel-Power events {len(rkp)}; {'clean' if clean else 'RERUN_UNCLEAN'}."
          " The classifier counts this shard by the re-run.")
        if n == 3:
            a(f"- SHARD3_SECONDS (re-run) {seconds(rt)} s: under the 7200 s timeout; Phase 55 measured 3487.39 s.")
    a("")
a("## Re-run completeness check (`64-09-rerun-check.py`)")
a("")
a("```")
a(rerun_check)
a("```")
a("")
run_record = "\n".join(R)

# ---------------------------------------------------------------- question plan
by_file: dict[str, list[str]] = {}
detail = {}
for x in findings:
    m = re.search(r"(tests/\S+?\.py)::(\S+)", x)
    node = f"{m.group(1)}::{m.group(2)}"
    by_file.setdefault(m.group(1), []).append(node)
    detail[node] = x
MSG = {}
for x in rd(S / "64-09-msgs-out.txt").split("\n"):
    pass
questions = []
for path in sorted(by_file):
    nodes = sorted(by_file[path])
    parts = [nodes[i:i + 2] for i in range(0, len(nodes), 2)]
    for i, part in enumerate(parts, 1):
        questions.append((path, i, len(parts), part))
QS = []
for k, (path, i, m, part) in enumerate(questions, 1):
    qid = f"F{k:02d}"
    head_txt = f"## {qid} -- {path}" + (f", part {i} of {m}" if m > 1 else "")
    QS.append({"id": qid, "heading": head_txt, "path": path, "part": i, "of": m, "nodes": part,
               "findings": [detail[n] for n in part]})

# ---------------------------------------------------------------- 64-WREG-RESULT.md
W = []
b = W.append
b("# Phase 64 -- WREG-01 result for phases 62, 63 and 64")
b("")
b("Written by the orchestrator from committed records and the run's own files (scratch script `64-09-records.py`). It")
b("records outcomes and puts every unaccounted node to the developer (Task 4); it rules on nothing.")
b("")
b("## Phase 62")
b("")
b("- Baseline EV62-B `22583c655c` (`62-WREG-BASELINE-RUN.txt`, runs A/B/C at `09c6665017`).")
b("- R62-B1: the three baseline reds accepted as reference by the developer (\"Accept as reference (Recommended)\").")
b("- Phase end: CHANGES 0 (`a286042bd9`); no finding (`c5b3102bae`).")
b("")
b("## Phase 63")
b("")
b("- EV63-E `1b67a17ea3`: CHANGES 126; F1-F6 and N1 ruled by the developer (`63-WREG-RULINGS.md`, `634c58d781`).")
b("- The whole-suite check deferred by Phase 63 is the run recorded here (`64-RUN-RECORD.md`).")
b("")
b("## Phase 64")
b("")
b("- WOUT-01 apply judge: `64-APPLY-RESULT.md` (`f4620eebcf`), JUDGE_OK; 21 admitted ids applied in C64-A1..A6.")
b(f"- Full run at F `{F}`, six shards plus D64-13 re-runs of shards 1 and 3 (`64-RUN-RECORD.md`).")
b("- Classifier `64-WREG-CLASSIFY.py.txt` over `64-WREG-EXPECTED.txt` (both committed at F, before shard 1), basis per")
b("  B1 \"Baselined + no-baseline split (Recommended)\" and B2 \"Ask per test, grouped by file (Recommended)\"")
b("  (`64-SUITE-RULINGS.md`, `371e166ac9`).")
b("")
b(f"Classification counts: `{counts}`")
b("")
b("Every FINDING line, verbatim from the classifier output:")
b("")
b("```")
for x in findings:
    b(x)
b("```")
b("")
b(findings_line)
b("")
b("### D64-11: the demo1a pair and F3/F4, re-measured in this run")
b("")
b("| Node | Outcome now | History | Result |")
b("|---|---|---|---|")
for x in infos:
    m = re.match(r"^INFO ASK_IF_RED green (\S+) ## (.*)$", x)
    b(f"| `{m.group(1)}` | PASSED | {m.group(2)} | info (green) |")
for x in findings:
    if "[CLASS.ask_if_red]" in x:
        m = re.search(r"ASK_IF_RED (\S+) is (\S+) \((shard-\d)\); history: (.*) \[CLASS", x)
        b(f"| `{m.group(1)}` | {m.group(2)} ({m.group(3)}) | {m.group(4)} | FINDING (asked, Task 4) |")
b("")
b("### Git-level evidence")
b("")
b("- WREG-PIN (64-01 § Common SC5 command): commit form exit 0; worktree form exit 0.")
b("- `tests/test_run_service_pins.py`: 9 PASSED in this run, none failed.")
b("- CHECK64 `--end HEAD` at F:")
b("")
b("```")
b(check64)
b("```")
b("")
b("### Facts recorded with the findings (measured, not causes ruled)")
b("")
b("- The seven NO_BASELINE_RED demo1a nodes are exactly seven of the nine `known_failed_ids` of")
b("  `.planning/suite-runtime/SUITE-MEASURE-PHASE-55.json` (v6.2, 2026-11-18); the other two are R62-B1's PRIOR")
b("  `test_demo0_summary` nodes, red here too as expected.")
b("- Their first assertion lines in this run (`64-09-msgs.py`, CR stripped):")
b("  - certification gate record / certification replay (3): an assertion that `evidence/` (or `evidence/demo1a_runs`)")
b("    does not exist; the gitignored `evidence/demo1a_runs` is present in this working tree.")
b("  - readonly proof (3): `the reflog line carries no identity segment` / `assert None is not None` on the origin/main")
b("    ref and its newest reflog entry.")
b("  - reconciliation (1): the committed record differs from a fresh build (`At index 4381 diff: b'f' != b't'`).")
b("  - profile boundaries (2, D64-11): module-scope figure 62 vs 60, and extra items in the outside-glob routing set.")
b("- `test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed` is")
b("  SKIPPED: `ac63778db896cd82e4d6407ebcae79092b678ab6 is a root commit for src/hayes_verify/cli.py; no parent")
b("  revision to plant against`.")
b("- `test_run_service_entry_sources.py::test_the_pin_split_record_names_both_pin_checks` PASSED; it is absent from")
b("  the baseline because commit `bea0f18e08` (63-07, WSPLIT-01) added it after EV62-B.")
b("")
b("### Per-file question plan (Task 4, R64-07 \"Accept the pair form (Recommended)\")")
b("")
b("One question per file, single-select for one node (`Accept the new outcome` / `Carry red, named` / `Stop`),")
b("multi-select Accept/Carry pairs for two nodes (Stop via Other), stated `part i of m` for more than two. Batches of at")
b("most four questions.")
b("")
for q in QS:
    form = "single-select" if len(q["nodes"]) == 1 else "multi-select pairs"
    b(f"- {q['id']} (batch {1 + (int(q['id'][1:]) - 1) // 4}) `{q['path']}`"
      + (f", part {q['part']} of {q['of']}" if q["of"] > 1 else "") + f": {form}; nodes "
      + ", ".join(f"`{n.split('::', 1)[1]}`" for n in q["nodes"]))
b("")
result = "\n".join(W)

for name, text in (("64-RUN-RECORD.md", run_record), ("64-WREG-RESULT.md", result)):
    data = text.encode("utf-8")
    assert b"\r" not in data
    (PH64 / name).write_bytes(data)
    print(f"WROTE {name} {len(data)} B")
(S / "64-09-questions.json").write_bytes((json.dumps(QS, indent=2) + "\n").encode("utf-8"))
print(f"QUESTIONS {len(QS)}: " + ", ".join(f"{q['id']} {q['path']} {q['part']}/{q['of']} n={len(q['nodes'])}" for q in QS))
```

`$SCRATCH/64-09-msgs.py`, sha256 `8a0eb40978e47697f075f7262e56bf662255d1983cafc3d53118bf1fc3896ea2`:

```python
"""Scratch (64-09 Task 3, orchestrator): the first assertion/error line of each finding node's failure block in the
shard outputs (re-run output where one exists), and the Phase 55 failed ids. Prints only; writes nothing."""

import json
import re
from pathlib import Path

S = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
ROOT = Path("C:/temp/standars/hayes-verify")
cls = (S / "64-09-class.txt").read_bytes().decode("utf-8", "replace").replace("\r", "")
nodes = []
for line in cls.split("\n"):
    if line.startswith("FINDING "):
        m = re.search(r"(tests/\S+?\.py::\S+)", line)
        nodes.append(m.group(1))
texts = {}
for n in range(1, 7):
    p = S / f"64-09-shard-{n}-rerun.txt"
    if not p.exists():
        p = S / f"64-09-shard-{n}.txt"
    texts[n] = p.read_bytes().decode("utf-8", "replace").replace("\r", "")
for node in nodes:
    func = node.split("::", 1)[1].split("[")[0]
    for n, t in texts.items():
        i = t.find(f"_ {func} _")
        if i < 0:
            continue
        block = t[i:i + 60000].split("\n")
        es = [x for x in block[1:] if x.startswith("E ")][:3]
        loc = [x for x in block[1:] if re.match(r"^tests/\S+\.py:\d+: ", x)][:1]
        print(f"NODE {node} (shard-{n})")
        for e in es:
            print("   ", e[:300])
        for x in loc:
            print("   at", x[:200])
        break
    else:
        print(f"NODE {node}: no failure block")
rec = json.loads((ROOT / ".planning/suite-runtime/SUITE-MEASURE-PHASE-55.json").read_bytes())
print("P55 known_failed_ids:")
for x in rec.get("known_failed_ids", []):
    print("  ", x)
```

`$SCRATCH/64-09-wrec.py`, sha256 `d0aa9c00dc8a4e899ef7fdefdc186c16c020bb7cc6dec52877b662499dc1cffb`:

```python
"""Scratch (64-09 Task 4, orchestrator): append one batch of WREG-01 per-test rulings to 64-WREG-RULINGS.md from a
JSON of exactly what was asked and selected. Usage: ./.venv/Scripts/python.exe -B <this> <asked-json> <batch k>

Per the R64-07 form: the selected line lists every selected label in option order; a `**Ruling for <node>:**` line is
written only when exactly one label of that node's pair was selected (single-select: the one node, when the label is
`Accept the new outcome` or `Carry red, named`). A node with neither or both gets no ruling line and is asked again.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
PH64 = ROOT / ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
REC = PH64 / "64-WREG-RULINGS.md"
RESULT = (PH64 / "64-WREG-RESULT.md").read_bytes().decode("utf-8").replace("\r", "")
p64 = RESULT.split("\n## Phase 64", 1)[1].split("\n## ", 1)[0]
FINDING_NODES = set(re.findall(r"tests/\S+?\.py::\S+", "\n".join(x for x in p64.split("\n") if x.startswith("FINDING "))))

HEAD = (
    "# Phase 64 -- WREG-01 full-run rulings\n"
    "\n"
    "Written and committed by the orchestrator, one commit per batch, from its own AskUserQuestion in the main session\n"
    "(plan 64-09 Task 4). The question form is the developer's ruling R64-07 (\"Accept the pair form (Recommended)\",\n"
    "64-RULINGS-PLAN.md § R64-07): one question per file, single-select for one node, multi-select Accept/Carry pairs for\n"
    "two, stated 'part i of m' questions for more than two. A node's ruling is its `**Ruling for <node>:**` line only; a\n"
    "node with neither or both of its pair selected has no ruling line and is asked again in a later question.\n"
)


def main(path, k):
    asked = json.loads(Path(path).read_bytes().decode("utf-8"))
    old = REC.read_bytes() if REC.exists() else None
    out = []
    unruled = []
    for q in asked:
        labels = [lab for lab, _d in q["options"]]
        sel = q["selected"]
        assert all(s in labels for s in sel), (q["id"], sel)
        for node in q["pairs"]:
            assert node in FINDING_NODES, node
        sel_ordered = [lab for lab in labels if lab in sel]
        out += [q["heading"], "", f"**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch {k}.", "",
                f'**Question as asked (verbatim):** "{q["question"]}"', "", "**Options offered, in order:**", ""]
        out += [f'- `{lab}` -- "{desc}"' for lab, desc in q["options"]]
        out += ["", "**Option selected (verbatim):** " + "; ".join(f'"{s}"' for s in sel_ordered), ""]
        for node, pair in q["pairs"].items():
            hit = [s for s in sel_ordered if s in pair]
            if len(hit) == 1:
                out += [f'**Ruling for {node}:** "{hit[0]}"', ""]
            else:
                unruled.append(node)
        out += ["**Free-text notes (verbatim):** none", ""]
    text = "\n".join(out)
    data = (HEAD + "\n" + text).encode("utf-8") if old is None else old + ("\n" + text).encode("utf-8")
    assert b"\r" not in data
    REC.write_bytes(data)
    print(f"BATCH {k} RECORDED {[q['id'] for q in asked]} {len(data)} B")
    for n in unruled:
        print(f"UNRULED {n}")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
```

`$SCRATCH/64-09-collectcheck.py`, sha256 `c3e3c080b4253a762939c381ddc2ee6c01351b3174bcdd891252eddcdd090b86`:

```python
"""Scratch (64-09 Task 2, orchestrator): the procedure's collection check -- collect-only of the whole tree and of each
of the six shards' file lists (from the committed manifest), then scripts/suite_shard_tools.py collect-check
(read-only use of scripts/). Outputs only into SCRATCH. Run from the repository root after no other pytest runs:
./.venv/Scripts/python.exe -B <this file>
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
P = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
PY = "./.venv/Scripts/python.exe"
manifest = json.loads((ROOT / "tests" / "suite_shards.json").read_bytes().decode("utf-8"))


def collect(args, out):
    r = subprocess.run([PY, "-m", "pytest", "-q", "--collect-only", "-p", "tests.aa4_suite_netblock", *args],
                       capture_output=True, cwd=ROOT)
    (P / out).write_bytes(r.stdout + r.stderr)
    return r.returncode


rc = [collect([], "64-09-collect-whole.txt")]
for i, shard in enumerate(manifest["shards"], start=1):
    rc.append(collect(shard["files"], f"64-09-collect-shard-{i}.txt"))
print("collect exits", rc)
args = [PY, "scripts/suite_shard_tools.py", "collect-check", "--whole", str(P / "64-09-collect-whole.txt")]
for i in range(1, 7):
    args += ["--shard", str(P / f"64-09-collect-shard-{i}.txt")]
r = subprocess.run(args, capture_output=True, cwd=ROOT)
(P / "64-09-collectcheck.txt").write_bytes(r.stdout + r.stderr)
sys.stdout.write((r.stdout + r.stderr).decode("utf-8", errors="replace"))
print(f"COLLECT_CHECK_EXIT={r.returncode}")
sys.exit(0)
```

`$SCRATCH/64-09-kp.ps1`, sha256 `51b541607d253ee9e5a04030ee29180c75ddedcf2bb1888f9309a81f81f03fd0`:

```powershell
# Scratch (64-09 Task 2, orchestrator): Kernel-Power 506/507 events for one shard window into a file.
# Usage: pwsh -NoProfile -File 64-09-kp.ps1 <startUTC> <endUTC> <outfile>
param([string]$StartUtc, [string]$EndUtc, [string]$Out)
$s = ([datetime]::Parse($StartUtc, $null, [System.Globalization.DateTimeStyles]::AdjustToUniversal)).ToLocalTime()
$e = ([datetime]::Parse($EndUtc, $null, [System.Globalization.DateTimeStyles]::AdjustToUniversal)).ToLocalTime()
$ev = Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-Kernel-Power'; Id=506,507; StartTime=$s; EndTime=$e} -ErrorAction SilentlyContinue
$text = "window local $s .. $e`n" + (($ev | Format-List TimeCreated,Id,Message | Out-String))
[System.IO.File]::WriteAllText($Out, $text)
"events $(@($ev).Count)"
```

## Self-Check: PASSED
