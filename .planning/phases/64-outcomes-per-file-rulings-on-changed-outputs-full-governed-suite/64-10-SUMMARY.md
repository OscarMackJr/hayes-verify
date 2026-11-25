---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 10
subsystem: planning-records
tags: [wrec-01, wreg-01, wout-01, phase-end, dispatch-check, closemap]
requires: [64-09]
provides: [D64-12 WREC-01 amendment, phase-end evidence for SC2/SC5, CHECK64 self-test evidence of record]
affects: [.planning/REQUIREMENTS.md]
tech-stack:
  added: []
  patterns: [one-line byte edit by venv script, closemap over committed rulings]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-10-SUMMARY.md
  modified:
    - .planning/REQUIREMENTS.md
decisions:
  - "WREC-01 line 64 amended per D64-12; not ticked (orchestrator ticks by hand after verification)"
  - "CHECK64 --self-test HEAD failure recorded and carried per the developer's ruling 'Record and carry (Recommended)'; evidence of record is --self-test --end e68dee1dd0 (SELF-TEST 120/120)"
metrics:
  completed: 2026-11-25
  tasks: 2
  files: 2
---

# Phase 64 Plan 10: WREC-01 amendment and phase-end checks Summary

WREC-01 line 64 now reads "from git history, plus the R63-01 negative-control fixture copy
(`docs/ems_v2/ems_v2_run_records_v1_negative_control.json`). [Q5; R63-01]" (D64-12, one-line byte edit, C64-W);
at the phase end CHECK64 `--end HEAD` reads PROBLEMS 0, WREG-PIN exits 0 in both forms, the pins file passes
(9 PASSED), and the close-out run's single red maps to S2 (`CLOSE_OK`). CHECK64 `--self-test` fails at HEAD on its
tree-dependent D7 fixture; per the developer's ruling "Record and carry (Recommended)" the evidence of record is the
`--end e68dee1dd0` reading `COVERAGE OK` / `SELF-TEST 120/120`, and the fixture's tree-dependence is carried as named debt.

Dispatch rule: `.planning/v6.5-DISPATCH-RULE.md`. Permitted paths: `.planning/REQUIREMENTS.md` and this SUMMARY only.

## Values

- P0 = `065d493be482a22c505c8203153b5ad3bcedc119`
- PLAN_BASE = `24765999d7a677a223c2542cb95a39065ed47a56` (HEAD at the start of Task 1)
- SCRATCH = `/c/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64`
  (Python path arguments used the `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64` form)
- Before-snapshots at PLAN_BASE: porcelain 268, `-uall` 292, `git diff | sha256sum` `d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62`.

## Commits

| Commit | Id | Paths |
|---|---|---|
| `7e6bfc3242eee06c7e18e0ecad2729065009874c` | C64-W "docs(64-10): WREC-01 amended per D64-12 (git history plus the R63-01 fixture copy)" | `M .planning/REQUIREMENTS.md` |
| this SUMMARY, committed alone | docs(64-10) | `A` this file |

## Task 1 -- D64-12 WREC-01 amendment (C64-W)

`$SCRATCH/64-10-wrec.py` asserted the start bytes (11177 B, sha256 `3596e839a56e0eeedb0e4873b9456cdbac327b14134307cd524f13b1dc77338b`,
0 CR, 130 LF, line 64 `  from git history only. [Q5]`) and that the fixture path exists at HEAD, then wrote line 64 only.
Its output:

```
WREC_WRITTEN 11177 3596e839a56e0eeedb0e4873b9456cdbac327b14134307cd524f13b1dc77338b -> 11287 52109ec42e03d853a408e05315769e6c7c31723d2e195a34c2e5e5721336c23b diff [64]
```

Task 1 `<automated>` verify, run as written:

```
WREC_OK [64]
M	.planning/REQUIREMENTS.md
FIXTURE_PRESENT
```

The WREC-01 checkbox stays `- [ ]`; no Traceability row was edited.

## Task 2 -- phase-end checks

### CHECK64 `--end HEAD` (`$SCRATCH/64-10-end.txt`)

```
END_EXIT=0
PLANS 28
PROBLEMS 0
```

### CHECK64 `--self-test` at HEAD (`$SCRATCH/64-10-self.txt`), verbatim last lines -- the ruled failure

```
SELF_EXIT=1
Traceback (most recent call last):
  File "C:\temp\standars\hayes-verify\.planning\phases\64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite\64-DISPATCH-CHECK.py.txt", line 2645, in <module>
    sys.exit(main(sys.argv[1:]))
             ^^^^^^^^^^^^^^^^^^
  File "C:\temp\standars\hayes-verify\.planning\phases\64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite\64-DISPATCH-CHECK.py.txt", line 2632, in main
    return self_test(end)
           ^^^^^^^^^^^^^^
  File "C:\temp\standars\hayes-verify\.planning\phases\64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite\64-DISPATCH-CHECK.py.txt", line 2334, in self_test
    raise ValueError(f"REGEN-row manifest is {len(regen_raw)} B sha256 {regen_sha}, not the pre-registered bytes")
ValueError: REGEN-row manifest is 16325 B sha256 a25823cc93af046a12e2235bf7ec676075a60a196b66186f9066bd18cbcd5645, not the pre-registered bytes
```

`grep -c '^COVERAGE OK'` on it prints 0. Cause: `self_test` (:2329-2334) inserts the `tests/test_ems_v2_output_regen.py`
shard-3 row into the manifest at the checked rev and pins the result to 16280 B / `f814d39c...`; 1ba442ad05 (64-03)
committed that row and 709b9ac6a5 (64-08) changed the counts, so at HEAD the insert gives 16325 B.

### CHECK64 `--self-test --end e68dee1dd0c1272b1a6280690bc0d14d85fd8d79` -- self-test evidence of record

Re-run at HEAD `7e6bfc3242` after the ruling (`$SCRATCH/64-10-self-e68.txt`); e68dee1dd0 is the parent of 1ba442ad05,
the rev the fixture was built for. `E68_SELF_EXIT=0`, `grep -c FAIL` 0. Lines:

```
REGEN-ROW 16280 B sha256 f814d39cc357f15129e29ff2c36b057bc77d7285d0f294af06b00b7bbc8f1c8b
COVERAGE OK sub-rules=90 mutated=89 unreachable=1
SELF-TEST 120/120
```

(An earlier diagnostic at `--end P0` read `SELF-TEST 0/0` with 11 BASELINE PROBLEMs, because the 64-01 dispatch-rule
append is not present at P0; it is not a usable rev for this check.)

### WREG-PIN (SC5)

- Commit form `git diff --quiet f46c390cc9ff84dcc0f3632525f55a8a33dd0f8c HEAD -- <SC5 pathspec>`: exit 0 (`WREG_PIN_COMMITTED_OK`).
- Worktree form `git diff --quiet -- <SC5 pathspec>`: exit 0 (`WREG_PIN_WORKTREE_OK`).
- `docs/demo3/FIXTURE_RUN_PACKAGE.json` and the profile 347364b8 are in that pathspec: byte-unchanged since BASE.

### Close-out pytest (R=`close`)

`./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_pins.py tests/test_ems_v2_output_regen.py tests/test_run_service_replay.py tests/test_run_service_terminal.py tests/test_demo3_debt_pins.py tests/test_demo3_run_request.py tests/test_suite_shard_partition.py tests/test_suite_shard_completeness.py tests/test_lint_line_length_regression.py`,
background, unpiped, to `$SCRATCH/64-10-close-out.txt`; venv process count 0 before launch.

```
PYTEST_EXIT=1
FAILED tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor
1 failed, 109 passed in 108.77s (0:01:48)
```

- Every FAILED/ERROR line: the one above; no ERROR line.
- `PASSED tests/test_run_service_pins.py::` count: 9; no pins node failed.
- The REGEN determinism tests (`tests/test_ems_v2_output_regen.py`) and the accepted-output readers in the set
  (replay, terminal, demo3 debt pins / run request) passed.

### Closemap

```
CLOSEMAP SELF-TEST 5/5
MAPPED tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor S2
CLOSE_OK
CLOSEMAP_EXIT=0
```

The F2 node maps to S2: the selected S2 option "Minimal: shard-6 and the sum" prints
`partition tests red: test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` (64-SUITE-RULINGS.md § S2, 371e166ac9).

### Task 2 `<automated>` verify output

Run with this SUMMARY written but not yet committed; the trailing `cmp` loop is omitted here because the
after-snapshots are taken after this SUMMARY's commit (reported to the orchestrator).

```
END_EXIT=0
PROBLEMS 0
SELF_EXIT=1
0
ValueError: REGEN-row manifest is 16325 B sha256 a25823cc93af046a12e2235bf7ec676075a60a196b66186f9066bd18cbcd5645, not the pre-registered bytes
WREG_PIN_COMMITTED_OK
WREG_PIN_WORKTREE_OK
PYTEST_EXIT=1
FAILED tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor
9
CLOSEMAP SELF-TEST 5/5
CLOSEMAP_EXIT=0
CLOSE_OK
DEBT_LINE 1
1
1
```

## Carried debt (D64-08)

Carried to the v6.5 milestone audit as listed debt, not worked here (64-CONTEXT.md D64-08, verbatim, one line):

CR63R2-IN-01 (rebind-only plant), RV3 (CR63-IN-01..04), RV5 (N2), RV8 (CR63R2-IN-02/03), CR63R3-IN-01..03, RV25 (CR63R5-IN-01), the RV18/RV22/RV24 runtime-environment and object-store routes, CR62* info items.

Added named debt item (per the developer's ruling below):

- CHECK64 self-test D7 fixture is tree-dependent (REGEN-row insert at the checked rev; fails at HEAD after 1ba442ad05/709b9ac6a5; 120/120 at e68dee1dd0) -- carried to the v6.5 milestone audit with s56/s36 per ruling 'Record and carry (Recommended)'

## Deviations from Plan

### STOP and the developer's ruling (CHECK64 `--self-test` at HEAD)

The plan's acceptance `SELF_EXIT=0`, `COVERAGE OK`, `SELF-TEST n/n` failed at HEAD. The executor stopped after C64-W,
committed nothing further and returned the facts. The orchestrator asked the developer; the ruling, relayed by the
orchestrator verbatim:

Asked by the orchestrator's own AskUserQuestion, 2026-11-25.

**Question as asked (verbatim):** "Plan 64-10 STOP: CHECK64 --self-test fails at HEAD with ValueError at :2334. Its D7 fixture inserts the regen shard row into the manifest at the checked rev and pins the result to 16280 B / f814d39c; since 64-03 committed that row and 64-08 changed the counts, at HEAD the insert gives 16325 B. It is a self-test fixture built from the live tree, not a check finding (--end HEAD reads PROBLEMS 0), the same tree-dependence class as the s56/s36 item 63-VERIFICATION carries. At the pre-row rev e68dee1dd0 it reads COVERAGE OK and SELF-TEST 120/120. CHECK64 is outside 64-10's permitted paths. How should 64-10 close?"

**Options offered, in order:**

- `Record and carry (Recommended)` -- "64-10 records the HEAD failure verbatim, plus the 120/120 reading at --end e68dee1dd0 (the rev the fixture was built for), as its self-test evidence. The fixture's tree-dependence is carried to the v6.5 milestone audit as named debt with s56/s36. CHECK64 is not edited, and the phase proceeds to SUMMARY, review and verification."
- `Gap plan to fix CHECK64` -- "Pause 64-10. A new plan makes the fixture tree-independent (build it from the E63 or BASE manifest), self-tests it at HEAD, then 64-10 resumes. Needs a CHECK64 revision under its own ruling."
- `Stop` -- "Pause the phase here for your investigation."

**Option selected (verbatim):** "Record and carry (Recommended)"

**Free-text notes (verbatim):** none

CHECK64 was not edited.

### Executor readings in the closemap (stated so they can be corrected)

1. **W8 reading.** The classifier's BASELINED FINDING lines read `baseline <X> -> run <OUTCOME>`, so the literal first
   word after the last `-> ` is `run`, never an outcome. The closemap takes the first outcome word (PASSED, FAILED,
   ERROR, SKIPPED, XFAIL, XPASS, ABSENT) after the last `-> `; red iff FAILED or ERROR; a line ending
   `[CLASS.ask_if_red]` is red; a line with no `-> ` is not red. The first self-test draft, using the literal first
   word, read 4/5 on the synthetic `baseline PASSED -> run FAILED` case. No effect on this run: the only red maps via S2
   and no WREG-ruled node is in the close-out set.
2. **Short-id check.** For `Accept: <x>` / `Carry red: <x>` labels the closemap also requires `<x>` to be a substring
   of the node's function name. This is stricter than the plan; a mismatch can only produce UNMAPPED, never a wrong MAPPED.

### Not done

- `63-DISPATCH-CHECK.py.txt --self-test` (63-VERIFICATION.md :141 carried item) was not re-run: the plan names CHECK64.
- No checkbox ticked, no Traceability row edited, STATE.md and ROADMAP.md untouched, no gsd-sdk tracking helper called.

## Worktree (T-1-11)

After-snapshots taken after this SUMMARY's commit; `cmp` results are in the Task 2 verify output above
(no `WORKTREE_CHANGED` line) and are reported to the orchestrator.

## Orchestrator by hand after verification

1. Tick WREC-01 in `.planning/REQUIREMENTS.md` with its derivation (D64-12: amended at C64-W `7e6bfc3242`, citing R63-01 and the fixture copy at C63-4 `9478bbf5ce`) and update its Traceability row.
2. Tick WOUT-01 and WREG-01 and update their Traceability rows.
3. Update STATE.md and ROADMAP.md by hand.
4. The REQUIREMENTS.md tick must land before the final verifier digest is taken (memory: verification digest stales on shared files).

## Enforcing scratch scripts (64-01 § Common)

### `$SCRATCH/64-10-wrec.py` -- sha256 `5e0f3c3c95559b8bf5946ac4cf3f1f2ed712a664f7bf9d19f314ddc48dd82050`

````python
"""64-10 Task 1 (D64-12): one-line byte edit of .planning/REQUIREMENTS.md line 64 (WREC-01)."""
import hashlib
import subprocess
import sys
from pathlib import Path

PATH = Path(".planning/REQUIREMENTS.md")
START_SHA = "3596e839a56e0eeedb0e4873b9456cdbac327b14134307cd524f13b1dc77338b"
OLD_LINE = b"  from git history only. [Q5]"
NEW_LINE = (
    b"  from git history, plus the R63-01 negative-control fixture copy "
    b"(`docs/ems_v2/ems_v2_run_records_v1_negative_control.json`). [Q5; R63-01]"
)
FIXTURE = "docs/ems_v2/ems_v2_run_records_v1_negative_control.json"


def main() -> int:
    old = PATH.read_bytes()
    sha = hashlib.sha256(old).hexdigest()
    assert sha == START_SHA, ("START_SHA_MISMATCH", sha)
    assert old.count(b"\r") == 0, "CR_PRESENT"
    assert old.count(b"\n") == 130, ("LF_COUNT", old.count(b"\n"))
    lines = old.split(b"\n")
    assert lines[63] == OLD_LINE, ("LINE64_MISMATCH", lines[63])
    assert old.count(OLD_LINE) == 1, "OLD_LINE_NOT_UNIQUE"
    probe = subprocess.run(["git", "cat-file", "-e", "HEAD:" + FIXTURE], capture_output=True)
    assert probe.returncode == 0, "FIXTURE_ABSENT_AT_HEAD"
    lines[63] = NEW_LINE
    new = b"\n".join(lines)
    o = old.split(b"\n")
    n = new.split(b"\n")
    diff = [i + 1 for i in range(max(len(o), len(n))) if (o[i] if i < len(o) else None) != (n[i] if i < len(n) else None)]
    assert diff == [64], ("DIFF_LINES", diff)
    assert new.count(b"\r") == 0 and new.count(b"\n") == 130, "NEW_COUNTS"
    assert b"- [ ] **WREC-01**" in new, "CHECKBOX_CHANGED"
    PATH.write_bytes(new)
    back = PATH.read_bytes()
    assert back == new, "WRITE_READBACK"
    print("WREC_WRITTEN", len(old), sha, "->", len(new), hashlib.sha256(new).hexdigest(), "diff", diff)
    return 0


if __name__ == "__main__":
    sys.exit(main())
````

### `$SCRATCH/64-10-closemap.py` -- sha256 `cdb8dfcb320abbb8a01b3ffe6363255c7cc36261b7e5dcd516335d6898b357e1`

````python
"""64-10 Task 2 closemap: map every FAILED/ERROR line of the close-out run to a ruling id.

Usage:
  closemap.py <close-out output file>   -> one MAPPED/UNMAPPED line per FAILED/ERROR line, then CLOSE_OK or CLOSE_BAD <n>
  closemap.py --self-test               -> CLOSEMAP SELF-TEST k/5

Records are read from the committed tree at HEAD only (git show, bytes, decoded UTF-8):
  64-WOUT-RULINGS.md + 64-WOUT-EDITS.json   Keep old / Keep red id: its `nodes` map to it; an admitted id's
                                            `turns_red` not cleared by an admitted Rewrite maps to it
  P01                                       its two nodes map to P01
  64-SUITE-RULINGS.md S2                    the F2 node maps to S2 when the selected option's printed
                                            consequence `partition tests red:` names it
  64-WREG-RULINGS.md (W-C) + 64-WREG-RESULT.md (W8)
                                            `**Ruling for <node>:**` with a Carry label maps to its F<nn>; with
                                            an Accept label only when the after-outcome on the node's FINDING line
                                            in section Phase 64 is red (word after the last `-> ` is FAILED/ERROR,
                                            or the line ends `[CLASS.ask_if_red]`)
  R63-02 (63-04-PLAN.md, sha256 69647bf1...) a carried node not in the `nodes` of any admitted id maps to R63-02
"""
import hashlib
import json
import re
import subprocess
import sys

PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
PH63 = ".planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate"
R6302_SHA = "69647bf179bd5967c5565e4bd1384379ec8dfd47ee2244f2be4d202700eefdf4"
F2_NODE = "tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor"
ADMITTING = {"Accept", "Rewrite"}
KEEPING = {"Keep old", "Keep red"}
OUTCOME_WORDS = ("PASSED", "FAILED", "ERROR", "SKIPPED", "XFAIL", "XPASS", "ABSENT")
SUMMARY_RE = re.compile(
    r"^(=+ )?\d+ (passed|failed|errors?|skipped|xfailed|xpassed|warnings?|deselected|rerun)"
    r"(, \d+ (passed|failed|errors?|skipped|xfailed|xpassed|warnings?|deselected|rerun))*"
    r" in [0-9.]+s( \([0-9:.]+\))?( =+)?$"
)


def show(path):
    out = subprocess.run(["git", "show", "HEAD:" + path], capture_output=True, check=True).stdout
    return out.decode("utf-8").replace("\r", "")


def strip_rec(label):
    return label[: -len(" (Recommended)")] if label.endswith(" (Recommended)") else label


def sections(text, head_re):
    """Split text into {id: body} on headings matching head_re (group 1 = id)."""
    out = {}
    cur = None
    for line in text.split("\n"):
        m = head_re.match(line)
        if m:
            cur = m.group(1)
            out[cur] = []
            continue
        if line.startswith("## "):
            cur = None
            continue
        if cur is not None:
            out[cur].append(line)
    return out


SEL_RE = re.compile(r'^\*\*Option selected \(verbatim\):\*\* "(.*)"$')
OPT_RE = re.compile(r'^- `([^`]+)` -- "(.*)"$')
RULING_RE = re.compile(r'^\*\*Ruling for (.+?):\*\* "(.*)"$')


def build_maps(rec):
    """rec: dict of texts -> (ordered list of (kind, mapping-fn)) as one function node -> id or None."""
    # WOUT rulings and edits
    wsec = sections(rec["wout_rulings"], re.compile(r"^## (\S+) -- .+$"))
    selected = {}
    for qid, body in wsec.items():
        for line in body:
            m = SEL_RE.match(line)
            if m:
                selected[qid] = strip_rec(m.group(1))
    edits = json.loads(rec["wout_edits"]) if rec["wout_edits"] else {"questions": []}
    qnodes = {q["id"]: list(q.get("nodes", [])) for q in edits["questions"]}
    qred = {q["id"]: list(q.get("turns_red", [])) for q in edits["questions"]}
    admitted = [q for q, lab in selected.items() if lab in ADMITTING]
    admitted_cleared = set()
    for q in admitted:
        admitted_cleared.update(qnodes.get(q, []))
    rewrite_cleared = set()
    for q in admitted:
        if selected[q] == "Rewrite":
            rewrite_cleared.update(qnodes.get(q, []))
    keep_map = {}
    for q, lab in selected.items():
        if lab in KEEPING:
            for n in qnodes.get(q, []):
                keep_map.setdefault(n, q)
    turns_map = {}
    for q in admitted:
        for n in qred.get(q, []):
            if n not in rewrite_cleared:
                turns_map.setdefault(n, q)
    p01_map = {n: "P01" for n in qnodes.get("P01", [])} if "P01" in selected else {}

    # S2
    s2_map = {}
    ssec = sections(rec.get("suite_rulings", ""), re.compile(r"^## (S2) -- .+$"))
    if "S2" in ssec:
        sel = None
        opts = {}
        for line in ssec["S2"]:
            m = SEL_RE.match(line)
            if m:
                sel = strip_rec(m.group(1))
            m = OPT_RE.match(line)
            if m:
                opts[strip_rec(m.group(1))] = m.group(2)
        desc = opts.get(sel or "", "")
        if "partition tests red: " in desc:
            reds = desc.split("partition tests red: ", 1)[1].strip()
            names = [x.strip() for x in reds.split(",")] if reds != "none" else []
            if F2_NODE.split("::", 1)[1] in names:
                s2_map[F2_NODE] = "S2"

    # WREG (W-C, W8)
    after_red = {}
    res = rec.get("wreg_result", "")
    p64 = sections(res, re.compile(r"^## (Phase 64)$")).get("Phase 64", [])
    for line in p64:
        if not line.startswith("FINDING "):
            continue
        parts = line.split(" ")
        if len(parts) < 3:
            continue
        node = parts[2]
        if line.endswith("[CLASS.ask_if_red]"):
            red = True
        elif "-> " in line:
            # the outcome word after the last `-> ` (the classifier writes `-> run <OUTCOME>` for BASELINED lines)
            tail = line.rsplit("-> ", 1)[1].split(" ")
            words = [w for w in tail if w in OUTCOME_WORDS]
            red = bool(words) and words[0] in ("FAILED", "ERROR")
        else:
            red = False
        after_red[node] = red
    wreg_map = {}
    fsec = sections(rec.get("wreg_rulings", ""), re.compile(r"^## (F\d+) -- .+$"))
    for fid, body in fsec.items():
        for line in body:
            m = RULING_RE.match(line)
            if not m:
                continue
            node, label = m.group(1), m.group(2)
            func = node.rsplit("::", 1)[-1]
            if label in ("Accept the new outcome",) or (
                label.startswith("Accept: ") and label[len("Accept: "):] in func
            ):
                if after_red.get(node, False):
                    wreg_map.setdefault(node, fid)
            elif label in ("Carry red, named",) or (
                label.startswith("Carry red: ") and label[len("Carry red: "):] in func
            ):
                wreg_map.setdefault(node, fid)

    # R63-02
    r_map = {}
    for n in rec.get("r6302", []):
        if n not in admitted_cleared:
            r_map[n] = "R63-02"

    order = [keep_map, turns_map, p01_map, s2_map, wreg_map, r_map]

    def lookup(node):
        for mp in order:
            if node in mp:
                return mp[node]
        return None

    return lookup


def r6302_list(plan_text):
    body = sections(plan_text, re.compile(r"^## (R63-02 carried red list) \(98 nodes\)$")).get(
        "R63-02 carried red list", []
    )
    items = [ln[3:-1] for ln in body if ln.startswith("- `") and ln.endswith("`")]
    blob = ("\n".join(items) + "\n").encode("utf-8")
    sha = hashlib.sha256(blob).hexdigest()
    assert sha == R6302_SHA and len(items) == 98, ("R63_02_LIST_MISMATCH", sha, len(items))
    return items


def load_records():
    return {
        "wout_rulings": show(PH64 + "/64-WOUT-RULINGS.md"),
        "wout_edits": show(PH64 + "/64-WOUT-EDITS.json"),
        "suite_rulings": show(PH64 + "/64-SUITE-RULINGS.md"),
        "wreg_rulings": show(PH64 + "/64-WREG-RULINGS.md"),
        "wreg_result": show(PH64 + "/64-WREG-RESULT.md"),
        "r6302": r6302_list(show(PH63 + "/63-04-PLAN.md")),
    }


def red_lines(text):
    lines = [ln for ln in text.replace("\r", "").split("\n")]
    nonempty = [ln for ln in lines if ln.strip()]
    if not nonempty or not SUMMARY_RE.match(nonempty[-1].strip()):
        return None
    out = []
    for ln in lines:
        m = re.match(r"^(FAILED|ERROR) (\S+)", ln)
        if m:
            node = ln[len(m.group(1)) + 1:].split(" - ", 1)[0].strip()
            out.append(node)
    return out


def classify(nodes, rec):
    lookup = build_maps(rec)
    lines = []
    bad = 0
    for n in nodes:
        rid = lookup(n)
        if rid is None:
            lines.append("UNMAPPED " + n)
            bad += 1
        else:
            lines.append("MAPPED %s %s" % (n, rid))
    return lines, bad


def _syn(wout_sel=None, wout_nodes=None, fid_ruling=None, finding=None):
    wr = ""
    edits = {"questions": []}
    if wout_sel:
        wr = '## W99 -- tests/x.py\n\n**Option selected (verbatim):** "%s"\n' % wout_sel
        edits["questions"].append({"id": "W99", "nodes": wout_nodes, "turns_red": []})
    wreg = ""
    if fid_ruling:
        node, label = fid_ruling
        wreg = '## F01 -- tests/y.py\n\n**Ruling for %s:** "%s"\n' % (node, label)
    res = "## Phase 64\n\n```\n%s\n```\n" % (finding or "")
    return {
        "wout_rulings": wr,
        "wout_edits": json.dumps(edits),
        "suite_rulings": "",
        "wreg_rulings": wreg,
        "wreg_result": res,
        "r6302": [],
    }


def self_test():
    ok = 0
    a = "tests/y.py::test_alpha_node"
    # 1: no ruling -> UNMAPPED
    lines, bad = classify([a], _syn())
    ok += lines == ["UNMAPPED " + a] and bad == 1
    # 2: Keep old -> MAPPED W99
    lines, bad = classify([a], _syn(wout_sel="Keep old (Recommended)", wout_nodes=[a]))
    ok += lines == ["MAPPED %s W99" % a] and bad == 0
    # 3: Accept: <node> with red after-outcome -> MAPPED F01
    fin = "FINDING BASELINED %s baseline PASSED -> run FAILED (shard-1) [CLASS.baselined]" % a
    lines, bad = classify([a], _syn(fid_ruling=(a, "Accept: alpha_node"), finding=fin))
    ok += lines == ["MAPPED %s F01" % a] and bad == 0
    # 4: Carry red, named -> MAPPED F01
    lines, bad = classify([a], _syn(fid_ruling=(a, "Carry red, named")))
    ok += lines == ["MAPPED %s F01" % a] and bad == 0
    # 5: Accept: <node> with green after-outcome (FAILED -> PASSED) -> UNMAPPED (W8)
    fin = "FINDING BASELINED %s baseline FAILED -> PASSED (shard-1) [CLASS.baselined]" % a
    lines, bad = classify([a], _syn(fid_ruling=(a, "Accept: alpha_node"), finding=fin))
    ok += lines == ["UNMAPPED " + a] and bad == 1
    print("CLOSEMAP SELF-TEST %d/5" % ok)
    return 0 if ok == 5 else 1


def main(argv):
    if argv[1:] == ["--self-test"]:
        return self_test()
    with open(argv[1], "rb") as fh:
        text = fh.read().decode("utf-8", errors="replace")
    nodes = red_lines(text)
    if nodes is None:
        print("CUT")
        return 1
    lines, bad = classify(nodes, load_records())
    for ln in lines:
        print(ln)
    print("CLOSE_OK" if bad == 0 else "CLOSE_BAD %d" % bad)
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
````

## Known Stubs

None.

## Self-Check: PASSED

- C64-W `7e6bfc3242` exists and lists only `.planning/REQUIREMENTS.md`.
- Both scratch scripts exist with the sha256 values above.
